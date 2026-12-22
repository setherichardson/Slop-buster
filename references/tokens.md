# Tokens

A default token set built on the principles. If the project already has tokens, keep its names and values wherever they agree with the principles, and only add or change what doesn't. Every color, font size, space, radius and duration in a component comes from tokens; no raw values.

## The contract

| Token | Dark default | Light default | Rule |
|---|---|---|---|
| `bg` | `#0A0A0C` | `#FAFAF8` | Ground. Near-neutral, never pure black/white for large areas. |
| `surface` | `#141417` | `#FFFFFF` | Raised: cards, sheets. Max two elevation levels per screen. |
| `surface-2` | `#1D1D21` | `#F1F1EE` | Controls on a surface (icon buttons, segmented). |
| `hairline` | `rgba(255,255,255,.08)` | `rgba(0,0,0,.08)` | Dividers, 0.5–1 px. Borders rarely. |
| `text` | `#F5F5F2` | `#121214` | Primary. |
| `text-2` | `rgba(255,255,255,.60)` | `rgba(0,0,0,.60)` | Secondary. |
| `text-3` | `rgba(255,255,255,.38)` | `rgba(0,0,0,.42)` | Tertiary: labels, captions. Check 4.5:1 for small text; bump if it fails. |
| `accent` | brand | brand | **The one accent.** Act / done only. |
| `on-accent` | `#0A0A0C` | per contrast | Text on the accent. |
| `spotlight` | accent at 8% | accent at 10% | One low-opacity fill per screen max. |
| `danger` | `#FF6B5E` | `#D93A2B` | Destructive only. |

Pick the accent from the brand. If there's none, choose one saturated hue that passes 3:1 against `bg` for large shapes and pair it with `on-accent` text that passes 4.5:1.

**Type** (system font: SF Pro / Inter / the brand's text face; never a "rounded" display face by default)

| Token | Size / weight | Use |
|---|---|---|
| `hero` | 64–72 / bold, tabular | The one big number. |
| `numeral` | 34 / bold, tabular | Secondary stats. |
| `large-title` | 34 / bold | Screen title, when there's no hero number. |
| `title` | 22 / semibold | Card titles. |
| `headline` | 17 / semibold | Buttons, row titles that need weight. |
| `body` | 17 / regular | Rows, paragraphs. |
| `subhead` | 15 / regular | Secondary lines. |
| `caption` | 13 / regular | Notes. |
| `label` | 12 / semibold, uppercase, +0.08em | Section labels. |

**Space** `4 · 8 · 12 · 16 · 20 (margin) · 24 · 32 (section) · 48`
**Radius** card `24`, control `14`, chip/button = full capsule
**Size** tap `44`, button `56`, row `56`
**Motion** snappy = spring(0.32 s, damping 0.86) · smooth = spring(0.45 s, 0.9) · bouncy = spring(0.5 s, 0.68, celebrations only) · stagger `50 ms` · press scale `0.97`

## CSS

```css
:root {
  --bg: #0A0A0C; --surface: #141417; --surface-2: #1D1D21;
  --hairline: rgba(255,255,255,.08);
  --text: #F5F5F2; --text-2: rgba(255,255,255,.6); --text-3: rgba(255,255,255,.38);
  --accent: #CFF24A; --on-accent: #0A0A0C; --spotlight: color-mix(in srgb, var(--accent) 8%, transparent);
  --danger: #FF6B5E;
  --font: -apple-system, "Inter", system-ui, sans-serif;
  --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px; --margin: 20px; --s-6: 24px; --section: 32px; --s-8: 48px;
  --r-card: 24px; --r-control: 14px;
  --ease-snappy: cubic-bezier(.2,.9,.25,1); --dur-snappy: 260ms;
  --ease-smooth: cubic-bezier(.22,1,.36,1); --dur-smooth: 380ms;
}
.num { font-variant-numeric: tabular-nums; }
.label { font-size: 12px; font-weight: 600; letter-spacing: .08em; text-transform: uppercase; color: var(--text-3); }
.hairline { height: .5px; background: var(--hairline); }
.btn-primary { height: 56px; border-radius: 999px; background: var(--accent); color: var(--on-accent); font: 600 17px var(--font); transition: transform var(--dur-snappy) var(--ease-snappy); }
.btn-primary:active { transform: scale(.97); }
.btn-ghost { height: 56px; border-radius: 999px; background: transparent; color: var(--text); border: 1px solid rgba(255,255,255,.16); }
@media (prefers-reduced-motion: reduce) { * { transition-duration: 1ms !important; animation-duration: 1ms !important; } }
```

## Tailwind (v3/v4 theme extension)

```js
theme: { extend: {
  colors: { bg: '#0A0A0C', surface: '#141417', 'surface-2': '#1D1D21', accent: '#CFF24A', 'on-accent': '#0A0A0C',
            text: { DEFAULT: '#F5F5F2', 2: 'rgba(255,255,255,.6)', 3: 'rgba(255,255,255,.38)' },
            hairline: 'rgba(255,255,255,.08)' },
  borderRadius: { card: '24px', control: '14px' },
  spacing: { margin: '20px', section: '32px' },
}}
```

Watch for the generated-UI tells and replace them: `bg-gradient-*`, `shadow-xl` on everything, `rounded-2xl border` on every block, `text-indigo-*` / `text-purple-*` defaults, multiple `bg-*-500` accents.

## SwiftUI

```swift
enum Theme {
    static let bg = Color(hex: 0x0A0A0C), surface = Color(hex: 0x141417), surface2 = Color(hex: 0x1D1D21)
    static let hairline = Color.white.opacity(0.08)
    static let text = Color(hex: 0xF5F5F2), textSecondary = Color.white.opacity(0.6), textTertiary = Color.white.opacity(0.38)
    static let accent = Color(hex: 0xCFF24A), onAccent = Color(hex: 0x0A0A0C)
    static let spotlight = accent.opacity(0.08)

    enum Typeface {   // not `Type`: `Theme.Type` is Swift's metatype syntax
        static let hero = Font.system(size: 64, weight: .bold).monospacedDigit()
        static let numeral = Font.system(size: 34, weight: .bold).monospacedDigit()
        static let largeTitle = Font.system(.largeTitle).weight(.bold)
        static let title = Font.system(.title2).weight(.semibold)
        static let headline = Font.system(.headline)
        static let body = Font.system(.body)
        static let subhead = Font.system(.subheadline)
        static let caption = Font.system(.footnote)
        static let label = Font.system(.caption).weight(.semibold)   // + .tracking(0.8).textCase(.uppercase)
    }
    enum Space { static let xxs: CGFloat = 4, xs: CGFloat = 8, s: CGFloat = 12, m: CGFloat = 16, margin: CGFloat = 20, l: CGFloat = 24, section: CGFloat = 32, xl: CGFloat = 48 }
    enum Radius { static let card: CGFloat = 24, control: CGFloat = 14 }
    enum Size { static let tap: CGFloat = 44, button: CGFloat = 56 }
}

enum Motion {
    static let snappy = Animation.spring(response: 0.32, dampingFraction: 0.86)
    static let smooth = Animation.spring(response: 0.45, dampingFraction: 0.9)
    static let bouncy = Animation.spring(response: 0.5, dampingFraction: 0.68)
    static let stagger = 0.05
    static let pressScale: CGFloat = 0.97
}

struct PrimaryButtonStyle: ButtonStyle {
    var color: Color = Theme.accent
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(Theme.Typeface.headline).foregroundStyle(Theme.onAccent)
            .frame(maxWidth: .infinity, minHeight: Theme.Size.button)
            .background(color, in: Capsule())
            .scaleEffect(configuration.isPressed ? Motion.pressScale : 1)
            .animation(Motion.snappy, value: configuration.isPressed)
    }
}

struct GhostButtonStyle: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(Theme.Typeface.headline).foregroundStyle(Theme.text)
            .frame(maxWidth: .infinity, minHeight: Theme.Size.button)
            .overlay(Capsule().strokeBorder(Color.white.opacity(0.16), lineWidth: 1))
            .contentShape(Capsule())
            .scaleEffect(configuration.isPressed ? Motion.pressScale : 1)
            .animation(Motion.snappy, value: configuration.isPressed)
    }
}

struct SectionLabel: View {
    let text: String
    var body: some View {
        Text(text).font(Theme.Typeface.label).tracking(0.8).textCase(.uppercase).foregroundStyle(Theme.textTertiary)
    }
}

struct Hairline: View {
    var body: some View { Rectangle().fill(Theme.hairline).frame(height: 0.5) }
}
```

`Color(hex:)` is a three-line extension; add it if the project lacks one.
