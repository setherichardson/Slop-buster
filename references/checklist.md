# Checklist

Use it twice: to audit the before, and to verify the after. Mark each line **pass** or **needs work** and name the element.

## 1. Color
- [ ] Exactly one accent, and every accent element means *act* or *done*.
- [ ] Categories told apart by icon/label, not by their own colors.
- [ ] Text uses three strengths (primary / ~60% / ~38%); no accent-colored body text.
- [ ] At most one tinted "spotlight" fill; no gradients or glows by default.
- [ ] No raw color values in components; all from tokens.

## 2. Restraint
- [ ] One primary action.
- [ ] No helper text that restates what the controls already say.
- [ ] No decorative icons; every icon identifies or acts.
- [ ] Nothing you could delete without losing meaning.

## 3. Hierarchy
- [ ] One clear hero (title or numeral), visibly the largest thing.
- [ ] Important numbers are big, tabular, with a smaller secondary unit.
- [ ] ≤ 3 text levels per block; section labels are small caps, tertiary.
- [ ] Eye path: top-left → hero → primary action, nothing competing.

## 4. Whitespace
- [ ] On an 8-pt rhythm: margins 20, sections 32, groups 12 (or the project's tokens).
- [ ] ≥ 24 pt around the hero.
- [ ] No double padding.

## 5. Layout
- [ ] Lists and stats are rows with hairlines, not stacked boxes.
- [ ] Cards only for things acted on as a unit.
- [ ] Primary action within thumb reach on action screens.
- [ ] Anchors stay put when content changes.
- [ ] Works at narrow width (375 pt / 360 px) and large text.

## 6. Components
- [ ] Shared button styles: solid primary capsule, ghost secondary, 44 pt icon buttons.
- [ ] Number entry is a big numeral with wheel or round − / +, not chips.
- [ ] Selection is neutral; the accent is saved for the action.
- [ ] Rows ≥ 56 pt; tap targets ≥ 44 pt.
- [ ] Every control has an accessible name, icon-only buttons included.

## 7. Motion
- [ ] Springs, not linear (except time fills like hold-to-confirm).
- [ ] Gestures track 1:1, spring on release; buttons mirror gestures.
- [ ] Numbers roll.
- [ ] Entrance stagger only on first appear, total ≤ 400 ms.
- [ ] Haptics only on select / start / success.
- [ ] Reduce Motion path: crossfades, no travel, static celebration.

## 8. Tone
- [ ] Short, second person, sentence case.
- [ ] No exclamation marks or emoji in UI copy.
- [ ] Numbers carry the message.
- [ ] Failure copy is neutral and forward-looking.

## Scoring
Count needs-work lines per dimension. Fix the worst dimension first — except **hierarchy and color always go before motion.**
