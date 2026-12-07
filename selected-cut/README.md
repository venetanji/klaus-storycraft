# The contest cut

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
