# The back-to-back

Every Slop-buster run ends with the before and after side by side. It's how the person judges the change, and it keeps the agent honest: if the after doesn't look clearly better next to the before, the pass isn't done.

## What it contains

1. **Before** — the screen exactly as it was. Never a re-creation.
2. **After** — the same screen, same content and state, same size.
3. **The changes** — 3–5 numbered lines, highest impact first, each tied to a principle ("One accent: …").
4. **References** — the open-ui IDs you used (`shots/0416`), or "none".

Same data in both. If the before shows "Run 1 of 3", so does the after. Otherwise you're comparing content, not design.

## By medium

**Code (SwiftUI, React, HTML).** Screenshot the before *before* editing (Simulator / Xcode preview / browser at the same viewport). Screenshot the after. Then:

```sh
python3 scripts/side_by_side.py before.png after.png out.png \
  --title "Settings" \
  --notes "1. One accent." "2. Rows, not cards." "3. Hero number."
```

If you can't run the app, build a static HTML mock of both states at the same size and screenshot those, and say that the after is a mock of the code change.

**Design canvas (artboards).** Duplicate the original artboard as `<Screen>Before` before editing. Put `<Screen>After` 80 px to its right on the same row, with a sticky note to the right listing the changes. One row per screen, each with a title above it. Keep the original flow page pointing at the after version.

**Several screens.** One back-to-back per screen, in the order a person meets them. Put the one with the biggest change first.

## Reporting

In the reply: one or two lines per screen on what changed, then where to see it (link, file or canvas page). Don't describe the images at length; they speak for themselves.
