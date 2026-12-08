# Klaus production authoring

Before writing or changing image/video prompts, read
[the mandatory authoring guide](docs/prompt-authoring.md), including its linked
model-specific FLUX guide. This applies to scripts that construct prompts too.

For boat shots and ship-reference selection, also read
[boat references and motion](docs/boat-references.md).

- Describe the shot's visible action and sound. Keep production checklists,
  source recovery, acceptance criteria and API instructions outside the prompt.
- Attach each visible named character's exact selected sheet directly. Inspect
  Storycraft's frozen reference IDs, roles and selected variants before
  submission. Record full original hashes when available; missing downloads
  must not stop authorized Studio generation when its exact selected references
  can be verified. Mark local byte verification pending and keep the bounded
  queue working. An anchor or an @name alone does not replace the attachment.
- Storycraft MCP owns production concepts, shot drafts, references and generation
  records; Canvas edits use the maintained Canvas MCP. Keep camera in its own
  field when supported. FilmCraft owns the accepted edit and mix.
- Preserve complete dialogue and separate narrator/dialogue timeline intervals.
  Never revise an accepted request or receipt to attribute an old take to new prose.
- Follow [the sound workflow](docs/audio-workflow.md): external dialogue/effects
  guide generation, dry sources and individual cues remain editable, and the
  final mix uses the accepted picture clock. FLUX audio stays muted scratch
  unless a specific excerpt is reviewed and selected. Verify actual export mute
  behavior; a "no music" prompt is not sufficient.
- Every new video shot requires its mixed audio guide in that scene's Canvas,
  directly connected to the video node and named by its real audio alias in
  the effective prompt. This includes shots without dialogue. Mix intended
  ambience and Foley with any speech before submission; do not leave a silent
  placeholder attached where scene sound is intended. Preserve dry layers.
- `selected-cut/reviewed-prompts.json` is current authoring. `generation.json`,
  the original project, prompt integrity files and older revisions are historical
  evidence. Explicit historical replay is for reproduction, not new defaults.
- No automatic rerolls or resumption of paused generation during source cleanup.
  Do not commit credentials, signed URLs or bulk media.
- Never drop required sheets to use an explicit first frame. Where Studio
  rejects first-frame plus references, use the scene frame as an ordinary
  image reference alongside the character sheets and record that choice.
- Preserve existing takes, masters, receipts and runtime state. Changed inputs
  require a new preparation/provider ID. Recover ambiguous submissions; never
  buy a second job to check the first. Keep private URLs and databases out of Git.
