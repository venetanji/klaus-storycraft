# Trailer anchor lab

[Open the editable Studio canvas](https://bfl-studio.preview.bfl.ai/canvas?project=91acacbb-3e9b-4e0c-84d1-d69cc74eb86a).

The lab now has 29 anchor/video pairs within Studio's 100-card limit, with
20 scene groups. It covers the original 23 trailer beats, alternative framings
and an additional Hinrik-at-the-helm comparison. Revision 110 preserves the
user's intervening edits and deletions; it does not restore removed cards.

The [initial image-only recipe](../production/2026-12-10/trailer-anchor-lab-v1.json)
records revision 85. The
[compact anchor/video recipe](../production/2026-12-10/trailer-anchor-video-lab-v1.json)
records revision 110, including direct reference IDs, selected original hashes,
prompts, camera fields and style connections. Both recipes now bind
`boat-exterior` and `boat-deck` to the selected wheel-free geometry from the
[steering study](../revisions/opening-steering-v5.json) for new requests. The
study retains the original wheel-bearing input and its provenance. Neither
recipe is a rendered cut.

## Edit and compare

1. Find the anchor on the left of a scene and edit its image prompt. Nine key
   **EDIT THIS PROMPT** text cards remain connected in the prompt bank below the
   reference cards. Nineteen other text-card prompts were copied verbatim into
   their image nodes before the redundant cards were removed. The additional
   Hinrik anchor also has an inline prompt.
2. Generate and select the anchor image, then generate its connected **VIDEO**
   node on the right. Anchors use FLUX 3.1 Image, 4K, Quality and 16:9. Videos use
   FLUX 3.1 Omni, UHD, Quality, reference mode and explicit 6-13 second durations.
   A/B/C choices are alternative takes, not consecutive shots in a finished cut.
3. Edit the video node's own prompt for motion and dialogue; its camera field
   holds the camera instruction. Anchor-image text is not connected as an extra
   video prompt. Every video receives its anchor as an ordinary image reference
   and every visible named character's selected portrait directly. The stein
   shot also receives the four-litre prop directly. There is no explicit first
   frame, which would conflict with the required references on this transport.
4. Edit **SHARED LOOK** to compare photographic finishes across the lab. It
   connects directly to all 29 anchors and all 29 videos, controlling grain,
   contrast, highlights and colour. The scene prompt retains the actual period
   and action. Both user-authored opening-style text experiments also remain
   connected to their respective anchor and video, with their text preserved.
5. Change the selected image on a central character card to test another
   casting. Each reference is one person in one view. Additional views belong
   in separate assets. The video reference graph stays small, generally its
   anchor and one or two portraits; the rescue has its anchor and three portraits.

The lab follows the user's native FLUX sound/dialogue experiment. The video
nodes have sound enabled and add no narrator or external audio guide. This
scoped comparison does not replace the normal production sound-guide workflow
or establish voice consistency, lip sync or successful exclusion of music.

The opening is a quiet fog approach before the raid. A working square sail,
light wind and a low wake agree with its slow pace. Storm shots instead use
shortened drawing sail, strong wind and heavy swell. The ship images are
geometry references, not proof of physical simulation or a calibrated deck.

## Compact crew test

A compact-crew option has no separate pilot: Klaus makes the route decisions,
Hinrik handles the helm, Gese handles the sails and Cord remains the apprentice.
The separate **F05 C | Hinrik at the helm** anchor/video pair below the prompt
bank tests that option without rewriting the existing Maren A/B drafts. Its
direct portrait is Hinrik, alongside the storm-ship reference on the anchor.
The two **Maren** portraits are casting alternatives for one character, not
two people. Anna is the Wismar merchant.

The current source notes consistently use `person.maren` if the pilot is kept.
The former separate deck-lead profile is merged into her responsibilities.
The compact-crew test does not permanently remove her from the episodes.
Historical asset handles, original prompts and generation receipts retain
their exact provenance.

## Period and visual identity

The new cast studies separate face shape, hair, build, costume silhouette,
colour and signature objects. Anna's dark braid, blue gown and keys differ
from Margaret's fair veiled head, crimson and ivory. Klaus's shorter red cote,
dark hair, crooked nose and brass clasp provide several recognition cues.
Crowns belong to formal states; private and captive variants need review.

New set and prop images are design candidates. The tavern's glazing and the
balance's construction still need period review. Hand-worked wood, casks,
pottery and linen should establish the world; a date in prose does not make
an unsuitable reference medieval. Vintage photographic finish is separate
from the architecture and trade goods. The existing 1980s-style canvas
experiments remain on the two opening comparisons. Their text is unchanged,
including the fluorescent-practical wording; inspect those results for modern
fixtures before selecting them. **SHARED LOOK** supplies the period-compatible
photographic finish across the rest of the lab.

Revision 110 was read back coherently and imported into the native Storycraft
project. All 29 anchor/video edges, direct character edges, style edges and
video settings were checked. Existing selected media and inlined prompt text
were preserved. Studio's outline omits scene geometry, so Storycraft retains
cached group positions for display; no cached scene geometry was written back.

Building this lab does not run image or video nodes or resume an earlier queue.
Review the anchors before using them for videos or selecting production takes.
