"""Prepare the selected edit locally and resolve inputs for the BFL Studio MCP."""

import argparse
import hashlib
import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text())


def identifier(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urn:klaus:selected-cut:" + name))


def write_project(output, media_root=None, edit=None):
    edit, generation = edit or load("edit.json"), load("generation.json")
    scene = identifier("scene")
    project = dict(
        name="Klaus - Selected moving shots",
        id=identifier("project"),
        scenes=[
            dict(
                id=scene,
                title="Selected takes",
                description="FilmCraft picture sources, ordered by first appearance.",
                collection="Contest cut",
                location_ids=[],
            )
        ],
        shots=[],
        assets=[],
        prompts=[],
        nodes=[],
        edges=[],
        jobs=[],
        design_categories=[],
        sessions=[],
        notes="Frame-accurate multilayer edit and mix: Klaus.fcproj. Typed input recipes: generation.json.",
    )
    ordered = sorted(edit["clips"], key=lambda clip: clip["start"])
    done = set()
    for clip in ordered:
        key = clip["source"]
        if key in done or clip["kind"] != "video" or key not in generation["shots"]:
            continue
        done.add(key)
        recipe = generation["shots"][key]
        inputs = recipe["input"]
        prompt = inputs["prompt"]
        title = edit["assets"][key]["name"]
        shot_id, prompt_id = identifier("shot/" + key), identifier("prompt/" + key)
        settings = dict(
            model=recipe["model"],
            aspect_ratio=inputs.get("aspect_ratio", "16:9"),
            seconds=inputs["duration"],
            resolution=inputs.get("resolution") or "hd",
        )
        video_id = None
        if media_root:
            video_id = identifier("asset/" + key)
            project["assets"].append(
                dict(
                    id=video_id,
                    name=title,
                    kind="Video",
                    backend="BflStudio",
                    origin="",
                    session="Selected takes",
                    remote_asset_id=None,
                    path=str(
                        (media_root / edit["assets"][key]["file"]).resolve(strict=True)
                    ),
                )
            )
        project["prompts"].append(
            dict(
                id=prompt_id,
                title=title,
                category="Selected video prompts",
                kind="Video",
                text=prompt,
                sources=["generation.json#" + key],
                generation=settings,
                needs_references=True,
            )
        )
        project["shots"].append(
            dict(
                id=shot_id,
                scene=scene,
                title=title,
                unit=key,
                duration=inputs["duration"],
                description=prompt,
                anchor_prompt="",
                use_anchor=False,
                prompt_ids=[prompt_id],
                generation=settings,
                source_status="See typed MCP recipe " + key,
                video_asset=video_id,
                asset=video_id,
                anchor_asset=None,
            )
        )
        project["nodes"].append(
            dict(
                id=identifier("node/" + key),
                kind="Video",
                title=title,
                prompt=prompt,
                shot_id=shot_id,
                asset=video_id,
                x=280,
                y=240 * len(done),
            )
        )

    output.write_text(
        json.dumps(
            dict(format="storycraft-project", version=1, project=project),
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )


def write_conform(output, edit, media_root=None):
    generation = load("generation.json")["shots"]
    signature = hashlib.sha256(
        json.dumps(edit["visible"], sort_keys=True).encode()
    ).hexdigest()
    scene = identifier("cut-scene")
    project = dict(
        name="Klaus - FilmCraft picture conform",
        id=identifier("cut/" + signature),
        scenes=[
            dict(
                id=scene,
                title="Contest cut",
                collection="Contest cut",
                description="Visible picture spans in editorial order",
                location_ids=[],
            )
        ],
        shots=[],
        nodes=[],
        assets=[],
        prompts=[],
        edges=[],
        jobs=[],
        design_categories=[],
        sessions=[],
        notes="FilmCraft owns the transitions, motion, layered sound and mix. Blank spans represent black.",
    )
    fps = edit["settings"]["frame_rate"]
    bound = {}
    for index, span in enumerate(edit["visible"]):
        key = span["source"]
        src = edit["assets"].get(key, {})
        name = src.get("name", "Black")
        recipe = generation.get(key, {})
        text = recipe.get("input", {}).get("prompt", name)
        shot_id = identifier(f"conform/{index}/{key}")
        duration = (span["end"] - span["start"]) * fps["den"] / fps["num"]
        shot = dict(
            id=shot_id,
            scene=scene,
            title=name,
            unit=str(index + 1),
            duration=duration,
            description=text,
            anchor_prompt="",
            use_anchor=False,
            prompt_ids=[],
            source_status=f"FilmCraft frames {span['start']} to {span['end']} (exclusive)",
        )
        if media_root and key:
            file = (media_root / src["file"]).resolve(strict=True)
            is_still = file.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")
            asset = identifier("cut-asset/" + key)
            if key not in bound:
                bound[key] = asset
                project["assets"].append(
                    dict(
                        id=asset,
                        name=name,
                        kind="Image" if is_still else "Video",
                        backend="BflStudio",
                        origin="",
                        session="FilmCraft conform",
                        path=str(file),
                    )
                )
            shot["asset"] = asset
            if is_still:
                shot["anchor_asset"] = asset
            else:
                shot["video_asset"] = asset
                shot["edit"] = dict(
                    asset_id=asset,
                    in_frame=span["source_in"],
                    out_frame=span["source_out"],
                    fps_num=fps["num"],
                    fps_den=fps["den"],
                )
        project["shots"].append(shot)
    output.write_text(
        json.dumps(
            dict(format="storycraft-project", version=1, project=project),
            indent=2,
            ensure_ascii=False,
        )
        + "\n"
    )


def verify(root, edit=None):
    catalog = [
        *(edit or load("edit.json"))["assets"].values(),
        *load("generation.json")["inputs"].values(),
    ]
    for row in catalog:
        path = root / row["file"]
        with path.open("rb") as stream:
            digest = hashlib.file_digest(stream, "sha256").hexdigest()
        if path.stat().st_size != row["bytes"] or digest != row["sha256"]:
            raise ValueError(f"Media mismatch: {path}")
    print(f"Verified {len(catalog)} source and reference files")


def request(shot, bindings, quality):
    recipe = load("generation.json")["shots"][shot]

    def resolve(value):
        if isinstance(value, list):
            return [resolve(x) for x in value]
        if isinstance(value, dict):
            return {key: resolve(v) for key, v in value.items()}
        if isinstance(value, str) and value.startswith("local:"):
            key = value.removeprefix("local:")
            if key not in bindings:
                raise ValueError(f"Missing Studio binding for {key}")
            return "asset:" + str(uuid.UUID(bindings[key].removeprefix("asset:")))
        return value

    inputs = resolve(recipe["input"])
    if quality:
        inputs["resolution"] = "fhd"
        if recipe["model"] == "flux-3-omni":
            inputs["generation_mode"] = "quality"
    print(
        json.dumps(
            dict(
                task="video",
                model=recipe["model"],
                input=inputs,
                waitSeconds=0,
                operationId=str(uuid.uuid4()),
            ),
            indent=2,
        )
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    p = commands.add_parser("verify")
    p.add_argument("directory", type=Path)
    p = commands.add_parser("storycraft")
    p.add_argument("output", type=Path)
    p.add_argument("--media", type=Path)
    p.add_argument("--conform", action="store_true")
    p.add_argument("--edit", type=Path, default=ROOT / "edit.json")
    p = commands.add_parser("request")
    p.add_argument("shot", choices=load("generation.json")["shots"])
    p.add_argument("bindings", type=Path)
    p.add_argument("--quality", action="store_true")
    args = parser.parse_args()
    if args.cmd == "verify":
        verify(args.directory)
    elif args.cmd == "storycraft":
        edit = json.loads(args.edit.read_text())
        if args.media:
            verify(args.media, edit)
        if args.conform:
            write_conform(args.output, edit, args.media)
        else:
            write_project(args.output, args.media, edit)
    else:
        request(args.shot, json.loads(args.bindings.read_text()), args.quality)
