"""Build a portable review snapshot from a saved FilmCraft sequence."""

import argparse
import hashlib
import json
import shutil
from pathlib import Path

import replay

TICKS = 254016000000


def dump(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")


def snapshot(source, output, media):
    fc = json.loads(source.read_text())
    project = fc["project"]
    active = str(fc["view"]["active_sequence"])
    items = project["items"]
    seq = items[active]["kind"]["Sequence"]
    settings = seq["settings"]
    fps = settings["frame_rate"]
    ticks = TICKS * fps["den"] // fps["num"]
    work = seq["work_area"]
    if work["start"] != 0:
        raise ValueError("This contest cut uses a work area starting at zero")
    end = work["duration"]
    reference = replay.load("edit.json")["assets"]
    by_hash = {a["sha256"]: key for key, a in reference.items()}
    assets, files, clips, used = {}, {}, [], {}
    tracks = seq["video_tracks"] + seq["audio_tracks"]
    for track in tracks:
        kept = []
        for clip in track["items"]:
            if (
                track["muted"]
                or not track["enabled"]
                or not clip["enabled"]
                or clip["start"] >= end
            ):
                continue
            item = str(clip["item"])
            if item not in used:
                record = items[item]["kind"]["Media"]
                file = record["media"]["File"]
                path = (source.parent / file["path"]).resolve(strict=True)
                with path.open("rb") as stream:
                    sha = hashlib.file_digest(stream, "sha256").hexdigest()
                key = by_hash.get(sha, "take-" + sha[:16])
                relative = (
                    reference[key]["file"]
                    if key in reference
                    else "media/" + key + path.suffix
                )
                files[relative] = path
                assets[key] = dict(
                    file=relative,
                    name=items[item]["name"],
                    sha256=sha,
                    bytes=path.stat().st_size,
                )
                file["path"] = relative
                used[item] = key
            clip["duration"] = min(clip["duration"], end - clip["start"])
            kept.append(clip)
            start = round(clip["start"] / ticks)
            stop = round((clip["start"] + clip["duration"]) / ticks)
            first = round(clip["source_in"] / ticks)
            clips.append(
                dict(
                    source=used[item],
                    name=clip["name"],
                    track=track["name"],
                    track_id=track["id"],
                    kind=track["kind"].lower(),
                    start=start,
                    end=stop,
                    source_in=first,
                    source_out=first + round((stop - start) * clip["speed"]),
                    speed=clip["speed"],
                    reverse=clip["reverse"],
                )
            )
        track["items"] = kept
        ids = {c["id"] for c in kept}
        track["transitions"] = [
            t
            for t in track["transitions"]
            if t["start"] < end and (t.get("from") in ids or t.get("to") in ids)
        ]
    frames = round(end / ticks)
    picture = [c for c in clips if c["kind"] == "video"]
    boundaries = sorted({0, frames, *(c[k] for c in picture for k in ("start", "end"))})
    spans = []
    for a, b in zip(boundaries, boundaries[1:]):
        top = next((c for c in reversed(picture) if c["start"] <= a < c["end"]), None)
        key = top["source"] if top else None
        if top and (top["speed"] != 1 or top["reverse"]):
            raise ValueError(f"Review retimed picture before conforming {top['name']}")
        first = top["source_in"] + a - top["start"] if top else 0
        if (
            spans
            and key
            and spans[-1]["source"] == key
            and spans[-1]["source_out"] == first
        ):
            spans[-1].update(end=b, source_out=first + b - a)
        else:
            spans.append(
                dict(
                    source=key,
                    start=a,
                    end=b,
                    source_in=first,
                    source_out=first + b - a,
                )
            )
    edit = dict(
        settings=settings, frames=frames, assets=assets, clips=clips, visible=spans
    )
    project["items"] = {k: v for k, v in items.items() if k in used or k == active}
    project["root"]["children"] = [
        {"Item": int(k)} for k in sorted(project["items"], key=int)
    ]
    project["root"]["name"] = project["name"] = "Klaus - Selected cut"
    project["notes"] = (
        "FilmCraft editorial master. Paths resolve relative to this snapshot."
    )
    fc["view"]["open_sequences"] = [int(active)]
    fc["view"]["playheads"] = {active: 0}
    fc["view"]["sequences"] = {active: fc["view"]["sequences"][active]}
    output.mkdir(parents=True, exist_ok=True)
    if media:
        for relative, path in files.items():
            target = output / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            if target.resolve() != path:
                shutil.copyfile(path, target)
    dump(output / "Klaus.fcproj", fc)
    dump(output / "edit.json", edit)
    replay.write_conform(output / "Klaus-cut.storycraft.json", edit)
    replay.write_project(output / "Klaus-selected.storycraft.json", edit=edit)
    return edit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("saved_project", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument(
        "--copy-media",
        action="store_true",
        help="Copy the used media into the output directory",
    )
    args = parser.parse_args()
    if (args.output / "Klaus.fcproj").resolve() == args.saved_project.resolve():
        parser.error("Use a separate output directory for the review snapshot")
    edit = snapshot(args.saved_project, args.output, args.copy_media)
    print(
        f"{edit['frames']} frames, {len(edit['visible'])} picture spans, {len(edit['assets'])} used media files"
    )
