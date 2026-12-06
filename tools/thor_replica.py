"""Apply a reviewed edit plan through Storycraft's existing native MCP owner."""

import argparse
import hashlib
import json
import os
import subprocess
import time
from fractions import Fraction
from pathlib import Path

# Storycraft MCP assets.import is intentionally limited independently of the UI.
MCP_IMPORT_MAX_BYTES = 32 * 1024 * 1024

PROJECT_ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads(Path(path).read_text())


def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def probe(path):
    return json.loads(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)
    ], text=True))['streams']


def native_call(app, workspace, method, params):
    return json.loads(subprocess.check_output([
        'node', str(app.resolve() / 'scripts/storycraft-mcp.mjs'),
        '--socket', str(workspace.resolve() / 'storycraft.sock'),
        '--call', method, json.dumps(params),
    ], text=True))


def validate_cut(project, canonical, editorial):
    if [s['title'] for s in project['shots']] != [s['title'] for s in canonical['shots']]:
        raise ValueError('The replica must preserve the canonical shot order and membership')
    scenes = {s['id']: s for s in project['scenes']}
    original_scenes = {s['id']: s for s in canonical['scenes']}
    if len(scenes) != len(original_scenes):
        raise ValueError('The replica must preserve the canonical scenes')
    for live, shot, definition in zip(project['shots'], canonical['shots'], editorial['shots']):
        if any(live[field] != shot[field] for field in ['description', 'anchor_prompt']):
            raise ValueError('Authored shot words changed: ' + shot['title'])
        scene, original = scenes.get(live['scene']), original_scenes[shot['scene']]
        if not scene or any(scene[field] != original[field] for field in ['title', 'collection']):
            raise ValueError('Shot scene or collection changed: ' + shot['title'])
        if Fraction(str(live['duration'])) * editorial['fps'] != definition['target_frames']:
            raise ValueError('A shot duration differs from the canonical cut: ' + shot['title'])


def verify_sources(project, sources, definitions, workspace, media):
    if set(sources) != set(definitions):
        raise ValueError('Freeze all seventeen source slots before applying the full cut')
    assets = {asset['id']: asset for asset in project['assets']}
    roots = [(workspace.resolve() / 'assets').resolve(), media.resolve()]
    verified = {}
    for key, definition in definitions.items():
        row = sources[key]
        source = Path(row['path']).resolve(strict=True)
        asset = assets.get(row['asset_id'])
        kind = 'Video' if definition['kind'] == 'video' else 'Image'
        if (not asset or asset['kind'] != kind or row['kind'] != kind or
                Path(asset['path']).resolve(strict=True) != source or
                not any(source.is_relative_to(root) for root in roots)):
            raise ValueError('The reviewed source does not match an allowed native asset: ' + key)
        if not source.is_file() or source.stat().st_size != row['bytes'] or digest(source) != row['sha256']:
            raise ValueError('The frozen source changed: ' + key)
        streams = probe(source)
        if digest(source) != row['sha256']:
            raise ValueError('The frozen source changed while probing: ' + key)
        video = next((stream for stream in streams if stream['codec_type'] == 'video'), None)
        if not video:
            raise ValueError('No picture stream in source: ' + key)
        verified[key] = (source, video, streams)
    return verified


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--app', type=Path, required=True)
    parser.add_argument('--workspace', type=Path, required=True)
    parser.add_argument('--media', type=Path, default=PROJECT_ROOT / 'media')
    parser.add_argument('--sources', type=Path,
                        help='Private local source map; never commit media or runtime receipts')
    parser.add_argument('--plan', type=Path)
    parser.add_argument('--capture-sources', type=Path,
                        help='Record the selected local outputs without editing or generating')
    parser.add_argument('--project-id')
    parser.add_argument('--apply', action='store_true', help='Apply local edits; never submits generation')
    parser.add_argument('--export', action='store_true', help='Export with the native timeline after applying')
    args = parser.parse_args()
    if args.export and not args.apply:
        parser.error('--export requires --apply')
    canonical = load(PROJECT_ROOT / 'Klaus-Trailer-v2-prompts.storycraft.json')['project']
    editorial = load(PROJECT_ROOT / 'editorial.json')
    project_id = args.project_id or canonical['id']
    if args.capture_sources:
        project = native_call(args.app, args.workspace, 'projects.get',
                              {'project_id': project_id})['project']
        assets = {asset['id']: asset for asset in project['assets']}
        by_title = {shot['title']: shot for shot in project['shots']}
        captured = {}
        for definition in editorial['shots']:
            shot = by_title[definition['title']]
            asset_id = shot['video_asset'] if definition['kind'] == 'video' else (
                shot['video_asset'] or shot['anchor_asset'] or shot['asset'])
            if asset_id not in assets:
                raise ValueError('Finish and select the local output for ' + definition['key'])
            asset = assets[asset_id]
            path = Path(asset['path']).resolve(strict=True)
            captured[definition['key']] = {'asset_id': asset_id, 'path': str(path),
                                          'kind': asset['kind'], 'sha256': digest(path),
                                          'bytes': path.stat().st_size}
        args.capture_sources.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
        fd = os.open(args.capture_sources, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as stream:
            json.dump(captured, stream, indent=2); stream.write('\n')
        print(json.dumps({'captured_sources': len(captured), 'generation_posts': 0}))
        return
    if not args.plan or not args.sources:
        parser.error('Provide --capture-sources, or both --sources and --plan')
    plan, sources = load(args.plan), load(args.sources)
    if plan.get('fps') != editorial['fps'] or plan.get('target_frames') != editorial['target_frames']:
        raise ValueError('The plan must preserve the canonical frame clock and duration')
    plan_id = hashlib.sha256(json.dumps(plan, sort_keys=True).encode()).hexdigest()[:16]
    scope = {'workspace': str(args.workspace.resolve()), 'project_id': project_id,
             'media': str(args.media.resolve()), 'sources': sources}
    scope_id = hashlib.sha256(json.dumps(scope, sort_keys=True).encode()).hexdigest()[:16]
    base = args.media.resolve() / 'reviewed-edits'
    if (base / plan_id / 'state.json').exists():
        raise ValueError('Legacy unscoped edit state exists; reconcile with the original pinned driver, without deleting its state')
    directory = base / (plan_id + '-' + scope_id)
    state_file = directory / 'state.json'
    state = load(state_file) if state_file.exists() else {'scope': scope, 'derivatives': {}, 'imports': {}}
    if state.get('scope') != scope:
        raise ValueError('Saved edit state belongs to another source snapshot or native owner')

    def rpc(method, params):
        return native_call(args.app, args.workspace, method, params)

    def save():
        directory.mkdir(mode=0o700, parents=True, exist_ok=True)
        temporary = state_file.with_suffix('.tmp')
        fd = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, 'w') as stream:
            json.dump(state, stream, indent=2); stream.write('\n')
        temporary.replace(state_file)

    def mutate(method, key, params):
        return rpc(method, {'project_id': project_id,
                            'operation_id': f'thor-replica:{plan_id}:{scope_id}:{key}', **params})

    project = rpc('projects.get', {'project_id': project_id})['project']
    validate_cut(project, canonical, editorial)
    by_title = {shot['title']: shot for shot in project['shots']}
    definitions = {shot['key']: shot for shot in editorial['shots']}
    verified = verify_sources(project, sources, definitions, args.workspace, args.media)
    expected_video = {key for key, shot in definitions.items() if shot['kind'] == 'video'}
    if {key for key, edit in plan['edits'].items() if edit['kind'] == 'video'} != expected_video:
        raise ValueError('Review every video shot before applying a full-cut plan')

    # Verify every source before creating derivatives or changing the native document.
    for key, edit in plan['edits'].items():
        if key not in definitions or key not in sources:
            raise ValueError('Unknown or missing source: ' + key)
        source, video, streams = verified[key]
        if sources[key]['sha256'] != edit['source_sha256']:
            raise ValueError('This plan belongs to different media: ' + key)
        if edit['kind'] == 'video':
            if definitions[key]['kind'] != 'video':
                raise ValueError('A video edit must select a canonical video slot: ' + key)
            if edit['target_frames'] != definitions[key]['target_frames']:
                raise ValueError('A shot target differs from the canonical cut: ' + key)
            if Fraction(video['r_frame_rate']) != 24:
                raise ValueError('Review a new frame clock before using this plan')
            start, end = edit['source_frames_half_open']
            if not all(type(value) is int for value in [start, end]) or not 0 <= start < end <= int(video['nb_frames']):
                raise ValueError('Invalid retained frame range: ' + key)
            if end-start != edit['target_frames'] and not any(s['codec_type'] == 'audio' for s in streams):
                raise ValueError('Retiming requires the reviewed native audio stream: ' + key)
        elif edit['kind'] == 'crop':
            if definitions[key]['kind'] == 'video':
                raise ValueError('A still crop cannot replace a video slot: ' + key)
            left, top, right, bottom = edit['box_exclusive']
            if not all(type(value) is int for value in [left, top, right, bottom]) or not 0 <= left < right <= video['width'] or not 0 <= top < bottom <= video['height']:
                raise ValueError('Invalid reviewed crop: ' + key)
        else:
            raise ValueError('Unknown local edit kind')
    for key, definition in definitions.items():
        if key not in plan['edits']:
            shot = by_title[definition['title']]
            legacy_video = any(a['id'] == shot['asset'] and a['kind'] == 'Video'
                               for a in project['assets'])
            if (shot['video_asset'] or legacy_video or
                    (shot['anchor_asset'] or shot['asset']) != sources[key]['asset_id']):
                raise ValueError('An unchanged still slot differs from its frozen source: ' + key)
    if not args.apply:
        print(json.dumps({'dry_run': True, 'verified_sources': len(verified),
                          'target_frames': editorial['target_frames'], 'generation_posts': 0}))
        return

    # Stage all required local derivatives before changing any native selection.
    # A later retime may exceed the MCP import cap even if its input fits.
    derivatives = {}
    for key, edit in plan['edits'].items():
        definition = definitions[key]
        source = Path(sources[key]['path']).resolve()
        if digest(source) != sources[key]['sha256']:
            raise ValueError('The source changed after preflight: ' + key)
        target_frames = definition['target_frames']
        derivative = None
        if edit['kind'] == 'crop':
            left, top, right, bottom = edit['box_exclusive']
            derivative = directory / (key + '.png')
            command = ['ffmpeg', '-nostdin', '-v', 'error', '-i', str(source),
                       '-vf', f'crop={right-left}:{bottom-top}:{left}:{top},scale=1280:704:flags=lanczos',
                       '-frames:v', '1', '-threads', '1', str(derivative)]
        else:
            start, end = edit['source_frames_half_open']
            if end - start != target_frames:
                derivative = directory / (key + '.mp4')
                samples = target_frames * 2000
                speed = (end - start) / target_frames
                filters = (
                    f'[0:v]trim=start_frame={start}:end_frame={end},'
                    f'setpts=(PTS-STARTPTS)*{target_frames}/{end-start},fps=fps=24:round=near,'
                    f'tpad=stop_mode=clone:stop_duration=1,trim=end_frame={target_frames},setpts=PTS-STARTPTS[v];'
                    f'[0:a]aresample=48000,atrim=start_sample={start*2000}:end_sample={end*2000},'
                    f'asetpts=PTS-STARTPTS,atempo={speed:.15g},apad=whole_len={samples},atrim=end_sample={samples}[a]'
                )
                command = ['ffmpeg', '-nostdin', '-v', 'error', '-i', str(source),
                           '-filter_complex', filters, '-map', '[v]', '-map', '[a]',
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
                           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k',
                           '-frames:v', str(target_frames), '-movflags', '+faststart', str(derivative)]
        if derivative is not None:
            if derivative.exists():
                if digest(derivative) != state['derivatives'].get(key, {}).get('sha256'):
                    raise ValueError('An existing derivative is unrecorded or changed; inspect it before reuse')
            else:
                directory.mkdir(mode=0o700, parents=True, exist_ok=True)
                subprocess.run(command, check=True)
                state['derivatives'][key] = {'sha256': digest(derivative), 'command': command}
                save()
            if key not in state['imports'] and derivative.stat().st_size > MCP_IMPORT_MAX_BYTES:
                size = derivative.stat().st_size
                raise ValueError(
                    f'{key} derivative is {size:,} bytes; Storycraft MCP assets.import accepts at most 32 MiB. '
                    'No project changes were applied in this run. '
                    'Use the native file picker and an explicitly reviewed conform for this take.'
                )
            derivatives[key] = derivative

    for key, edit in plan['edits'].items():
        definition = definitions[key]
        asset_id = sources[key]['asset_id']
        target_frames = definition['target_frames']
        derivative = derivatives.get(key)
        if derivative is not None:
            if key not in state['imports']:
                response = mutate('assets.import', 'import:' + key,
                                  {'path': str(derivative), 'name': key + ' / FLUX native editorial derivative',
                                   'session': 'Reviewed local edits'})
                state['imports'][key] = response['asset_id']; save()
            asset_id = state['imports'][key]
        if edit['kind'] == 'video':
            retained_start = 0 if derivative else edit['source_frames_half_open'][0]
            params = {'video_asset_id': asset_id, 'edit': {'asset_id': asset_id,
                      'in_frame': retained_start, 'out_frame': retained_start + target_frames,
                      'fps_num': 24, 'fps_den': 1}}
        else:
            params = {'anchor_asset_id': asset_id, 'asset_id': asset_id, 'video_asset_id': None,
                      'edit': None, 'use_anchor': False}
        mutate('shots.update', 'select:' + key, {'shot_id': by_title[definition['title']]['id'], **params})
        print(key, 'selected', flush=True)
    if args.export:
        response = mutate('timeline.export', 'export', {'collection': project['scenes'][0]['collection'],
                                                      'width': 1280, 'height': 704})
        state['export'] = response; save()
        deadline = time.monotonic() + 300
        while response['status'] == 'exporting':
            if time.monotonic() > deadline:
                raise TimeoutError('Export remains active; query its saved export_id')
            time.sleep(1)
            response = rpc('timeline.status', {'export_id': response['id']})
            state['export'] = response; save()
        if response['status'] != 'completed':
            raise RuntimeError('Native timeline export failed: ' + str(response.get('error')))
        print(json.dumps(response), flush=True)


if __name__ == '__main__':
    main()
