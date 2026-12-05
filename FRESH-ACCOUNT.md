# Rebuild On A Fresh Account

This is a prompt-and-workflow rebuild. A fresh generation produces a new visual
take, even with the original authored prompts. The portable project contains no
images, provider bindings or accepted jobs. `fresh-account-roots.json` records
recovered original root prompts and the image inputs they still require; it is
an evidence inventory, not an unattended generation batch.

## Recovered Root Evidence

| Root | Recovered evidence | Fresh-account limit |
| --- | --- | --- |
| Klaus identity | Original People's Captain casting, ensemble, storm-expression and photographic 4K chain; the documented crop reproduces the retained Batch identity bytes | Requires Bocksten garment and Bremen timber photos; current Studio reexecution is unqualified |
| Cog exterior | Original waterline exterior prompt and saved graph; output hash equals the accepted Batch cog reference | Requires the Bremen timber photo; current Studio reexecution is unqualified |
| Heavy beaker | Earlier drinking-scene, object-crop and object-study candidates | Exact clean source used by the later tavern-props generator is unproved |
| Stockholm materials | Earlier reference-assisted Hamburg environment candidates | Exact material upload and its upstream prompt are unproved |
| Wismar materials | Earlier reference-assisted Hamburg-alley candidate | Exact material upload and its upstream prompt are unproved |

No accepted zero-image root was found. The recovered chains used historical
Image Klein models. They preserve every image input and the original reference
syntax; they are not newly qualified Studio 3.1 recipes. Do not execute candidate
beaker/material chains as approved replacements or silently translate/remove
their references. The exact historical BFL-upload-to-local-hash mappings remain
unproved, including for the two locally traced specifications.

Thus a completely empty account still lacks a demonstrated end-to-end rebuild.
Thor's verified same-account library recovery supplies approved downstream
images and bypasses those upstream gaps for the current replica.

## Open And Qualify

Use the Storycraft app's installation instructions. The Thor replica qualified
app commit `fc9fa10d7aee4bda8d7050d5a1868c1d66c37f41`, API Anything 0.6.1 and
MCP SDK 1.32.2. The later UI revision is optional for that run. Install the
credential-free Studio catalog with `npm run studio:catalog` in the app checkout.

Authenticate the intended account in its own approved dedicated browser and
qualify BFL Studio in Settings. The read-only `storycraft --check-bfl` probe must
succeed with configuration and the required models before preparing references.
It checks admission internally; it does not print an account-identity field.
Official BFL is a future provider; the qualified adapter here is Studio.

Authentication is a separate local prerequisite. The standard dedicated-profile
importer needs readable local cookies/keyring. Thor qualified a local CDP import
and the SDK's encrypted `API_ANYTHING_KEY` store after its keyring stayed locked.
That machine's helper and key remain private. A generic reviewed bootstrap for
that locked-keyring case is not yet shipped in the app pin; this document does
not claim a fully unattended fresh installation.

With no owner running for the new replica workspace:

```sh
python3 tools/portable_project.py validate
storycraft --check-project Klaus-Trailer-v2-prompts.storycraft.json
STORYCRAFT_DATA_DIR="$HOME/.local/share/klaus-rebuild" storycraft --import-project "$PWD/Klaus-Trailer-v2-prompts.storycraft.json"
STORYCRAFT_DATA_DIR="$HOME/.local/share/klaus-rebuild" storycraft
```

Use the same data root/socket for the native app and MCP client. Reuse the
owner if already running. Get actual project/scene/shot/node IDs from
`projects.get`, `editorial.json` and `dependencies.json`; a cloned project has
new IDs and must use its returned mapping.

## Resolve Inputs And Build Concepts

There are two supported input routes:

1. On an account with the approved library, recover the exact selected concept
   variants/revisions and anchors. Verify SHA-256, size and dimensions against
   `library-lookup-hints.json` and retained evidence, then import/select/bind
   through the native owner. A matching handle alone is insufficient.
2. On a genuinely empty account, the two recovered historical specifications
   provide a starting point for qualification, with their explicit source-image
   requirements in `fresh-account-roots.json`. Resolve the recorded public
   inputs and retain their attribution/licenses. The three unproved exact roots
   remain blockers; do not omit an input or invent a new face, vessel, object or
   material source to make the graph run.

The unchanged `dependencies.json.external_roots` lists the five original graph
boundaries: Klaus identity, cog exterior, heavy beaker, Stockholm materials and
Wismar materials. Finding their older prompts does not make a dependent prompt
text-only. The new root inventory extends provenance; it does not silently
change the 334 accepted records, creating graphs or selected trailer prompts.

Build only the 27 concepts required by this cut. Review original standalone cast
and Hamburg-layout prompts, then derive the clean face/body/layout variants
listed in the dependency manifest. Follow the recorded upstream order for image
edits. Add ordered References nodes to generators and inspect every frozen
`image 1`/named-reference binding before submission. Select each actual output
as the concept image and bind the intended variant to each shot. New assets
require the same fictional-character/reference-use declaration as Studio.

Build and inspect anchors in editorial order. AU01/AU04/AU10/AU12 become the
explicit relational scene concepts needed downstream. Keep the corrected adult
Falsterbo bed, upper-body Oluf and sack-free trade-prop variants. Old faulty
geometry and excluded scene images must not return as inputs.

## Generate Through The Native Lifecycle

Use the installed `scripts/storycraft-mcp.mjs` or the app's initialized MCP relay.
The CLI also accepts `--socket PATH --call METHOD JSON` for one native command.

| Action | Maintained native method | Retained identity |
| --- | --- | --- |
| Freeze one anchor/concept/video for review | `generation.prepare` | Stable `operation_id`, then `preparation_id` |
| Read its exact inputs and result | `generation.status` | Same `preparation_id` |
| Submit the reviewed request once | `generation.submit` | Same `preparation_id`, `confirm:true` |
| Reconcile uncertain acceptance | `generation.recover` | Existing preparation/receipt; no new POST |
| Serialize a scene's reviewed tasks | `scene.render` | Stable operation, then `render_id` |
| Observe or resume that batch | `scene.status`, `scene.resume` | Same `render_id`; resume requires `confirm:true` |
| Assemble the selected local edit | `timeline.export`, `timeline.status` | Stable operation, then `export_id` |

Use `flux-3-1-image` for image preparation and the portable `flux-3-omni` video
presets for this replica. Check current capabilities, the exact selected image
bytes/bindings and the eight-image budget; AU02 fills all eight slots. An
appearance reference does not pin the first frame. Keep the documented AU01/AU02
cut review rather than claiming the old timed-frame join is reproduced.

Before a whole-collection video batch, generate AGREEMENT/TALLY as reviewed
FLUX stills. Recreate TITLE locally from `editorial.json.title_recipe`, using a
locally resolved font, and import/bind a title **Image** as its `anchor_asset`
with two-second duration. Keep all runtime media under the ignored `media/`
directory or the workspace's assets directory. No title generation is needed.

The relevant `scene.render` fields are:

```json
{
  "operation_id": "YOUR-STABLE-REPLICA-OPERATION",
  "project_id": "YOUR-ACTUAL-PROJECT-ID",
  "collection": "Current trailer",
  "anchors": false,
  "skip_existing": true,
  "stills": ["AGREEMENT-SHOT-ID", "TALLY-SHOT-ID", "TITLE-SHOT-ID"],
  "model": "flux-3-omni",
  "max_shots": 17,
  "confirm": true
}
```

`stills` schedules Image tasks rather than excluding those shots. The already
bound `anchor_asset` plus `skip_existing:true` prevents another image request;
a title bound only as a Video is insufficient. Without those prerequisites,
use individual preparations for the fourteen video shots. Do not send this
example alongside an already active batch. Persist returned IDs and reconcile
status after a timeout; never create replacement operation IDs or repeat a POST
to work around an ambiguous response.

## Conform And Export

Review new motion, dialogue and every cut before applying source ranges. The
accepted target is 17 timeline entries, 4,320 frames / 180 seconds at 24 fps.
`editorial.json` supplies target lengths, still/title rules and historical
pitch-preserving retime filters. Old source-frame numbers and retime ratios are
evidence for the old takes; they need review against the new performances.

The native exporter does not read `editorial.json` or apply its speed/crop
recipes. It exports selected source ranges, normalizes frame rate/geometry and
trims or pads native audio. A raw 17-second AU04 selected for 15 seconds is
truncated, not retimed; the same boundary applies to AU11's 11-to-8.75-second
conform. Render required speed/crop conforms locally first, preserving complete
native speech, then import/select those outputs through Storycraft. A direct
`shots.update` replacing a selected video must clear its old `edit` or supply a
new valid range for that asset.

Use `timeline.export` for `Current trailer`, width 1280, height 704. Its
maintained exporter calls the app's vendored creative-skills frame-span
assembler and keeps native audio. Check `timeline.status`, decode the whole
movie, verify 4,320 frames/24 fps and listen to the complete result.

## Driver Choice

Keep a thin durable caller around the native methods above. The app owns saved
attempts, reference freezing, provider submission/recovery, downloads, serial
batches and assembly. No second provider transport or assembly engine is needed.

The original Prometheus `run-production.mjs` is project-specific evidence: it
contains fixed local paths/IDs, an earlier 16-shot setup and historical correction
phases. It is not a drop-in fresh-account driver for this 17-entry project.
`tools/creative_flux.py` belongs to the separate official-API pipeline and does
not implement the Studio login/Element/reference lifecycle. Neither should
replace Thor's qualified native-MCP caller during its active replica.

## Recorded Source Attributions

No photograph bytes are included. The recorded source pages, authors, input
hashes, crop boxes and material-only roles are in `fresh-account-roots.json`.

| Source | Recorded author | Recorded license |
| --- | --- | --- |
| [Bocksten garments](https://commons.wikimedia.org/wiki/File:The_Bocksten_man_clothing.jpg) | Hallands kulturhistoriska museum | CC BY-SA 4.0 |
| [Bremen cog](https://commons.wikimedia.org/wiki/File:Bremer_Kogge_(Schiff_1380),_Bremerhaven.jpg) | Olga Ernst | CC BY-SA 4.0 |
| [Lubeck harbour](https://commons.wikimedia.org/wiki/File:L%C3%BCbeck_-_panoramio.jpg) | Oleg Dejan | CC BY 3.0 |

Retain these source attributions and license notices when obtaining/using the
photos. The garment crop excludes the face reconstruction; the cog crop is a
construction reference. The modern harbour photo is a materials comparator,
not evidence of medieval geography or permission to substitute an unproved
quay root. Project/programme rights remain separate in `RIGHTS.md`.
