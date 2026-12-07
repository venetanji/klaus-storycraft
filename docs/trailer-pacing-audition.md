# Klaus trailer: tighter cut audition

Read the [required prompt guide](prompt-authoring.md) first. The pack's
`authoring_revision: 2` replaces checklist-heavy image/motion prose with visible
action and a separate `camera` field. Dialogue and story/edit targets are
retained. Apply the camera field along with the motion prompt; transitions
and timing instructions in this runbook belong to the edit. This remains an
unrendered candidate and does not resume generation.

This document records the earlier v2 production. [Current contest cut and replay instructions](../selected-cut/README.md)

Use [the candidate prompt pack](../revisions/trailer-pacing-v1.json) in a **separate clone** of the reviewed v2 project. It is a prompt pack, not a Storycraft import or an edit decision list. It does not change the accepted 180-second cut, original prompt archive, stored takes, or master. Shot IDs identify the portable baseline; in a clone or the original production workspace match by the AU key in the title, since IDs can differ.

## Apply and compare

1. Duplicate the reviewed timeline and preserve all selected takes in v2. Keep AU01 and AU02's tavern exchange and the short pause before “Make her my queen.” In the audition, use the listed retained durations as targets, not provider duration settings. Keep complete words and actions and trim the tail of the take; don't speed up faces and voices to hit the number.
2. For AU03, AU06 and AU07A, paste each **anchor prompt** into the still generator first. Bind the listed concept handles to their reviewed images, and confirm the frozen prepared request actually includes them. For AU06 use only the corrected bed and upper-body Oluf. Rebind AU07A to Falsterbo and Margaret/Oluf, dropping the old Ystad room and letter references from this shot in the clone. Match its opening to the accepted AU06 end frame; if added as an Omni appearance input, inspect the frame match by eye, not as a guaranteed pin. Keep the eight-image cap and do not omit required references.
3. Paste the **motion prompts** into the matching video shots. Check the selected shot anchor and native concept references before preparing each take. AU09 depends on the approved AU04 scene/anchor; AU11 and AU13 depend on AU10 and AU12 respectively. Compare AU13 to AU12's accepted final pose, not just its opening pose. Reuse those anchors only if poses, props and layout still fit; refresh stale relational references before generating the follower. Preserve the silent AGREEMENT and TALLY inserts and the original local title.
4. Assemble a comparison cut with narration muted first. Use the warm clay clack into a wet hemp slap. Let the deck action establish itself before bringing in adult Klaus's line over arrival coverage, not over the first command or the merchant's next line. If the available arrival picture is too short, use a reviewed establishing cutaway or leave the line out of that comparison; do not pad the rope action or crowd the quay dialogue.
5. Run picture and sound checks with the old cut alongside: deck weight and rope geometry, eye closure and joined hands across the sickroom cut, Margaret still seated after the attendants leave, all speech intelligible at normal speed, no two competing lines on “Bo Jonsson,” and Anna the last speaker. Listen for replies starting on action rather than on a gap. Keep about 0–0.3 s between turns and cut within half a second of the last word where the shot doesn't need a specific physical action; preserve the short silences before the tavern joke and after Oluf closes his eyes. This bedside staging is dramatic reconstruction, not a claim about witnesses or cause of death. The [1384 will](https://tekstnet.dk/books/dipdan/1384/dd_13840416001/) supports the spoken name Bo Jonsson; use Bo Jonsson (Grip) in cast notes.

## Audio audition

Use ElevenLabs `eleven_v4` [Text to Dialogue with timestamps](https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert-with-timestamps) as the first comparison. Start with one small test: the adult Klaus narration as its own dry stem, then AU04's multi-voice exchange as a separate take. Map the prompt pack's speaker roles to approved voice IDs locally, with the same adult Klaus voice for narration and dialogue if an authorized match exists. The pack's `dialogue` entries are literal copy, not directions to speak aloud. Read briskly and conversationally, not ceremonially; use final timing and trims from the returned audio, not estimates. Keep stems and receipts outside Git and ingest only the reviewed media through Storycraft. Do not replace accepted takes.

Keep ambience under dialogue. If a shot already has distinct clean dialogue and room tone, replace only the dialogue. If they are baked together, mute the embedded audio where necessary and rebuild ambience to avoid doubled speech; do not lay new words over visibly mismatched lips. Use aligned new picture takes or an off-camera cutaway. Suno [Speech beta](https://help.suno.com/en/articles/14617089) can be auditioned manually, but this handoff assumes no public Suno Speech API. Nothing in the prompt pack reads credentials, submits a job, or renders audio.
