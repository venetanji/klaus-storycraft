# Klaus · Dialogue, emotional cues and Eleven v4

Use with the [season treatments](season-one.md), [cast](../storyworld/season-one-cast.md) and [cargo and props](../storyworld/trade-and-cargo.md). These are writing and performance notes, not approved voice assets, a render request or a change to the cut.

## Write the scene in three layers

1. **Screenplay:** The audience's words and the action they can see. Write short, playable replies. Let people talk while working. An exclamation mark isn't a substitute for a line with a clear target. Keep the clean dialogue suitable for subtitles.
2. **Performance cue:** What the speaker wants from this listener, what they won't say, and where that changes. Pick an action such as *win her over*, *corner him into naming a price*, *ask without admitting you need help*. That is more useful than “sad/angry.” Give the actor something to do with a cup, tally or seal instead of writing a speech about their feelings. Record which line must finish before the cut.
3. **Voice input:** Only the spoken words and the occasional short ElevenLabs audio tag. Omit screenplay action, narration about the actor, speaker labels that the tool does not consume, shot instructions and timecodes. Keep the voice input next to the screenplay and give it a take ID; do not silently replace the authored line with a pronunciation or pacing variant.

Short exchanges should move quickly because each reply answers the previous one. Leave a silence only where a choice changes: the room deciding whether young Klaus's joke is funny, Margaret staying at the bedside, Hanne waiting for Klaus to accept the vote. A full silence with a fixed length belongs in the edit, not in a pile of ellipses.

## Sound like people who share a world, not one voice in costume

| Speaker | What the ear should recognize | Example line (fiction) |
| --- | --- | --- |
| Klaus | Fast enough to find the joke, then plain when he runs out of room. Stop using charm once he accepts a consequence. | “The beer's sound. It's the buyer who's gone sour.” |
| Anna | Concrete nouns, quantities, deadlines. Warmth becomes audible when she no longer has to protect a deal. | “I can sell the beer. I can't sell your ‘perhaps.’” |
| Hanne | Short calls with an object or a decision. In a room she can be dry, but on deck someone must understand her the first time. | “Tell that to the tide.” |
| Gese | Points to the actual cost or the person whose work got left out. Anger makes her more exact, not necessarily louder. | “Count the hands before you count the shares.” |
| Maren | Starts the next piece of work before the others finish arguing. Projects across wind without shouting every word at a person a foot away. | “Let her finish. Then tell me what you can lift.” |
| Hinrik | Brings a bargain back to the person who will pay when it fails. Dislikes borrowing sympathy he can't repay. | “My sister can't boil a promise.” |
| Cord | Repeats people's exact words because he still believes they meant them. By the end he reads for clarity rather than a reaction. | “That's your hand. Do you want me to read the rest?” |
| Elin | Says who is due what; refuses the private favor. Let humor in only when it doesn't buy silence. | “His name won't make the weight any heavier.” |
| Margaret | Lets others fill the silence; when she speaks, the clause names who has to act. She needn't sound queenly at a child's bedside. | “Which of you will put your seal to that?” |

### Attested language and invented recurring lines

- **“Leuen vrunde”** (dear friends) opens a 1393 report that soon turns to ships and goods taken to Wismar. Use the friendly opening then the blunt claim, particularly for port and council scenes. It is an attested letter formula, not proof of a tavern greeting. [1393 report](https://tekstnet.dk/books/dipdan/1393/dd_13930913001/)
- **“de bittere nood”** (bitter necessity) appears in Wismar's 1391 defense of its conduct. Let a man with power say he had no choice, then let the next scene show whose choices he took away. [Wismar letter](https://tekstnet.dk/books/dipdan/1391/dd_13911113001/)
- **“in guden truwen”** (in good faith) appears in the 1395 release agreement, alongside language about peace and the common good. Use the English sense in the main dialogue unless intentionally quoting a document aloud. [Release agreement](https://tekstnet.dk/books/dipdan/1395/dd_13950926002/)
- **“Put my name to it.”** Invented. First say it when Klaus is proud to stand behind his beer deal. Later let Cord read Klaus's name on the pledge he had no right to give. At the end Cord reads households' names, turns the tally around and waits for someone to check it. No literal catchphrase is needed in that last scene.
- Write contemporary spoken English with period objects and relationships. Do not make Wismar sailors, Stockholm households and the court share an invented “medieval accent.” Keep lines short even when addressing rank. Put exact spellings in the cast/style sheet; spot-check important names by ear rather than assuming ElevenLabs supports historical Low German.

## Episode performance map

| Episode | What changes in the voice | Where the pause goes |
| --- | --- | --- |
| 1 · The keys / beer | Adult Klaus tries wit to buy time; Anna asks for the berth and makes him answer without wit. | Save the beat after “Make her my queen” in the prologue. The adult bargaining should move. |
| 2 · Lund | At the bedside Margaret speaks to one person. In the hall she starts with a question, then has the room's attention and uses fewer words. | Hold after Oluf closes his eyes. No generated crying or narrator over the silence. |
| 3 · Capture / first commercial voyage | Father and son have no useful answer at Åsle. On deck Gese is matter-of-fact when Klaus reaches for her linen. | One short stop after “That's my cargo”; he asks terms without another speech. |
| 4 · Port under siege | Elin stays audible and exact over a busy quay; the official expects quick compliance. Their pace differs without needing one to shout. | Pause only to hear the two lots acknowledged. Keep market noise on a separate track. |
| 5 · The release | A courteous formal greeting gives way to binding conditions. Among the crew, Hanne disagrees at an ordinary speaking volume. | Let Klaus accept the vote in real time rather than filling the gap with a quip. |
| 6 · The two Eriks | Sofia makes the offer while keeping grief private. Anna's refusal is direct and warm enough that it doesn't read as a breakup. | Give Sofia a held reaction outside the negotiating line, not a tremor in every word. |
| 7 · The last vote | Evert keeps the same civil delivery while the meaning of “good faith” changes. Cord reads rather than prosecutes. | Hold once after the signature is recognized. Leave time for Klaus to answer it. |
| 8 · The names | Klaus stops making appeals. Cord and Elin speak at working volume to people they expect to answer. | Leave space for the next person to challenge the tally. Keep the last name audible. |

## Prepare an ElevenLabs take

Use **Eleven v4** (`eleven_v4`) for production takes. Use **Text to Dialogue** with the selected voice for each speaker and one short exchange so the replies can hear each other in context. A narrator can have a separate take and its own timing. Keep actual speaker voice IDs in your working voice map, not in dialogue, shots or examples. The following are **writing examples only**:

| Beat | Performance note (not sent) | Example spoken input |
| --- | --- | --- |
| Tavern sale | Klaus tries a joke because Anna has seen the hole. Anna comes back before he can elaborate. | Klaus: `[mischievously] The beer's sound. It's the buyer who's gone sour.` Anna: `Which berth?` |
| Quay ownership | Klaus starts to offer the lot away; Elin makes him answer a precise question. | Klaus: `I told them they'd have it.` Elin: `Which lot did they pay for?` |
| Storm | Maren calls across space; Klaus answers close to her. Wind and rigging are a separate cue. | Maren: `[shouts] You promised to deliver! Let me get us there!` |
| The vote | Cord doesn't accuse him. He waits for Klaus to hear what his name meant. Start untagged. | Cord: `That's your hand. Do you want me to read the rest?` |
| Private aside | Hanne wants the person beside her to hear, not the merchant taking terms across the room. | Hanne: `[whispers] Ask him who'll pay the hands.` |

- Start from an **untagged** read. Add one short bracketed tag at the point where delivery must change; direct the exception more than the whole scene. The provider documents examples such as `[curious]`, `[mischievously]`, `[whispers]`, `[shouts]`, `[laughs]` and `[sighs]`. Natural-language tags can be auditioned, not ruled in as deterministic switches. Do not stack whisper, pace, mood and reaction tags on the same phrase. Avoid audible laughing/crying whenever a reaction in picture will do the work.
- For fast exchanges, shorten written replies and split long speeches on actual shifts. Avoid ellipses between ordinary turns. **Eleven v4 does not use SSML break tags.** For a repeatable exact pause or overlap, edit separate takes at the required frame; a tag cannot guarantee exact duration. Eleven v4 also documents slash-wrapped IPA; use only on the speech copy after verifying the pronunciation, and audition it on the actual voice and surrounding line. Never bake phonetics into captions.
- In Storycraft use **Generate → Audio → Voice**. With a single Voice ID supplied, enter that speaker's text. For multiple speakers leave the Voice ID field empty and use one `VOICE_ID: speech text` line per turn, with real assigned IDs in place of the placeholders. The current client adds each voice ID separately and requests `eleven_v4` with timestamps; it limits a take to 5,000 characters and 40 turns. Keep keys in Settings. This paragraph documents the existing path, not a claim that a particular voice has been tested.
- Keep dialogue, narration and sound effects separate. Check speaker, intelligibility, pronunciation, complete last word, where the answer starts and fit to the picture. Save a selected take with scene/line, model, voice assignment, exact text/tags, asset ID and segment timing. Review an alternative before replacing anything. Keep tags out of native FLUX spoken text. If using audio as a Studio reference, attach the verified audio asset directly; a text mention alone isn't an upload. Mark whether the audio is a voiced performance reference or intended to play in the finished cut.
- FilmCraft is the place to align separate voice and effects with retained wind, crowd or rigging. Storycraft's dialogue **audition** replaces the chosen shot's whole embedded soundtrack for that alternate; use the editable lanes/handoff if the source ambience should stay. No paid calls, cloned voices or existing takes are needed to use this writing guide.

**Sources:** [ElevenLabs model and tag guide](https://elevenlabs.io/docs/help-center/product/core-capabilities/text-to-speech/how-do-audio-tags-work-with-eleven-v3-and-v4) · [Text to Dialogue](https://elevenlabs.io/docs/overview/capabilities/text-to-dialogue) · [Timing response](https://elevenlabs.io/docs/api-reference/text-to-dialogue/convert-with-timestamps) · [Pacing and pronunciation](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices) · [Storycraft voice implementation](https://github.com/venetanji/storycraft/blob/main/src/elevenlabs.rs) · [Storycraft Sequencer and FilmCraft notes](https://github.com/venetanji/storycraft/blob/main/docs/SEQUENCER.md).
