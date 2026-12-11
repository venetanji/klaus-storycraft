# Required prompt authoring guide

[7 December audit, live readback and verification](prompt-review-20261207.md)
records the exact coverage and limits of the cleanup.

Read this before every new prompt batch, including prompt-building scripts.
Then read the [maintained FLUX 3 model-specific guide](https://github.com/venetanji/creative-skills/blob/fc7b55667c74d0844373dd5d08d8b0337e1d97a1/comfyui/references/flux3-prompt-guide.md).
That guide, pinned at `fc7b55667c74d0844373dd5d08d8b0337e1d97a1`, distinguishes
image edits, video action and the different reference contracts. Check the
connected Studio model schema for the actual surface being used. The legacy
Flux2/LTX guide is not the default for FLUX 3.1.

For boat scenes, also read [boat references and motion](boat-references.md).
Exterior and deck inputs must agree on ship scale, crew and sail state; the
prompt alone cannot correct a conflicting small-boat or gathered-sail image.

## Write what the audience will see and hear

Start with the subject doing something concrete. Give a short clip one main
action or exchange, with enough time for its complete spoken lines. Describe
space, light and the physical response that matter to that action. Add detail
after a reviewed result exposes a specific problem; there is no fixed word cap.

For example, a fog-approach draft can read:

> Aboard @cog in pale fog, @hinrik folds canvas over his axe. @cord's hand
> trembles around a concealed blade; Hinrik steadies his wrist. @klaus watches
> the distant ship. Water laps against oak beneath their silent wait. No music.

Camera field:

> Close on their hands, then rack focus to Hinrik and Cord. Gentle deck movement.

Avoid bolting on a checklist such as "ensure correct physics, preserve every
identity, keep all hands readable, do not float, follow all references exactly,
make it realistic, no random motion." Put test criteria in review notes. For a
physics trial, describe the motion itself: "A low swell lifts the bow, passes
beneath the hull and raises the stern; the sailors bend their knees with it."
Change one important variable at a time when comparing versions. A new prompt
is an untested draft until its result has been watched and heard.

## Compose the scene anchor on thirds

For a new scene anchor, describe where the frame places the faces, horizon
and visually important props. Use the rule of thirds as the starting layout.
Put the primary eyes near an upper-third intersection and leave room for the
eyeline or movement. In a two-shot, place the faces near opposite vertical
thirds and give a shared prop a readable position between them. Place a
landscape horizon on the upper or lower third according to whether the land,
sea or sky carries the shot.

Review the selected still at the actual video aspect ratio. Check face and
prop visibility, headroom, eyeline and screen direction before wiring it to
the video. A captured continuation frame records the existing shot's final
composition. Keep its exact provenance when using it as a reference.

## References carry identity; prose assigns roles

For new character references, use one person in one view. Additional angles
are separate images, not extra figures on the same reference. The pilot is
Maren (`person.maren`), distinct from Anna the merchant; two casting options
are alternatives for the same person. Historical media handles are retained
for lookup, not used as current character names.

Keep the actual story year and necessary period location/prop inputs while
shortening a prompt. A modern place name and a character portrait do not
establish a fourteenth-century shop. Show hand-worked casks, wooden vessels,
pottery, timber and period clothing through reviewed references. Separate
photographic finish from scene content: a vintage-film style should not
introduce modern fittings, contemporary clothing or fluorescent practicals.

Attach the exact selected character sheets for every named visible character,
alongside the necessary ship, scene, prop and audio inputs. Inspect actual IDs,
media kinds, roles and selected variants in Storycraft's frozen call. Record original
hashes when available; missing download access must not stop authorized
generation when the exact selected Library references are verifiable. Mark
local full-byte verification pending and keep the bounded queue working. Do not
replace these with extra descriptive prose or remove them to shorten a prompt.
An @alias only identifies a reference already attached to that request.

Brief edit/role instructions are valid: "Use image 1 for ship composition;
Klaus is the man from image 2." These are different from operational instructions
to an agent. Do not ban words such as "use", "keep" or "no" mechanically.
For images, reference positions follow the real ordered input array. Use the
maintained alias converter; a blind replacement can turn "the oak @cog" into
the meaningless "the oak image 6".

Choose reference mode or first-frame mode deliberately. A scene image can
establish the deck while direct sheets establish the people. A pinned first
frame is a different promise; preserve the provider's incompatibility guard
instead of dropping required references. A rough 3D clip is a motion/composition
reference, not proof of a calibrated camera or physical control.

## Camera, dialogue and sound

Keep framing and one main camera move in the dedicated camera field. Avoid
repeating them in the action prompt. Standalone request export may append one
`Camera:` paragraph when the provider has no separate field.

Identify the speaker and quote the complete approved line. A dialogue guide
gets a short role instruction such as "Dialogue voices and timing from
@dialogue"; it remains a genuine `type: audio` attachment. Preserve raised
storm performances, distinct actors and room for replies. Specify off-screen
narration explicitly and schedule it outside character speech. Brief "no music"
or "no speech" directions can be useful; long exclusion lists are not a default.
Reference acceptance alone proves neither voice fidelity nor lip sync.

For the [Trailer A native dialogue audition pack](../production/2026-12-08/TRAILER-A-NATIVE-DIALOGUE.md), enable native sound, put complete spoken lines in the video prompt, and attach **no audio reference**. That exception applies to the new audition drafts only; it does not rewrite historical takes or their receipts.

For external sound-guide work, follow the [sound-guide and editable-mix workflow](audio-workflow.md). Before
each guide-based video generation, mix the external dialogue and intended scene effects,
put the real audio guide in that scene's Canvas, connect it directly to the
video node and reference its actual audio alias in the effective prompt.
Speech-free shots require their ambience/Foley guide too. Keep dry layers and cue timings, review
contact and lip timing against selected picture, and mute unselected FLUX sound
in the final export. A flattened guide is not the only surviving master.

For conversational auditions, preserve the original dialogue and cast as a
baseline. Try alternate wording in a separate draft: let each response react
to the previous line, give the characters immediate wants, and leave shared
knowledge implied where the scene remains clear. Contractions, incomplete
sentences and pauses should fit the character and action, not follow a quota.
Generate the exchange with both speakers in context where supported. Compare
writing and delivery separately with the same voice seats. Do not replace
approved screenplay lines, old guides or receipts with an unreviewed audition.

## Current drafts and historical takes

`selected-cut/reviewed-prompts.json` supplies all 21 current regeneration drafts.
`replay.py storycraft` exports those by default with separate camera fields and
new project/shot identities. The checked-in shot catalog follows that default.
`replay.py request` is an offline inspection/export helper; production submission
still goes through Storycraft's reference review and generation records.

The inherited historical recipes do not necessarily contain every required
direct sheet. Bind and verify those sheets in Storycraft before making new
production shots; the text-only catalog is not a ready-to-submit reference graph.
This prose cleanup does not migrate models or invent missing Library bindings.

`generation.json` and `Klaus-cut.storycraft.json` retain the actual selected-take
provenance. Use `--historical` for the original prompt catalog/request. Even when
old footage is linked to a reviewed draft for comparison, it was generated with
the historical prompt. Frozen provider calls, receipts, original 334 prompt
records and their 908 integrity fields remain unchanged.

`revisions/prompt-review-v2.json` records the reviewed authoring for Thor's owned
Canvas labs and native fog-approach project, with before/after prompt hashes.
Old Canvas takes and saved submissions retain v1 provenance. Editing a draft
does not submit a job. The experiment queue remains paused.
