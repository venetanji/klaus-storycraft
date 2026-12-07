# Klaus production authoring

Before writing or changing image/video prompts, read
[the mandatory authoring guide](docs/prompt-authoring.md), including its linked
model-specific FLUX guide. This applies to scripts that construct prompts too.

For boat shots and ship-reference selection, also read
[boat references and motion](docs/boat-references.md).

- Describe the shot's visible action and sound. Keep production checklists,
  source recovery, acceptance criteria and API instructions outside the prompt.
- Attach each visible named character's exact selected sheet directly. Inspect
  Storycraft's frozen reference IDs, hashes, roles and selected variants before
  submission. An anchor or an @name alone does not replace that attachment.
- Storycraft MCP owns production concepts, shot drafts, references and generation
  records; Canvas edits use the maintained Canvas MCP. Keep camera in its own
  field when supported. FilmCraft owns the accepted edit and mix.
- Preserve complete dialogue and separate narrator/dialogue timeline intervals.
  Never revise an accepted request or receipt to attribute an old take to new prose.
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
