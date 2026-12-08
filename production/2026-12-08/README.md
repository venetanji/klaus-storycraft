# Three trailer treatments and Episode 1

Production development against Klaus knowledge-base commit
`2b469e760a889dd10678b453ee235ed17035c7bc` and the complete D03 screenplay,
`writing/scripts/s01e01.fountain` (SHA-256
`be0e3c25c4492097ac9af491aaaae2800598a9a3fc89cd6309c1e1c96038902f`).

The recipes in this directory describe reviewed drafts and their dependencies.
They are not completed movies or a ready-to-submit generation batch. Required
reference hashes and selections remain explicit dependencies until verified.
Local media, voice-account bindings, credentials and signed download links are
excluded from this source repository.

## Editorial directions

- **The Price of a Promise:** Anna's delivery, the hands' share and Johan's offer
  make the cost of Klaus's promises concrete.
- **The Two Ledgers:** Albrecht cannot produce the keys. Buyers and the garrison
  make competing claims against a marked grain sack and a public tally.
- **Hold Fast:** Maren's command, a held rescue and the crew's work make loyalty
  visible before Johan's short answer.

Each trailer plans 2,880 frames at 24 fps. Complete dialogue and third-person
narration occupy separate sample intervals. The early legitimate salt delivery
precedes Johan's offer; the Danish prize contains herring and cloth; winter
Stockholm relief is a separate voyage. Lund precedes Asle in the political
montage. The later sea encounter ends unresolved.

Episode 1 follows all 216 D03 turns once, with its marked beer lot, unbooked
berth, smaller workable bargain and independently costed labor. The 107 picture
request windows total 690 seconds. This is not retained screen time. The forty
minutes in the older treatment is an untimed planning target. Final duration
follows the performed exchanges, selected picture and necessary physical action.
The source-order plan preserves the bread and stool reversal, the extra hand's
payment at the tally, and the final unanswered letters and quill.

## Production owner and review

Use Storycraft's maintained MCP interface for concepts, selected variants,
typed references, camera fields, Canvas edits, paid operations and receipts.
FilmCraft and the existing shared assembly code handle the final edit and mix.
Read [the authoring guide](../../docs/prompt-authoring.md),
[boat references](../../docs/boat-references.md) and
[dialogue coverage](../../writing/scripts/shot-reverse-shot.md) first.

Each visible named actor directly carries the exact selected character sheet.
Verify the Library ID, full local SHA-256, media role and selected variant in
the frozen request. A scene anchor, a name in prose or a previous render does
not replace the sheet. Keep an explicit first frame absent when direct
references are required. Real MP3 guides use the audio role; 3D MP4 guides use
video. Count all typed inputs against the current model's limit.

Keep each submission identity and frozen input before the paid call. Inspect
existing run evidence after an uncertain reply. Never purchase again to discover
whether a prior call succeeded. Group independent work through Storycraft's
bounded batch tools and honor their next-check deadline.

The sound treatments use one consistent narrator, retained cast seats, separate
dry dialogue, narration, Foley and score stems. FLUX sound is scratch. Timing,
decode and loudness checks establish technical facts; listening, performance,
contact timing and lip sync still require review against the selected picture.

## CPU ship guide

`guides/cog_guide.py` adapts the retained Thor Lunch Lab primitive ship builder.
It creates a nominal 28 m by 8 m hull, 2.4 m freeboard, raised stern, twenty
anonymous human-scale proxies and a full square sail. The wave phase travels
from stern to bow; pitch follows the sampled water heights at those endpoints.

```sh
blender --background --factory-startup --threads 4 --python guides/cog_guide.py
python guides/test_wave.py
blender --background guides/cog-guide.blend --threads 4 --python guides/render_animation.py
```

The scripts use Blender Cycles on CPU. They produce procedural guides for FLUX,
with a boxy hull, fixed crew, a fixed sail and no computed wake. They do not
solve buoyancy, cloth, rigging tension or crew contact. Keep their provenance
distinct from final FLUX imagery. The prior guide and its original scene remain
unchanged. Generated guide media and scene files stay outside Git.

## Software qualification

Storycraft's published `0.0.1-rc3` tag remains at
`6b3fd79461a9f70f83269206b5720932962b0cee`. Later reviewed production fixes are
on main, including batch writer ordering, Library upload/inspection/download,
sanitized failure diagnostics and preservation of blank prompts on shots with
anchors disabled. Pin the exact tested application and adapter revisions when
reproducing a production run; a source fetch does not update a running owner.

Current access must permit downloading the selected originals before exact
hash verification, native import, picture review and final assembly. Complete
Studio's normal consent flow when it reports missing `media:download` scope.
Retain existing accounts, profiles, sessions and services.
