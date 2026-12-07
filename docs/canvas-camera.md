# Canvas camera directions and FLUX 3.1

Current reviewed drafts are in
[prompt-review-v2.json](../revisions/prompt-review-v2.json), following the
[required prompt guide](prompt-authoring.md). The v1 snapshot below records
the earlier saved authoring; it is historical provenance, not the current
prompt source. Existing takes keep their actual submitted prompts. The prompt
review changes authored drafts only and leaves generation paused.

The 7 December 2026 upstream baseline is
`7a91add421f2fe5542bd7765cc432c6ef3023396`. The new audition is recorded in
[canvas-camera-v1.json](../revisions/canvas-camera-v1.json). It keeps short
action/dialogue prompts and separate camera directions, with exact selected
character-sheet and scene/audio inputs. This is an authoring revision, not an
import file or a record of completed generation.

## Saved camera tests

The audition copy is `d653dc7a-a29a-439a-ac35-833004cdfc9a`, saved revision 12.
The original is `11ae97d1-70eb-464d-b4ac-6ecef54c8f37`; its current readback was
revision 51. Existing takes and the selected-cut recipe remain intact.

| Test | Direct character sheets | Additional input | Camera | Request duration |
| --- | --- | --- | --- | --- |
| Hinrik shares bread | Hinrik, Cord, Klaus | Bread-deck scene image | Eye-level medium three-shot; slow lateral drift, all three faces and passing bread visible | 8 s |
| Gese's crew share | Gese, Klaus | Gese-deck image and genuine dialogue MP3 | Tight shot/reverse-shot; move gently with deck and hold each speaking face | 12 s |
| Anna's grain commission | Anna, Klaus | Grain-table scene image | Intimate eye-level medium two-shot; restrained push, ledger between them | 14 s |

All three use FLUX 3.1 Video (`flux-3-omni`), reference mode, UHD, Quality and
sound. The JSON records the exact node and Library IDs, prompts, camera text,
ordered inputs and settings. No generation was submitted for these tests.
The Gese dialogue input is an actual audio asset, 9.048 seconds; review timing
and voice fidelity against the result before accepting a take. Keep narration
outside character dialogue intervals.

## Production rules

- Attach each visible named character's exact selected character sheet directly
  to the video. An earlier scene image conditioned on that sheet is insufficient.
- Review the frozen inputs and exact sheet IDs/hashes through Storycraft before
  generation. A matching title or a bare textual `@name` does not bind media.
- Put action, dialogue and sound in the prompt. Put framing, angle and movement
  in `camera`, limited to 500 characters. A camera mention must resolve to a
  connected input just like a prompt mention.
- A scene image alongside character sheets is an ordinary reference. Do not
  silently turn it into a start frame and drop the sheets.
- Preserve old takes and their original provider/model provenance when changing
  settings for the next generation.

[Storycraft camera PR #9](https://github.com/venetanji/storycraft/pull/9), source
`7d7b80ed47388ab5696fe0d9e860b0d22e15c94f`, saves the field in shots and exposes it in Video settings,
Storyboard details and the request-only regeneration drawer, and exports it as
the Studio Canvas card's separate `camera` field. Native video generation
freezes it separately and adds a labelled `Camera:` paragraph to the effective
prompt. Omni's connected input schema has no standalone camera parameter;
there is no promise of a physically exact trajectory.

## FLUX 3.1 migration

The latest original Canvas readback has 24 video-generation nodes, all using
`flux-3-omni`. Its frame-mode nodes each have one image input. The audition
copy also has only FLUX 3.1 video generators after migrating **Albrecht receives
the letter** from `flux-3-video`, retaining its one start image, selection,
prompt and other settings. The three new tests use reference mode.

Use either named-reference mode or one explicit start image. Preserve direct
character sheets; if both cannot be accepted together, keep reference mode.
Legacy end frames, multiple timed frames and video continuation need individual
review because Omni exposes no equivalent controls. Do not convert such nodes
by deleting inputs. The supplied **Burning parchment - motion reference** is
source media, has no generation model and is intentionally unchanged.

These facts come from authenticated Studio MCP `list_models`, Canvas reads and
validated/saved edits. Context7 was absent from the available tools, so the
connected provider schemas are the API evidence. Camera obedience, speech
timing and identity fidelity remain unverified until rendered media is reviewed.
