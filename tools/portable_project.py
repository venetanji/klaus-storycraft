#!/usr/bin/env python3
"""Build and validate the text-only Klaus handoff; never contacts a provider."""

import argparse
import copy
import hashlib
import json
import re
import struct
import subprocess
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECT_FILE = "Klaus-Trailer-v2-prompts.storycraft.json"
NAMESPACE = uuid.UUID("107c7317-e839-507a-98ed-bf114690b447")
MEDIA_FIELDS = {
    "asset", "anchor_asset", "video_asset", "selected_variant", "reference_assets",
    "bfl_library", "concept_variants", "edit", "continuity", "remote_asset_id",
    "image_data", "image_base64", "data_url", "input_snapshot",
}
POSITIONAL = re.compile(r"\bimage\s+\d+|<ref_image_\d+>|@[\w.-]+", re.I)
IMPLICIT = re.compile(r"\b(?:edit this existing|existing four-panel|input image|reference image)\b", re.I)


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def digest(value):
    if not isinstance(value, bytes):
        value = json.dumps(value, ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(value).hexdigest()


def text_digest(value):
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def save(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def remap_id(old):
    return str(uuid.uuid5(NAMESPACE, "klaus-v2-prompt-only:" + old))


def walk(value, path=""):
    if isinstance(value, dict):
        for key, child in value.items():
            yield path + "/" + key, key, child
            yield from walk(child, path + "/" + key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield path + "/" + str(index), str(index), child
            yield from walk(child, path + "/" + str(index))


def scan_text(value):
    for path, key, child in walk(value):
        assert key.lower() not in {"cookie", "cookies", "credential", "credentials", "api_key", "authorization", "access_token", "refresh_token"}, path
        if isinstance(child, str):
            assert not re.search(r"data:(?:image|video|audio)/|;base64,|iVBORw0KGgo|/9j/4AAQ", child, re.I), path
            assert not re.search(r"https?://|[?&](?:signature|token|x-amz-credential)=", child, re.I), path
            assert not re.search(r"(?:/home/|/Users/|[A-Za-z]:\\|file://)", child), path
            assert not re.search(r"\b(?:Bearer\s+[A-Za-z0-9._-]+|sk-[A-Za-z0-9]{20,})", child), path
            assert not re.search(r"[A-Za-z0-9+/]{512,}={0,2}", child), "encoded blob at " + path


def bound_concepts(project, shot_id):
    targets = {n["id"] for n in project["nodes"] if n.get("shot_id") == shot_id}
    nodes = {n["id"]: n for n in project["nodes"]}
    return [nodes[a] for a, b in project["edges"] if b in targets and nodes[a].get("concept_kind")]


def integrity(project):
    rows = []
    for prompt in project["prompts"]:
        rows.append({"id": prompt["id"], "field": "prompt-record", "sha256": digest({k: v for k, v in prompt.items() if k != "id"})})
    for node in project["nodes"]:
        rows.append({"id": node["id"], "field": "node.prompt", "sha256": text_digest(node["prompt"])})
    for shot in project["shots"]:
        for field in ["description", "anchor_prompt"]:
            rows.append({"id": shot["id"], "field": "shot." + field, "sha256": text_digest(shot[field])})
    return rows


def reference_fact(record):
    return {k: copy.deepcopy(record[k]) for k in ["sha256", "bytes", "dimensions"] if k in record}


def image_fact(path):
    """Read local headers/hashes only; no image bytes enter the exported files."""
    path = Path(path)
    if not path.is_file():
        return {"state": "local_source_unavailable"}
    data = path.read_bytes()
    dimensions = None
    if data[:8] == b"\x89PNG\r\n\x1a\n":
        dimensions = list(struct.unpack(">II", data[16:24]))
    elif data[:2] == b"\xff\xd8":
        offset = 2
        while offset + 4 < len(data):
            if data[offset] != 255:
                offset += 1
                continue
            marker = data[offset + 1]
            offset += 2
            if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
                continue
            length = int.from_bytes(data[offset:offset + 2], "big")
            if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                height, width = struct.unpack(">HH", data[offset + 3:offset + 7])
                dimensions = [width, height]
                break
            if length < 2:
                break
            offset += length
    assert dimensions, "Expected selected image source header"
    return {"sha256": digest(data), "bytes": len(data), "dimensions": dimensions}


def build(source_file, production_dir, output):
    source_file, production_dir, output = map(Path, [source_file, production_dir, output])
    original = read(source_file)
    source = original["project"]
    plan = read(production_dir / "render-plan.json")
    state = read(production_dir / "execution-state.json")
    decisions = read(production_dir / "review/edit-decisions.json")
    refs = read(production_dir / "references/manifest.json")
    keys = {v["id"]: k for k, v in state["shots"].items()}
    keys[source["shots"][-1]["id"]] = "TITLE"
    all_ids = {source["id"]}
    for field in ["nodes", "scenes", "shots", "prompts", "design_categories"]:
        all_ids.update(x["id"] for x in source[field])
    mapping = {old: remap_id(old) for old in sorted(all_ids)}

    project = copy.deepcopy(source)
    project["id"] = mapping[source["id"]]
    project["name"] = "Klaus trailer v2 - portable prompts"
    project["notes"] = (
        "Prompt-only replica. No media or jobs are attached. Exact authored source prompts and graph topology are preserved. "
        "Read README.md and dependencies.json before generation: positional image inputs require explicit reconstruction. "
        "The current video preset is Omni appearance references; exact first-frame continuity is not preserved. "
        "Final editorial target: 180 seconds at 24 fps; see editorial.json. No replica generation before owner login."
    )
    project["assets"], project["jobs"], project["sessions"] = [], [], ["Portable rebuild"]
    for node in project["nodes"]:
        node["id"] = mapping[node["id"]]
        node["asset"] = None
        for key in ["reference_assets", "bfl_library", "selected_variant", "reference_consent"]:
            node.pop(key, None)
        for field in ["graph_scope", "shot_id", "concept_category"]:
            if node.get(field) in mapping:
                node[field] = mapping[node[field]]
        if "source_prompt_ids" in node:
            node["source_prompt_ids"] = [mapping[x] for x in node["source_prompt_ids"]]
    project["edges"] = [[mapping[a], mapping[b]] for a, b in source["edges"]]
    for category in project["design_categories"]:
        assert "workflow" not in category, "Review nested workflow sanitization before exporting a changed source"
        category["id"] = mapping[category["id"]]
    for scene in project["scenes"]:
        scene["id"] = mapping[scene["id"]]
        scene["location_ids"] = [mapping[x] for x in scene["location_ids"]]
    editorial = []
    historical = []
    cursor = 0
    for shot, old in zip(project["shots"], source["shots"]):
        key = keys[old["id"]]
        shot["id"], shot["scene"] = mapping[old["id"]], mapping[old["scene"]]
        shot["prompt_ids"] = [mapping[x] for x in shot["prompt_ids"]]
        shot["asset"] = shot["anchor_asset"] = shot["video_asset"] = None
        for field in ["edit", "continuity", "concept_variants"]:
            shot.pop(field, None)
        shot["source_status"] = "Rebuild required; see dependencies.json"
        shot["generation"]["model"] = "flux-3-omni"
        if key == "AU02":
            shot["use_anchor"] = True
        edit = old.get("edit")
        frames = edit["out_frame"] - edit["in_frame"] if edit else round(old["duration"] * 24)
        shot["duration"] = frames / 24
        row = {
            "key": key, "shot_id": shot["id"], "title": shot["title"],
            "timeline_frames_half_open": [cursor, cursor + frames], "target_frames": frames,
            "target_seconds": frames / 24, "draft_duration_seconds": old["duration"],
            "kind": "local_title" if key == "TITLE" else "still_insert" if key in ["AGREEMENT", "TALLY"] else "video",
            "historical_selected_source_frames_half_open": [edit["in_frame"], edit["out_frame"]] if edit else None,
            "rebuild_rule": "Review the new take, retain complete speech and intended action, and conform to the target length. Historical source frame numbers belong only to the excluded takes.",
        }
        if key in decisions:
            row["accepted_decision"] = {k: decisions[key][k] for k in ["reason", "limits"]}
        if key in ["AU04", "AU11"]:
            d = state["editorial_derivations"][key]
            row["historical_retime"] = {k: d[k] for k in ["retained_source_frames_half_open", "source_seconds", "target_seconds", "target_frames", "speed_ratio", "filter_complex"]}
            row["historical_retime"]["audio"] = "Only that take's native soundtrack; pitch-preserving atempo, 48 kHz exact sample length. Reassess against the new take before reuse."
        if key == "TALLY":
            row["historical_crop"] = state["editorial_derivations"][key]["crop"]
            row["rebuild_rule"] += " Rebuild a hands-only insert from the new AU12 geography; the historical pixel crop is not portable to new dimensions."
        if key == "AGREEMENT":
            row["rebuild_rule"] += " Preserve the accepted two-seal packet; conform the new FLUX still to the film canvas."
        editorial.append(row)
        historical.append({"key": key, "shot_id": shot["id"], "generation": old["generation"], "use_anchor": old["use_anchor"]})
        cursor += frames
    for prompt in project["prompts"]:
        prompt["id"] = mapping[prompt["id"]]

    nodes = {n["id"]: n for n in source["nodes"]}
    concepts = {n["id"]: n for n in source["nodes"] if n.get("concept_kind")}
    planned = {c["handle"]: c for c in plan["concepts"]}
    prompt_map = {p["id"]: p for p in source["prompts"]}
    concept_dependencies = []
    lookup_hints = []
    assets = {a["id"]: a for a in source["assets"]}
    for node in concepts.values():
        handle = node["reference_name"]
        scoped = [n for n in source["nodes"] if n.get("graph_scope") == node["id"]]
        generators = [n for n in scoped if n.get("design_role") == "Generator"]
        users = [keys[s["id"]] for s in source["shots"] if node in bound_concepts(source, s["id"])]
        row = {
            "handle": handle, "concept_id": mapping[node["id"]], "kind": node["concept_kind"],
            "required_by_shots": users, "source_prompt_ids": [mapping[x] for x in node.get("source_prompt_ids", [])],
            "generators": [{"node_id": mapping[n["id"]], "prompt_sha256": text_digest(n["prompt"]), "positional_tokens": sorted(set(POSITIONAL.findall(n["prompt"]))), "implicit_image_input": bool(IMPLICIT.search(n["prompt"]))} for n in generators],
            "empty_reference_nodes": [{"node_id": mapping[n["id"]], "title": n["title"], "role_text": n["prompt"], "previously_had_image": bool(n.get("asset") or n.get("reference_assets"))} for n in scoped if n.get("design_role") == "References"],
            "state": "unbuilt", "selected_image": None,
        }
        c = planned.get(handle)
        positional = any(x["positional_tokens"] or x["implicit_image_input"] for x in row["generators"])
        row["regeneration"] = {"route": "prose_defined_generator" if not positional else "review_required_image_inputs", "standalone_generator_ready": not positional, "instructions": "Use the preserved graph generator and review the result before binding it. Fresh generation changes the accepted visual identity/materials."}
        if c:
            row["source_evidence"] = {"acquisition_in_original_run": c["acquisition"], "original_dependency_note": c["source_prompt_dependency"], "excluded_reference_hashes": {k: reference_fact(c[k]) for k in ["retained_source", "retained_source_body", "retained_source_face", "selected_variant"] if c.get(k)}}
            if c.get("generation", {}).get("references"):
                row["source_evidence"]["excluded_clean_inputs"] = [{"handle": r["handle"], "role": r["role"], **reference_fact(r)} for r in c["generation"]["references"]]
        if handle in ["klaus-age-14", "klaus-age-29"]:
            row["regeneration"] = {"route": "blocked_clean_identity", "standalone_generator_ready": False, "depends_on": ["external:klaus-original-identity"], "instructions": "Both preserved age generators require image 1 of the same original Klaus. No verified standalone bootstrap for that identity is included. Supply a clean approved identity after owner-approved transfer, or obtain explicit approval to cast a new identity and then use it consistently for both ages. Never submit this positional prompt without its image."}
        elif handle == "cog-deck-1391":
            row["regeneration"] = {"route": "blocked_clean_vessel", "standalone_generator_ready": False, "depends_on": ["external:cog-exterior"], "instructions": "The deck generator requires the cog exterior in image 1. Supply the approved exterior, or author/review a new exterior under separate approval before using the unchanged deck prompt. The required clean exterior is absent; its prompt is not established by the deck description."}
        elif handle == "tavern-work-props":
            row["regeneration"] = {"route": "blocked_clean_beaker", "standalone_generator_ready": False, "depends_on": ["external:heavy-pewter-beaker"], "instructions": "The preserved props generator explicitly requires image 1 of the existing heavy beaker. No verified independent beaker bootstrap is included. Supply that clean object reference, or approve a new original prop design before binding it. Existing insert prompts also use references and do not resolve this dependency."}
        elif handle in ["stockholm-quay-1391", "wismar-quay-1391"]:
            root = "external:" + ("stockholm-waterfront-materials" if handle.startswith("stockholm") else "wismar-town-materials")
            row["regeneration"] = {"route": "blocked_material_reference", "standalone_generator_ready": False, "depends_on": [root], "instructions": "The actual preserved generator explicitly uses image 1 for worn brick/timber/fabric material vocabulary and asks for new quay geometry. The old prose-defined dependency note is incomplete. The original clean material-reference image is absent and its exact provenance is not established here. Supply an approved clean source, or explicitly approve a regenerated material reference from a reviewed standalone environment, then attach it as image 1. Do not copy the source street/canal geometry and do not claim an exact source replica."}
        elif handle == "hamburg-taproom-1376":
            candidates = [r for r in source["prompts"] if r["kind"] == "Image" and r["title"] == "hamburg tavern 1376 location" and not POSITIONAL.search(r["text"])]
            assert candidates
            row["regeneration"] = {"route": "bootstrap_layout_then_refine", "standalone_generator_ready": False, "bootstrap_prompt_ids": [mapping[r["id"]] for r in candidates], "instructions": "First generate/review the standalone four-view tavern master from one listed original location prompt. Use a clean approved main view as image 1 for this v2 taproom generator. The old source-dependency note calls the set prose-defined but the actual v2 generator has an image-1 dependency; this analysis takes precedence."}
        elif handle in ["albrecht-age-50-bareheaded", "oluf-age-16-sickroom", "margaret-age-35-bareheaded"]:
            source_ids = node.get("source_prompt_ids", [])
            assert source_ids and all(not POSITIONAL.search(prompt_map[x]["text"]) for x in source_ids)
            row["regeneration"] = {"route": "bootstrap_cast_then_wardrobe", "standalone_generator_ready": False, "bootstrap_prompt_ids": [mapping[x] for x in source_ids], "instructions": "Generate/review one original prose-defined cast sheet from the listed source prompts, derive a clean face crop, then attach that crop as image 1 to the preserved wardrobe generator. This rebuild can be done without transferring the old face, but creates a fresh take of the casting. Keep Albrecht/Margaret bareheaded. For Oluf derive an upper-body variant so shoes cannot migrate onto the bed."}
        elif handle in ["tavern-scene-au01", "scene-au04", "scene-au10", "scene-au12"]:
            dependency = {"tavern-scene-au01": "AU01", "scene-au04": "AU04", "scene-au10": "AU10", "scene-au12": "AU12"}[handle]
            row["regeneration"] = {"route": "bind_regenerated_scene_anchor", "standalone_generator_ready": False, "depends_on": ["anchor:" + dependency], "instructions": "Review the newly generated source shot anchor, then select it explicitly as this concept output. Preserve the graph and reference role; do not generate a generic replacement from a relational description. Never bind an excluded old asset ID."}
        if handle == "trade-letter-props":
            row["regeneration"]["instructions"] += " Derive and select a sack-free clean trade-prop variant for AGREEMENT, AU12 and AU13. Exclude old tabletop/open-sack geometry; the single sack belongs on the ground beside Klaus in the new scene."
        if not users:
            row["scope"] = "archive_only_not_required_for_current_cut"
            row["regeneration"]["instructions"] += " Archive-only graph; do not include in the current-cut batch. Any positional or implicit reference requirement remains unresolved until reviewed."
        concept_dependencies.append(row)
        if users:
            selected = node.get("selected_variant") or node.get("asset")
            variants = list(dict.fromkeys([x for x in [selected, node.get("asset"), *node.get("reference_assets", [])] if x]))
            local_facts = [{"was_selected_default": x == selected, **image_fact(assets[x]["path"])} for x in variants if x in assets]
            override_facts = []
            for shot in source["shots"]:
                variant = shot.get("concept_variants", {}).get(node["id"])
                if variant and variant != selected and variant in assets:
                    override_facts.append({"shot_key": keys[shot["id"]], **image_fact(assets[variant]["path"])})
            lookup_hints.append({"concept_handle": handle, "concept_id": mapping[node["id"]], "selected_or_retained_local_variants": local_facts, "shot_specific_variants": override_facts, "confirmed_historical_library_candidates": [{"handle": b["handle"], "sha256": b["sha256"], "was_selected_variant_at_export": b.get("variant_asset_id") == selected} for b in node.get("bfl_library", []) if b.get("status") == "synced" and b.get("handle") and b.get("sha256")], "instructions": "After dedicated Thor login, optionally search the existing BFL library by this handle/name. Confirm exact downloaded SHA-256/size/dimensions against the appropriate listed variant before importing it locally and explicitly selecting/binding it. A name match alone proves no identity or bytes. Availability and account access have not been checked by this export."})

    shot_dependencies = []
    for old, shot in zip(source["shots"], project["shots"]):
        key = keys[old["id"]]
        cs = bound_concepts(source, old["id"])
        handles = [n["reference_name"] for n in cs]
        is_video = key not in ["AGREEMENT", "TALLY", "TITLE"]
        row = {"key": key, "shot_id": shot["id"], "scene_id": shot["scene"], "concept_handles": handles, "concept_ids": [mapping[n["id"]] for n in cs], "anchor_prerequisites": handles, "anchor_state": "not_generated", "video_prerequisites": ["reviewed_anchor:" + key] + handles if is_video else [], "current_model_preset": shot["generation"]["model"], "omni_max_appearance_images": len(cs) + (1 if is_video and shot["use_anchor"] else 0), "state": "blocked_until_references_are_built_and_bound", "named_anchor_is_pinned_first_frame": False}
        if key == "TITLE":
            row.update(state="local_editorial_rebuild", anchor_prerequisites=[], anchor_state="not_applicable")
        if key in ["AGREEMENT", "TALLY"]:
            row["render_as"] = "FLUX image anchor then local still insert; never submit as video"
        if key == "AU02":
            row["continuity"] = {"historical": "AU01 last retained native frame 455 supplied time zero; girl coverage at 1.5 seconds; return frame at 3 seconds, in a Max request.", "replica": "Clear those old assets. Omni preserves all seven concept appearances plus the reviewed own anchor (eight images), but does not pin the old AU01 boundary or timed girl coverage. Rebuild/review the girl reaction and answer coverage as a deliberate edit, or qualify another provider mode that preserves all required appearances and structured first/timed frames before submission. Full/Max that drop required concept references are blocked by the current compiler."}
        if key == "AU06":
            row["geometry"] = "Use the newly corrected adult-size bed and upper-body Oluf appearance. Exclude all old sickroom images and shoe-bearing lower-body crops."
        if key in ["AU12", "AU13", "AGREEMENT"]:
            row["geometry"] = "Use the sack-free trade-prop variant. AU12 excludes scene-au10. Keep the single grain sack grounded beside Klaus; do not revive old tabletop or duplicate-sack scenes."
        shot_dependencies.append(row)

    scene_dependencies = [{"scene_id": scene["id"], "title": scene["title"], "shot_keys_in_order": [r["key"] for r in shot_dependencies if r["scene_id"] == scene["id"]], "required_concept_handles": sorted({h for r in shot_dependencies if r["scene_id"] == scene["id"] for h in r["concept_handles"]}), "location_prompt_ids": scene["location_ids"], "state": "unbuilt"} for scene in project["scenes"]]
    evidence_files = {"canonical_project": source_file, "render_plan": production_dir / "render-plan.json", "execution_state": production_dir / "execution-state.json", "production_driver": production_dir / "run-production.mjs", "edit_decisions": production_dir / "review/edit-decisions.json", "reference_manifest": production_dir / "references/manifest.json"}
    evidence = {k: {"filename": p.name, "bytes": p.stat().st_size, "sha256": digest(p.read_bytes())} for k, p in evidence_files.items()}
    output.mkdir(parents=True, exist_ok=True)
    save(output / PROJECT_FILE, {"format": "storycraft-project", "version": 1, "project": project})
    save(output / "lineage.json", {"source": evidence, "source_project_id": source["id"], "portable_project_id": project["id"], "uuid_namespace": str(NAMESPACE), "id_map": mapping, "original_counts": {k: len(source[k]) for k in ["nodes", "edges", "scenes", "shots", "prompts", "assets", "jobs"]}, "reference_manifest_derivative_count": len(refs["derivatives"]), "media_included": False})
    save(output / "prompt-integrity.json", {"algorithm": "SHA-256; prompt records use sorted compact ASCII JSON excluding id; text fields use exact UTF-8", "records": integrity(project)})
    save(output / "historical-generation.json", {"warning": "Historical settings are provenance only. Current Full/Max may refuse required concept appearances. The portable shot preset is Omni; verify the current provider contract and frozen inputs.", "shots": historical})
    title = read(production_dir / "editorial/verification.json")
    save(output / "editorial.json", {"fps": 24, "target_frames": cursor, "target_seconds": cursor / 24, "raw_draft_duration_seconds": sum(s["duration"] for s in source["shots"]), "ranges_are_half_open": True, "audio": "Keep each new video take's native soundtrack linked. Conform final master to 48 kHz; no historical soundtrack is included. Inserts/title are silent. Listen to every complete line and review motion/lip sync before approval.", "shots": editorial, "title_recipe": {"kind": "local_editorial_no_generation", "seconds": 2, "frames": 48, "canvas": [1280, 704], "font_family": "Noto Serif Medium", "font_sha256_historical": title["font"]["sha256"], "style": title["style"], "audio": "silent", "instructions": "Resolve the font locally and recreate the text with the recorded positions/colors on the recorded solid background. No font binary or old title movie is included."}})
    external_roots = sorted({x for c in concept_dependencies if c["required_by_shots"] for x in c["regeneration"].get("depends_on", []) if x.startswith("external:")})
    save(output / "dependencies.json", {"media_included": False, "all_visuals_require_rebuild_or_owner_approved_supply": True, "provider": {"current_adapter": "qualified BFL Studio through API Anything 0.6.1", "future_official_bfl_adapter_implemented": False, "preset": "flux-3-omni appearance references", "maximum_images_including_scene_anchor": 8, "named_references_pin_first_frame": False}, "external_roots": external_roots, "regenerate_order": ["Login and qualify the dedicated Thor provider; no replica generation before login.", "Resolve all five external clean-source blockers or explicitly approve replacement casting/object/vessel/material designs.", "Build prose-defined cast/location/prop masters and the standalone Hamburg layout; inspect and select clean crops.", "Build image-dependent age/wardrobe/taproom/deck/prop/quay graphs with explicit ordered image inputs; inspect outputs and derive required clean variants.", "Build AU01, AU04, AU10 and AU12 anchors in editorial order and bind their reviewed outputs to the dependent scene concepts when reached.", "Build all other anchors using the dependency rows, select per-shot variants, and inspect exact compiled image lists and reference budgets.", "Generate only fourteen video shots with Omni after confirming their frozen inputs. Generate AGREEMENT/TALLY as stills, rebuild local title, and review coverage at every cut.", "Reapply editorial target lengths to the new takes, preserve full native speech, then export and fully review the 180-second cut."], "concepts": concept_dependencies, "scenes": scene_dependencies, "shots": shot_dependencies})
    save(output / "source-prompt-dependencies.json", {"warning": "Archive audit, not an executable batch. Reference tokens and implicit editing language are conservative input warnings; needs_references metadata alone does not establish attached images. Current-cut resolution is in dependencies.json.", "records": [{"prompt_id": mapping[r["id"]], "kind": r["kind"], "title": r["title"], "metadata_needs_references": r["needs_references"], "positional_or_named_tokens": sorted(set(POSITIONAL.findall(r["text"]))), "implicit_image_input": bool(IMPLICIT.search(r["text"]))} for r in source["prompts"]]})
    save(output / "library-lookup-hints.json", {"media_included": False, "remote_bindings_included": False, "network_calls_performed": False, "purpose": "Optional authenticated library lookup can recover approved source appearances without metered SSH media transfer or identity recasting. These are text search/hash hints only; nothing is attached or automatically downloaded.", "required_concepts": lookup_hints})
    validate(output, source_file)


def validate(root=ROOT, source_file=None):
    root = Path(root)
    export = read(root / PROJECT_FILE)
    assert export["format"] == "storycraft-project" and export["version"] == 1
    project = export["project"]
    assert set(project) == {"id", "name", "notes", "nodes", "edges", "assets", "shots", "sessions", "jobs", "scenes", "prompts", "design_categories"}, "unknown project fields require audit"
    assert not project["assets"] and not project["jobs"]
    assert len(project["nodes"]) == 540 and len(project["edges"]) == 455
    assert len(project["prompts"]) == 334 and len(project["scenes"]) == 9 and len(project["shots"]) == 17
    for path, key, value in walk(project):
        if key in MEDIA_FIELDS:
            assert not value, "media binding at " + path
        assert key not in {"userId", "workspaceId", "element_id", "submission_id", "remote_asset_id"}, path
    scan_text(project)
    groups = {key: {x["id"] for x in project[key]} for key in ["nodes", "shots", "scenes", "prompts"]}
    for key, ids in groups.items():
        assert len(ids) == len(project[key]), "duplicate " + key
    for a, b in project["edges"]:
        assert a in groups["nodes"] and b in groups["nodes"], "dangling graph edge"
    for node in project["nodes"]:
        assert set(node).issubset({"id", "title", "kind", "prompt", "x", "y", "asset", "concept_kind", "reference_name", "source_prompt_ids", "shot_id", "graph_scope", "design_role", "generator_task", "character_sheet_options", "graph_position", "concept_category"}), "unknown node fields require audit"
        assert not node.get("graph_scope") or node["graph_scope"] in groups["nodes"]
        assert not node.get("shot_id") or node["shot_id"] in groups["shots"]
        assert set(node.get("source_prompt_ids", [])).issubset(groups["prompts"])
    for shot in project["shots"]:
        assert set(shot).issubset({"id", "scene", "title", "description", "duration", "asset", "prompt_ids", "generation", "unit", "source_status", "anchor_prompt", "anchor_asset", "video_asset", "use_anchor"}), "unknown shot fields require audit"
        assert shot["scene"] in groups["scenes"] and set(shot["prompt_ids"]).issubset(groups["prompts"])
        assert shot["generation"]["model"] == "flux-3-omni"
    assert integrity(project) == read(root / "prompt-integrity.json")["records"], "authored prompt integrity changed"
    edit = read(root / "editorial.json")
    assert sum(s["duration"] for s in project["shots"]) == 180
    assert edit["target_frames"] == 4320 and edit["target_seconds"] == 180
    assert sum(s["target_frames"] for s in edit["shots"]) == 4320
    cursor = 0
    for shot, row in zip(project["shots"], edit["shots"]):
        assert row["shot_id"] == shot["id"] and row["target_seconds"] == shot["duration"]
        assert row["timeline_frames_half_open"] == [cursor, cursor + row["target_frames"]]
        cursor += row["target_frames"]
    cuts = {x["key"]: x for x in edit["shots"]}
    assert cuts["AU07A"]["target_frames"] == cuts["AU07B"]["target_frames"] == 96
    assert cuts["AU13"]["target_frames"] == 384 and cuts["TITLE"]["target_frames"] == 48
    deps = read(root / "dependencies.json")
    assert len(deps["concepts"]) == 100 and len(deps["shots"]) == 17 and len(deps["scenes"]) == 9
    assert set(x["shot_id"] for x in deps["shots"]) == groups["shots"]
    for row, shot in zip(deps["shots"], project["shots"]):
        assert row["concept_ids"] == [n["id"] for n in bound_concepts(project, shot["id"])]
        assert row["omni_max_appearance_images"] <= 8
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        is_selected_edit = path.relative_to(root).as_posix() in {
            "selected-cut/Klaus.fcproj", "revisions/first-minute-uhd-v1.fcproj"
        }
        assert is_selected_edit or path.suffix in [".json", ".md", ".py", ".txt"] or path.name in [".gitignore", "SHA256SUMS"], "unexpected binary/media: " + str(path)
        text = path.read_text(encoding="utf-8")
        assert "\x00" not in text, "binary content"
        if path.suffix == ".json" or is_selected_edit:
            document = json.loads(text)
            if is_selected_edit:
                assert document.get("format") == "filmcraft.project", "invalid FilmCraft project"
            scan_text(document)
    if source_file:
        source = read(source_file)["project"]
        mapping = read(root / "lineage.json")["id_map"]
        assert digest(Path(source_file).read_bytes()) == read(root / "lineage.json")["source"]["canonical_project"]["sha256"], "canonical source changed"
        assert set(mapping).isdisjoint(set(mapping.values())), "source IDs reused"
        for a, b in zip(source["prompts"], project["prompts"]):
            assert mapping[a["id"]] == b["id"]
            assert {k: v for k, v in a.items() if k != "id"} == {k: v for k, v in b.items() if k != "id"}, "prompt record changed"
        for a, b in zip(source["nodes"], project["nodes"]):
            assert a["prompt"] == b["prompt"] and mapping[a["id"]] == b["id"]
        for a, b in zip(source["shots"], project["shots"]):
            assert a["description"] == b["description"] and a["anchor_prompt"] == b["anchor_prompt"]
        assert project["edges"] == [[mapping[a], mapping[b]] for a, b in source["edges"]]
    return {"schema": "storycraft-project/v1", "nodes": 540, "edges": 455, "scenes": 9, "shots": 17, "source_prompt_records": 334, "assets": 0, "jobs": 0, "timeline_frames": 4320, "timeline_seconds": 180, "prompt_integrity_fields": len(integrity(project)), "source_comparison": bool(source_file), "maximum_omni_image_budget": max(r["omni_max_appearance_images"] for r in deps["shots"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["export", "validate"])
    parser.add_argument("--source", type=Path)
    parser.add_argument("--production-dir", type=Path)
    parser.add_argument("--output-dir", type=Path, default=ROOT)
    parser.add_argument("--native-checker", type=Path)
    args = parser.parse_args()
    if args.command == "export":
        if not args.source or not args.production_dir:
            parser.error("export requires --source and --production-dir")
        build(args.source, args.production_dir, args.output_dir)
    result = validate(args.output_dir, args.source)
    if args.native_checker:
        check = subprocess.run([str(args.native_checker), "--check-project", str(args.output_dir / PROJECT_FILE)], check=True, capture_output=True, text=True)
        result["native_check"] = {"returncode": check.returncode, "stdout": check.stdout.strip(), "checker_sha256": digest(args.native_checker.read_bytes())}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
