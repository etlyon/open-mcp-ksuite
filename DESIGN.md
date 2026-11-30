# Design: the connect window

One small card per step, centred on the page. Fewest words; nothing a person has to decode. Pictures of every step, with example data: [docs/design/](docs/design/).

```
┌───────────────────────────────────────────┐  ← 3 px accent line
│ (C) Claude · kSuite                       │  ← circle: the assistant's initial
│                                           │
│ Connect kSuite to Claude                  │  ← title
│ Claude will use kSuite as you, with       │  ← one lead line
│ your own rights — nothing more.           │
│                                           │
│ Next:                                     │
│ 1. Open Infomaniak ↗                      │
│ 2. Create a token with user_info,         │
│    workspace:mail and workspace:calendar  │
│ 3. Paste it below                         │
│                                           │
│ API token                                 │
│ [ Paste your token here                 ] │  ← the example is inside the box
│ [               Connect                 ] │
│                 Not now                   │
│                                           │
│        English  Français  Deutsch         │
│        kSuite connector · open source     │  ← links to the source code
└───────────────────────────────────────────┘
```

## The steps

| # | Step | Title | Content | Buttons |
|---|---|---|---|---|
| 1 | Token | **Connect kSuite to {Assistant}** | the lead line; the **Next:** box: 1. Open Infomaniak ↗ (Infomaniak's own API token page, new tab) 2. Create a token with user_info, workspace:mail and workspace:calendar 3. Paste it below; the box "API token" | **Connect** · Not now |
| 2 | Connected | **kSuite is connected to {Assistant}.** (green) | "Signed in as {name} ({email})"; "You can go back to {Assistant} now."; small "Not the right account? Delete the token in Infomaniak, then connect again." The page returns to the assistant by itself. | Back to {Assistant} |
| 3 | Didn't connect | **kSuite didn't connect. Nothing was changed.** (orange) | one line saying why and what to do, e.g. "Infomaniak refused this token. Make a new one and paste it again." | **Try again** · Not now |

kSuite works by account on Infomaniak's own servers, so the window never asks for an address.

Only for an assistant the connector does not know, one more step before 2: **Allow "{name}"?**, with *"{name}" ({return host}) wants to use your kSuite. It is not an assistant we know: continue only if you added it yourself.* and *It will read and change what you can in kSuite, as {who}.*, then **Allow** · Not now. For a known assistant, pressing Connect is the consent.

## Words

- One title, one lead line, one action. No paragraph a person must read to succeed.
- Examples live inside the boxes.
- Green title = connected, orange title = didn't connect. Colours are for status only.
- No raw identifiers: a person's name and email, or nothing.
- Infomaniak's own words: *Create a token* / *Créer un token* / *Token erstellen*, *API token* / *Token API* / *API-Token*. In French "token" is masculine (*Collez-le*), in German neuter (*das Token*).
- English, French and German for every word; the switch keeps the person on the same step.

## Colours and sizes

Dark is the default; light follows the system setting.

| Token | Dark | Light | Used for |
|---|---|---|---|
| page | `#101116` | `#F2F3F5` | page background |
| card | `#181B20` | `#FFFFFF` | the card |
| inset | `#1F242B` | `#F2F4F7` | the Next: box, input boxes |
| text | `#ECEDEF` | `#15181D` | titles and body |
| muted | `#9BA0A8` | `#5B616B` | lead line, "Not now", labels |
| foot | `#8F959E` | `#6B717B` | the small foot line |
| blue | `#5B97F5` | `#5B97F5` | main button (text `#101116`), links (light `#2F6FD6`) |
| green | `#6FD38A` | `#1E7B45` | "connected" title |
| orange | `#F0A24A` | `#A85A10` | "didn't connect" title, errors |
| accent | `#E0B84A` | `#9C7A1E` | top line, focused box |
| circle | `#C99A2E` | `#C99A2E` | circle, letter `#101116` |

Every text pair has at least 4.5:1 contrast, the accent line and the focused box at least 3:1.

Card at most 26 rem wide, radius 14 px; at 390 px it fills the width with a 16 px gutter. Buttons are full width and at least 44 px tall. Checked at 390 and 1440 px, dark and light.
