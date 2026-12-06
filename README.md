# Klaus Storycraft Prompt Project

This is the private, prompt-only portable copy of the completed Klaus v2
trailer. It opens as a valid Storycraft project with 9 scenes, 17 timeline shots,
334 verbatim source prompt records, 540 graph nodes and 455 edges. The cut target
is 180 seconds / 4,320 frames at 24 fps, including two still inserts and a
two-second local title. There are no attached images, movies, audio or jobs.

The canonical movie and original project remain on Prometheus. This handoff
rebuilds the project on Thor; it cannot recreate the exact original pixels,
voices or performances from prompts alone. The QHD pilot and unfinished v3
proposal are outside this repository.

**Already choosing a master?** Thor completed a separate 180-second replica using
the approved Studio library. Start with [Production handoff](docs/production-handoff.md)
for editorial sign-off and preparing the RTL packet. Use the rebuild instructions
below only when a new editable replica is actually needed.

## Contest work in progress

The [December review page](docs/contest-wip.md) collects the current FilmCraft key frames, character sheets and the two submission links.

## Trailer Audition

For the optional faster trailer cut, use the [shot revision and audio audition
runbook](docs/trailer-pacing-audition.md). The accepted v2 project remains unchanged.

## Storyworld And Writing

The [storyworld register](storyworld/README.md) holds shared historical and
visual references. The [episode board](writing/episode-board.md) holds working
story choices separately from the completed v2 trailer.

## RC1 Review

Use the [RC1 review checklist](docs/rc1-review.md) to check the portable archive
and review the merged proposals alongside the matching Storycraft application.

## Install And Open

Install/build the separate private `venetanji/storycraft` application using its
README and retained dependency notices. Python 3.11+ is sufficient for this
repository's offline validator; it needs no packages or network.

From this repository, with the installed app executable on `PATH`:

```sh
python3 tools/portable_project.py validate
storycraft --check-project Klaus-Trailer-v2-prompts.storycraft.json
```

The native check decodes/normalizes/validates the real import schema and exits
before opening SQLite or taking the workspace lock. Expected native output:
`9 scenes, 17 shots, 334 prompts, 0 assets, 0 jobs`.

Use Storycraft's Import Project action in the running native document owner.
For a separate replica workspace, while that replica workspace has no running
owner, the supported CLI import is:

```sh
mkdir -p media/replica-workspace
STORYCRAFT_DATA_DIR="$PWD/media/replica-workspace" storycraft --import-project Klaus-Trailer-v2-prompts.storycraft.json
STORYCRAFT_DATA_DIR="$PWD/media/replica-workspace" storycraft
```

Keep the same data directory for that replica's native owner and MCP client.
Never edit its SQLite behind the app. An existing workspace lock means connect
to its owner, not start a second document process. Import refuses duplicate
project IDs; deterministic fresh IDs avoid collisions with the canonical
project but intentionally identify repeat imports as the same portable project.
Use the app's clone operation with fresh IDs for another independent rebuild.

## Provider And Recovery

Thor owns the dedicated VNC/browser/provider setup. Complete the Discord login
and qualify Thor's own BFL Studio adapter before any replica generation. Do not
copy Prometheus profiles, cookies, sealed sessions, account IDs or services.
The app snapshot uses the qualified Studio adapter through API Anything 0.6.1.
An official BFL provider is a future adapter, not an implemented selectable path
in this snapshot. Obtain current provider capabilities through the app before
preparing any request.

### Optional: BFL Studio MCP in Codex

On the machine where you run Codex, register the BFL Studio preview MCP:

```sh
codex mcp add bfl-studio --url https://bfl-studio.preview.bfl.ai/mcp
codex mcp list
```

Complete sign-in if prompted. Seeing `bfl-studio` in the list confirms the
configuration entry, not successful authentication or access to generation.
This is separate from both a custom ChatGPT plugin and Storycraft's native
Studio adapter; the command does not install either one. Keep authorization
and tokens local. Verify available tools before using them, and do not submit
a generation job just to check the connection.

`library-lookup-hints.json` supplies optional authenticated library search
names/handles and SHA-256, byte counts and dimensions for all 27 required
concepts' available local variants. Confirmed historical library candidates
are distinguished from the selected variant. These hints contain no executable
remote bindings, account IDs or image data; provider availability was not
checked during export.

After login, Thor may recover selected references directly from BFL's library
when accessible. Verify the downloaded bytes against the exact variant's hash
and size/dimensions, import them through Storycraft, then explicitly select and
bind the local image to its concept/shot. Name matches alone are insufficient.
This can preserve the approved casting without sending images over metered
Prometheus-to-Thor SSH. Some latest variants may have local hash facts but no
confirmed matching historical library candidate. Do not claim they are present
in the library until checked. If a provider transcodes a download and its hash
differs, treat it as a distinct candidate requiring review and fresh lineage.

All media is excluded. Any later direct transfer requires measuring the payload
and obtaining Gio's metered-transfer approval. A private Git checkout contains
only these text files; cloning does not fetch hidden LFS/media dependencies.

## Rebuild Dependencies

For an empty provider account, read [FRESH-ACCOUNT.md](FRESH-ACCOUNT.md) and
`fresh-account-roots.json`. The targeted recovery adds ten verbatim historical
prompts and their input/provenance evidence. Accepted Klaus/cog specifications
were recovered, but both are reference-assisted and their current Studio
reexecution remains unqualified. Exact beaker/Stockholm/Wismar roots remain
unproved; historical candidates are not approved replacements. This is not yet
a demonstrated self-contained fresh-account rebuild. The original project,
334 source records and existing dependency/integrity manifests are unchanged.

Read `dependencies.json` before rendering. It describes every concept graph,
each scene and each shot, including empty reference inputs, generator tokens,
bootstrap prompt IDs, source hashes, required variants and scene dependencies.
Only 27 of 100 concept outputs are required by this cut; the rest are preserved
archive graphs and should not enter the current batch.

Five external clean inputs must be supplied when regenerating the preserved
graphs from scratch; the new root evidence distinguishes recovered historical
specifications from still-unproved exact sources:

- Klaus's original identity: both age-14 and age-29 generators require the same
  image 1. Prose descriptions do not recover that individual identity.
- The established cog exterior: the deck generator explicitly needs it as image 1.
- The heavy pewter beaker: the tavern prop sheet requires its existing object image.
- Stockholm's original waterfront material reference, used as image 1 for materials.
- Wismar's original town material reference, used as image 1 for materials.

No accepted zero-image version was found for any root. The Klaus and cog
historical chains have documented public-photo inputs and accepted local output
evidence; exact mapping to the old BFL input uploads is not established. The
other three roots retain their explicit limits in the new inventory.

Recover an approved downstream concept output from the library to bypass its
upstream rebuild, selectively supply the clean source after transfer approval,
or obtain approval for a newly designed identity/vessel/object/material source.
Never execute a positional-image prompt with its image omitted. The quay and
taproom dependency notes in the old production plan are incomplete; the actual
preserved generator text and the new dependency analysis take precedence.

The original standalone four-view Hamburg layout prompt can bootstrap image 1
for the v2 taproom. Albrecht, Oluf and Margaret have original prose-defined cast
sheet prompts: regenerate/review the base sheet, crop a clean face, and attach
it to the unchanged bareheaded/sickroom wardrobe generator. This preserves the
authored casting specification but produces a new visual take. Oluf needs a
clean upper-body variant so shoes do not move onto the corrected adult-size bed.

The practical order is:

1. Recover verified accepted references or resolve the missing clean inputs.
   Build prose-defined cast/location/prop masters and the Hamburg layout.
2. Build the image-dependent graphs with explicit ordered local inputs. In the
   graph, add/select a References node, connect it to the intended Generator,
   and confirm the compiler's ordered image list matches every `image 1` token.
   Review each output before selecting it as the concept image. Reference-use
   consent is cleared in the portable copy; confirm permitted use in Thor's app.
3. Select a sack-free trade-prop crop for AGREEMENT, AU12 and AU13. Build the
   corrected Falsterbo bed and upper-body Oluf, excluding old faulty geometry.
4. Build shot anchors in timeline order using the listed concept images. After
   reviewing AU01/AU04/AU10/AU12, bind those new anchors explicitly to
   `tavern-scene-au01` / `scene-au04` / `scene-au10` / `scene-au12` as needed.
   These relational scene concepts are not standalone scenes to invent from text.
5. Check every frozen preparation: exact prompt, ordered selected images, local
   hashes, confirmed provider bindings and the eight-image budget. Generate the
   fourteen video shots only after the required references are present.
6. Render AGREEMENT/TALLY as FLUX image stills and rebuild the local title.
   Exclude those three entries from a generic video batch. Reapply editorial
   lengths to the new takes and review every cut, complete spoken line and mix.

Use the existing native owner/MCP generation lifecycle: prepare, inspect the
frozen inputs, submit once within authorized scope, and recover/poll the saved
receipt. Never retry an ambiguous generation POST blindly. The historical AU12
moderated requests are not imported. The portable shot description is the final
ordinary trade clarification; do not restore the rejected spill-handling prompt.

## References And Continuity

Current video presets use `flux-3-omni` so required concept appearance images are
kept. Each shot's budget is at most eight images including its scene anchor;
AU02 uses all eight. Historical Full/Max settings are retained separately in
`historical-generation.json` and are not a runnable fallback. The current app
blocks Full/Max requests that would silently omit required concept images.

Omni named images constrain appearance; they do not pin time zero. In the
original AU02 Max take, AU01's actual last retained frame 455 pinned time zero,
with a girl-coverage image at 1.5 seconds and a return frame at 3 seconds. All
those old assets and the continuity binding are removed. The portable preset
enables AU02's own anchor as an appearance reference and preserves its seven
concept links, but it does not reproduce that exact first-frame/timed-keyframe
join. Rebuild a deliberate reaction/answer cut and review it, or first qualify a
mode that supports all required appearance inputs and structured frame timing.
Do not disable the compiler's required-reference guard to imitate old settings.

`source-prompt-dependencies.json` audits all 334 archive records for named,
positional and implicit editing inputs. An old `needs_references` flag is
provenance, not evidence of an attached image or an executable recipe.

## Editorial And Verification

`editorial.json` records the final half-open retained ranges and timeline spans.
The old draft duration fields summed to 182 seconds. AU07A and AU07B each retain
four seconds, AU13 retains sixteen seconds, and the title retains two seconds,
giving the accepted 180-second cut. Portable shot durations use these accepted
lengths; all stale asset-based edits are removed.

AU04's complete 17-second dialogue take was retimed to 15 seconds, and AU11's
11-second offer to 8.75 seconds, using only each take's native audio with
pitch-preserving tempo changes. Historical ratios/filter recipes are included
as text. Frame ranges, crop pixels and retimes belong to the old media; review
the new takes before applying them. TALLY is a hands-only bridge; AGREEMENT
keeps the two-seal packet. The silent title recipe includes text, typography,
colors and positions, but no font or movie binary.

For offline checks and optional real native schema acceptance:

```sh
python3 -m unittest discover -s tests -v
python3 tools/portable_project.py validate --native-checker "$(command -v storycraft)"
STORYCRAFT_CHECKER="$(command -v storycraft)" python3 -m unittest discover -s tests -v
```

The tests reject media/remote/account injection, changed authored words, broken
graph links and incorrect cut lengths. `prompt-integrity.json` covers all 334
complete prompt records, all 540 node prompt strings and both prompt fields of
all 17 shots: 908 integrity entries. `lineage.json` records deterministic ID
mapping and exact hashes of the canonical source and reused production inputs.

An operator with the original private source can reproduce the export without
provider calls:

```sh
python3 tools/portable_project.py export --source "$CANONICAL_PROJECT" --production-dir "$PRODUCTION_RECORDS" --output-dir "$TEXT_EXPORT"
```

The exporter reads production JSON and selected local image headers/hashes;
it writes text only. Keep original private inputs outside the published repo.
Private programme rights and the no-training restriction are in `RIGHTS.md`.
