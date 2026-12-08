# Eight-slot overnight expansion

The later [other-scene auditions](other-scenes-uhd-20261208.md) add a separate
56-video pack after Gio's morning review. The overnight receipts and cutoff
recorded here remain unchanged.

The campaign now targets 48 submissions per hour with a rolling ceiling of 60
and eight nonterminal jobs across the campaign. This follows Gio's instruction
to raise the rate to 30-60 per hour and expand concurrency to eight. Actual
completion rate depends on provider render time and availability. The cutoff
remains 8 December, 10:04 HKT; full media remains in Studio.

The [additional source pack](../revisions/overnight-uhd-highrate-20261208.json)
contains 384 trials: 360 UHD/Quality FLUX 3.1 videos and 24 4k/Quality FLUX 3.1
Image stills. Every trial records its source template, complete short prompt,
separate camera, settings, exact selected Library references and main variable.
All prompts are at most 436 characters before the separate camera field.

Each new canvas has 48 trials in six treatment frames. V1 deliberately makes a
fresh control take; other treatments vary framing, voice delivery, sound,
physical performance, reference order or still/video spatial references. The
original templates remain in the earlier source pack, with their receipts.

| Canvas | Main comparisons |
| --- | --- |
| [A - Fog Approach](https://bfl-studio.preview.bfl.ai/canvas?project=ec6cd38a-699a-4d2e-9f69-b5c7af0d8580) | Tension, hull/deck scale, full working sail, camera positions |
| [B - Male Crew](https://bfl-studio.preview.bfl.ai/canvas?project=95dcc00f-6b45-4381-a23c-240ad6bcb188) | Whisper guide, native voices, breath and acoustic distance |
| [C - Storm Voices](https://bfl-studio.preview.bfl.ai/canvas?project=7501176d-1d0c-48d9-9d68-91445d109391) | Genuine shouted guides, new native performances and physical effort |
| [D - Boarding Action](https://bfl-studio.preview.bfl.ai/canvas?project=ee30114f-6949-4b66-bbb5-8f0a2edc3c47) | Hooks, ropes, shield contact, crossing and grain transfer |
| [E - Promises and Sunset](https://bfl-studio.preview.bfl.ai/canvas?project=d150be02-cd26-457d-a342-902b30f4c2b6) | Longer Anna/Gese exchanges and Maren/Klaus/Cord possibilities |
| [F - 3D Camera and Narration](https://bfl-studio.preview.bfl.ai/canvas?project=baa0b849-7cfa-4b2e-9d9d-e308a533827f) | Retained blockouts, genuine narrator guides and native voice treatments |
| [G - Titles and Transitions](https://bfl-studio.preview.bfl.ai/canvas?project=07c23daf-0574-4f8e-91d3-452e79243880) | Letter materials, lighting, graphic framing and scene transitions |
| [H - Reference Combinations](https://bfl-studio.preview.bfl.ai/canvas?project=59ffc2ba-70e6-4ffb-8928-3061ec843003) | Hull-first ordering and additional image/video spatial references |

Every named visible actor retains the exact selected sheet directly on the
request. Genuine MP3s keep the audio role. Native voice auditions deliberately
author the complete lines and remove the audio guide where indicated; fixed
voice identity and lip sync still require listening. Light-wind and storm ship
references remain matched to their weather and sail state. Required sheets are
never removed to accommodate a first-frame option.

## Execution and verification

Storycraft MCP creates and caches the eight canvases, authors their reference
graphs in reviewed chunks and freezes each quoted batch. The compatible native
owner remains at `1bcf90268ccf5b3a600689f5409d0c41cf57e813`; the task's isolated
creation adapter is `74cb706915c1aabb31315b7b54333d123469d13d`. Its runtime
inspection adapter is `58953c99875078811e9397f6443222c132bad0f0`, also in
Storycraft PR28. Cross-canvas inspection reuses one Studio client and one native
project snapshot for a whole wave. The creation, inspection and current
30-edit/100-card guards pass 95 Node/MCP tests. Current main's selected-concept binding and unchanged-canvas
cache improvements are retained. No native app, browser or auth restart is
required by the expansion.

The original timer was retired after a temporary Studio read failure had held
it. All four existing provider operations and their batch identities were
carried forward; the fourth receipt was recovered before new dispatch.
The remaining 50 original tests join the expanded pool. The first eight-target
batch dispatched, seven missing replies were reconciled from the exact new
nodes, and a freed slot was refilled. A provider-reported failed trial remains
recorded without an automatic reroll.

The task-local timer uses a token bucket targeting 48/hour and a separate
rolling 60/hour guard. Accepted and uncertain work consume capacity. Each wave
uses at most one new target per canvas, keeping unknown receipt recovery
unambiguous. A canvas with unresolved acceptance stays held while independent
canvases can proceed. Batch status respects native backoff; temporary recovery
read failures back off without repeating a paid call. Input changes hold the
affected tests before submission.

Five scheduler checks pass for eight-slot accounting, rate refill, rolling
limits, unresolved-canvas isolation and restart/deadline preservation. Offline
admission verifies all 384 prompt/reference/model/settings records. Portable
validation retains the original 334 prompts, 908 protected fields and
4,320-frame accepted historical cut.

Only text receipts and the online review index are written locally. A task-local
STOP file prevents future submissions; already accepted outputs stay in Studio.
Provider completion is separate from review of acting, typography, voices,
actual returned resolution and boat physics. No audition automatically replaces
the accepted FilmCraft picture or mix.
