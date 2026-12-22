# Pattern → open-ui references

[open-ui](https://github.com/21ar/open-ui) holds interaction recordings from ~750 apps, each with a `DESIGN.md` guide. Paths are from that repo's root; cite entries by section ID (`shots/0416`).

The repo has **no license file**: study behavior and look; never copy its Swift snippets, images or video.

## Looking things up

1. `guides/apps/<app>/DESIGN.md`: the app's summary, interaction vocabulary and entries.
2. `guides/<section>/<id>/DESIGN.md`: one recording's behavior, tags, sampled colors and checks.
3. `library/by-app/<App Name>/<section>/<id-slug>/video.mp4` (+ `image-*.png`; `source.swift` for snippets).
4. `browse/tag-*.md`: every entry with a tag (Card Stack, Counter, Confetti, Streak, Spring Physics, Swipe, Progress, Checkmark…).
5. `guides/index.json`: machine lookup.

`scripts/fetch_open_ui.sh Dropset Ladder` pulls guides plus just those apps.

## Restraint benchmarks

| App | Guide | Why |
|---|---|---|
| Dropset | `guides/apps/dropset-6e47ad73` | Near-monochrome dark UI, huge numerals, hairlines, one white pill. |
| Ladder | `guides/apps/ladder-0bf3d1de` | Black + one neon accent used sparingly; one earned celebration. |
| Things 3 | `guides/apps/things-3-27b318a2` | Calm list UI, motion that explains. |
| Linear | `guides/apps/linear-af502f2b` | Dense but quiet; hierarchy through type, not boxes. |
| Opal | `guides/apps/opal-13dc0b64` | Premium commit moments and streaks. |
| Bevel | `guides/apps/bevel-a2a7fc6a` | Springy onboarding, rings that draw. |
| Gentler Streak | `guides/apps/gentler-streak-20654782` | Data recaps that reveal with rhythm. |

## By pattern

| Pattern | References | What to take |
|---|---|---|
| Swipeable card deck | `shots/1959` (Swypn) · `browse/tag-card-stack-*.md` | Card tracks the finger, tilts, flies off on a spring; buttons mirror the gesture; next card rises. |
| Tabs that slide content | `snippets/047`, `shots/1601` (Dropset) | Label brightens instantly; content slides; soft resistance at the ends. |
| Number entry | `shots/0416`, `shots/0106`, `shots/0407` (Dropset) | Wheel with center scale and fade, snap, big tabular numerals. |
| Data graph | `shots/0541` (Dropset) · `shots/0081` (Gentler Streak) | Scrub with a sticky big-number tooltip; line morphs between ranges. |
| One-tap log / check | `snippets/068` (Strong) | Crisp state change on a single tap. |
| Hold to confirm | `shots/2036` (Opal) | Fill over time, label changes, crisp success state. |
| Onboarding | `shots/0416` (Dropset) · `shots/0016` (Bevel) | One big question per screen; ring draws with slight overshoot; list staggers in. |
| Recap / stats reveal | `shots/0083` (Gentler Streak) | Dots scale in with stagger; bars grow left to right. |
| Number roll / counter | `snippets/057` (Gentler Streak) · `browse/tag-counter-*.md` | Digits settle into place; the value is the hero. |
| Streak | `shots/2195` (Opal) · `browse/tag-streak-*.md` | Small, alive, stoppable idle motion. |
| Earned celebration | `shots/0425` (Ladder) · `shots/1843` (Strava) · `shots/2160` (Opal) | Short burst from the source of the action; rare. |
| Menus and settings | `snippets/157`, `shots/0643` (Strong) · `snippets/040` (Bevel) | Nested pages slide; dimmed backdrop; tap outside closes. |
| Bottom sheet / start flow | `shots/1625` (Strong) | Sheet out, session in, clear hierarchy change. |

Fitness and health apps worth a look: Strong, Strava, Whoop, Oura, Nike Run Club, Nike Training Club, Peloton, Apple Fitness, MacroFactor.
