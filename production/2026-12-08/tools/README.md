# Exact audio end after native picture export

The production's FilmCraft 0.21.0 H.264 exports kept the final AAC block beyond
the picture end for non-block-aligned durations. A six-second test contained
288,768 decoded samples per channel instead of 288,000. Five- and seven-second
tests had the same type of padding. The 120-second trailers were already aligned
to complete AAC blocks and needed no correction.

`conform_export_audio.py` keeps the native encoded picture and encodes the
reviewed external PCM master once with exact program-end metadata. This is a
post-export step for the current 24 fps, stereo 48 kHz workflow. It complements
the native edit and shared frame-span assembler; it does not reconstruct the
picture or rerun generation. The shared assembler always encodes picture, so
it cannot preserve the native export's encoded video payload for this step.

Provision the reviewed stereo WAV and a manifest with these fields:

```json
{
  "master_path": "review-mix.wav",
  "master_sha256": "FULL_REVIEWED_WAV_SHA256",
  "runtime_frames": 15603,
  "fps": 24,
  "sample_rate": 48000,
  "width": 1920,
  "height": 1080
}
```

Relative master paths resolve against the manifest directory. Keep the original
native export and choose a new MP4 filename beside it:

```sh
python production/2026-12-08/tools/conform_export_audio.py manifest.json native-export.mp4 final.mp4
ffmpeg -v error -xerror -i final.mp4 -f null -
python -m unittest discover -s tests -p test_audio_export_conform.py -v
```

The tool verifies the master hash, dimensions and complete uniform picture PTS
sequence, then checks unchanged encoded-video payload and exact decoded stereo
audio samples. The separate full-decode command checks the encoded picture too.
The sibling `.audio-conform.json` records input, master and output hashes and
the clock checks. A successful process exit and matching `output_sha256`
identify that completion; sibling file existence alone does not.

Media and proof publish through separate no-replacement hard links on the same
local filesystem. Existing files and dangling symlinks are preserved. A late
proof-name collision or interruption can leave verified media without a matching
proof, and returns failure. Preserve that state and choose a new reviewed
revision after inspection. Filesystems must support hard links.

The manifest master remains authoritative in this pass. After changing the
FilmCraft mix, render and review its new PCM master and update the manifest's
path/hash before using this step; the old R7 master does not represent a new mix.
Dry dialogue, ambience and Foley remain separate editable sources in the native
project.
