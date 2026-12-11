# The earlier contest cut

This guide covers the original 1080p contest edit. It does not describe the later UHD trailer treatments or Episode 1; see the [latest review cuts and delivery record](../docs/contest-wip.md#latest-review-cuts) for those.

The FilmCraft project is the editorial master for this trailer. Its selected work area runs 3,091 frames at 24 fps (2:08.79), at 1920 × 1080 with stereo 48 kHz sound. Johan’s original quay performance, the Visby cutaway, the character cards and the burning parchment are all in the project.

## Open the cut

| To inspect | Open |
| --- | --- |
| 21 reviewed shot drafts, with separate camera direction | [Storycraft shot catalog](Klaus-selected.storycraft.json) |
| The order and length of the visible picture, including cards, cutaways and gaps | [Storycraft picture conform](Klaus-cut.storycraft.json) |
| The exact edit, framing, transitions, track levels, dialogue and music | [FilmCraft project](Klaus.fcproj) |
| Source in/out frames and named tracks | [Edit map](edit.json) |
| New prompt drafts for regeneration | [Reviewed prompts](reviewed-prompts.json) |
| Exact historical model, prompt, reference role and settings behind each selected take | [Historical generation recipes](generation.json) |

The two checked-in Storycraft projects open as text-only documents. For playback, reviewers can use the accompanying selected-media ZIP (41 editorial source files and 33 reference inputs). Extract its `media/` and `inputs/` directories beside `Klaus.fcproj`. The ZIP is supplied by review link. The public repository contains the workflow and manifests.

From the `selected-cut` directory, with Python 3.11 or newer:

```sh
python3 replay.py verify .
python3 replay.py storycraft /tmp/Klaus-picture.json --media . --conform
python3 replay.py storycraft /tmp/Klaus-takes.json --media .
```

Open `Klaus.fcproj` in FilmCraft for the finished mix. In Storycraft choose **Settings → Import project JSON** and select the generated picture or take project. Keep the unpacked media in place after import. The conform follows the uppermost enabled picture clip at each cut and preserves its source trim. Dissolves, animated transforms, compositing and the multitrack mix play in FilmCraft. [Storycraft installation](https://github.com/venetanji/storycraft)

## Refresh after a FilmCraft edit

Save the FilmCraft project or use **Save a Copy** to capture the open cut. Run the following from this directory, substituting the path to that snapshot. Each refresh can go into a new review folder.

```sh
python3 sync.py /path/to/saved.fcproj /tmp/klaus-next --copy-media
python3 replay.py storycraft /tmp/klaus-next/Klaus-picture-linked.json \
  --edit /tmp/klaus-next/edit.json --media /tmp/klaus-next --conform
```

For the linked command also place the existing `inputs/` folder in the new review folder for verification. The refresh reads the active sequence and zero-based work area. It preserves the FilmCraft layers and mixer, identifies source media by SHA-256 and rebuilds the shot catalog and picture sequence. Newly used media receive content-based IDs and appear in the conform. Add the actual Studio receipt and its named inputs to `generation.json` before including a new take in generation replay. A retimed or reversed picture clip requires a separate conform review. A revision with a changed picture map gets a new Storycraft project ID; existing imports are snapshots.

After changing the historical recipe catalog, review the corresponding entries
in `reviewed-prompts.json` and update its historical source digest. Reviewed
exports reject a stale digest or incomplete shot coverage. The historical
picture conform remains available independently.

## Regenerate a take at higher quality

First read the [mandatory authoring guide](../docs/prompt-authoring.md). The
default request/catalog export now uses the reviewed, unrendered prompts and
separate camera directions. Selected footage and the picture conform still
have their historical provenance. To inspect the exact old prompt instead,
add `--historical` to `request` or the non-conform `storycraft` command.

### Generate Through Storycraft

The checked-in take catalog lists the selected shots; it does not yet attach
their reference inputs. `storycraft_recreate.py` builds a separate generation
project with all 21 shots, 33 typed input assets and 28 named-reference edges.
First-frame-only recipes use the native shot anchor field. It defaults to the reviewed prompt/camera overlay, preserving
reference aliases/order/kinds and saved generation controls;
it carries no selected historical outputs or jobs.

Current integrated Storycraft is `b0420f81a7282bb638d22a9b6d007c99fa499ba7`.
Use a reviewed build supporting typed Omni scene guides and saved
`generation.studio_options`. In a fresh native data directory, with the
selected-media bundle extracted:

```sh
python3 storycraft_recreate.py /tmp/Klaus-regenerate.storycraft.json \
  --media /path/to/selected-media --workspace /path/to/new-storycraft-data
STORYCRAFT_DATA_DIR=/path/to/new-storycraft-data storycraft \
  --import-project /tmp/Klaus-regenerate.storycraft.json
STORYCRAFT_DATA_DIR=/path/to/new-storycraft-data storycraft
```

Use `--historical` only for explicit historical-prompt reproduction. Mixing
reviewed catalog text with historical recipe text fails before materialization.
Changed prompts/camera receive a new project identity.

The builder verifies every reference's bytes and SHA-256 before copying into
the native workspace. It needs only `inputs/`, not all 41 editorial sources.
Without `--media`/`--workspace`, it writes an inspectable template whose missing
files cannot pass native preparation. It never submits a provider request.
Recipes omitting a resolution become explicit HD, and a single keyframe is
represented as a one-item array. Those are declared normalizations, rather
than a claim of identical request bytes or deterministic rendered results.

Use native `generation.prepare`/`generation.status` to review each shot, then
`generation.submit` with confirmation. The external Studio MCP agent reads
`generation.mcp_pending`, verifies exact Library bytes, and calls
`generation.mcp_bind` with the complete local ID/hash/remote ID set. Send only
the returned provider call, preserving its operation ID; record receipts and
import outputs through the native lifecycle. Missing references block the
shot. Audio remains actual `type:"audio"`, and video `type:"video"`.
Do not substitute prompt mentions or a first frame for required appearance
references. Keep the resulting new takes in Storycraft; conform chosen takes
back into FilmCraft, which remains the master for titles, transitions and mix.

Thor qualification on 7 December restored 32 of the 33 exact inputs and used
the compiled native owner to prepare, queue locally and bind 20 shots to
byte-verified Library sources. Every bound input matched its recipe after the
two normalizations above. A real owner restart and replay retained identical
operation IDs and calls. No provider generation was submitted by this check.
The remaining `file-9` Margaret shot correctly blocked before preparation on
missing `inputs/input-13.png` (26,368,130 bytes); recover that exact file from
the selected-media bundle before claiming a complete 21-shot recreation.

### Direct MCP Inspection

The following offline helper defaults to reviewed prose; `--historical` restores the old prompt. It constructs a standalone request. It is useful
for inspection, but bypasses Storycraft's preparation/receipt lifecycle; use
the native route above for the recreation workflow.

1. Use the external agent’s authenticated BFL Studio MCP. Check `list_models` for the current model and input contract.
2. Read the recipe for the desired source ID. Bind each `local:input-NN` to the matching verified file under `inputs/`. Upload through Studio MCP or reuse an exact Library match. Keep named reference types (including MP3 dialogue and video), order, and start-frame roles intact. Save a local bindings JSON such as `{"input-01":"asset:<Studio UUID>"}` with the IDs the connection returned.
3. Prepare a request. This command prints the arguments locally:

```sh
python3 replay.py request file-22 bindings.json --quality > johan-request.json
```

4. Treat this printed request as an offline inspection aid. Bind the exact selected character sheets and required scene/prop/audio references in Storycraft, then review its frozen provider call and use its generation/receipt lifecycle. The inherited recipes do not all contain the currently mandatory direct sheets; the text-only catalog is not a complete production graph. The quality preset requests FHD and, for Omni, quality mode. Preserve the actual submitted operation ID for recovery. A new generation is a new take.
5. Import the chosen take in FilmCraft. For a picture-only change, unlink picture and sound first, keep the intended audio and check the source trim, frame fill and sync. Refresh the handoff after saving the cut.

The original request shapes were checked against the Studio MCP model schemas.
The reviewed prose is an unrendered authoring revision, not a demonstrated
quality improvement. Models, durations, settings and inherited reference arrays
are unchanged by the overlay. The historical FilmCraft conform keeps the
original prompts. Paid comparison remains a separate production step.
[Application MCP contract](https://github.com/venetanji/storycraft/blob/main/docs/STUDIO-MCP.md)
