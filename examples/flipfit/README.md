# Example: Flipfit

[Flipfit](https://github.com/setherichardson/Flipfit) is a one-screen SwiftUI workout app: open it, get today's card (a run or a kettlebell workout), go. It was generated quickly and then put through Slop-buster, screen by screen.

The audit found the same handful of problems everywhere: **two accent colors** (orange for runs, lime for kettlebells) on every card, border and button; **no hero** (the key number buried in a gray line); **boxes around everything**; and **no motion system**.

## Today
![Today](today.png)

## Check-in
![Check-in](check-in.png)

## Setup
![Setup](setup.png)

## What changed in the code
- A `Theme` v2 (one accent, three text strengths, hairline, `Typeface`, `Space`, `Radius`, `Motion`, `Haptics`, `SectionLabel`, `Hairline`) added beside the old tokens so unmigrated screens kept compiling.
- The card became monochrome; runs and kettlebells are told apart by icon. Lime means act or done.
- Swipe commits on the predicted end, the card flies off, cards underneath rise, haptics fire on skip / start / logged, and Reduce Motion crossfades.
- Profile went from seven stacked cards to labeled sections with hairline rows; the grid fills in column by column on first appear.

References used: open-ui `shots/1959` (card swipe), `shots/0106` and `shots/0416` (Dropset numerals), `snippets/068` (Strong one-tap check), `shots/0083` (Gentler Streak recap), `shots/0016` (Bevel ring).
