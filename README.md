# Hopgrid changelog and feedback

[Hopgrid](https://hopgrid.app) is a MeshCore app for iPhone and iPad. This repository holds
its release notes and is the place to report a problem or ask for a feature.

- **Read the changelog:** <https://hopgrid.app/changelog/>, or What's New in the app
  (Settings › About).
- **Report a bug or ask for a feature:** open an
  [issue](../../issues/new/choose). Please leave out personal messages, precise locations and
  your radio's keys.

The app's source code is not in this repository.

## For maintainers

Every release is one file in `releases/`, named `<id>.json`. Files are added, not replaced, so
the folder is the whole history. `changelog.json`, which the app and the website read, is built
from them by `tools/build_feed.py` and is never edited by hand. hopgrid.app passes it on from
this repository's `main` branch, so a push is live within a few minutes. A GitHub Action
rebuilds the file if a push forgot to, and keeps one GitHub Release per release file.

Releases are published by the app's own repository: when a change is merged there, a workflow
waits for the build, reads its number from App Store Connect and pushes the release file and
the rebuilt `changelog.json` here. To add or correct one by hand:

1. Add or edit `releases/<id>.json` (copy the newest one for the shape).
2. Run `python3 tools/build_feed.py` and commit both files.
3. Push to `main`.

In a release file:

- `id` never changes once published: the app uses it to know which release it has shown, and
  which one it is itself. The app carries a copy of its own entry under the same `id`.
- `build` is the first build that has these changes. An app on that build or a newer one lists
  the release as its own; an app on an older build shows it as an update that is out. It may
  be corrected here after the build is known.
- `channel` is `beta` (TestFlight) or `release` (App Store). App Store users see only
  `release` entries.
- `featured: true` makes the app show the release by itself after the update. Leave it out
  for small builds.
- `sections` have `kind` `new`, `improved` or `fixed`; each item has `text` and may have a
  `title`. Text is shown as plain text.
- `testing` lists what beta testers are asked to try. It is shown only on TestFlight builds.

### Pictures and animations

An item may have `"media": {"path": "media/80/offline-maps.mp4", "alt": "…", "width": 1206, "height": 2622}`.

- Files go under `media/`, in a folder per build. Names use letters, digits, `-`, `_` and `.` only.
- Pictures: `.jpg`, `.png`, `.heic` or `.webp`, at most 1 MB.
- Animations: prefer a short `.mp4` with **no audio track** (it plays silent and looping);
  `.gif` also works. At most 5 MB.
- `alt` says what it shows, for VoiceOver. `width` and `height` (in pixels) keep the page
  from jumping while the file loads; give them for every video.
- A file that is missing or too large is left out; the note still shows.
