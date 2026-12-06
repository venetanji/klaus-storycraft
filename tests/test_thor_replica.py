"""Replica-driver regressions using fake native state and no external processes."""

import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import shutil
import sys
import tempfile
import unittest
import uuid
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("replica_under_test", ROOT / "tools/thor_replica.py")
DRIVER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(DRIVER)


def checksum(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class ReplicaFixture:
    def __init__(self, directory):
        self.root = Path(directory)
        self.workspace = self.root / "workspace"
        self.media = self.root / "media"
        (self.workspace / "assets").mkdir(parents=True)
        self.media.mkdir()
        self.canonical = json.loads((ROOT / "Klaus-Trailer-v2-prompts.storycraft.json").read_text())["project"]
        self.editorial = json.loads((ROOT / "editorial.json").read_text())
        self.plan = json.loads((ROOT / "replica-plans/thor-v2-20261205.json").read_text())
        self.project = copy.deepcopy(self.canonical)
        self.project_id = self.project["id"]
        self.sources = {}
        self.streams = {}
        self.projects = {(str(self.workspace.resolve()), self.project_id): self.project}
        self.journal = {}
        self.mutations = []
        self.import_count = 0
        for shot, definition in zip(self.project["shots"], self.editorial["shots"]):
            key = definition["key"]
            video = definition["kind"] == "video"
            kind = "Video" if video else "Image"
            path = self.workspace / "assets" / (key + (".mp4" if video else ".png"))
            path.write_bytes(("temporary fixture bytes: " + key).encode())
            asset_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "fixture:" + key))
            self.project["assets"].append({"id": asset_id, "path": str(path), "kind": kind})
            shot["video_asset" if video else "anchor_asset"] = asset_id
            self.sources[key] = {"asset_id": asset_id, "path": str(path), "kind": kind,
                                 "sha256": checksum(path), "bytes": path.stat().st_size}
            self.streams[str(path.resolve())] = self.video_streams() if video else self.image_streams()
            if key == "TITLE":
                self.streams[str(path.resolve())][0].update(width=1280, height=704)
            if key in self.plan["edits"]:
                self.plan["edits"][key]["source_sha256"] = checksum(path)
        self.plan_file = self.root / "reviewed-plan.json"
        self.sources_file = self.root / "sources.json"
        self.flush()

    @staticmethod
    def video_streams():
        return [
            {"codec_type": "video", "codec_name": "h264", "r_frame_rate": "24/1",
             "avg_frame_rate": "24/1", "nb_frames": "1000", "width": 1280, "height": 704,
             "start_time": "0.000000", "duration": "41.666667"},
            {"codec_type": "audio", "codec_name": "aac", "sample_rate": "44100",
             "channels": 1, "start_time": "0.000000", "duration": "41.666667"},
        ]

    @staticmethod
    def image_streams():
        return [{"codec_type": "video", "codec_name": "png", "width": 4096,
                 "height": 2048, "r_frame_rate": "25/1", "nb_frames": "1"}]

    def flush(self):
        self.plan_file.write_text(json.dumps(self.plan))
        self.sources_file.write_text(json.dumps(self.sources))

    def probe(self, path):
        return copy.deepcopy(self.streams[str(Path(path).resolve())])

    def process(self, command, **kwargs):
        if not command or command[0] != "ffmpeg":
            raise AssertionError("Unexpected external process: " + repr(command))
        output = Path(command[-1])
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(("fake derivative for " + output.stem).encode())
        if output.suffix == ".png":
            streams = self.image_streams()
            streams[0].update(width=1280, height=704)
        else:
            streams = self.video_streams()
            frames = int(command[command.index("-frames:v") + 1])
            streams[0].update(nb_frames=str(frames), duration=str(frames / 24))
            streams[1].update(sample_rate="48000", duration=str(frames / 24))
        self.streams[str(output.resolve())] = streams
        return SimpleNamespace(returncode=0, stdout="", stderr="")

    def native(self, app, workspace, method, params):
        owner = str(Path(workspace).resolve())
        project = self.projects[(owner, params["project_id"])]
        if method == "projects.get":
            return {"project": copy.deepcopy(project)}
        fingerprint = json.dumps({"method": method, "params": params}, sort_keys=True)
        identity = (owner, params["operation_id"])
        if identity in self.journal:
            saved, result = self.journal[identity]
            if saved != fingerprint:
                raise ValueError("operation_id was already used with a different method or payload")
            return copy.deepcopy(result)
        self.mutations.append((owner, method, copy.deepcopy(params)))
        if method == "assets.import":
            self.import_count += 1
            source = Path(params["path"])
            asset_id = str(uuid.uuid5(uuid.NAMESPACE_URL, f"import:{owner}:{self.import_count}"))
            destination = Path(workspace) / "assets" / (asset_id + source.suffix)
            shutil.copyfile(source, destination)
            self.streams[str(destination.resolve())] = self.probe(source)
            project["assets"].append({"id": asset_id, "path": str(destination),
                                      "kind": "Image" if source.suffix == ".png" else "Video"})
            result = {"asset_id": asset_id}
        elif method == "shots.update":
            shot = next(s for s in project["shots"] if s["id"] == params["shot_id"])
            asset_ids = {asset["id"] for asset in project["assets"]}
            for field in ["asset_id", "anchor_asset_id", "video_asset_id"]:
                if params.get(field) and params[field] not in asset_ids:
                    raise ValueError("Selected asset does not exist in this project")
            for field, value in params.items():
                if field in ["operation_id", "project_id", "shot_id"]:
                    continue
                shot[{"asset_id": "asset", "anchor_asset_id": "anchor_asset",
                      "video_asset_id": "video_asset"}.get(field, field)] = copy.deepcopy(value)
            result = {"shot_id": shot["id"], "shot": copy.deepcopy(shot)}
        else:
            raise AssertionError("Unexpected native method: " + method)
        self.journal[identity] = (fingerprint, copy.deepcopy(result))
        return result

    def invoke(self, apply=False, workspace=None, project_id=None, sources_file=None, probe=None, process=None):
        argv = ["thor_replica.py", "--app", str(self.root / "no-running-app"),
                "--workspace", str(workspace or self.workspace), "--media", str(self.media),
                "--plan", str(self.plan_file), "--sources", str(sources_file or self.sources_file),
                "--project-id", project_id or self.project_id]
        if apply:
            argv.append("--apply")
        output = io.StringIO()
        with patch.object(DRIVER, "native_call", self.native), \
                patch.object(DRIVER, "probe", probe or self.probe), \
                patch.object(DRIVER.subprocess, "run", process or self.process), \
                patch.object(DRIVER.subprocess, "check_output", side_effect=AssertionError("Real process forbidden")), \
                patch.object(sys, "argv", argv), contextlib.redirect_stdout(output):
            DRIVER.main()
        return output.getvalue()

    def select_raw_outputs(self, project, sources):
        for shot, definition in zip(project["shots"], self.editorial["shots"]):
            field = "video_asset" if definition["kind"] == "video" else "anchor_asset"
            shot[field] = sources[definition["key"]]["asset_id"]


class ThorReplicaTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="thor-replica-offline-")
        self.fixture = ReplicaFixture(self.temporary.name)

    def tearDown(self):
        self.temporary.cleanup()

    def reject_before_mutation(self, **kwargs):
        with self.assertRaises(ValueError):
            self.fixture.invoke(apply=True, **kwargs)
        self.assertEqual(self.fixture.mutations, [], "Preflight must complete before the first mutation")

    def test_default_is_read_only_dry_run(self):
        result = json.loads(self.fixture.invoke())
        self.assertTrue(result["dry_run"])
        self.assertEqual(result["target_frames"], 4320)
        self.assertEqual(self.fixture.mutations, [])
        self.assertFalse((self.fixture.media / "reviewed-edits").exists())

    def test_rejects_asset_id_for_different_live_file(self):
        self.fixture.sources["AU01"]["asset_id"] = self.fixture.sources["AU03"]["asset_id"]
        self.fixture.flush()
        self.reject_before_mutation()

    def test_rejects_source_map_kind_hash_and_size_disagreement(self):
        original = copy.deepcopy(self.fixture.sources["AU01"])
        for field, value in [("kind", "Image"), ("sha256", "0" * 64), ("bytes", 1)]:
            with self.subTest(field=field):
                self.fixture.sources["AU01"] = {**original, field: value}
                self.fixture.flush()
                self.reject_before_mutation()

    def test_rejects_source_outside_workspace_assets_and_media(self):
        row = self.fixture.sources["AU01"]
        outside = self.fixture.root / "unapproved.mp4"
        shutil.copyfile(row["path"], outside)
        asset = next(a for a in self.fixture.project["assets"] if a["id"] == row["asset_id"])
        asset["path"] = row["path"] = str(outside)
        self.fixture.streams[str(outside.resolve())] = self.fixture.video_streams()
        self.fixture.flush()
        self.reject_before_mutation()

    def test_rejects_live_shot_order_collection_and_still_duration_drift(self):
        original = copy.deepcopy(self.fixture.project)
        for case in ["order", "collection", "membership", "title_duration", "insert_duration"]:
            with self.subTest(case=case):
                self.fixture.project.clear()
                self.fixture.project.update(copy.deepcopy(original))
                if case == "order":
                    self.fixture.project["shots"].reverse()
                elif case == "collection":
                    self.fixture.project["scenes"][0]["collection"] = "Another cut"
                elif case == "membership":
                    self.fixture.project["shots"][0]["scene"] = self.fixture.project["scenes"][-1]["id"]
                else:
                    key = "TITLE" if case == "title_duration" else "AGREEMENT"
                    index = next(i for i, s in enumerate(self.fixture.editorial["shots"]) if s["key"] == key)
                    self.fixture.project["shots"][index]["duration"] += 1
                self.reject_before_mutation()

    def test_verifies_unchanged_raw_still_sources_before_any_mutation(self):
        for key in ["AGREEMENT", "TITLE"]:
            with self.subTest(key=key):
                source = Path(self.fixture.sources[key]["path"])
                original = source.read_bytes()
                source.write_bytes(b"changed unedited still")
                self.reject_before_mutation()
                source.write_bytes(original)

    def test_rejects_legacy_video_fallback_that_overrides_an_unchanged_still(self):
        title = next(s for s in self.fixture.project['shots'] if s['title'].startswith('End Title'))
        title['asset'] = self.fixture.sources['AU01']['asset_id']
        self.reject_before_mutation()

    def test_rejects_missing_native_audio_before_retime_mutations(self):
        source = self.fixture.sources["AU04"]["path"]
        self.fixture.streams[str(Path(source).resolve())] = self.fixture.video_streams()[:1]
        self.reject_before_mutation()

    def test_rejects_source_that_changes_during_probe(self):
        target = Path(self.fixture.sources["AU01"]["path"])
        def changing_probe(path):
            result = self.fixture.probe(path)
            if Path(path).resolve() == target.resolve():
                target.write_bytes(b"source changed after its initial hash check")
            return result
        self.reject_before_mutation(probe=changing_probe)

    def test_oversized_late_retime_fails_before_any_native_mutation(self):
        def process(command, **kwargs):
            result = self.fixture.process(command, **kwargs)
            if Path(command[-1]).name == "AU05.mp4":
                with Path(command[-1]).open("r+b") as handle:
                    handle.truncate(DRIVER.MCP_IMPORT_MAX_BYTES + 1)
            return result

        with self.assertRaisesRegex(ValueError, "AU05 derivative.*at most 32 MiB"):
            self.fixture.invoke(apply=True, process=process)
        self.assertEqual([], self.fixture.mutations)
        self.assertEqual(0, self.fixture.import_count)

    def test_same_plan_has_independent_project_operation_scope(self):
        self.fixture.invoke(apply=True)
        before = len(self.fixture.mutations)
        other_id = str(uuid.uuid5(uuid.NAMESPACE_URL, "second-project"))
        other = copy.deepcopy(self.fixture.canonical)
        other["id"] = other_id
        raw_ids = {row["asset_id"] for row in self.fixture.sources.values()}
        other["assets"] = [copy.deepcopy(a) for a in self.fixture.project["assets"] if a["id"] in raw_ids]
        self.fixture.select_raw_outputs(other, self.fixture.sources)
        self.fixture.projects[(str(self.fixture.workspace.resolve()), other_id)] = other
        self.fixture.invoke(apply=True, project_id=other_id)
        first = {p["operation_id"] for _, _, p in self.fixture.mutations[:before]}
        second = {p["operation_id"] for _, _, p in self.fixture.mutations[before:]}
        self.assertTrue(second)
        self.assertTrue(first.isdisjoint(second))

    def test_same_plan_has_independent_workspace_state_and_imports(self):
        self.fixture.invoke(apply=True)
        other_workspace = self.fixture.root / "workspace-two"
        (other_workspace / "assets").mkdir(parents=True)
        other = copy.deepcopy(self.fixture.canonical)
        new_sources = copy.deepcopy(self.fixture.sources)
        for key, row in new_sources.items():
            source = Path(row["path"])
            destination = other_workspace / "assets" / source.name
            shutil.copyfile(source, destination)
            row["path"] = str(destination)
            self.fixture.streams[str(destination.resolve())] = self.fixture.probe(source)
            other["assets"].append({"id": row["asset_id"], "path": str(destination), "kind": row["kind"]})
        self.fixture.projects[(str(other_workspace.resolve()), self.fixture.project_id)] = other
        self.fixture.select_raw_outputs(other, new_sources)
        snapshot = self.fixture.root / "sources-two.json"
        snapshot.write_text(json.dumps(new_sources))
        self.fixture.invoke(apply=True, workspace=other_workspace, sources_file=snapshot)
        imported = [p for owner, method, p in self.fixture.mutations
                    if owner == str(other_workspace.resolve()) and method == "assets.import"]
        self.assertTrue(imported, "A different workspace must import its own derivatives")

    def test_changed_source_snapshot_has_new_operation_scope(self):
        self.fixture.invoke(apply=True)
        before = len(self.fixture.mutations)
        replacement = copy.deepcopy(next(a for a in self.fixture.project["assets"]
                                         if a["id"] == self.fixture.sources["AU01"]["asset_id"]))
        replacement["id"] = str(uuid.uuid5(uuid.NAMESPACE_URL, "recaptured-source-asset"))
        self.fixture.project["assets"].append(replacement)
        self.fixture.sources["AU01"]["asset_id"] = replacement["id"]
        selected = self.fixture.project["shots"][0]
        selected["video_asset"] = replacement["id"]
        if selected.get("edit"):
            selected["edit"]["asset_id"] = replacement["id"]
        self.fixture.flush()
        self.fixture.invoke(apply=True)
        first = {p["operation_id"] for _, _, p in self.fixture.mutations[:before]}
        second = {p["operation_id"] for _, _, p in self.fixture.mutations[before:]}
        self.assertTrue(second)
        self.assertTrue(first.isdisjoint(second))


if __name__ == "__main__":
    unittest.main()
