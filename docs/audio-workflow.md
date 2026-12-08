# Sound guides, picture review and the editable final mix

Storycraft owns the shot, its exact references and generation receipt. FilmCraft
owns the accepted picture edit. Keep dialogue, narration, ambience, individual
Foley and music editable through that edit; a flattened guide is a generation
input, not the only surviving sound source.

Read this alongside [prompt authoring](prompt-authoring.md) and the
[production sound edits](../production/2026-12-08/README.md). The workflow below
defines production practice. It does not claim that Studio guarantees lip sync
or that Storycraft already implements an automatic Foley editor or mixer.

## Before video generation

Generate the approved actor performances with ElevenLabs. Preserve each dry
performance, voice/model provenance, complete words, pauses and cue timings.
Keep the narrator consistent and place narration outside character speech.
Prepare external location beds and the important action sounds too. Every new
video shot needs its mixed audio guide as an actual card in that scene's
Canvas, connected directly to the video and named by its real audio alias in
the effective prompt. This is mandatory for speech-free shots as well as
dialogue. Record whether the guide contains an effects bed or explicit
intentional silence. A missing guide, disconnected card, unbound audio asset,
or alias in prose without its actual attachment leaves the shot incomplete.

Make a per-shot guide from those sources. Include the complete exchange and
enough lead and tail for the action. Keep dialogue intelligible above wind,
water and rigging. Omit score from the guide by default, so it cannot become
unwanted on-scene music. Keep narration out of on-camera dialogue guides unless
that specific off-screen performance is an intended conditioning input.

This extends the existing voice-reference path: mix the intended Foley and
ambience with the voice guide, then attach that result through the same Canvas
audio mechanism. An establishing shot follows the same path with no voice
layer. Keep the underlying sources and mix recipe; do not create an independent
SFX submission pipeline or rely on the video model to fill missing sound.

Upload the actual audio file and attach the exact selected Library asset with
the audio role. Check both the media kind and the frozen input role. Preserve
the guide's source-to-shot offset and the actual
decoded duration. MP3 is an exchange copy; use the lossless WAV and its sample
clock for the edit. Do not rename or relabel a video as an audio asset. Verify
the frozen request also includes every required direct character sheet and the
correct scene, ship and prop references. Observe the current model's combined
reference limit.

Prompts describe audible action concisely: for example, a loaded rope creaks
while Maren projects her complete line over the sea. A short instruction such
as "Dialogue voices and timing from @dialogue. Water and rigging, no music."
assigns a role to an attached reference; the text alone attaches nothing.

## What a guide can and cannot fix

The guide supplies intended performance, rhythm and atmosphere. Studio request
acceptance does not establish that its output preserves words, actor identity,
mouth timing or the exact frame of an impact. Review the original guide and
the returned sound separately against picture.

Use different rules for different sound:

| Material | Planned before generation | Adjustment after picture selection |
| --- | --- | --- |
| Dialogue | Complete approved performance and pauses | Review words, speaker, delivery and lip timing; use another take or picture edit for substantial mismatch |
| Narration | Consistent actor and complete line | Move within its approved speech-free interval |
| Ambience | Continuous location/weather bed | Extend, crossfade, change perspective and level across cuts |
| Action Foley | Important intended contacts and effort | Move each contact to the visible event; replace or remove an event that does not occur |
| Music | Selected source and editorial intent | Fit to the final cut; automate beneath speech and important action |

For example, a guide can put a coin contact after a merchant's line. If the
selected picture shows the coin landing later, move that one dry coin cue.
Preserve the actor's line and the continuous tavern bed. Do not stretch the
whole premix, which would move speech and every other sound. A visible action
that changes the story needs a picture decision rather than an invented sound
to conceal the discrepancy.

FLUX sound is a scratch candidate by default. Retain it for comparison on a
muted track. Select any useful excerpt explicitly with source provenance and
a reviewed range. A "no music" prompt is not a delivery guarantee. Mute the
unselected source soundtrack in the actual export so music or doubled voices
cannot enter through a speech-free shot. Source separation is an optional
salvage attempt, with artifacts to review, not a prerequisite for every cut.

## One clock for guide, edit and master

Use integer 24 fps timeline ranges and 48 kHz audio samples. One timeline frame
is exactly 2,000 samples. Keep half-open ranges, the picture source In/Out in
its native frame rate/timebase, and the source
audio In/Out; do not recover timing from rounded decimal seconds or file
modification order. Word and transient timing may fall between frames.

Each cue needs its stable ID, shot/scene and cut revision, source asset and
hash, source range, timeline range, gain/fades, bus and provenance. A picture
contact should also carry the chosen take and its reviewed contact frame.
Retain the original performance even when a processed or conformed copy is
made. Verify decoded sample counts when encoding guides, especially MP3 lead
padding, and keep that offset in the mapping.

An intentional edit creates a new cut revision. Re-conform affected cues from
their shot and source ranges, preserve continuous beds and flag orphaned cues
or changed action. Do not silently ripple an absolute-time master when the
picture is recut. The present Episode R8 picture changes deliberately retain
the existing R7 sound clock; that does not make every future picture change
sound-neutral.

## Editable package and rendered master

Keep these buses separate, with individual source clips and automation inside
them where supported:

- Dialogue, with separate actor clips and dry originals.
- Narration, with complete non-overlapping line ranges.
- Continuous ambience, separate from close action effects.
- Foley/effects, with individual editable contacts and tails.
- Music, including source trims, fades and speech ducking.
- Muted, unselected FLUX source sound for comparison.

Export both the editable session/interchange and aligned full-length WAV
stems, all starting at timeline zero with identical sample counts. Also export
the stereo master, source hashes, cue/edit map and mix revision. Aligned stems
permit a later rebalance; source clips plus automation permit a later change
to one footstep or line. Preserve both levels of editability.

Use SoundCraft as the mixer if its installed version supports the required
clip offsets, tracks and saved automation. Qualify that actual interchange
before claiming a SoundCraft/FilmCraft round trip. Keep FilmCraft's accepted
picture revision as the shared clock. A master WAV accompanies that revision;
after a recut, re-conform and render a new master rather than assuming it stays
in sync.

The related [SoundCraft DAW source](https://github.com/storytold/soundcraft/tree/19565eaff5ef256f4299004d12f4027f0e39d93d)
documents a video playhead/sync offset, 24 fps SMPTE and sample rulers,
automation, stem export and loudness reporting. That makes it a candidate for
this role; source inspection does not qualify its installation or a live
FilmCraft interchange. Do not confuse this editor with Meta's AudioCraft
audio-generation library.
Its documented AAF input is a strict subset for external WAV SourceClip/Filler
and source offsets; it rejects gain, fades, transitions, nested sequences and
embedded essence. Do not treat that importer as a complete mix-automation
round trip. Preserve the picture reference, WAV sources/stems and cue map as
the currently usable fallback.

Current Storycraft source has a portable OTIO handoff for picture and placed
Voice/SFX clips. Its documented behavior suppresses embedded source sound on
Voice-overlapped picture clips, but leaves source sound active elsewhere. Any
Voice intersection mutes that picture clip's entire retained source soundtrack
in the FilmCraft handoff, not just the intersection. An SFX placement alone
does not mute it. The mute is FilmCraft-specific OTIO metadata; check that the
actual importer honors it.
Its ordinary MP4 export does not include those separate Voice/SFX placements.
Consequently, neither button alone proves this complete sound policy: verify
source mute and the layered final mix in FilmCraft or the qualified assembly.
OTIO does not by itself guarantee transfer of mixer automation or processing.
This behavior was checked in Storycraft source
`28125a222ed3b8ae20a67acedaff50d1f8f1eb46`, particularly
`docs/SEQUENCER.md`, `src/timeline_audio.rs` and `src/filmcraft.rs`.

## Storycraft's agent coordinates the applications

The production agent should drive Storycraft, SoundCraft and FilmCraft through
their maintained MCP interfaces. Storycraft keeps concepts, reference
selections, generation inputs and receipts. FilmCraft owns the chosen picture
and its cut revision. SoundCraft owns the editable sound session, source clips,
processing and automation. Keep each application's document identity explicit.

The coordinated workflow is to read the accepted FilmCraft cut, conform sound
cues in SoundCraft, render its master and aligned stems, verify their decoded
duration against that cut, then attach the master to that same FilmCraft
revision. On a recut, preserve the earlier mix and re-conform the changed cues.
Do not attach an old master to a new cut silently. Operations need durable IDs
and readback so an interrupted reply cannot duplicate an import or edit.

The current Storycraft embedded agent bridge exposes Storycraft tool discovery
and calls. Cross-application dispatch from that embedded agent is an integration
target, not a qualified feature of that build. An external MCP agent can use
the applications' existing tools once their exact connections and project
identities have been qualified. Neither a helper script nor a Studio grant
establishes those additional connections.

## Automation and review

Automate source/hash checks, conforming cue ranges, continuous-bed crossfades,
speech-aware level automation, stem rendering and final muxing. Use speech
intervals for smooth ducking; do not make the score pump between every word.
The existing external mix recipes already contain source transforms, speech
protection, gain automation and loudness/peak checks. Reuse them rather than
introducing another sound-generation provider.

Keep dialogue edits, contact timing and performance as explicit review tasks.
Action detection or audiovisual alignment may suggest event frames, but mark
uncertain detections for review. Do not label that automation implemented until
it has been tested against the actual shots. No sound task should leave the
authorized generation queue idle while its exact references are available.

Check final speech completeness, narrator/dialogue overlap, missing/extra
contacts, unwanted music, doubled voices, abrupt loops, perspective, mono
compatibility, decoded duration, loudness and true peak. Measurements do not
replace listening or lip-sync review. Current trailer review masters target
-16 LUFS and Episode's provisional master -18 LUFS, with peaks at -1.2 dBTP;
these are review choices, not a universal broadcast delivery specification.
