# Build notes — Finance Modeling Course Library (Report No. 07)

Rebuild (safe to re-run):

    python3 build/build.py        # regenerates chapters/, img/, downloads/, visuals/, index.html, search-index.json
    python3 build/check_links.py  # internal link + anchor check (exit 1 on any break)

Inputs read at build time (outside this repo):

- Courses: `$FML_COURSES` (default `<project>/courses/`): `modules/*.md`, `build/*.pdf`, `build/img/*.png`, `models/*.xlsx`.
- Visuals: `$FML_VISUALS` (default `<project>/studylab/visuals/`). If `manifest.json` exists there
  (`[{course, module, file, kind: animation|gif|chart, title, caption, alt}]`, `file` relative to that folder),
  each file is copied to `visuals/` and rendered into the chapter's `<section id="visuals">`.
  Animations (`kind: animation` or `.html` files) embed as an auto-height iframe; others as a figure.
  `visuals/` is wiped and re-copied on each build, so put new visuals in the source folder, not here.
- Free resources: `$FML_RESOURCES` (default `<project>/studylab/data/resources.json`) is copied to
  `data/resources.json`. `js/extras.js` renders it into `<section id="free-resources">` at runtime
  (keys may be the chapter slug or `<course dir>/<module stem>`). Nothing renders if absent.

Hand-written per-chapter study data: `build/learn_data.py`. Retrieval questions and drill cards come
from each module's quiz and answer key. `lab/index.html` is written only if missing.
