# Cask contact studies

Scene 116 of the D03 screenplay has a cask jam, a reinforced retry and a
final chock check. These actor-free studies isolate the later uphill crossing
and stop for `E01-S116-X22C`. The three tests live on a study Canvas separate
from the 107-shot Episode project. [Pinned screenplay](../../../writing/scripts/s01e01.fountain)

## CPU guide

The retained R2 Blender source uses the Lund and cog guides' primitive
geometry, material, camera and CPU Cycles methods. Its constant-radius cask
rolls over three planks toward the chock. Rotation follows path arc length
divided by the 0.438 m radius. The three boards dip together by up to 4 mm as a
prescribed translation. The ramp-to-hold transition has an approximately
8 mm height discontinuity. [Guide source](cask_guide.py)

The straight hauling line runs from the visible end-face center toward a
fixed forward anchor at `(2.1, -0.42, 1.7)` and shortens as the cask moves
uphill. The visible anchor is unsupported by modeled geometry. A separate
static cylinder represents the mooring line. The guide omits rope wrapping,
fastening, tension dynamics, collision, hull motion and fluid simulation.
The partial hold and crew-free layout are schematic.

Run from `production/2026-12-08/cask-contact/` with Blender 5.2.3 and
FFmpeg. Cycles uses four CPU threads, four samples and denoising.

```sh
blender --background --factory-startup --threads 4 --python cask_guide.py > render.log 2>&1
ffmpeg -y -v error -threads 4 -framerate 12 -i frames/frame-%04d.png -c:v libx264 -threads 4 -pix_fmt yuv420p -crf 18 -movflags +faststart cask-contact.mp4
```

The script saves the scene at frame 1 and writes a frame-25 still and 60 PNG
frames. The retained silent H.264 guide decodes at 640 x 360, 12 fps and
5 seconds. Its original bytes, the still and the Blender scene are identified
by SHA-256 in the study record. Generated media stays outside Git.
[Artifact hashes and settings](study-r3.json)

## FLUX comparison

All three R3 studies requested 8 seconds, UHD, 16:9, Quality and sound on in
FLUX 3.1 Omni reference mode. The action and camera are shared. A uses the
layout and fork-mark images. B adds the silent 5-second roll-and-stop video
guide and a direction naming its role. C adds the separate 8-second MP3 and
a sound direction. The MP3 derives from the Episode ambience and Foley
stems. Final audio uses external masters. [Frozen prompts, ordered inputs and receipts](study-r3.json)

The three receipts are ready. Canvas revision 5 selects those takes for study
playback. Production selection and full-original motion review are pending.
Seeds were hidden, each variant has one sample, and the 5-second guide and
8-second output clocks differ. Audio-to-motion alignment is unverified. The
comparison can inform review of the uphill roll, rope continuity and the
stop, with original downloads, dimensions and frame-by-frame contact still
pending. The campaign has zero finished movies out of four planned.
[Comparison playback and review state](study-r3.json)
