# Prompt review, 7 December 2026

The user rejected prompts written as operational checklists. Current authoring
now describes visible action, concise camera direction and relevant sound.
Brief reference-role instructions and complete approved dialogue remain.
Read the [mandatory guide](prompt-authoring.md) before authoring more shots.
This is a source/draft correction; generation remains paused.

## Coverage

| Current authoring | Change |
| --- | --- |
| 21 selected-cut regeneration recipes | Reviewed prompt overlay is now the default request/catalog source; camera exported separately |
| 10 pacing-pack shots, including three new anchors | Shorter image/action prose, camera separated; dialogue and editorial targets preserved |
| 55 owned Canvas nodes | 47 video drafts and eight still drafts rewritten and saved through Canvas MCP |
| Seven native fog-approach shots | Anchor/action/camera fields updated through Storycraft MCP |

The checked-in [review pack](../revisions/prompt-review-v2.json) records current
Canvas/native authoring, source prompt fingerprints and exact inherited input
IDs, aliases, kinds and selected assets. Its fingerprints use SHA-256 over
UTF-8 Python `json.dumps(value, sort_keys=True, ensure_ascii=False)`; protected
Canvas fields exclude only prompt/camera. Private full before/after snapshots
and mutation receipts stay on Thor. The two older private lunch-lab prompt
builders were retired, with their exact source archived by hash, so rerunning
them cannot overwrite frozen request files with obsolete prose.

The original 334 source prompt records, 908 protected prompt fields,
`generation.json`, historical picture conform and accepted provider receipts
are unchanged. The earlier camera snapshot is explicitly historical; its
current drafts are in v2. Text-only reviewed catalogs have new project/shot
identities. Linked old footage remains identified as historically generated.
Inherited recipes still require production reference review: this cleanup does
not invent missing direct sheets or migrate a historical model.

## Live draft readback

| Owned Canvas | Saved revision | Rewritten nodes |
| --- | --- | --- |
| THOR Opening Lab | 3 | 8 |
| THOR Boat Physics Lab | 3 | 8 |
| THOR Voice Lab | 4 | 14 |
| THOR 3D Guide Lab | 5 | 18 |
| Klaus Canvas copy, Thor audition nodes only | 34 | 7 |

All 55 full-node readbacks match the reviewed prompts/camera. Every other node
field is identical to its pre-edit snapshot, including ordered inputs,
selections, settings, duration and layout. Each board has an unconnected text
note distinguishing new drafts from v1 takes. The original Klaus Canvas was
not edited. Native project `8afe5e35-e72c-4012-84c9-208878fb070d` matches its
pre-edit snapshot except the seven intended authored-field changes: assets,
nodes, edges, selected variants, settings and jobs are unchanged. No generation
or queue-resume call was made.

## Source verification

Klaus base: `82419709f5bc2333bda82e25a9d45b92cb6d8363`.
Storycraft base: `5a9e03d902090cdaa03f5ddaf5e54406a414c03f`.
Canonical creative-skills guide: `fc7b55667c74d0844373dd5d08d8b0337e1d97a1`.
Context7 is unavailable in this session; the existing official-source guide
and accepted connected schemas provide the reference contract.

Klaus validation:

```sh
STORYCRAFT_CHECKER=/path/to/isolated/storycraft python3 -m unittest discover -s tests
storycraft --check-project selected-cut/Klaus-selected.storycraft.json
python3 tools/portable_project.py validate
```

Thirty tests pass, with one optional original-production-file evidence check
skipped. The native checker accepts 21 shots/21 prompts, zero assets/jobs. The
portable validator confirms the original 334 source records, 908 protected
prompt fields and 4,320-frame historical timeline. New tests cover default
reviewed requests, exact historical prompt replay, unchanged typed inputs,
camera, complete dialogue, overlay drift rejection and the historical conform.
All ten pacing shots retain their non-prompt metadata and complete dialogue.

Storycraft validation: 356 Rust tests, 46 Node tests and the native build pass.
The changed Rust file passes rustfmt. Strict repository-wide formatting fails
on 16 files in the untouched base; strict Clippy produces the same 11 diagnostics
outside this patch on base and candidate. These upstream issues were retained
as separate findings. The compiler fix keeps concept descriptions and prior
generator prompts in snapshots, while explicit Prompt/Style/References stages
still reach the provider. Its two new regressions fail against the old compiler.

No app installation/restart was performed. The installed compiler will acquire
that source change only after its PR is integrated and deployed. These checks
establish authoring/data integrity, not improved acting, boat physics or lip
sync; those require later watched/listened comparisons after the user resumes
generation.
