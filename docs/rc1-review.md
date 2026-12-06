# Klaus project RC1 review

This document records the earlier v2 production. [Current contest cut and replay instructions](../selected-cut/README.md)

Once published, use this repository's `0.0.1-rc1` tag with the same tag in the
private `venetanji/storycraft` application repository. This project tag contains
the portable v2 archive, production handoff, optional pacing audition and
provisional storyworld/episode board. It contains no media or provider session.

From the project checkout, Python 3.11+ and the standard library are sufficient
for the offline checks:

```sh
sha256sum --check SHA256SUMS
python3 tools/portable_project.py validate
python3 -m unittest discover -s tests -v
```

Expected portable validation: 9 scenes, 17 shots, 334 source prompt records,
908 integrity fields, 4,320 frames / 180 seconds, 0 assets and 0 jobs. The
default test run skips the private original-source comparison and native
executable checks. To include the latter, set `STORYCRAFT_CHECKER` to the built
Storycraft executable from the matching application tag and rerun the tests.
Its `--check-project` path validates the import schema without importing into
the live workspace. Do not point this variable at a desktop launch wrapper.

Review these documents as distinct deliverables:

- [Production handoff](production-handoff.md): master selection and editorial
  acceptance; it does not approve or publish a screener.
- [Pacing audition](trailer-pacing-audition.md): an unrendered manual prompt pack
  for a separate clone, with duration targets and reference checks.
- [Storyworld](../storyworld/README.md) and [episode board](../writing/episode-board.md):
  proposed reusable concepts and story choices, with record/fiction limits.

These proposals do not replace the accepted v2 cut. New casting, images, video,
dialogue and their timing remain subject to review; no new cut has been rendered
by this integration. Fresh-account reconstruction remains incomplete: see
[Fresh account](../FRESH-ACCOUNT.md) for the unresolved clean inputs and current
reexecution limits. Keep any authorized future rebuild in its own workspace and
preserve the selected original takes.
