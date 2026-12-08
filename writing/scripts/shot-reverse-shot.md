# Dialogue coverage through Storycraft

Use the [dialogue and Eleven v4 guide](../dialogue-and-performance.md),
[performance cue sheet](dialogue-performance-cues.md) and
[worked Scene 109 plan](s01e01-109-coverage.json). This workflow reuses Storycraft
MCP authoring, Canvas inspection/editing/batches and FilmCraft's edit/mix.
The storyboard skill supplies scene-specific reference composition; drama-video
supplies the dialogue-first cue/shot pattern. Their legacy LTX transport,
continuation controls and negative prompts do not become FLUX controls.

## 1. Finish the exchange, then perform it

Write a complete exchange whose replies answer the previous line. Keep spoken
words, a speaker's playable intention and image action separate. Choose one
performance change per comparison. Do not write a pause after every sentence.

Make a short Text to Dialogue take with `eleven_v4`, selected consistent speaker
voices and timestamps, following the parent guide. Start untagged. Keep the
clean words suitable for subtitles; a speech-only pronunciation variant and
occasional tag get their own take record. Keep each take within 5,000 characters
and 40 turns. Never send scene directions, timecodes or symbolic speaker keys
as speech. Keep narrator takes separate and outside the dialogue interval.

Listen before freezing timing: right speaker, complete last word, natural
response, intelligibility, pronunciation and acting. Save dry dialogue and a
separate effects/ambience bed. One approved performed exchange supplies the
editing reference for all angles; separately generated camera angles are not
an excuse to recast the voices.

## 2. Establish the room and its axis

Use the actual selected character sheets and a reviewed location/prop set to
make one two-person master. For Scene 109, Klaus is left, Anna right, the slate
between them and the closed beer cask beside Klaus. Camera positions stay on
the harbour side of their eyeline. The light has a physical source, not a new
"camera-left" source that flips when the camera turns.

A minimal layout, in arbitrary planning units:

| Element | Position / screen relationship |
| --- | --- |
| Klaus | `(-1, 0)`; looks toward Anna, screen right in his close coverage |
| Anna | `(1, 0)`; looks toward Klaus, screen left in her close coverage |
| Camera A | `(0.7, -2.4)`, on Klaus over Anna's near shoulder |
| Camera B | `(-0.7, -2.4)`, reverse on Anna over Klaus's near shoulder |
| Axis | Line between actors; both cameras stay in `y < 0` |
| Props | Cask stays closed; the slate changes hands only after Anna's last reply |

Derive both angle stills from that master, with both direct sheets and the
required prop attached again. Review the pair together: same people, left/right
eyelines, shoulder position, wardrobe, hands, props, background and light.
An intentional reverse angle is a cut. Capturing the previous shot's last frame
is useful for same-angle continuation, not the default way to create a reverse.

## 3. Cover speakers, listeners and the physical turn

Use a master, A and B angles, a listener reaction and a useful prop insert when
the action needs one. A listener is still doing something: deciding whether to
accept the claim, waiting for a straight answer, checking a mark. Do not add
speech to fill a reaction. A close-up can stay on a listener while the other
actor speaks off camera; the sound remains the same performed exchange.

Every generated video directly carries the exact sheet of **each visible named
actor**, including an over-shoulder foreground actor. Retain real Library IDs,
roles, hashes where available, selected variants and the shared scene reference.
An upstream master alone does not satisfy this requirement. A supplied MP3 is
`audio`; a motion-guide MP4 remains `video`. A name in prose attaches nothing.

For Omni use ordinary image-reference mode for the master/angle image plus the
required sheets and props. The JSON plan's `start_frame:false` is a planning flag, not a provider value.
Keep `start_frame` absent in actual requests when those references are
required. Do not drop a sheet to use a pinned first frame. Eight references is
the current video cap; count actual typed attachments before submission.

## 4. Align shots to the selected performance

Take line boundaries from the **selected audio timestamps**, then review them
by ear. Store retained frame intervals at the edit frame rate and leave picture
and sound handles. Request enough provider duration for each complete line and
handle; a one-second retained reaction can come from a longer request. Request
duration and retained duration are separate fields.

Scene 109's JSON has six complete lines and eight contiguous coverage shots,
with 576 planned frames at 24 fps. Its times are reading estimates and its
`audio.library_asset_id` is null. It is explicitly **not ready to submit**.
Replace the estimates with the approved performance, then freeze a new revision.
Do not label estimated frames as measured alignment or invent an audio asset.

If using voice guidance for generated lip sync, prepare the exact selected
scene or cue slice, inspect the uploaded Library asset's actual kind/bytes/hash,
and attach it directly. If the connected uploader still refuses audio, use the
supported manual Library upload and verify the result; a relabeled MP4 is not
a fix. No audio-guided submission is ready until that binding exists.

## 5. Author and run in Storycraft, in batches

1. Create the episode scene and shot drafts with `scenes.create` and
   `shots.create`, preserving full spoken lines, separate camera, model and
   duration. Keep unbound drafts out of `generation.prepare`.
2. On the episode Canvas, add the exact supplied sheet/location/prop/audio
   cards and the new angle/video nodes with one reviewed edit group. Link nodes
   to actual native concepts/shots. Use `canvas.preview_edits` followed by
   `canvas.apply_edits` with the same operation, revision and proposal hash.
3. Use `canvas.inspect_batch` or `canvas.inspect` once for the group. Verify
   prompt, camera, exact selected IDs, typed roles and every required sheet.
   Reference roles and material choices are not inferred from titles.
4. Quote independent ready nodes with `canvas.quote_batch`, then dispatch one
   confirmed `canvas.run_batch`. Keep stable operation IDs and honor the
   returned status backoff. At most eight jobs per model; account for existing
   jobs. Resolve dependent reference selections before quoting downstream work.
5. Follow the durable batch receipt. Recover uncertain acceptance against exact
   saved evidence; never buy again to find out. Review/select the results in
   bulk with `canvas.select_outputs`. Prior takes remain available.

Do not use `scene.render` to automatically buy every shot while audio, angle
references or dated cast variants are still unreviewed. A saved draft is not
production qualification. The current worked example stages eight native shot
records and a separate angle-study Canvas; no new dialogue video or voice take
has been submitted by this workflow exercise.

## 6. Cut one conversation

FilmCraft owns the final edit and mix. Put the approved dry dialogue on one
continuous track, with crowd/wind/rigging on separate tracks and music separate
again. Cut picture using the retained spans and handles. Short J/L cuts can
bridge the exchange, but do not duplicate a spoken line or cut off its last
word. A breath may bridge a cut; it does not need to restart in every close-up.

Compare the generated on-camera speech with the master before substituting
sound. A good voice recording does not repair an unreviewed lip mismatch.
Storycraft's whole-clip dialogue audition replaces that alternate's complete
embedded soundtrack; use FilmCraft lanes when the original ambience must stay.
Export/check a short stitched conversation before expanding an entire episode.

## Current qualification

This source workflow has no new voice or video quality claim. Its timing and
input checks are offline. The native owner remains
`1bcf90268ccf5b3a600689f5409d0c41cf57e813`; compatible adapter
`e499b06e3590f6543e8daaae347121bc4c8f73d2` supports knowledge-board discovery,
loading and read-only receipt history with 102 passing Node/MCP checks. The newer Voice UI described in
PR14 has not been installed over that owner. Context7 is unavailable here;
the merged guide's official ElevenLabs references and current Studio model
schema provide the documented contracts.
