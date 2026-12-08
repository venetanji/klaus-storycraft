# Editable dialogue and effects handoff

This isolated proof builds a 9.416667-second audio guide from dry dialogue,
quay ambience and a cask contact. It exercises the maintained SoundCraft and
FilmCraft stdio MCPs; it does not generate or claim a finished picture. The
guide lasts 226 frames at 24 fps (452,000 samples at 48 kHz). The full dry
dialogue occupies samples `[12000, 434400)`, leaving 12,000 samples of lead and
17,600 samples of tail. The complete 422,400-sample performance stays intact.

## Reproduction

Supply a private JSON config based on
[`mcp-audio-config.example.json`](mcp-audio-config.example.json), replacing
paths with the local SDK, binaries, source project, source media, and a new
output directory. The example carries the verified source hashes and timings
for the current `crew-a` audition. It contains no account identifiers or
credentials.

Run from the repository root:

```sh
node tools/mcp_audio_handoff.mjs /path/to/private-config.json
```

The runner checks every source, source-project and tool hash before starting
either MCP editor. A read-only FilmCraft CLI preflight checks the source
timeline's
settings, empty video tracks, sample-aligned end and relation to the guide
clock before SoundCraft starts. It validates plain, unique staging filenames
and uses exclusive copies, so traversal and collisions fail before any MCP
starts. It starts a new SoundCraft session, retains the editable source ranges, gains and
linear fades, bounces a stereo PCM24 master and aligned stems, then saves and
reopens the session. It verifies decoded sample counts, 24-bit format, the
dialogue's lead/tail silence and that the master equals the aligned stems
within two PCM24 least-significant bits.

FilmCraft receives a private copy of the empty-video two-audio-track template
named `source-baseline.fcproj`, distinct from the revision's Save As output
even when the original project already has that output filename.
Before taking its baseline snapshot, the runner extends the existing ambience
from the exact native duration ticks to the 452,000-sample guide clock, then
checks exact ticks, frame rate, sample rate and every empty video track. It
derives the displayed frame count with ceiling only after duration is exact.
It imports the master on a new muted A3, verifies the prior picture tracks and A1
and A2 snapshot are identical, saves a new project and reopens it through a
second native MCP process. The original source project is hash-checked before
and after the run. Output media and MCP transcripts stay in the configured
output directory, outside Git.

Effect source ranges are expressed in SoundCraft's 48 kHz session samples after
its import/resample step. The water and cask originals are 44.1 kHz MP3; saved
session readback confirmed the requested offsets and lengths in the 48 kHz edit
clock.

An additional native run started from a 287,000-sample baseline that FilmCraft
reported as 144 frames. The runner extended from that exact sample end by
165,000 samples, then froze the 452,000-sample/226-frame baseline before A3.
Separate preflight runs rejected a traversal filename and duplicate staging
names before creating output directories or launching either MCP.
An independent native run also used an original project with the exact Save As
filename. Its original and staged baseline hashes stayed unchanged, the separate
A3 project reopened at 226 frames, and the master and three stems each retained
452,000 samples with a one-LSB maximum sum error.

## Verified run

The completed local run retained all three editable SoundCraft tracks. The
dialogue starts at sample 12,000 and ends at 434,400; both effects use the
cue-ledger timings: Quay water source `[38400, 490400)`, guide `[0, 452000)`,
gain `-6.7 dB`, fades 2,400/4,800 samples; Gangway cask source `[0, 336000)`,
guide `[0, 336000)`, gain `-11.2 dB`, fades 2,400/4,800 samples. The master
SHA-256 is `850d1d5942f833fadd6a77d0a8a44639d68f46a41d464cddc7396177ac5917cc`.
The master and each of the three aligned stems decoded as stereo 48 kHz PCM24
with 452,000 samples per channel; master-to-stem sum error peaked at one PCM24
least-significant bit. FilmCraft reopened with 226 frames, an empty video track, the two
conformed baseline audio tracks and the muted A3 master. Its A1/A2 and video
state matched the pre-insert baseline exactly. The original blank project hash
was unchanged.

The dialogue source hash is
`5eade9057ebd90506b650c3bc5fb70514bf1ee603f337613b058103f79e11820`; the
ambience source hash is
`a63f73017cf819c512e1680d55db8babd2496b65f88409808b220eec779cb696`; the
cask source hash is
`f3deee312c45573bd2993a6e7a956b01b0b001955b707d465d6890a68f72ab8f`.
These are the selected local audition bytes, not claims about other takes.

## Reuse, pins and limits

This implementation reuses the already tested `0.21.0` SoundCraft/FilmCraft
MCP call contracts and session/edit workflow from the private pilot at
`planning/soundcraft-mcp-sol/pilot.mjs`; it keeps the same source project
template. The portable runner replaces that pilot's fixed X22B/144-frame
assumptions with an external config and derives the guide and FilmCraft clock
from integer samples. SoundCraft is pinned to source
`8e700934fd37f74377b21d8625329ac517012e54` and binary SHA-256
`09be99a170378a04e9adea5204fb97188f99c81a65ff71288466653a096e1e68`.
FilmCraft is pinned to source
`1d72183dba1a424c16404741982472f98e294253` and binary SHA-256
`4dbedbae3d5261066aa87c503b02c7d52a0cb5898014cb38ad11b2f659a5ddb9`.
Both are version `0.21.0`; the MCP client uses the installed SDK `1.32.2`.
The official release sources and their MIT/Apache license and NOTICE files
remain with the installed tools. No upstream binaries, SDK code or license
files are copied into this repository.

Context7 documentation lookup was unavailable in this session. The command
contracts were checked against the installed CLIs' `--help`, MCP tool lists
and command descriptions, and the pinned upstream source documentation linked
from the existing pilot record.

This audio-only proof does not invoke Storycraft, upload a Library asset, or
claim acceptance against picture. The cue placements remain provisional and
require listening and picture review before production use. The saved session,
PCM renders and detailed receipts are deliberately retained only in the
configured private output directory.
