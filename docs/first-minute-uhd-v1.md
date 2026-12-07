# First-minute UHD audition

Gio requested a longer, more dramatic opening, occupied boats, the highest Studio video resolution, and a first-minute preview. Storycraft owns generation/reference binding; FilmCraft remains the editorial master.

The source revision is [first-minute-uhd-v1.json](../revisions/first-minute-uhd-v1.json). The [receipt ledger](../revisions/first-minute-uhd-v1-receipts.json) identifies actual submitted jobs for recovery. It is historical state, not a queue to resubmit. Media, local workspace state, signed URLs and credentials stay on Thor.

## Opening

Build a fresh 4K scene anchor from the exact cog, coaster, Klaus, Cord and Hinrik inputs, showing working sailors on both decks. The opening animation is first-frame-only, with cast/ship conditioning retained in the anchor provenance. Request 20 seconds in UHD/Quality to provide editorial handles; retain approximately 14 seconds. Extend the original opening by ten seconds in a separate FilmCraft copy and review the first 1,440 frames at 24 fps.

The new frame explicitly fixes the empty merchant-deck problem. A thrown grappling hook catches the other rail, its rope pulls taut, and the crews brace as the two distinct hulls draw together. This is a new take, not a deterministic upscale of the favorite.

## Remaining first-minute shots

Keep the selected source prompts/reference setups, requesting UHD and Omni Quality. The Albrecht keys shot remains on its selected keyframe model, whose schema has no Quality selector. Actual returned geometry must be checked before describing the result as native 4K.

Margaret receives an explicitly new council anchor from her exact selected queen sheet. The missing historical `input-13.png` is not guessed, falsely relinked or claimed recovered. The other selected input hashes and named media roles remain unchanged.

## Native lifecycle

Use the reviewed Storycraft build at `6a40bf87ff6dc232dd7b16807cf077939bcb8abe`. Each new request must pass native preparation, confirmation and exact reference binding; the Studio operation ID equals its native preparation UUID. Submit the returned call once, record its acceptance/output IDs, and import verified local output through the owner. Ambiguous acceptance requires recovery, not another generation purchase.

All twelve jobs are now complete: two anchors and ten videos. Every output passed the native import path, and the owner readback confirms twelve completed jobs. Imported file hashes were independently reread. The receipt ledger contains the exact frozen provider calls, operation/request/output identities, imported hashes, byte counts and measured geometry. It describes existing purchases; it must never be dispatched as a fresh batch.

All ten videos returned 3840 x 2176 at 24 fps. The 3840 x 2160 FilmCraft sequence center-crops eight rows from the top and bottom without upscaling. Both new image anchors returned 5456 x 3072; Studio's image `4k` option does not mean exactly 3840 pixels wide.

## Narration and title cards

Gio authorized replacing the inconsistent original narrator and recreating the missing PNGs. All four narration lines were generated in one ElevenLabs `eleven_v4` dialogue request, using Raymond Verne (`HWDDFlsSVOpTSkiLijPq`) for every input. All returned voice segments confirm that same voice ID. One master was normalized to -16 LUFS, then segmented into stereo 48 kHz PCM24 WAVs with 12 ms edge fades. The lines remain:

- "A king without a crown."
- "A queen without a son."
- "And a sailor caught between them."
- "For now, just a drinker."

The actual cuts last 2.08, 1.80, 2.36 and 2.08 seconds. The provider's last punctuation alignment extends 80 ms past the decoded master; the last spoken character ends before 8.08 seconds and the master ends at 8.32 seconds. The recorded cut uses the actual available samples.

Five new 3840 x 2160 PNGs use restrained gold Cinzel lettering over a cool dark radial field: FIVE YEARS EARLIER, A KING / ALBRECHT, A QUEEN / MARGARET, KLAUS / STORTEBEKER (with the original umlaut), and A DRINKER. These are new editorial cards, not recovered originals. Font provenance and the retained SIL Open Font License are recorded in the [finishing specification](../revisions/first-minute-uhd-v1-finishing.json).

The offline [card renderer](../selected-cut/title_cards.py) reproduced all five accepted PNGs byte for byte with Pillow 13.0.0 and NumPy 2.5.4. Download `ofl/cinzel/Cinzel[wght].ttf` and its adjacent `OFL.txt` from `google/fonts` commit `4662aa00aa3cbe69de11428b65ead922c2ab9683`; verify the font SHA-256 in the specification. Render into a fresh directory:

```sh
python selected-cut/title_cards.py \
  revisions/first-minute-uhd-v1-finishing.json \
  /path/to/Cinzel.ttf /path/to/new-cards
```

The specification also preserves the exact narrator request, master and cut hashes, sample boundaries, music selection and mixer levels. Recreating cards is offline; generating another narrator master would be a new paid request and is unnecessary when the accepted local master is available.

## Editable cut and export

The portable [FilmCraft project](../revisions/first-minute-uhd-v1.fcproj) and [EDL](../revisions/first-minute-uhd-v1-edit.json) preserve the real FilmCraft transitions, clip effects, track routing and mix. They reuse `selected-cut/sync.py` for packaging. Place media next to the project at the exact relative paths listed in the EDL, verifying every hash and byte count. Media stays on Thor and in the authorized Library; it is not committed to this source repository.

The opening is extended by 240 frames. Small compensating trims give the regenerated king/keys exchanges enough time to finish while retaining the first-minute structure. ASR word times were used to set source ranges: keys [146, 234), captives [57, 164), and Margaret [38, 233), all at 24 fps. The flashback card loses 15 frames and the drinker card loses 12. Margaret's picture and sound now end together. One obsolete extra two-second ambience clip is excluded because the new captured-king take already contains scene sound. The original selected cut remains the source master.

Music reuses **Then Carry Theirs TAKE A**, Suno song `0dc93fc9-75e3-49fb-8ab6-26b766b75a1e`. The original FilmCraft music bus stays at -13 dB, practical-scene bus at -3 dB, and master at -1.8 dB. The new narrator remains independently editable.

Export uses the official portable `storytold/filmcraft` v0.21.0 CLI, with the release archive SHA-256 recorded in the finishing specification. It uses a task-private data directory and CPU rendering:

```sh
filmcraft-cli --data-dir /path/to/private-filmcraft-state \
  --project revisions/first-minute-uhd-v1.fcproj \
  export /path/to/Klaus-First-Minute-UHD-v1.mp4 \
  --preset 'High Quality 2160p 4K' --start 0 --end 60 \
  --gpu-rendering off
```

Do not accept offline-media placeholders. The actual export completed with 1,440 frames, an empty `offlineMedia` list and no warnings. The [verification record](../revisions/first-minute-uhd-v1-verification.json) contains the final movie hash, size, native-job readback, source hashes and probe/decode results. The picture is exactly 60 seconds; the MP4 container reports 60.01 seconds because of its AAC tail. Stereo audio is 48 kHz, measured at -18.46 LUFS integrated with -3.24 dBTP. The H.264/AAC movie is 452,385,589 bytes (about 431 MiB), and a full software decode passes.

The source suite passes 25 tests, including native import-schema checks; one historical root-recovery check is skipped because its original evidence root is not configured. All twenty packaged media files pass hash/byte checks. Sampled frames show occupied decks, the recreated cards and correct crop; dialogue timing is supported by ASR. Direct listening and a frame-by-frame lip-sync/physics review remain viewer checks, not established results. Context7 was unavailable in this session; exporter behavior was checked against official FilmCraft release/source material and its live CLI.
