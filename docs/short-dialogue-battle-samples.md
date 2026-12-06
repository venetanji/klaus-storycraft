# Short dialogue and battle samples

These are new Thor auditions for the three-trailer task, not replacements for
the completed v2 project. Exact short prompts and ordered reference roles are
in [the sample revision](../revisions/short-dialogue-battle-samples-v1.json).
This revision is authoring material, not an executable provider payload or a
Storycraft import. Provider operation records and media stay private on Thor.

## Gese: a promise has a cost

The previous backlit-canvas take and its "One more trip?" line were rejected.
Use a new medium two-shot: the damaged sail lies on the hatch below their faces;
Gese can look directly at Klaus while pointing to the torn seam. No hand-behind-
cloth trick is needed for the scene to make sense.

Both alternatives follow Anna's existing commission, "Grain for Stockholm.
You deliver to the buyers I name," and Klaus's "I can get it there."

| Take | Gese | Klaus | Gese's reply |
| --- | --- | --- | --- |
| Crew stakes | "You promised Anna her grain. What did you promise us?" | "A share." | "Then keep us alive to spend it." |
| Hanne's authority | "You told Anna you could get it there." | "I can." | "Not on this sail. Listen to Hanne." |

The first gives the crew a material stake and sets up the later equal-risk/share
argument. The second connects the sail problem to the pilot's decisions, but
its spoken "Hanne" now needs "Maren" in any future take. Retain the historical
request and result unchanged; it is comparison material after the rename.
Choose one for a cut. These are alternate fictional lines before
delivery; neither moves Johan's raid offer ahead of the legitimate shipment.
Both were submitted as separate 12-second takes with the same new anchor.
Ready status is provider evidence; full speech, speaker attribution, lip sync
and performance still need listening/creative approval.

## Maren: attach the character reference and say why

The pilot's working name is Maren, formerly Hanne, to distinguish her from Anna
the merchant. Stable concept/reference IDs remain unchanged. Her new
14-second test supplies three actual named image inputs, in order: the scene
composition, her current casting reference, and Klaus's accepted identity.
She says, "The deep channel is watched. We take the shoals." Klaus asks,
"With Anna's grain?" She replies, "I know this water. You promised to deliver.
Let me get us there." The user approved this dialogue text. It develops her
existing channel warning into a decision
that connects Anna's commission, the danger and her authority aboard.

This is explicitly **named-reference mode**, not an exact-first-frame test.
The scene image is a composition reference and the second image is Maren's
character reference; neither is scheduled as a later video keyframe. Studio
has rejected explicit first frame plus references. Do not present this test as
proof that both controls work together, or that reference order pins frame zero.
Studio accepted the request, then returned `moderated` with no output IDs and
only "The generation was blocked by moderation." No input-specific reason was
given. Preserve that failed receipt; do not describe it as a finished video or
automatically repeat the paid request.

A fresh two-speaker anchor was then generated with the scene image first,
Maren's casting image second and Klaus's identity third. Both speakers are
visible together. A separate 14-second first-frame-only audition uses that
anchor and the approved exchange; the direct character inputs belong to its
image lineage, not its video request. Keep the moderated named-reference
attempt as a distinct failed take.

## PR5 battle rules applied

[PR5](https://github.com/venetanji/klaus-storycraft/pull/5) was reviewed at
`7dafd543428caa24fd828bd0c6510108f36de351` and merged as
`f3a33cec74e5eefddf2da4f583b212f34a2b7b92`. All 30 listed file hashes pass.
The suite runs 23 tests, with 22 passing including the native project-schema
check and one skip for unavailable private original-source comparison.

- **Asle, 1389:** lances, spears, crossbows, straight swords and shields;
  helmets, mail, padding and coats of plates. No cannon in this staging.
  Klaus is absent. Capture of Albrecht and Erik is a separate close shot.
- **Stockholm siege composite, circa 1394:** guards take cover, civilians
  shelter or hurry through gates; ships move on the water. One stone-gun report
  originates at the castle, not the besieging fleet. Its earlier presence and
  firing are dramatization: the cited castle gun is attested in 1395.
- **Danish raid:** separate engagement and shipment. Crossbows, axes and
  swords are the baseline. An optional small gun belongs to the Danish ship;
  keep it silent if that scene precedes the siege. Do not add guns or gunports
  to Klaus's established cog.
- The bronze handgonne is an optional later prop, not an opening weapon or a
  musket. The museum dates its example circa 1360 and identifies the displayed
  shaft/fittings as reconstructed. No museum photograph was imported here.

See [battle props](../storyworld/battle-props.md) for object evidence, research
links and the distinction between records, inference and staging choices.

## Real aerial references and credits

These are modern photographic references for geography, not period plates.
Generation changes the buildings, roads and harbour treatment; the result is
a fictional reconstruction. Coastline fidelity, castle position and obsolete
landmarks remain visual review items, not a surveyed camera solve.

| Reference | Credit and license | Reviewed input bytes |
| --- | --- | --- |
| [Gamla Stan aerial](https://commons.wikimedia.org/wiki/File:Aerial_view_of_Gamla_Stan,_Stockholm.jpg) | Blondinrikard Fr&#246;berg, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/) | 1920 x 1082 JPEG, 652,367 bytes; SHA-256 `e083a6722cefc386462faed0fa0aaec97f0438579de77395e264dd46c6aa2023` |
| [Visby aerial](https://commons.wikimedia.org/wiki/File:Visby_-_KMB_-_16000300024304.jpg) | Jan Norrman / Swedish National Heritage Board, [CC BY 2.5](https://creativecommons.org/licenses/by/2.5/) | 752 x 480 JPEG, 99,447 bytes; SHA-256 `b46b67e4fb208eaa4bc9ea3538fc36e8e4ed1dd24ca16ae22b6cd60b032b78ac` |

Stockholm uses the real island/water/viewpoint, replacing the modern palace
with a proposed Tre Kronor castle and removing modern infrastructure. Visby's
prompt restores an old harbour at Almedalen rather than treating the modern
ferry terminal as medieval. Its first request encountered a temporary server
failure; recovery has not yet returned an accepted request. It remains
unresolved and has not been purchased again. Preserve credits and indicate
the medieval alterations when publishing these derived scenes. No Google Maps
imagery or photograph binaries are included in this repository.

## Recurring four-litre prop

`klaus-four-litre-stein` is a separate **Prop**, not a character attribute.
The nominal four-litre vessel targets roughly 30 cm height and 17 cm body
diameter; this is a legend-inspired design, not a measured surviving artifact.
The new tavern anchor uses separate Klaus and prop references, followed by an
eight-second drinking take. Review vessel scale and two-handed weight across
the take. The old small-cup take is comparison material. A standalone Studio
reference exists; native Storycraft concept registration is still pending.

## First-frame continuation proof

The rescue experiment joins two 12-second Omni clips with a changed prompt.
The first source has 289 decoded frames at 24 fps; retain frames `[0, 288)`.
Reuse `drama-video/scripts/profiled_video.py::extract_endpoint` from
creative-skills `fc7b55667c74d0844373dd5d08d8b0337e1d97a1` to extract frame 287,
upload that PNG through Studio MCP, then use it as the second clip's explicit
first frame. The endpoint PNG SHA-256 is
`29f7d03d2bdd43781e7af60b8ddef934161a842f17986be053614d9a18c92d67`.

The accepted Storycraft exporter and existing creative-skills assembly module
produced 576 frames / 24 seconds, 1280 x 704, 24 fps, 1,152,000 audio samples
at 48 kHz. Both clips' native audio is retained. Export size is 19,388,294 bytes;
SHA-256 `e40af38ba54f15ea93fdeade65e24d8f0296cc56194596d5e0ad1b523ae4428f`.
The two frames on either side of the cut were inspected as a contact sheet;
subject positions are close. This does not establish velocity, voice, music
or ambience continuity. The joined proof is uploaded for online review.

## Transport and review limits

All new imagery/video uses authenticated BFL Studio MCP, FLUX 3.1 Image
(`flux-3-1-image`) or FLUX 3.1 Video (`flux-3-omni`). Image samples use fast
2k; video samples use fast HD, 16:9, explicit durations. No local model or
legacy browser adapter is involved. Studio rejected `output_format` for this
image model despite advertising the field. Its live Omni tool also returned
`invalid_input`: `input.references: Send a start frame or references, not both.`

The new video requests explicitly choose **first frame only**. Selected cast,
prop and location references condition the image anchor; video receives that
anchor alone. Named appearance references are a different mode. Never
silently drop required direct inputs or claim the image anchor pins a voice.
Textual handles alone attach no media. Each paid attempt freezes its full
request and unique operation ID before submission; ambiguous attempts are
recovered by that ID, never repeated as a new purchase to check acceptance.

Most exploratory originals stay online. Only the two rescue clips needed for
the continuation experiment were downloaded in this sample pass. Short Gese
and battle takes are auditions, not three completed trailers or proof of native
Storycraft MCP migration. Keep the accepted v2 cut/master and frozen runtime
separate while the maintained app migration is qualified by its owner.

Thor separately qualified published Storycraft source
`fc914d3fa5183848688a8b8214cc6a02ebd5ed3d` in a new isolated worktree:
`npm ci --ignore-scripts --no-audit --no-fund`, all 14 Node tests, all 261 Rust
tests with `cargo test --locked`, `cargo fmt --check`,
`cargo clippy --locked --all-targets -- -D warnings`, and `cargo build --locked`
pass. Its compiled read-only `--check-project` accepts the unchanged portable
project as 9 scenes, 17 shots, 334 prompts, no assets or jobs. That tree has no
tracked changes. No production owner or workspace was restarted or migrated;
this offline source check is separate from the external Studio sample calls.


## Additional cavalry and sea-raiding coverage

The previous cavalry take stopped before the fight. A new batch adds five
eight-second cavalry videos and five eight-second raiding videos, plus three
image anchors. Cavalry starts inside broken lines or an active melee with a
clear lane to keep moving through; shield and weapon contact is explicit.
Three cavalry takes use a named battlefield reference, two use new mid-action
first frames. These are alternative motion tests, not accepted battle footage.

The separate Danish raid covers hulls closing, a hook catching the enemy rail,
Klaus boarding, Hinrik fighting on deck and a wide boarding wave. The two
character-led takes attach actual Klaus and Hinrik image references alongside
the new scene image in named-reference mode; they do not also pin frame zero.
All ten videos are fast HD, 16:9, with no score. Asle has no cannon; the ship
raid has no cannon report and remains separate from Stockholm. Original media
stays online; no new full-quality downloads were needed. Exact short prompts
and reference roles are retained in the sample revision above. Performance,
contact, horse motion, ship geometry and cast identity require visual review.
