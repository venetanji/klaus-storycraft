import copy
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("replay", ROOT / "selected-cut/replay.py")
REPLAY = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(REPLAY)


class PromptReviewTests(unittest.TestCase):
    def test_default_requests_change_only_prose_and_append_camera_once(self):
        historical = REPLAY.recipes(historical=True)
        reviewed = REPLAY.recipes()
        bindings = {key: f"00000000-0000-4000-8000-{index:012d}"
                    for index, key in enumerate(historical["inputs"], 1)}
        self.assertEqual(len(reviewed["shots"]), 21)
        for key, source in historical["shots"].items():
            with self.subTest(shot=key):
                old = REPLAY.build_request(key, bindings, historical=True)
                new = REPLAY.build_request(key, bindings)
                self.assertEqual(new["model"], old["model"])
                self.assertNotEqual(new["input"]["prompt"], old["input"]["prompt"])
                self.assertEqual(new["input"]["prompt"].count("Camera:"), 1)
                self.assertEqual({k:v for k,v in new["input"].items() if k != "prompt"},
                                 {k:v for k,v in old["input"].items() if k != "prompt"})
                self.assertEqual(old["input"]["prompt"], source["input"]["prompt"])
                self.assertNotEqual(old["operationId"], new["operationId"])

    def test_quality_preset_and_missing_binding_guard_survive(self):
        with self.assertRaisesRegex(ValueError, "Missing Studio binding"):
            REPLAY.build_request("file-22", {})
        binding = {"input-20": "00000000-0000-4000-8000-000000000001"}
        quality = REPLAY.build_request("file-22", binding, quality=True)
        self.assertEqual(quality["input"]["resolution"], "fhd")
        self.assertEqual(quality["input"]["generation_mode"], "quality")

    def test_historical_recipe_drift_or_incomplete_overlay_requires_review(self):
        original = REPLAY.load
        for change in ["digest", "coverage"]:
            def load(name):
                value = copy.deepcopy(original(name))
                if name == "reviewed-prompts.json":
                    if change == "digest":
                        value["historical_sha256"] = "0" * 64
                    else:
                        value["shots"].pop("file-22")
                return value
            with self.subTest(change=change), patch.object(REPLAY, "load", load):
                with self.assertRaises(ValueError):
                    REPLAY.recipes()

    def test_reviewed_catalog_has_new_identity_camera_and_honest_provenance(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "project.json"
            REPLAY.write_project(out)
            new = json.loads(out.read_text())["project"]
            self.assertEqual(new, json.loads((ROOT / "selected-cut/Klaus-selected.storycraft.json").read_text())["project"])
            REPLAY.write_project(out, historical=True)
            old = json.loads(out.read_text())["project"]
        self.assertNotEqual(new["id"], old["id"])
        self.assertFalse(new["assets"] or new["jobs"])
        for draft, selected in zip(new["shots"], old["shots"], strict=True):
            self.assertNotEqual(draft["id"], selected["id"])
            self.assertTrue(draft["camera"])
            self.assertIn("Unrendered", draft["source_status"])
            self.assertEqual(selected["description"], REPLAY.recipes(True)["shots"][selected["unit"]]["input"]["prompt"])

    def test_historical_picture_conform_is_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / "conform.json"
            REPLAY.write_conform(out, REPLAY.load("edit.json"))
            self.assertEqual(json.loads(out.read_text()), REPLAY.load("Klaus-cut.storycraft.json"))

    def test_selected_cut_preserves_complete_approved_dialogue(self):
        approved = {
            "file-5": ["Send for Johan. Stockholm must hold.", "Ask him for ships."],
            "file-9": ["Tell Denmark's captains to make ready. Albrecht has had his warning."],
            "file-14": ["Stockholm needs this grain. Can you get it through?", "I can.", "Then bring me the tally."],
            "file-16": ["You promised Anna her grain. What did you promise us?", "A share!", "Then keep us alive to spend it!"],
            "file-19": ["The deep channel is watched! We take the shoals!", "With Anna's grain?", "I know this water! You promised to deliver. Let me get us there!"],
            "file-22": ["I can give you work. But it's not exactly what you think. You'll be raiding Margaret's ships, under my protection. Are you in?"],
            "file-25": ["Sire. The Swedish garrisons are taking orders from his executors.", "Then send them mine."],
        }
        for key, lines in approved.items():
            self.assertEqual(re.findall(r'"([^"]+)"', REPLAY.recipes()["shots"][key]["input"]["prompt"]), lines)

    def test_canvas_drafts_preserve_spoken_lines_and_resolve_reference_mentions(self):
        pack = json.loads((ROOT / "revisions/prompt-review-v2.json").read_text())
        self.assertEqual(len(pack["canvas_nodes"]), 55)
        self.assertEqual(len(pack["native_shots"]), 7)
        for node in pack["canvas_nodes"]:
            with self.subTest(node=node["alias"]):
                self.assertEqual([r["id"] for r in node["reference_inputs"]], node["input_ids"])
                aliases = {r["alias"] for r in node["reference_inputs"]}
                mentions = set(re.findall(r'@([a-z0-9][a-z0-9_-]*)', node["prompt"] + " " + node.get("camera", "")))
                self.assertLessEqual(mentions, aliases)
                for line in node["spoken_lines"]:
                    self.assertIn('"' + line + '"', node["prompt"])
                self.assertEqual(node["kind"] == "video", "camera" in node)

    def test_pacing_pack_keeps_each_complete_dialogue_line_in_the_action_prompt(self):
        pack = json.loads((ROOT / "revisions/trailer-pacing-v1.json").read_text())
        for shot in pack["shots"]:
            with self.subTest(shot=shot["key"]):
                self.assertTrue(shot["camera"])
                for line in shot["dialogue"]:
                    self.assertIn('"' + line["text"] + '"', shot["motion_prompt"])


if __name__ == "__main__":
    unittest.main()
