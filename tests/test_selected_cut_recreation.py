import copy
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "selected-cut"))
import replay
import storycraft_recreate as recreate


class NativeRecreationTests(unittest.TestCase):
    def setUp(self):
        self.catalog = replay.load("Klaus-selected.storycraft.json")
        self.generation = replay.recipes()

    def test_all_selected_recipes_have_exact_native_edges_and_no_historical_jobs(self):
        project = recreate.build_project(self.catalog, self.generation)["project"]
        self.assertEqual(len(project["shots"]), 21)
        self.assertEqual(len(project["assets"]), 33)
        self.assertEqual(len(project["edges"]), 28)
        self.assertEqual(project["jobs"], [])
        self.assertNotEqual(project["id"], self.catalog["project"]["id"])
        nodes = {node["id"]: node for node in project["nodes"]}
        for shot in project["shots"]:
            with self.subTest(source=shot["unit"]):
                original = self.generation["shots"][shot["unit"]]["input"]
                target = next(n for n in nodes.values() if n.get("shot_id") == shot["id"])
                attached = [nodes[a] for a, b in project["edges"] if b == target["id"]]
                self.assertEqual([(n["reference_name"], n["kind"].lower()) for n in attached],
                                 [(r["name"], r["type"]) for r in original.get("references", [])])
                self.assertEqual(shot["description"], original["prompt"])
                self.assertEqual(shot["camera"], self.generation["shots"][shot["unit"]]["camera"])
                self.assertEqual(shot["generation"]["studio_options"],
                                 {k: original[k] for k in ("generation_mode", "prompt_upsampling", "generate_audio") if k in original})
                self.assertEqual(shot["use_anchor"], "start_frame" in original or "keyframes" in original)
                self.assertIsNone(shot["video_asset"])
                self.assertIsNone(target["asset"])
        self.assertEqual(self.catalog, replay.load("Klaus-selected.storycraft.json"))

    def test_historical_recreation_is_explicit_and_mixed_authoring_cannot_be_mislabeled(self):
        historical = replay.recipes(historical=True)
        with self.assertRaisesRegex(ValueError, "prompt mismatch"):
            recreate.build_project(self.catalog, historical)
        old = recreate.build_project(replay.project_document(historical=True), historical, historical=True)["project"]
        new = recreate.build_project(self.catalog, self.generation)["project"]
        self.assertNotEqual(old["id"], new["id"])
        self.assertIn("Historical", old["name"])
        changed = copy.deepcopy(self.generation)
        changed["shots"]["file-1"]["camera"] = "New camera."
        with self.assertRaisesRegex(ValueError, "camera mismatch"):
            recreate.build_project(self.catalog, changed)

    def test_reference_verification_is_complete_before_workspace_materialization(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            generation = copy.deepcopy(self.generation)
            for key, row in generation["inputs"].items():
                path = root / row["file"]
                path.parent.mkdir(parents=True, exist_ok=True)
                data = ("synthetic offline fixture " + key).encode()
                path.write_bytes(data)
                row.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
            workspace = root / "native"
            result = recreate.build_project(self.catalog, generation, root, workspace)
            for asset in result["project"]["assets"]:
                self.assertTrue(Path(asset["path"]).is_relative_to(workspace / "assets"))
            self.assertEqual(recreate.build_project(self.catalog, generation, root, workspace), result)
            (root / generation["inputs"]["input-33"]["file"]).write_bytes(b"changed")
            with self.assertRaises(ValueError):
                recreate.build_project(self.catalog, generation, root, root / "untouched")
            self.assertFalse((root / "untouched").exists())

    def test_no_required_inputs_controls_or_roles_can_be_silently_dropped(self):
        for mutate in [
            lambda g: g["shots"]["file-1"]["input"].update(seed=42),
            lambda g: g["shots"]["file-1"]["input"].update(start_frame="local:input-02"),
            lambda g: g["shots"]["file-1"]["input"]["references"][0].update(type="audio"),
            lambda g: g["shots"]["file-1"]["input"]["references"][0].update(name="other"),
            lambda g: g["shots"]["file-1"]["input"]["references"][0].update(source="local:missing"),
            lambda g: g["inputs"]["input-01"].update(file="../outside.png"),
            lambda g: g["shots"]["file-25"]["input"].update(keyframes=["local:input-05", "local:input-02"]),
        ]:
            generation = copy.deepcopy(self.generation)
            mutate(generation)
            with self.assertRaises(ValueError):
                recreate.build_project(self.catalog, generation)


if __name__ == "__main__":
    unittest.main()
