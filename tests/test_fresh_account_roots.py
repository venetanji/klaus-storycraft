"""Offline checks for recovered evidence; optional original-source comparison."""

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "fresh-account-roots.json"
SPEC = importlib.util.spec_from_file_location("portable_root_scan", ROOT / "tools/portable_project.py")
PORTABLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PORTABLE)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def pointer(document, path):
    for part in path.strip("/").split("/"):
        key = part.replace("~1", "/").replace("~0", "~")
        document = document[int(key)] if isinstance(document, list) else document[key]
    return document


class FreshAccountRootTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_five_roots_keep_input_and_confidence_boundaries(self):
        data = self.data
        self.assertEqual(data["format"], "klaus-fresh-account-root-evidence")
        roots = {root["id"]: root for root in data["roots"]}
        expected = set(json.loads((ROOT / "dependencies.json").read_text())["external_roots"])
        self.assertEqual(set(roots), expected)
        self.assertFalse(data["media_included"])
        self.assertFalse(data["new_generation_authorized"])
        self.assertEqual(data["summary"]["accepted_zero_image_roots"], [])
        self.assertTrue(all(not root["zero_image_readiness"] for root in roots.values()))
        self.assertTrue(all(not prompt["zero_image_ready"] for prompt in data["prompts"]))
        for prompt in data["prompts"]:
            self.assertTrue(prompt["image_inputs_in_order"])
            self.assertEqual(sha(prompt["text"].encode()), prompt["text_sha256"])
            self.assertIn("Image Klein", prompt["historical_model"])
            self.assertFalse(prompt["current_Studio_reexecution_qualified"])
        for key in ["external:heavy-pewter-beaker", "external:stockholm-waterfront-materials", "external:wismar-town-materials"]:
            self.assertFalse(roots[key]["accepted_root_prompt_available"])
            self.assertIn("candidate", " ".join(roots[key].keys()))
        for root in roots.values():
            self.assertEqual(root["downstream_use"]["input_images_count"], 1)
            self.assertIn("unproved", root["downstream_use"]["upload_to_local_hash_mapping"])

    def test_media_absence_attribution_and_original_project_preservation(self):
        PORTABLE.scan_text(self.data)
        for row in self.data["source_catalog"]:
            path = Path(row["path"])
            self.assertFalse(path.is_absolute())
            self.assertNotIn("..", path.parts)
            self.assertEqual(len(row["sha256"]), 64)
        self.assertEqual(len(self.data["public_inputs"]), 3)
        for photo in self.data["public_inputs"]:
            self.assertTrue(photo["author"])
            self.assertTrue(photo["license_id"].startswith("CC BY"))
            self.assertEqual(set(photo["source_page"]), {"host", "page_path"})
            self.assertEqual(len(photo["original"]["sha256"]), 64)
        for filename, expected in self.data["immutable_portable_inputs_sha256"].items():
            self.assertEqual(sha((ROOT / filename).read_bytes()), expected, filename)
        project = json.loads((ROOT / PORTABLE.PROJECT_FILE).read_text())["project"]
        self.assertEqual(len(project["prompts"]), 334)
        self.assertEqual(sum(shot["duration"] for shot in project["shots"]), 180)
        crop = next(row for row in self.data["local_derivations"] if row["id"] == "derived:klaus-batch-identity")
        self.assertEqual(crop["crop_half_open"], [800, 0, 3000, 2160])
        self.assertEqual(crop["in_memory_reproduction"]["sha256"], self.data["known_outputs"]["klaus-batch-identity"]["sha256"])

    @unittest.skipUnless(os.environ.get("KLAUS_PRODUCTION_ROOT"), "Set KLAUS_PRODUCTION_ROOT for original-source evidence checks")
    def test_recovered_words_and_receipts_match_original_local_sources(self):
        source_root = Path(os.environ["KLAUS_PRODUCTION_ROOT"]).resolve()
        for row in self.data["source_catalog"]:
            source = source_root / row["path"]
            self.assertTrue(source.resolve().is_relative_to(source_root))
            self.assertEqual(source.stat().st_size, row["bytes"], row["path"])
            self.assertEqual(sha(source.read_bytes()), row["sha256"], row["path"])
        for prompt in self.data["prompts"]:
            ref = prompt["verbatim_source"]
            original = json.loads((source_root / ref["source"]).read_text())
            self.assertEqual(pointer(original, ref["json_pointer"]), prompt["text"], prompt["id"])
            if "actual_saved_graph_prompt" in prompt:
                ref = prompt["actual_saved_graph_prompt"]
                graph = json.loads((source_root / ref["source"]).read_text())
                self.assertEqual(pointer(graph, ref["json_pointer"]), prompt["text"], prompt["id"])
        for root in self.data["roots"]:
            ref = root["downstream_use"]
            receipt = json.loads((source_root / ref["completed_provider_readback_source"]).read_text())
            self.assertEqual(receipt["state"], "ready")
            self.assertEqual(len(pointer(receipt, ref["input_array_json_pointer"])), 1)


if __name__ == "__main__":
    unittest.main()
