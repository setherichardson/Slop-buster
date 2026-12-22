# Motion recipes

SwiftUI (iOS 17+) first, then the web equivalents at the end.

Rules first, from the README §7: springs only, gestures track 1:1, spring on release, stagger only on first appear, haptics on three moments, Reduced Motion turns movement into fades.

Always read Reduced Motion once per view:

```swift
@Environment(\.accessibilityReduceMotion) private var reduceMotion
```

## Haptics helper

```swift
import UIKit

enum Haptics {
    static func select()  { UISelectionFeedbackGenerator().selectionChanged() }            // skip / flip / picker tick
    static func start()   { UIImpactFeedbackGenerator(style: .medium).impactOccurred() }    // Let's go
    static func success() { UINotificationFeedbackGenerator().notificationOccurred(.success) } // workout logged
}
```

iOS 17 also offers `.sensoryFeedback(.selection, trigger: value)` on a view; either is fine, pick one and use it everywhere.

## Swipeable card: drag, tilt, fly off or settle

Behavior reference: open-ui `shots/1959` (Swypn left/right card swipe): the card follows the finger, shows a verdict, rotates and slides off with a spring; buttons do the same thing as the gesture.

```swift
@State private var drag: CGSize = .zero
@State private var flyOut: CGFloat = 0     // -1 left, 1 right, 0 none

var cardGesture: some Gesture {
    DragGesture()
        .onChanged { drag = $0.translation }                  // 1:1, no animation
        .onEnded { v in
            let predicted = v.predictedEndTranslation.width   // a fast flick commits early
            if predicted < -160 { commit(-1) }
            else if predicted > 160 { commit(1) }
            else { withAnimation(Motion.smooth) { drag = .zero } }
        }
}

func commit(_ dir: CGFloat) {
    if reduceMotion {                                          // no travel: crossfade to next
        withAnimation(.easeInOut(duration: 0.2)) { advance(dir) }
        return
    }
    withAnimation(Motion.smooth) { flyOut = dir }              // off screen
    DispatchQueue.main.asyncAfter(deadline: .now() + 0.25) {
        drag = .zero; flyOut = 0
        advance(dir)                                           // left = next, right = accept
    }
}

// on the top card:
.offset(x: drag.width + flyOut * 500, y: drag.height * 0.15)
.rotationEffect(.degrees(Double((drag.width + flyOut * 500) / 30).clamped(to: -8...8)))
```

(`clamped(to:)` is a two-line `Comparable` extension; add it to `Theme.swift`.)

The cards underneath should **rise into place** as the top one leaves: animate their `scale` (0.94 → 0.97 → 1) and `offset.y` with `Motion.smooth`, keyed on the deck index.

## Numbers that roll

```swift
Text(value.formatted())
    .font(Theme.Typeface.hero)
    .contentTransition(.numericText(value: value))
    .animation(Motion.snappy, value: value)
```

Reference: open-ui `snippets/057` (Gentler Streak: digits fall into place out of a soft blur). `.numericText` is the native equivalent; don't hand-roll blur-per-digit.

## Wheel picker for a number (Dropset style)

Reference: open-ui `shots/0416` and `shots/0106`: vertical wheel, values scale and fade toward the center, inertial scroll, snap with a soft spring, summary text updates with a fade.

```swift
ScrollView(.vertical, showsIndicators: false) {
    LazyVStack(spacing: 0) {
        ForEach(values, id: \.self) { v in
            Text(v.formatted())
                .font(Theme.Typeface.hero)
                .frame(height: 88)
                .scrollTransition(.interactive, axis: .vertical) { content, phase in
                    content
                        .opacity(1 - abs(phase.value) * 0.75)
                        .scaleEffect(1 - abs(phase.value) * 0.25)
                }
                .id(v)
        }
    }
    .scrollTargetLayout()
}
.scrollTargetBehavior(.viewAligned)
.scrollPosition(id: $selected)
.frame(height: 88 * 3)
.onChange(of: selected) { _, _ in Haptics.select() }
```

Always pair a wheel with an accessible alternative (`.accessibilityAdjustableAction` that steps the value).

## Press feedback

Use the button styles in `tokens.md` (scale to `Motion.pressScale` with `Motion.snappy`). For a tappable card that isn't a `Button`, wrap it in one with `.buttonStyle(.plain)` and apply the same scale.

## Staggered entrance (first appear only)

Reference: open-ui `shots/0016` (Bevel onboarding: ring draws with a slight overshoot, list items fade and rise in sequence) and `shots/0083` (Gentler Streak recap: activity dots scale up with a staggered delay).

```swift
@State private var appeared = false

ForEach(Array(items.enumerated()), id: \.offset) { i, item in
    Row(item)
        .opacity(appeared ? 1 : 0)
        .offset(y: appeared || reduceMotion ? 0 : 10)
        .animation(Motion.smooth.delay(Double(i) * Motion.stagger), value: appeared)
}
.onAppear { appeared = true }
```

For dense grids (a habit calendar), stagger by **column**, not by cell, or hundreds of delays feel sluggish. Cap total stagger at ~400 ms.

## Ring / bar progress

```swift
Circle()
    .trim(from: 0, to: progress)
    .stroke(Theme.accent, style: StrokeStyle(lineWidth: 10, lineCap: .round))
    .rotationEffect(.degrees(-90))
    .animation(Motion.smooth, value: progress)
```

Draw from 0 on first appear (set progress after `onAppear`); afterwards animate only the change.

## Hold to commit (for destructive or momentous actions)

Reference: open-ui `shots/2036` (Opal: holding fills the pill, label changes to "Keep holding…", then a crisp success state). Use for destructive or momentous actions only. Implement with `LongPressGesture(minimumDuration: 1.2)` + an `onPressingChanged` that animates a fill width with `.linear(duration: 1.2)` (the one place linear is right: it represents time), then `Haptics.success()`.

## Celebration (earned moments only)

Reference: open-ui `shots/0425` (Ladder: fist-bumps burst from the tapped avatar in a loose arc, rotate slightly, fade; the avatar squishes and springs back) and `shots/1843` (Strava: save morphs into a dark "Nice work!" moment, then reveals the detail).

When: a goal completed, a personal best, a milestone. Never on a routine action.
How: a short burst of 8–12 small accent-colored shapes from the button that caused it using `Motion.bouncy`, ~900 ms total, plus `Haptics.success()`. With Reduce Motion: a static "Week complete" badge with a fade.

---

## Web equivalents

**Springs.** CSS has no true spring; use `cubic-bezier(.22,1,.36,1)` ~380 ms for "smooth" and `cubic-bezier(.2,.9,.25,1)` ~260 ms for "snappy". In React, Framer Motion `transition={{ type: "spring", stiffness: 380, damping: 32 }}` ≈ snappy, `{ stiffness: 260, damping: 30 }` ≈ smooth.

**Press.** `.btn:active { transform: scale(.97) }` with the snappy curve.

**Rolling numbers.** Framer Motion `<AnimatePresence mode="popLayout">` keyed on the value, digits sliding 8 px with opacity; or `@number-flow/react`.

**Swipe card.** Framer Motion `drag="x"`, `dragElastic={0.6}`, `onDragEnd` reads `info.velocity.x` / `info.offset.x` to commit; `style={{ rotate: useTransform(x, [-200, 200], [-8, 8]) }}`.

**Stagger.** Framer Motion `variants` with `staggerChildren: 0.05`, child `initial={{ opacity: 0, y: 10 }}` → `animate={{ opacity: 1, y: 0 }}`, first mount only.

**Reduce Motion.** `@media (prefers-reduced-motion: reduce)` in CSS; `useReducedMotion()` in Framer Motion to swap travel for opacity.

**Haptics (web).** `navigator.vibrate(10)` on Android only; skip on iOS web.
