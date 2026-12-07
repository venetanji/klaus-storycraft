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

The single square sail is fully spread and visibly drawing in a light following
breeze. A broad hull, deep sides, long stretches of deck and small human figures
establish size together. Crew occupy the rails, cargo hatch, rigging and stern;
the deck should feel worked and inhabited. A low swell lifts the heavy hull,
with a modest trailing wake appropriate to slow sailing.

The action remains the quiet approach before the attack: the Danish ship is far
ahead in fog, Hinrik and Cord conceal their weapons, Maren steers, Gese tends a
line, and Klaus watches and waits. Concealed weapons and a tense crew do not
mean boarding or fighting has started. Speech and music are absent in these
opening auditions; later narration has its own editorial interval.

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

Both opening videos therefore attach the five exact cast sheets and the
selected large-cog exterior: six image references in FLUX 3.1 reference mode.
The ship image is an ordinary reference, not a pinned first frame. A later
matching deck can be added after review; a scene image's cast provenance never
replaces direct sheets on the video request.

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
