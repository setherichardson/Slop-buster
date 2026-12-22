---
name: slop-buster
description: Audit and refine an AI-generated or existing interface (SwiftUI, React/HTML/Tailwind, or a design canvas) to prosumer quality — color, restraint, hierarchy, whitespace, layout, components, motion and tone — using real-app recordings from open-ui as reference, and always finish with a before/after back-to-back. Use for "polish this", "make it feel premium", "de-slop", "refine this screen", or any UI review.
---

# Slop-buster

Generated UI tends to fail the same way: too many colors, a box around everything, no hero, no rhythm, motion missing or everywhere. This skill fixes that by **removing** more than adding, and proves it with a before/after.

The rules are in `README.md` (eight principles). Read them first, every time.

## Files

| File | Read it when |
|---|---|
| `README.md` | Always, first: the eight principles. |
| `references/checklist.md` | To audit the before, and to verify the after. |
| `references/tokens.md` | Before touching any color, font, spacing, radius or duration. |
| `references/motion.md` | Before writing any animation, gesture or haptic. |
| `references/open-ui-map.md` | To find a real-app recording for the pattern you're fixing. |
| `references/before-after.md` | To present the result. Required. |
| `scripts/fetch_open_ui.sh` | To pull just the open-ui guides and app folders you need. |
| `scripts/frames.sh` | To see a recording as a strip of stills. |
| `scripts/side_by_side.py` | To compose the before/after image. |
| `examples/flipfit/` | A worked example, if you want to see the bar. |

## Workflow

1. **Capture the before, untouched.** Screenshot it, copy the artboard, or save the current file. You'll need it for the back-to-back. Never edit the only copy.

2. **Learn the target.** Read the screen's code or artboard and the project's existing tokens, if it has any. If the person named a north-star app ("like Ladder"), look it up in open-ui before deciding anything.

3. **Audit.** Go through `references/checklist.md`. Mark every dimension pass / needs work, naming the element. Then pick the **3–5 changes with the most impact**, in order. Hierarchy and color go before motion: fix the stillness first. If a change is large (navigation, removing a feature, a new accent) and the person is present, say it in two lines before doing it.

4. **Reference.** Pick one or two entries from `references/open-ui-map.md` that match the pattern and the input method. `scripts/fetch_open_ui.sh <App>` → `scripts/frames.sh <video.mp4>` → look at the sheet. Keep what you **observed** separate from what you **choose**: recordings show behavior, not exact curves, fonts or tokens.

5. **Implement, in this order:**
   1. Tokens (one accent, three text strengths, hairline, spacing scale, radii, motion constants). Adopt the project's existing tokens where they agree with the principles; add `references/tokens.md` defaults where they don't exist.
   2. Shared components (primary / ghost buttons, section label, row, hairline, big-number stat).
   3. The screen.
   4. Motion and haptics last.

   Don't change product behavior or content unless asked: this is about how it looks, moves and reads. Copy edits are in scope only for tone (§8).

6. **Verify.** Re-run the checklist on the after. Check Reduce Motion, large text / zoom, 4.5:1 contrast, 44 pt targets, narrow width. If you can't compile or run (no toolchain), read the diff line by line for errors and say it's unverified.

7. **Show the back-to-back.** Follow `references/before-after.md`: before and after side by side, the numbered changes beside them, the open-ui IDs used. This step is not optional.

## Guardrails

- **open-ui has no license file.** Study it; never copy its source, images, icons or video into a project.
- **Don't wear another brand.** Borrow principles and behavior, not a company's colors, wordmarks or illustrations.
- **One idea per screen.** If a change adds a second accent, a second primary button or a new card style, it's probably wrong.
- **Celebrate rarely.** Bursts and confetti only for an earned moment.
- **Keep the person's edits.** If they changed the screen by hand since you last saw it, their changes win unless the request says otherwise.
