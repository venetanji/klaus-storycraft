# Boat references and motion

Read this with [prompt authoring](prompt-authoring.md) before choosing boat
references or drafting a sailing shot. These are production notes; they do not
become a connected prompt input automatically.

## Opening correction, 7 December

Gio rejected the latest fog opening because the boat reads as too small and
moves with its sail gathered. The new opening uses a large, high-sided Baltic
merchant cog with a long working deck and raised sterncastle. The visual design
target is roughly 28 metres long and eight metres across, with around twenty
crew including Klaus, Hinrik, Cord, Gese and Maren. These dimensions describe
the intended scale; generated imagery is not a measured ship reconstruction.

In the light-breeze version, the single square sail is fully spread and visibly
drawing. A broad hull, deep sides, long stretches of deck and small human figures
establish size together. Crew occupy the rails, cargo hatch, rigging and stern;
the deck should feel worked and inhabited. A low swell lifts the heavy hull,
with a modest trailing wake appropriate to slow sailing.

The action remains the quiet approach before the attack: the Danish ship is far
ahead in fog, Hinrik and Cord conceal their weapons, Maren steers, Gese tends a
line, and Klaus watches and waits. Concealed weapons and a tense crew do not
mean boarding or fighting has started. Speech and music are absent in these
opening auditions; later narration has its own editorial interval.

## Match weather, sail and headway

Choose the sailing condition before writing the shot or selecting its reference.
Wind direction and strength, wave direction and scale, working sail area, hull
motion, wake, crew effort and sound belong to the same setting. A moving cog
needs visible drive; a working sail need not expose its full area in strong wind.
Distinguish shortened, wind-filled canvas from an entirely gathered sail.

| Condition | Wind and water | Sail and movement | Crew and sound |
| --- | --- | --- | --- |
| Light-breeze approach | Light following breeze, roughly 5-8 knots; slight ripples/waves around 0.2-0.5m; thinning sea mist | Full square sail softly drawing; roughly 1-2 knots headway; faint wake and small, slow hull movement | Quiet concealed weapons, modest balance adjustments, soft water/canvas/rigging |
| Strong-wind approach | Strong quartering wind from aft, roughly 22-27 knots; following whitecapped seas around 2-3m; dark rain and windblown haze | Shortened square sail still drawing firmly; roughly 4-6 knots headway when conditions permit; heavier roll/pitch, spray and a more active wake | Low braced bodies, firm tiller/line/rail contact, wind and strained rigging over crashing water |

These are approximate art-direction targets, not a sailing simulation, weather
forecast or measured vessel performance. Stronger wind does not automatically
mean faster passage: rough seas, heading, load and the need for control can
require less sail and lower speed. The storm's faster screen rhythm should come
from waves, spray, rigging and physical effort, while the hull retains its mass.
Do not turn a heavy merchant cog into a planing speedboat.

Following seas should overtake from aft and pass beneath the hull. An opposing
head sea would produce a different pitch, bow impact and safe speed; describe
that deliberately rather than mixing the two. Spray, rain, loose cloth and sail
pressure should agree with the apparent wind. Keep the sail visibly working in
both cases, with appropriately reduced area in the strong-wind reference.

An old swell can persist after wind drops. If that is the intended setting,
record it explicitly; low local wind does not prove a flat sea. Dense fog and
rough water can coexist too, but do not default to the same calm-looking fog
image for every storm. The present paired auditions use slight misty seas for
the light case and a fresh rain-squall reference for the strong case.

Keep numerical settings and review criteria in notes. The generation prompt
describes their visible effects concisely. Attach the exact cast sheets directly
in either weather condition. Current paired prompts and reference/receipt IDs
are in [`opening-weather-v4.json`](../revisions/opening-weather-v4.json).

## Select matching images

Inspect actual images before binding them. A Library title is not evidence of
ship identity, scale, sail state or scene content. Both the exterior and deck
reference must show the intended large vessel and sailing condition. An old
small-boat deck can counteract a new exterior even when the prompt says large.

For these new underway shots, retire the following inputs from the new requests:

| Earlier asset | Observed conflict |
| --- | --- |
| `cddf49a4-bdc1-43f0-b805-5c739199e5cf` | Compact storm-boat exterior rather than the new large fog-approach cog |
| `cc76f8ea-daa6-499c-88ae-b431842c667b` | Small open fog deck, with the sail largely gathered |
| `e85a3ee1-31cf-4522-96de-174909431d0f` | Empty coaster with gathered sail; unsuitable as an underway sailing reference |

Those historical inputs and their original takes remain provenance. They are
not deleted or relabeled. Their use in older jobs does not qualify them for the
revised opening.

The selected new exterior establishes the large cog, its deployed sail and a
distant second vessel. A deck candidate made from that exterior and all five
cast sheets returned another exterior view, with ambiguous target placement
after the hull's screen direction reversed. It remains an unselected study.
Do not attach an unsuitable extra image merely because it was generated.

Each opening video attaches the five exact cast sheets and one reviewed ship
image: six image references in FLUX 3.1 reference mode. The light-wind version
uses the large-cog exterior; the strong-wind version uses its reviewed
shortened-sail derivative. The ship image is an ordinary reference, not a
pinned first frame. A later matching deck can be added after review; a scene
image's cast provenance never replaces direct sheets on the video request.

## Review before extending

First review the new stills for hull scale, deck depth, visible crew and deployed
sail. Only selected reviewed images feed the next stage. Keep a clear ship
exterior for scale and a matching inhabited deck for the people. Do not let an
unselected sibling take enter the request.

For moving results, inspect sail pressure, rigging, hull displacement, wake,
foot and hand contact, and the distance to the other ship. These are review
criteria, not an exclusion list to append to every prompt. Underway shots need
a visible source of propulsion: a drawing sail here. A deliberately drifting,
towed or moored vessel would require its own coherent action and references.

The revised source recipe and exact selected Library IDs are recorded in
[`revisions/opening-large-cog-v3.json`](../revisions/opening-large-cog-v3.json).
Provider acceptance or completion establishes receipt state, not successful
physics, identity or acting. Preserve earlier takes for comparison.

## Steering correction, 9 December

The earlier large-cog exterior contains a conspicuous wheel. A versioned
[steering study](../revisions/opening-steering-v5.json) replaces that exterior
with selected image `59a457f6-fe65-4e1a-8242-0e66de5b3d22`. Its ordinary scene
reference, all five directly attached cast sheets and the genuine R2 mixed
audio guide are recorded with original byte counts and SHA-256 hashes. The
first new eight-second A opening is ready and downloaded; earlier images,
videos and receipts remain retained.

Two independent sampled-frame reviews accept provisional use as an establishing
wide. The wheel is absent, the square sail draws and the deck is inhabited.
The long wooden pole and aft blade do not expose a verified pivot or connection.
The foamy wake reads brisker than a near-drifting approach; raised cloth alone
does not clearly establish weapon concealment, and the distant target's
geography is ambiguous. Continuous playback, physical contact and final audio
remain review tasks. This is a composition reference, not a calibrated steering
or sailing simulation. Do not describe those mechanics as proven or select the
unreviewed sibling deck image as a technical guide.

Independent B/C revisions may use the same exterior for continuity while keeping
their own camera and scene action. Each still requires the direct selected
character sheets and its own real mixed audio guide; none is replaced by the
earlier image's cast conditioning. The source record does not assert B/C
completion or approve the full trailer.
