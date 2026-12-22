# Slop-buster

**AI can generate a UI in seconds. It usually looks like it.** Too many colors, a box around everything, every label the same size, gradients and emoji doing the work that hierarchy should do, motion that's either missing or everywhere.

Slop-buster is a skill for Claude (and any agent that reads skills) that takes a generated or existing interface and refines it to prosumer quality — the restraint of apps like Ladder, Dropset, Things or Linear — then **shows you the before and after, back to back.**

The rule behind almost every fix: **the content is loud, the chrome is quiet.** Most of the improvement comes from taking things away.

![Flipfit Today: before and after](examples/flipfit/today.png)

---

## The principles

Eight dimensions. Each has a short rule and the slop it replaces.

### 1. Color — one accent, and earn it
- A near-neutral ground and **one** accent color. The accent means *act* or *done*: the primary button, progress, a completed check. If something is accent-colored and is neither, make it white/black or gray.
- Categories (types, tags, sections) are told apart by **icon and label**, not by giving each its own color.
- Text at three strengths: primary, secondary (~60%), tertiary (~38%). Never accent-colored body text.
- No gradients, glows or tinted card fills by default. One low-opacity "spotlight" fill per screen, at most.

*Slop it replaces:* a different color per card, colored borders, rainbow icon tiles, gradient buttons.

### 2. Restraint — remove before you add
- **One primary action per screen.** Everything else is secondary (ghost, text or icon).
- Each screen answers one question. If an element doesn't help answer it, move it or cut it.
- Delete helper text that restates the controls ("Tap the button below to continue").
- Icons must identify something or be a control. No decorative icon tiles.

*Slop it replaces:* three equal buttons, "pro tips", badges on everything, icons as decoration.

### 3. Hierarchy — make one thing the hero
- Every screen has **one hero**: a title or a number that's visibly the largest thing.
- Numbers that matter are big and tabular, with a small secondary unit beside them ("20" + "min").
- At most three text levels per block: small-caps label (tertiary), value (primary), note (secondary).
- Left-align almost everything. Center only empty states and celebrations.

*Slop it replaces:* a big page title competing with a big card title, the key number buried in a gray line.

### 4. Whitespace — 8-point rhythm, generous outside, tight inside
- Screen margins 20, section gaps 32, inside a group 12, label-to-value 4.
- When a screen feels cluttered, the fix is **more space and fewer containers**, not smaller type.
- No double padding (a padded card inside a padded stack).

### 5. Layout — rows and hairlines; cards only for objects
- Lists, stats, settings and history are **rows separated by hairlines**, not stacks of rounded boxes.
- A card is for **a thing you act on as a unit**. That's it.
- Primary actions sit in the thumb zone on action screens. Anchors stay put when content changes.

*Slop it replaces:* seven stacked rounded cards on one screen.

### 6. Components — few, consistent
- Primary: a solid capsule, 56 tall. Secondary: a ghost capsule or plain text. Icon buttons: 44 pt circles.
- Rows ≥ 56 pt, tap targets ≥ 44 pt.
- Number entry: a big numeral with a wheel or round − / + — not a row of chips.
- Selection is neutral (white fill, dark text), so the accent stays reserved for the action.

### 7. Motion — physical, quick, purposeful
- Springs, not linear easing. Nothing over 0.5 s except an earned celebration.
- Gestures track the finger 1:1; the spring happens on release. Buttons do what the gesture does.
- Numbers roll instead of jumping. Entrances fade and rise 8–12 px, staggered 40–60 ms, **first appearance only**.
- Haptics on three moments at most: select, start, success.
- Every motion has a Reduce Motion path: crossfades, no travel.
- Celebrate rarely — only for something earned.

### 8. Tone — a calm expert
- Short. Second person. Sentence case. One idea per line.
- Encouraging, not hype. No exclamation marks or emoji in UI copy.
- Numbers carry the message; words frame them: "3 of 5 mi this week".
- Failure is neutral and forward-looking: "Didn't finish. We'll hold it next week."

**Order of fixes:** hierarchy and color first, then layout and restraint, then components, then motion. Fix the stillness before adding movement.

---

## How it works

1. **Capture the before.** Screenshot, mockup artboard or the code as it is now.
2. **Audit** against the [checklist](references/checklist.md): every dimension gets pass / needs work, with the exact element. Pick the 3–5 highest-impact changes.
3. **Find a reference** in [open-ui](https://github.com/21ar/open-ui) — real recordings from ~750 apps — using the [pattern map](references/open-ui-map.md). Note what you observed separately from what you'll choose.
4. **Implement**: tokens first, then shared components, then the screen, then motion.
5. **Verify** with the checklist again: Reduce Motion, Dynamic Type / zoom, contrast, tap targets.
6. **Show the back-to-back** ([how](references/before-after.md)): before and after side by side, with the numbered changes and the references used.

Works on SwiftUI, React / HTML / Tailwind, and design canvases. Token and motion recipes are in [references/tokens.md](references/tokens.md) and [references/motion.md](references/motion.md).

## Use it

**Claude Code / any repo:** copy this folder to `.claude/skills/slop-buster/` in your project, then ask: *"Run slop-buster on the settings screen."*

**Claude app:** zip this folder (with `SKILL.md` at the top level of the folder) and add it as a skill.

**The generate → bust loop:** have AI generate a screen however you like (v0, Lovable, Claude, Figma Make), drop it in, and run Slop-buster on it. You get the refined screen and the back-to-back.

## In this repo

| Path | What |
|---|---|
| `SKILL.md` | The workflow the agent follows. |
| `references/checklist.md` | The audit, one line per rule. |
| `references/tokens.md` | A default token set (CSS, Tailwind, SwiftUI) built on these rules. |
| `references/motion.md` | Spring, gesture, numeral, stagger and haptic recipes (SwiftUI + web). |
| `references/open-ui-map.md` | Which real-app recordings to study for which pattern. |
| `references/before-after.md` | How to present the back-to-back. |
| `scripts/fetch_open_ui.sh` | Pull only the open-ui guides and app folders you need (the full repo is ~5 GB). |
| `scripts/frames.sh` | Turn a recording into a contact sheet of stills. |
| `scripts/side_by_side.py` | Compose a labeled before/after image. |
| `examples/flipfit/` | A full worked example: five screens of a SwiftUI workout app. |

## Credits

Reference recordings: [open-ui](https://github.com/21ar/open-ui) by 21ar. That repo has no license file, so Slop-buster only points to it; it doesn't copy its code, images or video. Study the behavior, write your own.
