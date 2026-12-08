import assert from 'node:assert/strict';
import {execFile} from 'node:child_process';
import {createHash} from 'node:crypto';
import {constants as fsConstants} from 'node:fs';
import {copyFile, mkdir, readFile, writeFile} from 'node:fs/promises';
import {basename, dirname, isAbsolute, join, relative, resolve, sep} from 'node:path';
import {pathToFileURL} from 'node:url';
import {promisify} from 'node:util';

const runCommand = promisify(execFile);
const configPath = resolve(process.argv[2] ?? '');
assert(process.argv[2], 'Usage: node tools/mcp_audio_handoff.mjs /path/to/private-config.json');
const c = JSON.parse(await readFile(configPath, 'utf8'));
const out = resolve(c.outputDir);
const totalSamples = c.totalSamples;
const sampleRate = c.sampleRate;
const samplesPerFrame = sampleRate / c.frameRate;
assert(Number.isInteger(samplesPerFrame));
const frameCount = Math.ceil(totalSamples / samplesPerFrame);
const ticksPerSample = 254016000000 / sampleRate;
const durationTicks = totalSamples * ticksPerSample;
assert(Number.isSafeInteger(totalSamples) && totalSamples > 0);
assert(sampleRate === 48000 && c.frameRate === 24, 'This qualified handoff uses 48 kHz / 24 fps.');
const within = (parent, target) => {
  const rel = relative(parent, target);
  return rel === '' || (rel !== '..' && !rel.startsWith(`..${sep}`) && !isAbsolute(rel));
};
assert(!within(out, configPath), 'Output must not contain the private config.');
assert(Number.isSafeInteger(totalSamples * 6 + 65536), 'Guide is too long for a safe decode buffer.');
assert(/^[A-Za-z0-9][A-Za-z0-9._-]*$/.test(c.revision) && !c.revision.includes('..'),
  'Revision must be a plain filename stem.');
assert(Array.isArray(c.baseMedia) && c.baseMedia.length > 0);
const names = new Set();
for (const source of c.baseMedia) {
  assert(typeof source.name === 'string' && source.name.length > 0);
  assert(source.name === basename(source.name) && !source.name.includes('/') && !source.name.includes('\\'),
    `Base media name must be a plain filename: ${source.name}`);
  assert(!['.', '..'].includes(source.name));
  const stagedPath = resolve(out, 'FilmCraft', 'edit-media', source.name);
  assert(within(resolve(out, 'FilmCraft', 'edit-media'), stagedPath), 'Base media path escaped its staging directory.');
  assert(!names.has(source.name), `Colliding base media name: ${source.name}`);
  names.add(source.name);
}
await mkdir(out, {recursive: false});
const sdk = resolve(c.sdkRoot);
const {Client} = await import(pathToFileURL(join(sdk, 'dist/esm/client/index.js')));
const {StdioClientTransport} = await import(pathToFileURL(join(sdk, 'dist/esm/client/stdio.js')));

async function sha256(path) { return createHash('sha256').update(await readFile(path)).digest('hex'); }
async function save(name, value) { await writeFile(join(out, name), JSON.stringify(value, null, 2) + '\n'); }
async function withMcp(label, command, args, callback) {
  const transport = new StdioClientTransport({command, args, cwd: out, stderr: 'pipe'});
  let stderr = '';
  transport.stderr?.on('data', chunk => { stderr += chunk; });
  const client = new Client({name: 'klaus-audio-handoff', version: '1'});
  const transcript = {command, args, calls: []};
  try {
    await client.connect(transport);
    transcript.server = client.getServerVersion();
    transcript.tools = (await client.listTools()).tools.map(tool => tool.name);
    assert.equal(transcript.server.version, c.toolVersion);
    const call = async (name, args = {}) => {
      assert(transcript.tools.includes(name), `${label} MCP lacks ${name}`);
      const entry = {name, arguments: args}; transcript.calls.push(entry);
      const reply = await client.callTool({name, arguments: args}, undefined, {timeout: 60000});
      const message = reply.content?.find(part => part.type === 'text')?.text;
      assert(!reply.isError, `${label} ${name}: ${message}`);
      entry.result = reply.structuredContent ?? (message ? JSON.parse(message) : null);
      return entry.result;
    };
    return await callback(call);
  } finally {
    const pid = transport.pid;
    await client.close();
    if (pid != null) {
      try { process.kill(pid, 0); transcript.processExited = false; }
      catch (error) { if (error.code !== 'ESRCH') throw error; transcript.processExited = true; }
    }
    transcript.stderr = stderr;
    await save(`${label}-mcp.json`, transcript);
    assert.notEqual(transcript.processExited, false);
  }
}

const lanes = c.lanes;
assert.equal(lanes.length, 3, 'Expected dialogue, ambience and Foley lanes.');
for (const lane of lanes) {
  assert(lane.name && lane.source && /^[a-f0-9]{64}$/.test(lane.sha256));
  assert.equal(await sha256(lane.source), lane.sha256, `Source hash mismatch: ${lane.name}`);
  const [from, to] = lane.sourceRange;
  assert(Number.isSafeInteger(from) && Number.isSafeInteger(to) && from >= 0 && to > from);
  assert(Number.isSafeInteger(lane.at) && lane.at >= 0 && lane.at + to - from <= totalSamples);
}
assert.equal(await sha256(c.soundcraft), c.soundcraftSha256);
assert.equal(await sha256(c.filmcraft), c.filmcraftSha256);
assert.equal(await sha256(c.baselineConformSource), c.baselineConformSha256);
for (const source of c.baseMedia) assert.equal(await sha256(source.path), source.sha256);
const originalProject = resolve(c.baseProject);
const baseHash = await sha256(originalProject);
assert.equal(baseHash, c.baseProjectSha256);
const {stdout: baselineJson} = await runCommand(c.filmcraft, ['--project', originalProject, 'inspect', 'sequence']);
const baselinePreflight = JSON.parse(baselineJson);
assert(baselinePreflight.video.every(track => track.items.length === 0), 'Baseline must not contain video.');
assert.equal(baselinePreflight.audio.length, 2, 'Baseline must contain two source audio lanes.');
assert.deepEqual(baselinePreflight.settings.frame_rate, {num: c.frameRate, den: 1});
assert.equal(baselinePreflight.settings.sample_rate, sampleRate);
assert(baselinePreflight.duration <= durationTicks, 'Baseline must not exceed the guide clock.');
assert.equal(baselinePreflight.duration % ticksPerSample, 0, 'Baseline duration must align to an audio sample.');
const master = join(out, `${c.revision}-SoundCraft-master.wav`);
const stemsDir = join(out, 'stems'); await mkdir(stemsDir);
const session = join(out, 'SoundCraft', `${c.revision}.scraft`); await mkdir(dirname(session));
const sound = await withMcp('soundcraft', c.soundcraft,
  ['mcp', '--automation-read-root', c.sourceRoot, '--automation-read-root', out, '--automation-write-root', out], async call => {
    const execute = (command, params) => call('execute', {command, params});
    await call('new_session', {name: c.revision, sample_rate: sampleRate});
    await execute('setup.session', {frame_rate: String(c.frameRate), bit_depth: '24'});
    await execute('edit.mode', {mode: 'slip', snap_to_grid: false});
    for (const lane of lanes) {
      await call('import_audio', {path: lane.source, at: 0});
      const state = await call('inspect_session', {detail: 'full'});
      const track = state.tracks.at(-1), clip = track.clips[0];
      const [from, to] = lane.sourceRange;
      const calls = [
        {command: 'track.rename', params: {track: track.id, name: lane.name}},
        {command: 'edit.trim_clip', params: {clip: clip.id, start: from, end: to}},
        {command: 'edit.move_clips', params: {clips: [clip.id], to: lane.at}},
        {command: 'clip.gain', params: {clips: [clip.id], db: lane.gainDb}},
      ];
      if (lane.fades) for (const [i, side] of ['in', 'out'].entries())
        calls.push({command: 'edit.fades_create', params: {clip: clip.id, side, length: lane.fades[i], shape: 'linear'}});
      await call('batch', {calls});
    }
    const before = await call('inspect_session', {detail: 'full'});
    assert.equal(before.length_samples, totalSamples);
    await save('soundcraft-before-save.json', before);
    const wav = {format: 'wav', bit_depth: '24', start: 0, end: totalSamples, dither: false};
    const mix = await execute('file.bounce_mix', {path: master, ...wav});
    const stems = await execute('file.bounce_stems', {dir: stemsDir, ...wav});
    await call('save_session', {path: session});
    assert.deepEqual((await call('open_session', {path: session})).missing, []);
    const after = await call('inspect_session', {detail: 'full'});
    assert.equal(after.length_samples, totalSamples);
    assert.deepEqual(after.tracks, before.tracks);
    for (const [i, lane] of lanes.entries()) {
      const clip = after.tracks[i].clips[0];
      assert.equal(after.tracks[i].name, lane.name);
      assert.deepEqual([clip.offset, clip.length, clip.start], [lane.sourceRange[0], lane.sourceRange[1] - lane.sourceRange[0], lane.at]);
      assert(Math.abs(clip.gain_db - lane.gainDb) < 0.000001);
    }
    await save('soundcraft-reopened.json', after);
    return {mix, stems};
  });
assert.equal(sound.stems.files.length, lanes.length);

const projectDir = join(out, 'FilmCraft');
for (const d of ['project', 'edit-media', 'data']) await mkdir(join(projectDir, d), {recursive: true});
const stagedProject = join(projectDir, 'project', basename(originalProject));
await copyFile(originalProject, stagedProject, fsConstants.COPYFILE_EXCL);
for (const source of c.baseMedia)
  await copyFile(source.path, join(projectDir, 'edit-media', source.name), fsConstants.COPYFILE_EXCL);
const savedProject = join(projectDir, 'project', `${c.revision}-A3.fcproj`);
const filmArgs = project => ['--project', project, '--data-dir', join(projectDir, 'data'), 'mcp'];
const baseline = await withMcp('filmcraft', c.filmcraft, filmArgs(stagedProject), async call => {
  const command = (id, params) => call('command_run', {id, params});
  const unConformed = await call('sequence_inspect');
  assert.equal(unConformed.video[0].items.length, 0, 'Baseline must not contain video.');
  assert(unConformed.video.every(track => track.items.length === 0), 'Every baseline video track must be empty.');
  assert.equal(unConformed.audio.length, 2, 'Baseline must contain two source audio lanes.');
  assert.deepEqual(unConformed.settings.frame_rate, {num: c.frameRate, den: 1});
  assert.equal(unConformed.settings.sample_rate, sampleRate);
  assert(unConformed.duration <= durationTicks, 'Baseline must not exceed the guide clock.');
  assert.equal(unConformed.duration % ticksPerSample, 0, 'Baseline duration must align to an audio sample.');
  if (unConformed.duration < durationTicks) {
    const extension = await call('media_import', {paths: [c.baselineConformSource]});
    assert.deepEqual(extension.errors, []); assert.equal(extension.items.length, 1);
    const remainingTicks = durationTicks - unConformed.duration;
    await command('timeline.place', {item: extension.items[0], track: unConformed.audio[0].id,
      time: unConformed.duration, sourceIn: 0, duration: remainingTicks,
      video: false, audio: true, insert: false});
  }
  const initial = await call('sequence_inspect');
  assert.equal(initial.duration, durationTicks, 'Conformed baseline must reach the exact audio end.');
  assert.equal(initial.durationFrames, frameCount, 'Baseline must be conformed before its snapshot.');
  assert(initial.video.every(track => track.items.length === 0));
  assert.deepEqual(initial.settings.frame_rate, {num: c.frameRate, den: 1});
  assert.equal(initial.settings.sample_rate, sampleRate);
  await save('filmcraft-baseline.json', initial);
  const imported = await call('media_import', {paths: [master]});
  assert.deepEqual(imported.errors, []); assert.equal(imported.items.length, 1);
  const added = await command('sequence.addTracks', {video: 0, audio: 1, audioAfter: 'A2'});
  const [track] = added.audio;
  await command('timeline.setTrack', {track, name: 'SoundCraft master (muted audition)', muted: true});
  const placement = await command('timeline.place', {item: imported.items[0], track, time: 0,
    sourceIn: 0, duration: durationTicks, video: false, audio: true, insert: false});
  const after = await call('sequence_inspect');
  assert.deepEqual(after.video, initial.video);
  assert.deepEqual(after.audio.slice(0, 2), initial.audio);
  assert.equal(after.audio.length, 3);
  assert.equal(after.duration, durationTicks);
  assert.equal(after.durationFrames, frameCount);
  assert.deepEqual(after.settings.frame_rate, {num: c.frameRate, den: 1});
  assert.equal(after.settings.sample_rate, sampleRate);
  const a3 = after.audio[2]; assert.equal(a3.muted, true); assert.equal(a3.items.length, 1);
  assert.deepEqual([a3.items[0].start, a3.items[0].sourceIn, a3.items[0].sourceOut, a3.items[0].duration],
    [0, 0, durationTicks, durationTicks]);
  await save('filmcraft-after.json', after);
  await command('file.saveAs', {path: savedProject});
  return {initial, after, track, imported, placement};
});
const reopened = await withMcp('filmcraft-reopened', c.filmcraft, filmArgs(savedProject), call => call('sequence_inspect'));
assert.deepEqual(reopened, {...baseline.after, selection: []});
assert.equal(await sha256(originalProject), baseHash);
assert.equal(await sha256(stagedProject), baseHash);
const audio = [];
const pcm = [];
for (const file of [master, ...sound.stems.files]) {
  const {stdout} = await runCommand('ffprobe', ['-v', 'error', '-select_streams', 'a:0', '-show_entries',
    'stream=codec_name,sample_rate,channels,bits_per_sample,duration_ts', '-of', 'json', file]);
  const [stream] = JSON.parse(stdout).streams;
  assert.equal(stream.codec_name, 'pcm_s24le'); assert.equal(Number(stream.sample_rate), sampleRate);
  assert.equal(stream.channels, 2); assert.equal(stream.duration_ts, totalSamples);
  audio.push({path: file, sha256: await sha256(file), ...stream});
  const decoded = await runCommand('ffmpeg', ['-v', 'error', '-xerror', '-i', file, '-map', '0:a:0', '-f', 's24le', '-'],
    {encoding: 'buffer', maxBuffer: totalSamples * 6 + 65536});
  assert.equal(decoded.stdout.length, totalSamples * 6);
  pcm.push(decoded.stdout);
}
let maxSumErrorLsb = 0;
for (let byte = 0; byte < pcm[0].length; byte += 3) {
  const sum = pcm.slice(1).reduce((value, stem) => value + stem.readIntLE(byte, 3), 0);
  maxSumErrorLsb = Math.max(maxSumErrorLsb, Math.abs(pcm[0].readIntLE(byte, 3) - sum));
}
assert(maxSumErrorLsb <= 2, 'Master should equal aligned stems within two PCM24 LSB.');
const [dialogue] = lanes;
const dialoguePcm = pcm[1];
for (let byte = 0; byte < dialoguePcm.length; byte += 3) {
  const sample = Math.floor(byte / 6);
  if (sample < dialogue.at || sample >= dialogue.at + dialogue.sourceRange[1] - dialogue.sourceRange[0])
    assert.equal(dialoguePcm.readIntLE(byte, 3), 0, 'Dialogue stem must have lead and tail silence.');
}
await save('handoff.json', {revision: c.revision, sampleRate, frameRate: c.frameRate, totalSamples, durationTicks, frameCount,
  ticksPerSample, audio, session: {path: session, sha256: await sha256(session)},
  originalProject, baseHash, filmcraftProject: {path: savedProject, sha256: await sha256(savedProject)},
  previousTracksAndPictureIdentical: true, reopenedEditIdentical: true, lanes,
  stemVerification: {maxSumErrorLsb, dialogueRange: [dialogue.at,
    dialogue.at + dialogue.sourceRange[1] - dialogue.sourceRange[0]], silenceOutsideDialogueRange: true}});
console.log(`Audio handoff complete: ${out}`);
