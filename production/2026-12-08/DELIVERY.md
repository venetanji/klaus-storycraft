# Four complete Klaus reviews

Three 120-second UHD trailers and a complete Episode 1 review have been
assembled in UHD. Episode 1 runs 650.125 seconds, with all 216 D03 dialogue turns,
107 selected generated sources and 124 picture clips. These are playable
creative-review drafts, with performance and contact limitations retained.
Movies, native FilmCraft projects, original sources and sound remain outside
Git; the records here contain text and hashes.

The [four-movie technical record](recipes/complete-four-review-delivery-r2.json)
records output/project hashes, dimensions, full decode, frame/sample counts
and external-master comparisons. The [complete Episode EDL](recipes/episode-1-complete-review-edl-r1.json)
retains every original source interval, crop and the 216 complete timed turns.
All four primary reviews are 3840 x 2160 at 24 fps. Episode's original FHD
reviews remain preserved. Its [UHD presentation](recipes/episode-1-uhd-presentation-r1.json)
uses actual UHD originals and retains the same source ranges and R8 audio
clock, with three editable screenplay date/location supers. Sampled output
checks confirm their readability; this does not establish continuous playback
or a phone-size review.

## Selected sources and production canvases

- [Trailer source receipts R4](recipes/trailer-selected-source-receipts-r4.json)
  record the 69 actual selected editorial spans, their generation identities,
  frozen prompts, camera, ordered image/audio inputs and source ranges.
- [Episode source receipts R2](recipes/episode-1-selected-source-receipts-r2.json)
  record all 107 actual selected originals, including distinct recovery takes.
- [Selected Canvas index](recipes/production-selected-canvas-index-r2.json)
  projects those exact sources into the four Storycraft production projects.
  The [native link audit](recipes/production-canvas-index-r1.json) preserves
  the earlier native project/board readback.
- [Knowledge media receipts](recipes/knowledge-native-media-receipts-r1.json)
  record nine existing cast, prop and location images attached to previously
  empty native concept cards. Their original source receipts and hashes remain.

Every required visible actor has a directly attached selected image sheet.
Episode's [cast audit](recipes/episode-1-cast-continuity-audit-r1.json) verifies
one exact Library ID and original hash per actor alias across its 107 sources,
including separate young and adult Klaus sheets. All selected videos directly
attach a genuine mixed audio reference and name its actual alias. Episode's
[guide audit](recipes/episode-1-guide-mix-audit-r1.json) matches all selected
guide hashes to the nonzero external speech/effects premixes. All selected
inputs remain within the eight-reference limit; explicit first frame is absent.

R4 corrects five earlier trailer receipt attributions: A F05-weather, A F08,
B F07, C F01 and C F06-landing. Each now resolves the selected alternate's
actual Canvas/node before reading its frozen prompt, camera and inputs. Earlier
receipt records are preserved as historical evidence. Movies and selected
media did not change. B intentionally reuses seven seconds of A's corrected
opening; its remaining 22 pictures and sound treatment are its own.

The current receipt files identify an immutable local ledger snapshot by
relative evidence locator and full hash. These snapshots and input media must
be provisioned separately. Historical operation IDs are evidence, not a batch
to resubmit or an import for a fresh account. Four old unresolved continuation
reservations remain preserved; none authorizes a replacement paid call.

## Sound and timing

The three trailer sound edits retain separate dialogue, narration, ambience/
Foley and score stems. Their authored speech spans never overlap. FLUX sound
is muted scratch; external masters are active in the native projects.

Episode's [R8 sound EDL](recipes/episode-1-sound-edl-r8.json) preserves all 216
complete D03 turns and the entire R7 clock. Its only Foley timing change moves
the isolated S117-X23 coin cue 79,140 samples earlier, placing its strongest
5 ms transient at program frame 14,463 inside measured contact. Dialogue and
ambience bytes are unchanged; the moved cue's PCM is unchanged. The complete
master measures -18.0 LUFS and -1.2 dBTP, with 31,206,000 samples per channel.
Dry dialogue, ambience and Foley remain separate editable sources; their saved
gain/limiter recipe is required for an exact remix.

Episode has 15,603 frames at 24 fps. Only its intentional final 71 frames are
black, starting at frame 15,532/sample 31,064,000. Every earlier interval uses
verified in-bounds original frames; the S101-X04 capacity-fit exception remains
explicitly unapproved. The native audio-end conform preserves
encoded picture and validates uniform picture timestamps plus exact decoded
audio length. The first full FHD baseline remains preserved alongside the
contact-aligned review and its matching FilmCraft project.

Audio input provenance distinguishes verified local upload/completion from an
independent Library-original download. The three additional trailer location
inputs' [hash supplement](recipes/trailer-additional-reference-hashes-r1.json)
rehashes the retained tavern original and two CPU Blender guides against their
selected-ID map or upload/completion receipts. Together with R4, all selected
trailer inputs have local hashes under their stated provenance.

## Review limits

Technical decode, frame counts, input hashes and master comparisons do not
establish continuous motion, appearance fidelity, acting, lip sync or human
listening approval. Sampled picture/contact checks remain explicitly limited.
The [independent sampled edit review](recipes/episode-1-sampled-review-r1.json)
records ten inspected timestamps and root adjudication against D03. Its initial
X04/scene-102 interpretation was rejected: the stool insert belongs to scene
101, while its actual capacity-fit/performance limitations remain.

- Opening steering linkage, wake, concealed weapons and some rope/sack contacts
  remain provisional in the trailers.
- Episode S101-X04 uses a decoded capacity-fit draft range. Its sampled action
  does not prove the complete initial stool pull; tray contents vary across
  adjacent shots.
- S103-D01 has weak provider speech matches. The external complete dialogue
  remains authoritative, with lip motion unapproved.
- S110-X16 does not prove a deliberate tally reduction. Several S116 cask
  arrangements and hand positions remain continuity/action flags.
- The S105 quay opening around 02:42 shows an invented warehouse sign and a
  modern-looking downpipe. Period setting and background lettering remain
  review points.
- Around 06:40, a still may read as Klaus aboard the departing ship while D03
  leaves him ashore. This is a lower-confidence framing flag requiring playback.
- Around 08:40, an early coin pile differs from adjoining negotiation coverage;
  existing slate coverage is a possible cutaway for a later edit.
- The baseline S120 close does not prove fresh quill ink. Its separate newly
  generated macro has a [verified 49-frame audition](recipes/episode-1-quill-ending-audition-r1.json)
  preserving the complete final line and R8 sound. A 12-frame replacement shows
  grip, contact and fresh ink, but its brighter page/candle position differ.
  It remains unselected and does not change the full Episode.
- Six chosen crop repairs improve local framing but cannot restore detail
  beyond their recorded source crop sizes. They do not imply motion approval.

## Tested software

Storycraft RC3 was published first and its existing tag is unchanged. The live
production native source remained
`e408f726f58fdfcec6c34ac9000039296de2fd91`; the adapter base remained
`5713d5b78f4a241664f44d35b94ec11639348e66` with narrowly qualified overlays.
Storycraft main `ac9b5b5c8b87005a60bc3313db2a3bb5941044e8` contains the reviewed
bounded parallel-read and durable approved-run-continuation fixes (PR42/43).
Qualification recorded 185 source Node checks, 87 backport checks and three
official SDK cases. No running native owner was replaced for these overlays.

FilmCraft 0.21.0 owns the edit/export. The external audio conform and its
[portable helper](tools/README.md) preserve the exact picture/audio clock.
Storycraft and Studio remain production owners for concepts, typed references,
Canvas edits and receipts. No provider operation is invented to make an
external result resemble an earlier native preparation.
