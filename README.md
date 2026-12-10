# Snappa Pastel

Pastel color themes for VS Code, named after cat coats: five dark and two light.

Every theme uses a plain neutral background instead of the usual blue or purple tint, so the pastels do the work. The colors are soft enough for long sessions but still distinct, so keywords, strings, functions and types are easy to tell apart at a glance. Each theme also colors the integrated terminal to match.

![Snappa Pastel Tuxedo](images/screenshots/tuxedo.png)

## Dark themes

* **Tuxedo:** purple keywords and operators, blue functions, green strings, yellow types, orange numbers, teal italic parameters, pink decorators and HTML tags, and pale aqua object keys and properties.
* **Tabby:** a classic terminal layout, with blue keywords, yellow functions, pink strings, green numbers, purple types, teal object keys, and lilac operators and properties.
* **Calico:** warm-forward, with orange keywords, yellow functions, pink types and green strings. Cool colors are used sparingly.
* **Smoke:** minimal. Purple keywords, green strings, orange numbers, white functions and pale aqua types; everything else is plain text.
* **Bombay:** Tuxedo's colors on a pure black background, for OLED screens and maximum contrast.

## Light themes

* **Cream:** the light version of Tuxedo.
* **Siamese:** the light version of Tabby.

On a light background, pastels are too faint to read as text, so the light themes use deeper versions of the same hues. Every code color has at least 4.6:1 contrast against the background.

## Screenshots

### Tabby
![Snappa Pastel Tabby](images/screenshots/tabby.png)

### Calico
![Snappa Pastel Calico](images/screenshots/calico.png)

### Smoke
![Snappa Pastel Smoke](images/screenshots/smoke.png)

### Bombay
![Snappa Pastel Bombay](images/screenshots/bombay.png)

### Cream
![Snappa Pastel Cream](images/screenshots/cream.png)

### Siamese
![Snappa Pastel Siamese](images/screenshots/siamese.png)

## Install

1. Open the Extensions view (`Ctrl+Shift+X`, or `Cmd+Shift+X` on macOS) and search for **Snappa Pastel**.
2. Click **Install**.
3. Open the Command Palette, run **Preferences: Color Theme**, and choose any Snappa Pastel theme.

## Accent color

The accent color marks notification badges, the active tab, panel and sidebar item, buttons, focus outlines and the progress bar. It's purple by default. To change it, run **Snappa Pastel: Choose Accent Color** from the Command Palette, or search for **Snappa** in Settings. You can choose purple, blue, teal, green, yellow, orange or pink. Light themes use a deeper version of the same color.

Any color other than purple is saved as a small block in your `workbench.colorCustomizations` setting that only applies to the Snappa Pastel themes. Switching back to purple removes it.

## Recommended setting

VS Code adjusts terminal text colors to meet a minimum contrast ratio, which can shift the pastel terminal colors. To see them exactly as designed, add this to your `settings.json`:

```json
"terminal.integrated.minimumContrastRatio": 1
```

## Palette

| Color | Dark themes | Light themes |
| --- | --- | --- |
| Background | `#1a1a1a` (Bombay: `#000000`) | `#fbfbfb` |
| Text | `#d0d6f0` | `#2e2e2e` |
| Pink | `#ff9eab` | `#be4a61` |
| Orange | `#f8b080` | `#af5d19` |
| Yellow | `#e9d299` | `#8e6e02` |
| Green | `#a4e09c` | `#318327` |
| Teal | `#90dcd0` | `#008074` |
| Blue | `#94c0ff` | `#3372c9` |
| Purple | `#c4b5ff` | `#7b61c5` |
| Pale aqua | `#d4edf2` | `#2e545b` |
| Lilac | `#dcd5fe` | `#55497b` |

In the dark themes, the integrated terminal uses the original AizenDark iTerm2 values for its 16 colors.

## Credits

Dark palette adapted from the AizenDark iTerm2 color scheme. Icon and themes by Snappa-Alex. Released under the MIT License.
