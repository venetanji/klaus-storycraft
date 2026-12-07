"""Wire selected take recipes into native Storycraft generation graphs.

This prepares local inputs only. Storycraft owns preparation, confirmation,
Studio bindings, operation identities, receipts and output imports.
"""

import argparse
import hashlib
import json
import re
import shutil
from pathlib import Path

import replay


def input_key(value, inputs):
    if not isinstance(value, str) or not value.startswith("local:"):
        raise ValueError("Expected a local reference from generation.json")
    key = value.removeprefix("local:")
    if key not in inputs:
        raise ValueError(f"Unknown input {key}")
    return key


def verify_input(path, row):
    if not path.is_file() or path.stat().st_size != row["bytes"]:
        raise ValueError(f"Missing reference or wrong byte count: {path}")
    with path.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    if digest != row["sha256"]:
        raise ValueError(f"Reference SHA-256 mismatch: {path}")


def build_project(catalog, generation, media_root=None, workspace=None, historical=False):
    project = json.loads(json.dumps(catalog["project"]))
    signature = hashlib.sha256(
        json.dumps({"generation":generation,"authored_catalog":catalog,"historical":historical}, sort_keys=True).encode()
    ).hexdigest()
    project.update(
        id=replay.identifier("native-recreation/" + signature),
        name="Klaus - Historical generation recreation" if historical else "Klaus - Reviewed generation drafts",
        assets=[],
        jobs=[],
        edges=[],
        notes=(
            ("Historical prompt reproduction from generation.json. " if historical else
             "Unrendered reviewed prompts/camera from reviewed-prompts.json. ") +
            "No historical jobs or takes. "
            "Confirm and bind through native Storycraft Studio MCP. "
            "FilmCraft retains Klaus.fcproj, the edit, titles, transitions and audio mix. "
            "Recipes without resolution use explicit HD; a single keyframe uses a one-item array."
        ),
    )
    rows = generation["inputs"]
    paths = {}
    for key, row in rows.items():
        if row["kind"] not in ("image", "audio", "video"):
            raise ValueError(f"Unsupported reference kind: {key}")
        relative = Path(row["file"])
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError("Reference paths must stay inside the media bundle")
        paths[key] = relative
        if media_root is not None:
            source = (media_root / relative).resolve(strict=True)
            if not source.is_relative_to(media_root.resolve()):
                raise ValueError("Reference escapes the media bundle")
            verify_input(source, row)
            paths[key] = source

    nodes = {n["shot_id"]: n for n in project["nodes"]}
    for shot in project["shots"]:
        recipe = generation["shots"][shot["unit"]]
        settings = recipe["input"]
        supported = {
            "prompt", "references", "start_frame", "generation_mode", "resolution",
            "duration", "aspect_ratio", "prompt_upsampling", "generate_audio", "mode", "keyframes",
        }
        if set(settings) - supported:
            raise ValueError(f"Unmapped recipe controls: {sorted(set(settings) - supported)}")
        if recipe["model"] not in ("flux-3-omni", "flux-3-video", "flux-3-max"):
            raise ValueError("Unsupported recipe model")
        refs = settings.get("references", [])
        if settings.get("start_frame") and refs:
            raise ValueError("Omni start frame cannot be combined with references")
        if len(refs) > 8 or (refs and recipe["model"] != "flux-3-omni"):
            raise ValueError("Required named inputs cannot be attached to this model")
        options = {k: settings[k] for k in ("generation_mode", "prompt_upsampling", "generate_audio") if k in settings}
        if shot["description"] != settings["prompt"]:
            raise ValueError(f"Catalog/recipe prompt mismatch: {shot['unit']}")
        camera = recipe.get("camera", "")
        if shot.get("camera", "") != camera:
            raise ValueError(f"Catalog/recipe camera mismatch: {shot['unit']}")
        shot["generation"]["studio_options"] = options
        shot.update(asset=None, video_asset=None, anchor_asset=None, use_anchor=False)
        shot["source_status"] = ("Historical recreation: generation.json#" if historical else
                                 "Unrendered reviewed draft: reviewed-prompts.json#/shots/") + shot["unit"]
        node = nodes[shot["id"]]
        node["asset"] = None
        names = set()
        for index, ref in enumerate(refs):
            key = input_key(ref["source"], rows)
            name = ref.get("name", "")
            if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,31}", name) or name in names:
                raise ValueError("Every native reference needs a unique valid explicit alias")
            names.add(name)
            if ref["type"] != rows[key]["kind"]:
                raise ValueError(f"Reference kind mismatch: {key}")
            reference_id = replay.identifier(f"native-ref/{shot['unit']}/{index}")
            project["nodes"].append(dict(
                id=reference_id, title=name, kind=ref["type"].title(), prompt="",
                reference_name=name, asset=replay.identifier("native-input/" + key),
                x=-200, y=node["y"] + index * 45,
            ))
            project["edges"].append([reference_id, node["id"]])
        for name in re.findall(r"(?<![\w-])@([a-zA-Z0-9_-]+)", settings["prompt"] + " " + camera):
            if name not in names:
                raise ValueError(f"Prompt @{name} has no frozen reference in {shot['unit']}")
        first = settings.get("start_frame")
        if "keyframes" in settings:
            if settings.get("mode") != "i2v" or first or refs:
                raise ValueError("Review incompatible keyframe recipe")
            frames = settings["keyframes"]
            if isinstance(frames, list):
                if len(frames) != 1 or not isinstance(frames[0], str):
                    raise ValueError("Only a single selected first keyframe is mapped here")
                frames = frames[0]
            first = frames
        elif "mode" in settings and settings["mode"] != "t2v":
            raise ValueError("An i2v recipe requires a first keyframe")
        if first:
            key = input_key(first, rows)
            if rows[key]["kind"] != "image":
                raise ValueError("First frame must be an image")
            shot.update(use_anchor=True, anchor_asset=replay.identifier("native-input/" + key))

    # Verify the whole bundle before materializing anything in a workspace.
    for key, row in rows.items():
        path = paths[key]
        if workspace is not None:
            if media_root is None:
                raise ValueError("--workspace requires a verified --media bundle")
            path = workspace / "assets" / f"klaus-{row['sha256']}{path.suffix.lower()}"
            if path.exists():
                verify_input(path, row)
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open("xb") as destination, paths[key].open("rb") as source:
                    shutil.copyfileobj(source, destination)
                verify_input(path, row)
            path = path.resolve(strict=True)
        project["assets"].append(dict(
            id=replay.identifier("native-input/" + key), name=key,
            path=str(path), kind=row["kind"].title(), session="Selected-cut references",
            backend="BflStudio", origin="", sha256=row["sha256"], bytes=row["bytes"],
        ))
    return dict(format="storycraft-project", version=1, project=project)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--media", type=Path, help="Bundle root containing inputs/; verifies all 33 references")
    parser.add_argument("--workspace", type=Path, help="Fresh native data root; copies verified refs into assets/")
    parser.add_argument("--historical", action="store_true", help="Explicitly reproduce historical prompts instead of reviewed drafts")
    args = parser.parse_args()
    catalog = replay.project_document(historical=args.historical)
    result = build_project(catalog, replay.recipes(args.historical), args.media, args.workspace, args.historical)
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    project = result["project"]
    print(f"{len(project['shots'])} native shots, {len(project['assets'])} typed inputs, {len(project['edges'])} reference edges; no jobs submitted")
    if args.workspace is None:
        print("Template only: native preparation requires verified files in the active workspace assets/ directory.")


if __name__ == "__main__":
    main()
