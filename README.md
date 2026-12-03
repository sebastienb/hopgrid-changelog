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

`changelog.json` is what the app and the website show. hopgrid.app passes it on from this
repository's `main` branch, so a push is live within a few minutes.

- Add a release at the top of `releases` once its build is on TestFlight or the App Store,
  with the build's real number. The app shows a release only on that build or a newer one.
- `id` never changes once published: the app uses it to know which release it has shown.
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
