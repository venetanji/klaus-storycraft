# Thor Replica

This document records the earlier v2 production. [Current contest cut and replay instructions](../selected-cut/README.md)

The 5 December 2026 Thor run regenerated fourteen videos with FLUX 3.1 Video
(`flux-3-omni`) and two inserts with FLUX 3.1 Image through BFL Studio/API
Anything. Each intended generation was submitted once. The app's native serial
batch, frozen input validation, receipt/recovery code and timeline exporter
were reused. No replacement generation client or assembly engine was added.

The completed cut is 180 seconds, 4,320 frames at 24 fps, 1280 x 704, with its
new takes' native audio conformed to a 48 kHz master. A local silent title uses
the recorded typography and the exact historical Noto Serif Medium font hash.
Individual videos and the complete master pass full decoding. Motion samples
were inspected for every video; local CPU ASR checked the spoken lines.
Listening, acting and lip-sync approval remain human review steps.

For selection, human sign-off and preparation of the RTL delivery packet, see
[Production handoff](production-handoff.md).

## Source And Reference Reuse

The run starts from Storycraft `fc9fa10d7aee4bda8d7050d5a1868c1d66c37f41` and
this project's `02b23b86dbdee4c538e8a6d55bf75cf1d18c51e2`. The app's scoped
Studio-bootstrap addition documents a reusable login path in
`docs/STUDIO-BOOTSTRAP.md`. Dependency and assembly pins/notices remain unchanged.

All 334 source prompt records, 540 node prompt strings and the seventeen shots'
authored image/video words were preserved. Approved concept variants and
fourteen anchors were recovered directly from the same account's Studio
library and checked against SHA-256 and byte counts, including historical
revisions and per-shot variants. They were imported, selected and explicitly
bound through the native document owner. No Prometheus-to-Thor media transfer
was required; credentials and runtime/account bindings stayed local.

The earlier dependency/continuity limits still apply. A fresh account needs
access to approved references or reviewed regeneration inputs. The five external
roots in `dependencies.json` are not invented by this run. Subsequent
[fresh-account recovery](../FRESH-ACCOUNT.md) records ten verbatim historical
prompts, attributed image inputs and the accepted Klaus/cog chains. Three exact
roots remain unproved, and none is an accepted zero-image starting point.
Studio Omni
retains direct appearance references, while the historical AU02 Max timed-frame
join is not recreated exactly. Fresh takes also change voices and performances.
Official BFL remains a future adapter; this run qualifies Studio/API Anything.

## Repeating The Local Edit And Export

`tools/thor_replica.py` calls Storycraft's existing MCP CLI. It captures local
selected outputs, verifies a reviewed plan's source hashes/frame clock, applies
local trims/retimes/crops, imports derivatives with stable operation IDs, and
uses `timeline.export`. It never submits an image/video generation.
Before any edit it checks all seventeen frozen source slots against the native
asset IDs, paths, kinds, byte counts and hashes, under the workspace assets or
configured media directory. It verifies canonical shot order, scene/collection
membership, authored words and every duration, including the stills and title.
Retime inputs must contain their native audio. A changed source or conflicting
video fallback on an unchanged still fails before document mutation.

After generation and selection, record the source map in ignored media storage:

```sh
python3 tools/thor_replica.py \
  --app /path/to/storycraft --workspace "$STORYCRAFT_DATA_DIR" \
  --capture-sources media/native-sources.json
```

Capture refuses to overwrite a previous map. The map contains local asset IDs
and paths and must remain private/ignored. Capture before applying edits if the
plan is intended for the original generated takes.

Review every new take's timing, complete lines and geometry. Author a plan in
the format of `replica-plans/thor-v2-20261205.json`, with those new source hashes,
half-open frame ranges and crop coordinates. The retained example is evidence
for this particular Thor take set. Its hash checks deliberately refuse another
set of generated pixels; it is not a universal crop/timing recipe.

Dry-check the recorded sources without making document changes:

```sh
python3 tools/thor_replica.py \
  --app /path/to/storycraft --workspace "$STORYCRAFT_DATA_DIR" \
  --media /path/to/ignored/project-media \
  --sources media/native-sources.json \
  --plan replica-plans/your-reviewed-plan.json
```

The app must already allow that media directory through
`STORYCRAFT_PROJECT_MEDIA_DIR`. To apply the reviewed local edits and export:

```sh
python3 tools/thor_replica.py \
  --app /path/to/storycraft --workspace "$STORYCRAFT_DATA_DIR" \
  --media /path/to/ignored/project-media \
  --sources media/native-sources.json \
  --plan replica-plans/your-reviewed-plan.json --apply --export
```

Derived files and replay state stay under the specified media directory. Apply
renders and checks all derivatives before the first native mutation; a new
derivative over the MCP import cap (32 MiB) stops this run before changing the
project. For that case, use Storycraft's native file picker and have the editor
review and apply the conform in a separate, explicit step. Do not replace the
driver's recorded derivative in place or delete replay state.
Reusing the same plan and source snapshot in the same workspace/project/media
scope preserves native operation IDs. Other projects, workspaces and snapshots
have independent derivative/import state. The real Thor run also
replayed this operation without duplicating imported assets, generation jobs or
the completed export. Keep the plan and state together when reconciling an
interrupted local operation.

The integrated driver adds these guards to the original frozen Thor helper.
Existing unscoped `reviewed-edits/<plan-id>/state.json` is deliberately refused;
continue reconciliation of that completed run with the original helper at
project commit `25596fa95810044624665f58b2313718f563fb6a`. Do not delete its state
to make a new import/export run. New runs use scoped state. A repeated operation
reconciles its original result; it does not override later manual take choices.
After intentional editorial changes, review and freeze a new plan/snapshot.

## Decisions In This Take Set

- AU04/AU05 generated a repeated final line. The retained 14.5-second source
  spans exclude the repeat; a small pitch-preserving slowdown yields each
  fifteen-second target while preserving the first complete delivery.
- AU11's complete offer finishes within five seconds in this take. Its
  8.75-second selection retains natural cadence; the old take's retime is not
  mechanically reused.
- The two four-second Margaret beats use reviewed silent reaction/rising
  windows. The final sixteen-second Anna/Klaus take keeps its full performance.
- The new TALLY still is cropped to the hands and notched wood, excluding its
  tabletop sack so the insert fits the adjacent grounded-sack geography.
- Every other selection follows the reviewed final cut's intended length.
  Full native takes, frozen requests, hashes, ASR and derivation receipts remain
  in Thor's ignored workspace for further editing.

The source-map capture, real-media dry check, local application and exact native
export were verified on Thor. The example plan contains text and hashes only.
No images, video, audio, encoded media, browser state, signed URLs or live
provider bindings are added to this repository.
