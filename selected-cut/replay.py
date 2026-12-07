"""Export reviewed shot drafts or explicitly inspect historical selected-take inputs."""

import argparse
import copy
import hashlib
import json
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text())


def identifier(name):
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "urn:klaus:selected-cut:" + name))


def recipes(historical=False):
    generation = load("generation.json")
    if historical:
        return generation
    reviewed = load("reviewed-prompts.json")
    digest = hashlib.sha256((ROOT / "generation.json").read_bytes()).hexdigest()
    if reviewed["historical_sha256"] != digest:
        raise ValueError("Historical recipes changed; review the prompt overlay before reuse")
    if reviewed["shots"].keys() != generation["shots"].keys():
        raise ValueError("Reviewed prompts must cover every historical shot exactly once")
    for key, authoring in reviewed["shots"].items():
        generation["shots"][key]["input"]["prompt"] = authoring["prompt"]
        generation["shots"][key]["camera"] = authoring["camera"]
    return generation


def project_document(media_root=None, edit=None, historical=False):
    edit, generation = edit or load("edit.json"), recipes(historical)
    scene = identifier("scene")
    project = dict(
        name=("Klaus - Selected moving shots" if historical else "Klaus - Reviewed shot drafts"),
        id=identifier("project" if historical else "reviewed-project-v1"),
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
        notes=(
            "Historical selected takes: generation.json. FilmCraft owns the edit and mix."
            if historical else
            "Unrendered reviewed prompts: reviewed-prompts.json. Any linked selected "
            "footage was generated with historical generation.json, not these drafts. "
            "Bind exact character sheets in Storycraft before preparing new production "
            "shots. FilmCraft owns the edit and mix."
        ),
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
        prefix = "" if historical else "reviewed-v1/"
        shot_id = identifier(prefix + "shot/" + key)
        prompt_id = identifier(prefix + "prompt/" + key)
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
                sources=[
                    ("generation.json#" if historical else "reviewed-prompts.json#/shots/")
                    + key
                ],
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
                camera=recipe.get("camera", ""),
                anchor_prompt="",
                use_anchor=False,
                prompt_ids=[prompt_id],
                generation=settings,
                source_status=(
                    "Historical recipe " if historical else
                    "Unrendered reviewed draft; selected media uses historical recipe "
                ) + key,
                video_asset=video_id,
                asset=video_id,
                anchor_asset=None,
            )
        )
        project["nodes"].append(
            dict(
                id=identifier(prefix + "node/" + key),
                kind="Video",
                title=title,
                prompt=prompt,
                shot_id=shot_id,
                asset=video_id,
                x=280,
                y=240 * len(done),
            )
        )

    return dict(format="storycraft-project", version=1, project=project)


def write_project(output, media_root=None, edit=None, historical=False):
    output.write_text(
        json.dumps(
            project_document(media_root, edit, historical),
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


def build_request(shot, bindings, quality=False, historical=False):
    recipe = recipes(historical)["shots"][shot]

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

    inputs = resolve(copy.deepcopy(recipe["input"]))
    if recipe.get("camera"):
        inputs["prompt"] += "\n\nCamera: " + recipe["camera"]
    if quality:
        inputs["resolution"] = "fhd"
        if recipe["model"] == "flux-3-omni":
            inputs["generation_mode"] = "quality"
    return dict(
        task="video",
        model=recipe["model"],
        input=inputs,
        waitSeconds=0,
        operationId=str(uuid.uuid4()),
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
    p.add_argument(
        "--historical", action="store_true",
        help="Use the exact selected-take prompts instead of reviewed drafts",
    )
    p.add_argument("--edit", type=Path, default=ROOT / "edit.json")
    p = commands.add_parser("request")
    p.add_argument("shot", choices=load("generation.json")["shots"])
    p.add_argument("bindings", type=Path)
    p.add_argument("--quality", action="store_true")
    p.add_argument(
        "--historical", action="store_true",
        help="Use the exact selected-take prompt; never rewrites its receipt",
    )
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
            write_project(args.output, args.media, edit, args.historical)
    else:
        print(json.dumps(build_request(
            args.shot, json.loads(args.bindings.read_text()), args.quality, args.historical,
        ), indent=2))
