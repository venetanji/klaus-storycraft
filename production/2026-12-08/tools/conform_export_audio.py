"""Keep native encoded picture and conform the reviewed PCM master exactly."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import tempfile
from fractions import Fraction


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("manifest", type=Path)
parser.add_argument("native_export", type=Path)
parser.add_argument("output", type=Path)
args = parser.parse_args()
manifest_path, native = [value.resolve() for value in [args.manifest, args.native_export]]
output = args.output.parent.resolve() / args.output.name
manifest = json.loads(manifest_path.read_text())


def require(condition, message):
    if not condition:
        raise ValueError(message)


require(native.is_file(), "Native export must be a local regular file")
require(not os.path.lexists(output) and output.parent == native.parent,
        "Choose a new output beside the native export; existing files are preserved")
proof_path = output.with_suffix(".audio-conform.json")
require(not os.path.lexists(proof_path), "The existing conform proof is preserved; choose a new output name")
master = Path(manifest["master_path"])
if not master.is_absolute():
    master = manifest_path.parent / master
master = master.resolve()
frames, samples = manifest["runtime_frames"], manifest["runtime_frames"] * 2000
require(isinstance(frames, int) and not isinstance(frames, bool) and frames > 0, "Use a positive integer frame count")
require(manifest["fps"] == 24 and manifest["sample_rate"] == 48000, "This conform is for 24 fps and 48 kHz")


def sha(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def probe(path):
    return json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)]))


def video_hash(path):
    return subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-map", "0:v:0", "-c:v", "copy",
                                    "-f", "hash", "-hash", "sha256", "pipe:1"], text=True).strip()


def check_picture_clock(path, stream):
    packets = json.loads(subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0", "-show_packets",
        "-show_entries", "packet=pts", "-of", "json", str(path)
    ]))["packets"]
    times = sorted(int(packet["pts"]) * Fraction(stream["time_base"]) for packet in packets)
    require(times == [Fraction(frame, 24) for frame in range(frames)],
            "Picture PTS sequence is not the complete uniform 24 fps program")


require(sha(master) == manifest["master_sha256"], "The reviewed master hash changed")
before = probe(native)
video = next(s for s in before["streams"] if s["codec_type"] == "video")
require(int(video["nb_frames"]) == frames and video["r_frame_rate"] == "24/1", "Native picture frame count or rate changed")
require([video["width"], video["height"]] == [manifest["width"], manifest["height"]], "Native picture geometry changed")
check_picture_clock(native, video)
master_audio = next(s for s in probe(master)["streams"] if s["codec_type"] == "audio")
require(master_audio["time_base"] == "1/48000" and master_audio["duration_ts"] == samples, "Master must contain the exact program samples")
require(master_audio["channels"] == 2, "Use the reviewed stereo master")
with tempfile.TemporaryDirectory(prefix=output.stem + "-conform-", dir=output.parent) as scratch:
    temporary = Path(scratch) / "picture-and-master.mp4"
    # Observed FilmCraft 0.21.0 exports leave AAC's last packet untrimmed.
    # Preserve their encoded picture; encode the original PCM master once.
    subprocess.run(["ffmpeg", "-nostdin", "-n", "-v", "error", "-xerror", "-i", str(native), "-i", str(master),
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-af",
                    f"atrim=end_sample={samples},asetpts=N/SR/TB", "-ar", "48000", "-c:a", "aac", "-b:a", "320k",
                    "-t", f"{frames / 24:.9f}", "-video_track_timescale", "24000", "-movie_timescale", "48000",
                    "-movflags", "+faststart", str(temporary)], check=True)
    after = probe(temporary)
    out_video = next(s for s in after["streams"] if s["codec_type"] == "video")
    audio = next(s for s in after["streams"] if s["codec_type"] == "audio")
    require(int(out_video["nb_frames"]) == frames and out_video["start_pts"] == 0, "Conformed picture count/start differs")
    check_picture_clock(temporary, out_video)
    require(audio["time_base"] == "1/48000" and audio["duration_ts"] == samples and audio["start_pts"] == 0,
            "Conformed audio count/start differs")
    require(abs(float(after["format"]["duration"]) - frames / 24) < .000001, "Conformed program duration differs")
    original_video_hash, final_video_hash = video_hash(native), video_hash(temporary)
    require(original_video_hash == final_video_hash, "Encoded video packets changed")
    decoded = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-xerror", "-i", str(temporary), "-map", "0:a:0",
                                "-f", "s16le", "pipe:1"], stdout=subprocess.PIPE)
    count = 0
    while chunk := decoded.stdout.read(1024 * 1024):
        count += len(chunk)
    decoded.stdout.close()
    require(decoded.wait() == 0 and count == samples * 2 * 2, "Decoded audio samples differ from the exact program")
    require(sha(master) == manifest["master_sha256"], "The reviewed master changed during conform")
    proof = {"policy": "Unchanged native encoded picture with original external PCM master encoded once; exact audio end metadata.",
             "native_export": str(native), "native_export_sha256": sha(native),
             "native_audio_duration_samples": next(s for s in before["streams"] if s["codec_type"] == "audio")["duration_ts"],
             "master_sha256": manifest["master_sha256"], "output": str(output), "output_sha256": sha(temporary),
             "frames": frames, "audio_samples_per_channel": samples, "video_packet_hash_before": original_video_hash,
             "video_packet_hash_after": final_video_hash, "picture_reencoded": False,
             "uniform_picture_pts_verified": True, "decoded_audio_samples_verified": True}
    proof_temporary = Path(scratch) / "proof.json"
    with proof_temporary.open("x") as file:
        json.dump(proof, file, indent=2)
        file.write("\n")
    proof_temporary.chmod(0o600)
    # Each publication refuses a concurrently created destination, including symlinks.
    os.link(temporary, output)
    os.link(proof_temporary, proof_path)
    print(json.dumps({"output": str(output), "frames": frames, "samples_per_channel": samples, "picture_reencoded": False}))
