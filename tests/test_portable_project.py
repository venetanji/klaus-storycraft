import copy
import importlib.util
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("portable_project", ROOT / "tools/portable_project.py")
PORTABLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(PORTABLE)


class PortableProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for file in ROOT.glob("*.json"):
            shutil.copy2(file, self.root / file.name)

    def tearDown(self):
        self.temp.cleanup()

    def change_project(self, callback):
        path = self.root / PORTABLE.PROJECT_FILE
        document = PORTABLE.read(path)
        callback(document["project"])
        PORTABLE.save(path, document)

    def test_deliverable_validates_all_prompt_digests_and_exact_180s_cut(self):
        result = PORTABLE.validate(self.root)
        self.assertEqual(result["prompt_integrity_fields"], 908)
        self.assertEqual(result["source_prompt_records"], 334)
        self.assertEqual(result["timeline_frames"], 4320)

    def test_rejects_media_and_remote_binding_injection(self):
        original = PORTABLE.read(self.root / PORTABLE.PROJECT_FILE)
        mutations = [
            lambda p: p["assets"].append({"path": "hidden.png"}),
            lambda p: p["nodes"][0].update(asset="stale-image"),
            lambda p: p["nodes"][0].update(bfl_library=[{"element_id": "foreign"}]),
            lambda p: p["shots"][0].update(continuity={"image_asset_id": "stale"}),
            lambda p: p["shots"][0].update(edit={"asset_id": "stale"}),
            lambda p: p["nodes"][0].update(image_data="data:image/png;base64,AAAA"),
            lambda p: p["nodes"][0].update(extra="A" * 1024),
            lambda p: p["nodes"][0].update(extra="https://example.invalid/image.png"),
            lambda p: p["nodes"][0].update(extra=["data:image/png;base64,AAAA"]),
            lambda p: p["nodes"][0].update(cookie="private"),
        ]
        for mutate in mutations:
            with self.subTest(mutation=mutate):
                document = copy.deepcopy(original)
                mutate(document["project"])
                PORTABLE.save(self.root / PORTABLE.PROJECT_FILE, document)
                with self.assertRaises(AssertionError):
                    PORTABLE.validate(self.root)

    def test_rejects_embedded_media_in_manifest_and_binary_files(self):
        path = self.root / "library-lookup-hints.json"
        document = PORTABLE.read(path)
        document["image"] = "data:image/png;base64,AAAA"
        PORTABLE.save(path, document)
        with self.assertRaises(AssertionError):
            PORTABLE.validate(self.root)
        shutil.copy2(ROOT / path.name, path)
        (self.root / "workspace.sqlite").write_bytes(b"SQLite format 3\x00")
        with self.assertRaises(AssertionError):
            PORTABLE.validate(self.root)

    def test_first_minute_edit_is_validated_as_json_instead_of_allowing_arbitrary_media(self):
        path = self.root / "revisions/first-minute-uhd-v1.fcproj"
        path.parent.mkdir()
        source = ROOT / "revisions/first-minute-uhd-v1.fcproj"
        shutil.copy2(source, path)
        PORTABLE.validate(self.root)
        path.write_text('{"format":"filmcraft.project","image":"data:image/png;base64,AAAA"}')
        with self.assertRaises(AssertionError):
            PORTABLE.validate(self.root)

    def test_rejects_changed_authored_prompt(self):
        self.change_project(lambda p: p["prompts"][0].update(text="Changed words."))
        with self.assertRaisesRegex(AssertionError, "prompt integrity"):
            PORTABLE.validate(self.root)

    def test_rejects_dangling_graph_and_wrong_duration(self):
        original = PORTABLE.read(self.root / PORTABLE.PROJECT_FILE)
        self.change_project(lambda p: p["edges"][0].__setitem__(0, "missing"))
        with self.assertRaises(AssertionError):
            PORTABLE.validate(self.root)
        PORTABLE.save(self.root / PORTABLE.PROJECT_FILE, original)
        self.change_project(lambda p: p["shots"][6].update(duration=6))
        with self.assertRaises(AssertionError):
            PORTABLE.validate(self.root)

    def test_reference_dependencies_expose_blockers_and_historical_geometry(self):
        deps = PORTABLE.read(self.root / "dependencies.json")
        required = {r["handle"]: r for r in deps["concepts"] if r["required_by_shots"]}
        self.assertEqual(len(required), 27)
        self.assertEqual(len(deps["external_roots"]), 5)
        for handle in ["klaus-age-14", "klaus-age-29", "cog-deck-1391", "tavern-work-props", "stockholm-quay-1391", "wismar-quay-1391"]:
            self.assertFalse(required[handle]["regeneration"]["standalone_generator_ready"])
            self.assertTrue(required[handle]["regeneration"]["depends_on"][0].startswith("external:"))
        shots = {s["key"]: s for s in deps["shots"]}
        self.assertEqual(shots["AU02"]["omni_max_appearance_images"], 8)
        self.assertFalse(shots["AU02"]["named_anchor_is_pinned_first_frame"])
        self.assertNotIn("scene-au10", shots["AU12"]["concept_handles"])
        self.assertIn("scene-au12", shots["AU13"]["concept_handles"])

    @unittest.skipUnless(os.environ.get("STORYCRAFT_CHECKER"), "Set STORYCRAFT_CHECKER to the native executable")
    def test_native_import_schema_accepts_export_and_rejects_broken_scene(self):
        checker = os.environ["STORYCRAFT_CHECKER"]
        valid = subprocess.run([checker, "--check-project", str(self.root / PORTABLE.PROJECT_FILE)], capture_output=True, text=True)
        self.assertEqual(valid.returncode, 0, valid.stderr)
        self.assertIn("334 prompts, 0 assets, 0 jobs", valid.stdout)
        self.change_project(lambda p: p["shots"][0].update(scene="missing-scene"))
        invalid = subprocess.run([checker, "--check-project", str(self.root / PORTABLE.PROJECT_FILE)], capture_output=True, text=True)
        self.assertNotEqual(invalid.returncode, 0)
        self.assertIn("unknown scene", invalid.stderr)


if __name__ == "__main__":
    unittest.main()
