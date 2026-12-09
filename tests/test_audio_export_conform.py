import array
import hashlib
import json
import math
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock
import wave


ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "production/2026-12-08/tools/conform_export_audio.py"


@unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "FFmpeg and ffprobe required")
class ExportAudioConformTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.frames = 31
        self.samples = self.frames * 2000
        self.master = self.root / "master.wav"
        self.expected = array.array("h")
        for index in range(self.samples):
            self.expected.extend((round(7000 * math.sin(index * 2 * math.pi * 311 / 48000)),
                                  round(5000 * math.sin(index * 2 * math.pi * 733 / 48000))))
        with wave.open(str(self.master), "wb") as audio:
            audio.setnchannels(2)
            audio.setsampwidth(2)
            audio.setframerate(48000)
            audio.writeframes(self.expected.tobytes())
        picture = self.root / "picture.mp4"
        self.run_ffmpeg("-f", "lavfi", "-i", "testsrc2=s=64x64:r=24", "-frames:v", str(self.frames),
                        "-an", "-c:v", "libx264", "-threads", "1", str(picture))
        self.native = self.root / "native-export.mp4"
        self.run_ffmpeg("-i", str(picture), "-i", str(self.master), "-map", "0:v:0", "-map", "1:a:0",
                        "-c:v", "copy", "-af", "apad=pad_len=464", "-c:a", "aac", "-b:a", "320k", str(self.native))
        self.manifest = self.root / "manifest.json"
        self.record = {"master_path": str(self.master), "master_sha256": hashlib.sha256(self.master.read_bytes()).hexdigest(),
                       "runtime_frames": self.frames, "fps": 24, "sample_rate": 48000, "width": 64, "height": 64}
        self.manifest.write_text(json.dumps(self.record))
        self.output = self.root / "conformed.mp4"

    def run_ffmpeg(self, *arguments):
        subprocess.run(["ffmpeg", "-v", "error", *arguments], check=True, capture_output=True)

    def conform(self, optimized=False):
        command = [sys.executable, *(["-O"] if optimized else []), str(TOOL), str(self.manifest), str(self.native), str(self.output)]
        return subprocess.run(command, capture_output=True, text=True)

    def test_non_aac_aligned_program_has_exact_audio_and_unchanged_encoded_picture(self):
        result = self.conform()
        self.assertEqual(result.returncode, 0, result.stderr)
        proof = json.loads(self.output.with_suffix(".audio-conform.json").read_text())
        self.assertGreater(proof["native_audio_duration_samples"], self.samples)
        self.assertEqual(proof["audio_samples_per_channel"], self.samples)
        self.assertEqual(proof["video_packet_hash_before"], proof["video_packet_hash_after"])
        self.assertFalse(proof["picture_reencoded"])
        decoded = array.array("h")
        decoded.frombytes(subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(self.output),
                                                   "-map", "0:a:0", "-f", "s16le", "pipe:1"]))
        self.assertEqual(len(decoded), self.samples * 2)
        dot = sum(a * b for a, b in zip(decoded, self.expected))
        actual_energy = sum(a * a for a in decoded)
        expected_energy = sum(a * a for a in self.expected)
        self.assertGreater(dot / math.sqrt(actual_energy * expected_energy), .99)

    def test_changed_reviewed_master_fails_even_with_python_optimization(self):
        self.record["master_sha256"] = "0" * 64
        self.manifest.write_text(json.dumps(self.record))
        result = self.conform(optimized=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("reviewed master hash changed", result.stderr)
        self.assertFalse(self.output.exists())

    def test_existing_output_is_preserved(self):
        self.output.write_bytes(b"accepted existing output")
        result = self.conform()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(self.output.read_bytes(), b"accepted existing output")

    def test_existing_proof_is_preserved_before_any_media_publication(self):
        proof = self.output.with_suffix(".audio-conform.json")
        proof.write_bytes(b"accepted existing proof")
        result = self.conform()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())
        self.assertEqual(proof.read_bytes(), b"accepted existing proof")

    def test_dangling_output_symlink_does_not_redirect_publication(self):
        target = self.root / "previously-absent.mp4"
        self.output.symlink_to(target.name)
        result = self.conform()
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(self.output.is_symlink())
        self.assertEqual(self.output.readlink(), Path(target.name))
        self.assertFalse(target.exists())
        self.assertFalse(target.with_suffix(".audio-conform.json").exists())

    def test_dangling_proof_symlink_is_preserved(self):
        proof = self.output.with_suffix(".audio-conform.json")
        target = self.root / "previously-absent.json"
        proof.symlink_to(target.name)
        result = self.conform()
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(proof.is_symlink())
        self.assertFalse(target.exists())
        self.assertFalse(self.output.exists())

    def test_concurrently_created_output_is_not_replaced(self):
        real_link = os.link

        def competing_link(source, destination):
            if Path(destination) == self.output:
                self.output.write_bytes(b"concurrent output")
            return real_link(source, destination)

        with mock.patch.object(sys, "argv", [str(TOOL), str(self.manifest), str(self.native), str(self.output)]), \
                mock.patch("os.link", side_effect=competing_link), self.assertRaises(FileExistsError):
            runpy.run_path(str(TOOL), run_name="__main__")
        self.assertEqual(self.output.read_bytes(), b"concurrent output")
        self.assertFalse(self.output.with_suffix(".audio-conform.json").exists())

    def test_concurrently_created_proof_is_not_replaced(self):
        real_link = os.link
        proof = self.output.with_suffix(".audio-conform.json")

        def competing_link(source, destination):
            if Path(destination) == proof:
                proof.write_bytes(b"concurrent proof")
            return real_link(source, destination)

        with mock.patch.object(sys, "argv", [str(TOOL), str(self.manifest), str(self.native), str(self.output)]), \
                mock.patch("os.link", side_effect=competing_link), self.assertRaises(FileExistsError):
            runpy.run_path(str(TOOL), run_name="__main__")
        self.assertEqual(proof.read_bytes(), b"concurrent proof")
        self.assertTrue(self.output.is_file())

    def test_one_shifted_picture_timestamp_is_refused_despite_nominal_frame_rate(self):
        shifted = self.root / "shifted.mp4"
        self.run_ffmpeg("-i", str(self.native), "-map", "0:v:0", "-map", "0:a:0", "-c", "copy",
                        "-bsf:v", r"setts=pts=PTS+if(eq(N\,10)\,1\,0)", "-video_track_timescale", "24000", str(shifted))
        self.native = shifted
        nominal = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=nb_frames,r_frame_rate", "-of", "json", str(shifted)]))["streams"][0]
        self.assertEqual(nominal["nb_frames"], str(self.frames))
        self.assertEqual(nominal["r_frame_rate"], "24/1")
        result = self.conform()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Picture PTS sequence", result.stderr)
        self.assertFalse(self.output.exists())

    def test_wrong_program_clock_fails_before_output(self):
        self.record["runtime_frames"] += 1
        self.manifest.write_text(json.dumps(self.record))
        result = self.conform()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())

    def test_manifest_relative_master_is_resolved_outside_the_callers_directory(self):
        self.record["master_path"] = "master.wav"
        self.manifest.write_text(json.dumps(self.record))
        result = self.conform()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.output.is_file())
