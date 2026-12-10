"""Generate the Snappa Pastel VS Code themes (palette adapted from the AizenDark iTerm2 scheme).

Run from the repository root:  python3 scripts/generate.py
"""
import json, os, sys

_HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else (os.path.dirname(_HERE) if os.path.basename(_HERE) == "scripts" else ".")
PUBLISHER = sys.argv[2] if len(sys.argv) > 2 else "snappa-alex"
# Public GitHub repository, e.g. "https://github.com/your-name/snappa-pastel".
# Once set, the Marketplace listing links to it and README images can use relative paths.
REPOSITORY = "https://github.com/alexander-chekal3/snappa-pastel"

# ---- Palette straight from AizenDark.itermcolors -------------------------
bg       = "#1a1a1a"   # Background / Ansi 0
fg       = "#d0d6f0"   # Foreground / Ansi 7 / Bold
ansi_red     = "#f08898"   # Ansi 1 / 9
ansi_green   = "#a4e09c"   # Ansi 2 / 10
ansi_yellow  = "#f5dea4"   # Ansi 3 / 11
ansi_blue    = "#84b4f8"   # Ansi 4 / 12
ansi_magenta = "#c8a2f4"   # Ansi 5 / 13
ansi_cyan    = "#90dcd0"   # Ansi 6 / 14
ansi_orange  = "#f8b080"   # Cursor color

# ---- Code and window colours: the same hues, evened out to similar brightness ----
# (the integrated terminal keeps the exact iTerm values above)
red      = "#ff9eab"
green    = ansi_green
yellow   = "#e9d299"
blue     = "#94c0ff"
magenta  = "#c4b5ff"   # purple: a wisteria-leaning lilac
cyan     = ansi_cyan
orange   = ansi_orange
brblack  = "#444444"   # Ansi 8
white    = "#ffffff"   # Ansi 15
sel      = "#333333"   # Selection

# ---- Derived shades (same neutral greys, same cool tint as the foreground) -
bg_dark   = "#151515"  # sidebar, panel, title/status/activity bars
bg_widget = "#202020"  # hover, suggest, find, inputs
bg_line   = "#222222"  # current line
bg_hover  = "#262626"
bg_active = "#2c2c2c"
border    = "#262626"
border_hi = "#333333"
comment   = "#7f7f7f"  # neutral greys, matching the neutral background (4.3:1)
punct     = "#9a9a9a"
dim_fg    = "#bcbcbc"  # sidebar text
muted     = "#616161"
lavender  = "#b0baf8"  # markdown link text
ice       = "#d4edf2"  # object keys / property access (pale aqua)
lilac     = "#dcd5fe"  # very pale purple, same hue as the purple
linenr    = "#6c6c6c"  # 3.3:1

DARK = dict(
    bg=bg, fg=fg, red=red, green=green, yellow=yellow, blue=blue, magenta=magenta, cyan=cyan,
    orange=orange, white=white, sel=sel, bg_dark=bg_dark, bg_widget=bg_widget, bg_line=bg_line,
    bg_hover=bg_hover, bg_active=bg_active, border=border, border_hi=border_hi, comment=comment,
    punct=punct, dim_fg=dim_fg, muted=muted, lavender=lavender, ice=ice, lilac=lilac, linenr=linenr,
    ansi_red=ansi_red, ansi_green=ansi_green, ansi_yellow=ansi_yellow, ansi_blue=ansi_blue,
    ansi_magenta=ansi_magenta, ansi_cyan=ansi_cyan, ansi_orange=ansi_orange,
    ansi_black=bg, ansi_white=fg, ansi_brblack=brblack, ansi_brwhite=white,
    ov="#ffffff", shadow="#00000066", btn2_hover="#363636", sel_inactive="#2a2a2a",
    indent_active="#3a3a3a", inlay="#808080", err_bg="#3a2226", warn_bg="#3a3426", info_bg="#222a3a",
    accent=magenta,
)

# ---- Light palette: the same hues, deepened so every code colour reads at >= 4.6:1 on #fbfbfb ----
LIGHT = dict(
    bg="#fbfbfb", fg="#2e2e2e", red="#be4a61", green="#318327", yellow="#8e6e02", blue="#3372c9",
    magenta="#7b61c5", cyan="#008074", orange="#af5d19", white="#111111", sel="#e2dafc",
    bg_dark="#f2f2f2", bg_widget="#ffffff", bg_line="#f1f1f1", bg_hover="#e9e9e9", bg_active="#e1e1e1",
    border="#e4e4e4", border_hi="#d4d4d4", comment="#777777", punct="#6b6b6b", dim_fg="#4a4a4a",
    muted="#a3a3a3", lavender="#6068ca", ice="#2e545b", lilac="#55497b", linenr="#8a8a8a",
    ansi_red="#be4a61", ansi_green="#318327", ansi_yellow="#8e6e02", ansi_blue="#3372c9",
    ansi_magenta="#7b61c5", ansi_cyan="#008074", ansi_orange="#af5d19",
    ansi_black="#2e2e2e", ansi_white="#bdbdbd", ansi_brblack="#8a8a8a", ansi_brwhite="#d9d9d9",
    ov="#000000", shadow="#00000022", btn2_hover="#d6d6d6", sel_inactive="#ebe7f8",
    indent_active="#c4c4c4", inlay="#8a8a8a", err_bg="#fde8eb", warn_bg="#fbf3dc", info_bg="#e6efff",
    accent="#7a5fc3",
)

def a(color, alpha):  # hex + alpha byte
    return color + alpha

def mix(c1, c2, t):
    x = [int(c1[i:i+2], 16) for i in (1, 3, 5)]; y = [int(c2[i:i+2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(p + (q - p) * t):02x}" for p, q in zip(x, y))

def _lum(x):
    def ch(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (int(x[i:i+2], 16) for i in (1, 3, 5))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)

def on_color(acc):  # white or near-black text, whichever reads better on the accent
    l = _lum(acc)
    return "#ffffff" if 1.05 / (l + 0.05) >= (l + 0.05) / (_lum("#1a1a1a") + 0.05) else "#1a1a1a"

# Accent: users can swap this for any pastel via the snappaPastel.accentColor setting.
# Dark themes use the pastels; light themes use deeper versions of the same hues.
ACCENTS = {
    "dark": {"purple": magenta, "blue": blue, "teal": cyan, "green": green,
             "yellow": yellow, "orange": orange, "pink": red},
    "light": {"purple": "#7a5fc3", "blue": "#3473ca", "teal": "#07877a", "green": "#37892e",
              "yellow": "#b38d15", "orange": "#b05904", "pink": "#bb475e"},
}
DEFAULT_ACCENT = "purple"

def accent_colors(acc):
    return {
        "focusBorder": a(acc, "66"),
        "button.background": acc,
        "button.hoverBackground": mix(acc, "#ffffff", 0.2),
        "progressBar.background": acc,
        "badge.background": acc,
        "activityBarBadge.background": acc,
        "activityBar.activeBorder": acc,
        "tab.activeBorderTop": acc,
        "tab.unfocusedActiveBorderTop": a(acc, "66"),
        "panelTitle.activeBorder": acc,
        "pickerGroup.foreground": acc,
        "settings.modifiedItemIndicator": acc,
        "button.foreground": on_color(acc),
        "badge.foreground": on_color(acc),
        "activityBarBadge.foreground": on_color(acc),
    }

def workbench(P):
    (bg, fg, red, green, yellow, blue, magenta, cyan, orange, white, sel, bg_dark, bg_widget, bg_line, bg_hover, bg_active, border, border_hi, comment, punct, dim_fg, muted, lavender, ice, lilac, linenr, ansi_red, ansi_green, ansi_yellow, ansi_blue, ansi_magenta, ansi_cyan, ansi_orange, ansi_black, ansi_white, ansi_brblack, ansi_brwhite, ov, shadow, btn2_hover, sel_inactive, indent_active, inlay, err_bg, warn_bg, info_bg) = (P[k] for k in ('bg', 'fg', 'red', 'green', 'yellow', 'blue', 'magenta', 'cyan', 'orange', 'white', 'sel', 'bg_dark', 'bg_widget', 'bg_line', 'bg_hover', 'bg_active', 'border', 'border_hi', 'comment', 'punct', 'dim_fg', 'muted', 'lavender', 'ice', 'lilac', 'linenr', 'ansi_red', 'ansi_green', 'ansi_yellow', 'ansi_blue', 'ansi_magenta', 'ansi_cyan', 'ansi_orange', 'ansi_black', 'ansi_white', 'ansi_brblack', 'ansi_brwhite', 'ov', 'shadow', 'btn2_hover', 'sel_inactive', 'indent_active', 'inlay', 'err_bg', 'warn_bg', 'info_bg'))
    colors = {
    # Base
    "foreground": fg,
    "descriptionForeground": punct,
    "disabledForeground": muted,
    "errorForeground": red,
    "focusBorder": a(blue, "66"),
    "icon.foreground": punct,
    "selection.background": a(blue, "55"),
    "widget.shadow": shadow,
    "widget.border": border,
    "sash.hoverBorder": a(blue, "88"),
    "textLink.foreground": blue,
    "textLink.activeForeground": cyan,
    "textPreformat.foreground": green,
    "textPreformat.background": bg_widget,
    "textBlockQuote.background": bg_dark,
    "textBlockQuote.border": magenta,
    "textCodeBlock.background": bg_dark,
    "textSeparator.foreground": border_hi,

    # Buttons, badges, progress
    "button.background": blue,
    "button.foreground": bg,
    "button.hoverBackground": "#9cc3fa",
    "button.secondaryBackground": bg_active,
    "button.secondaryForeground": fg,
    "button.secondaryHoverBackground": btn2_hover,
    "button.border": "#00000000",
    "badge.background": magenta,
    "badge.foreground": bg,
    "progressBar.background": blue,
    "checkbox.background": bg_widget,
    "checkbox.border": border_hi,
    "checkbox.foreground": blue,

    # Inputs / dropdowns
    "input.background": bg_widget,
    "input.border": border_hi,
    "input.foreground": fg,
    "input.placeholderForeground": comment,
    "inputOption.activeBackground": a(blue, "33"),
    "inputOption.activeBorder": a(blue, "88"),
    "inputOption.activeForeground": fg,
    "inputValidation.errorBackground": err_bg,
    "inputValidation.errorBorder": red,
    "inputValidation.warningBackground": warn_bg,
    "inputValidation.warningBorder": yellow,
    "inputValidation.infoBackground": info_bg,
    "inputValidation.infoBorder": blue,
    "dropdown.background": bg_widget,
    "dropdown.border": border_hi,
    "dropdown.foreground": fg,
    "dropdown.listBackground": bg_widget,

    # Scrollbars
    "scrollbar.shadow": "#00000000",
    "scrollbarSlider.background": a(ov, "14"),
    "scrollbarSlider.hoverBackground": a(ov, "22"),
    "scrollbarSlider.activeBackground": a(ov, "33"),

    # Activity bar
    "activityBar.background": bg_dark,
    "activityBar.foreground": fg,
    "activityBar.inactiveForeground": muted,
    "activityBar.border": bg_dark,
    "activityBar.activeBorder": magenta,
    "activityBar.activeBackground": "#00000000",
    "activityBarBadge.background": magenta,
    "activityBarBadge.foreground": bg,

    # Side bar
    "sideBar.background": bg_dark,
    "sideBar.foreground": dim_fg,
    "sideBar.border": bg_dark,
    "sideBarTitle.foreground": fg,
    "sideBarSectionHeader.background": bg_dark,
    "sideBarSectionHeader.foreground": fg,
    "sideBarSectionHeader.border": border,

    # Lists / trees
    "list.activeSelectionBackground": bg_active,
    "list.activeSelectionForeground": fg,
    "list.activeSelectionIconForeground": fg,
    "list.inactiveSelectionBackground": bg_hover,
    "list.inactiveSelectionForeground": fg,
    "list.hoverBackground": bg_widget,
    "list.hoverForeground": fg,
    "list.focusBackground": bg_active,
    "list.focusForeground": fg,
    "list.focusOutline": a(blue, "66"),
    "list.highlightForeground": blue,
    "list.focusHighlightForeground": blue,
    "list.dropBackground": a(blue, "22"),
    "list.errorForeground": red,
    "list.warningForeground": yellow,
    "list.invalidItemForeground": red,
    "listFilterWidget.background": bg_widget,
    "listFilterWidget.outline": a(blue, "88"),
    "listFilterWidget.noMatchesOutline": red,
    "tree.indentGuidesStroke": border_hi,
    "tree.inactiveIndentGuidesStroke": border,

    # Title bar
    "titleBar.activeBackground": bg_dark,
    "titleBar.activeForeground": punct,
    "titleBar.inactiveBackground": bg_dark,
    "titleBar.inactiveForeground": muted,
    "titleBar.border": bg_dark,
    "commandCenter.background": bg_widget,
    "commandCenter.foreground": punct,
    "commandCenter.border": border,
    "commandCenter.activeBackground": bg_hover,
    "commandCenter.activeForeground": fg,

    # Menus
    "menu.background": bg_widget,
    "menu.foreground": fg,
    "menu.selectionBackground": bg_active,
    "menu.selectionForeground": fg,
    "menu.separatorBackground": border_hi,
    "menu.border": border,
    "menubar.selectionBackground": bg_hover,
    "menubar.selectionForeground": fg,

    # Tabs / editor groups
    "editorGroup.border": border,
    "editorGroup.dropBackground": a(blue, "1a"),
    "editorGroupHeader.tabsBackground": bg_dark,
    "editorGroupHeader.tabsBorder": bg_dark,
    "editorGroupHeader.noTabsBackground": bg_dark,
    "tab.activeBackground": bg,
    "tab.activeForeground": fg,
    "tab.activeBorderTop": magenta,
    "tab.activeBorder": bg,
    "tab.inactiveBackground": bg_dark,
    "tab.inactiveForeground": comment,
    "tab.hoverBackground": bg_widget,
    "tab.hoverForeground": fg,
    "tab.unfocusedActiveForeground": punct,
    "tab.unfocusedActiveBorderTop": a(magenta, "66"),
    "tab.unfocusedInactiveForeground": muted,
    "tab.border": bg_dark,
    "tab.lastPinnedBorder": border_hi,
    "tab.activeModifiedBorder": yellow,
    "tab.inactiveModifiedBorder": a(yellow, "66"),
    "breadcrumb.background": bg,
    "breadcrumb.foreground": comment,
    "breadcrumb.focusForeground": fg,
    "breadcrumb.activeSelectionForeground": blue,
    "breadcrumbPicker.background": bg_widget,

    # Editor
    "editor.background": bg,
    "editor.foreground": fg,
    "editorCursor.foreground": orange,
    "editorCursor.background": bg,
    "editor.lineHighlightBackground": bg_line,
    "editor.lineHighlightBorder": "#00000000",
    "editorLineNumber.foreground": linenr,
    "editorLineNumber.activeForeground": fg,
    "editor.selectionBackground": sel,
    "editor.selectionForeground": fg,
    "editor.inactiveSelectionBackground": sel_inactive,
    "editor.selectionHighlightBackground": a(blue, "1f"),
    "editor.selectionHighlightBorder": "#00000000",
    "editor.wordHighlightBackground": a(blue, "22"),
    "editor.wordHighlightStrongBackground": a(blue, "33"),
    "editor.wordHighlightTextBackground": a(blue, "22"),
    "editor.findMatchBackground": a(orange, "55"),
    "editor.findMatchBorder": orange,
    "editor.findMatchHighlightBackground": a(yellow, "2a"),
    "editor.findRangeHighlightBackground": a(blue, "14"),
    "editor.hoverHighlightBackground": a(blue, "1a"),
    "editor.rangeHighlightBackground": a(blue, "14"),
    "editor.linkedEditingBackground": a(magenta, "22"),
    "editor.foldBackground": a(blue, "12"),
    "editor.snippetTabstopHighlightBackground": a(blue, "22"),
    "editorLink.activeForeground": blue,
    "editorWhitespace.foreground": border_hi,
    "editorIndentGuide.background1": border,
    "editorIndentGuide.activeBackground1": indent_active,
    "editorRuler.foreground": border,
    "editorCodeLens.foreground": comment,
    "editorInlayHint.foreground": inlay,
    "editorInlayHint.background": bg_line,
    "editorGhostText.foreground": muted,
    "editorUnnecessaryCode.opacity": "#000000aa",
    "editorBracketMatch.background": a(orange, "22"),
    "editorBracketMatch.border": a(orange, "88"),
    "editorBracketHighlight.foreground1": magenta,
    "editorBracketHighlight.foreground2": blue,
    "editorBracketHighlight.foreground3": cyan,
    "editorBracketHighlight.foreground4": yellow,
    "editorBracketHighlight.foreground5": orange,
    "editorBracketHighlight.foreground6": red,
    "editorBracketHighlight.unexpectedBracket.foreground": red,
    "editorStickyScroll.background": bg,
    "editorStickyScrollHover.background": bg_widget,
    "editorStickyScroll.shadow": shadow,
    "editorOverviewRuler.border": "#00000000",
    "editorOverviewRuler.findMatchForeground": a(orange, "aa"),
    "editorOverviewRuler.modifiedForeground": a(blue, "aa"),
    "editorOverviewRuler.addedForeground": a(green, "aa"),
    "editorOverviewRuler.deletedForeground": a(red, "aa"),
    "editorOverviewRuler.errorForeground": red,
    "editorOverviewRuler.warningForeground": yellow,
    "editorOverviewRuler.infoForeground": blue,

    # Diagnostics
    "editorError.foreground": red,
    "editorWarning.foreground": yellow,
    "editorInfo.foreground": blue,
    "editorHint.foreground": cyan,
    "problemsErrorIcon.foreground": red,
    "problemsWarningIcon.foreground": yellow,
    "problemsInfoIcon.foreground": blue,

    # Gutter
    "editorGutter.background": bg,
    "editorGutter.addedBackground": green,
    "editorGutter.modifiedBackground": blue,
    "editorGutter.deletedBackground": red,
    "editorGutter.foldingControlForeground": punct,

    # Widgets
    "editorWidget.background": bg_widget,
    "editorWidget.foreground": fg,
    "editorWidget.border": border_hi,
    "editorHoverWidget.background": bg_widget,
    "editorHoverWidget.border": border_hi,
    "editorSuggestWidget.background": bg_widget,
    "editorSuggestWidget.border": border_hi,
    "editorSuggestWidget.foreground": fg,
    "editorSuggestWidget.selectedBackground": bg_active,
    "editorSuggestWidget.highlightForeground": blue,
    "editorSuggestWidget.focusHighlightForeground": blue,
    "quickInput.background": bg_widget,
    "quickInput.foreground": fg,
    "quickInputList.focusBackground": bg_active,
    "quickInputTitle.background": bg_dark,
    "pickerGroup.foreground": magenta,
    "pickerGroup.border": border_hi,
    "keybindingLabel.background": bg_active,
    "keybindingLabel.foreground": fg,
    "keybindingLabel.border": border_hi,
    "keybindingLabel.bottomBorder": border_hi,
    "notifications.background": bg_widget,
    "notifications.foreground": fg,
    "notifications.border": border_hi,
    "notificationCenterHeader.background": bg_dark,
    "notificationLink.foreground": blue,
    "notificationsErrorIcon.foreground": red,
    "notificationsWarningIcon.foreground": yellow,
    "notificationsInfoIcon.foreground": blue,

    # Peek view
    "peekView.border": blue,
    "peekViewEditor.background": bg_dark,
    "peekViewEditor.matchHighlightBackground": a(orange, "44"),
    "peekViewResult.background": bg_dark,
    "peekViewResult.matchHighlightBackground": a(orange, "44"),
    "peekViewResult.selectionBackground": bg_active,
    "peekViewTitle.background": bg_widget,
    "peekViewTitleLabel.foreground": fg,
    "peekViewTitleDescription.foreground": punct,

    # Diff / merge
    "diffEditor.insertedTextBackground": a(green, "22"),
    "diffEditor.removedTextBackground": a(red, "22"),
    "diffEditor.insertedLineBackground": a(green, "12"),
    "diffEditor.removedLineBackground": a(red, "12"),
    "diffEditor.diagonalFill": border,
    "merge.currentHeaderBackground": a(green, "55"),
    "merge.currentContentBackground": a(green, "1a"),
    "merge.incomingHeaderBackground": a(blue, "55"),
    "merge.incomingContentBackground": a(blue, "1a"),

    # Panel
    "panel.background": bg_dark,
    "panel.border": border,
    "panelTitle.activeForeground": fg,
    "panelTitle.activeBorder": magenta,
    "panelTitle.inactiveForeground": comment,
    "panelInput.border": border_hi,

    # Status bar
    "statusBar.background": bg_dark,
    "statusBar.foreground": punct,
    "statusBar.border": bg_dark,
    "statusBar.noFolderBackground": bg_dark,
    "statusBar.debuggingBackground": orange,
    "statusBar.debuggingForeground": bg,
    "statusBarItem.hoverBackground": bg_hover,
    "statusBarItem.activeBackground": bg_active,
    "statusBarItem.remoteBackground": blue,
    "statusBarItem.remoteForeground": bg,
    "statusBarItem.errorBackground": red,
    "statusBarItem.errorForeground": bg,
    "statusBarItem.warningBackground": yellow,
    "statusBarItem.warningForeground": bg,
    "statusBarItem.prominentBackground": bg_active,

    # Git / SCM
    "gitDecoration.modifiedResourceForeground": yellow,
    "gitDecoration.addedResourceForeground": green,
    "gitDecoration.untrackedResourceForeground": green,
    "gitDecoration.deletedResourceForeground": red,
    "gitDecoration.renamedResourceForeground": cyan,
    "gitDecoration.conflictingResourceForeground": orange,
    "gitDecoration.ignoredResourceForeground": muted,
    "gitDecoration.submoduleResourceForeground": magenta,

    # Debug
    "debugToolBar.background": bg_widget,
    "debugIcon.breakpointForeground": red,
    "editor.stackFrameHighlightBackground": a(yellow, "1a"),
    "editor.focusedStackFrameHighlightBackground": a(green, "1a"),
    "debugConsole.infoForeground": blue,
    "debugConsole.warningForeground": yellow,
    "debugConsole.errorForeground": red,

    # Minimap
    "minimap.background": bg,
    "minimap.selectionHighlight": a(blue, "55"),
    "minimap.findMatchHighlight": a(orange, "88"),
    "minimapSlider.background": a(ov, "0d"),
    "minimapSlider.hoverBackground": a(ov, "18"),
    "minimapSlider.activeBackground": a(ov, "22"),
    "minimapGutter.addedBackground": green,
    "minimapGutter.modifiedBackground": blue,
    "minimapGutter.deletedBackground": red,

    # Welcome / settings
    "walkThrough.embeddedEditorBackground": bg_dark,
    "welcomePage.tileBackground": bg_widget,
    "settings.headerForeground": fg,
    "settings.modifiedItemIndicator": magenta,

    # Terminal: exact AizenDark iTerm values
    "terminal.background": bg,
    "terminal.foreground": fg,
    "terminalCursor.foreground": ansi_orange,
    "terminalCursor.background": bg,
    "terminal.selectionBackground": sel,
    "terminal.selectionForeground": fg,
    "terminal.border": border,
    "terminal.ansiBlack": ansi_black,
    "terminal.ansiRed": ansi_red,
    "terminal.ansiGreen": ansi_green,
    "terminal.ansiYellow": ansi_yellow,
    "terminal.ansiBlue": ansi_blue,
    "terminal.ansiMagenta": ansi_magenta,
    "terminal.ansiCyan": ansi_cyan,
    "terminal.ansiWhite": ansi_white,
    "terminal.ansiBrightBlack": ansi_brblack,
    "terminal.ansiBrightRed": ansi_red,
    "terminal.ansiBrightGreen": ansi_green,
    "terminal.ansiBrightYellow": ansi_yellow,
    "terminal.ansiBrightBlue": ansi_blue,
    "terminal.ansiBrightMagenta": ansi_magenta,
    "terminal.ansiBrightCyan": ansi_cyan,
    "terminal.ansiBrightWhite": ansi_brwhite,
}
    colors.update(accent_colors(P["accent"]))
    return colors

def tok(name, scopes, foreground=None, style=None):
    s = {}
    if foreground: s["foreground"] = foreground
    if style is not None: s["fontStyle"] = style
    return {"name": name, "scope": scopes, "settings": s}

def token_colors(c, P):
    blue, comment, cyan, fg, green, lavender, magenta, orange, punct, red, yellow = (
        P[k] for k in ("blue", "comment", "cyan", "fg", "green", "lavender", "magenta", "orange", "punct", "red", "yellow"))
    return [
        tok("Comments", ["comment", "punctuation.definition.comment", "string.comment"], comment, "italic"),
        tok("Doc comment tags", ["storage.type.class.jsdoc", "entity.name.type.instance.jsdoc", "keyword.other.phpdoc"], punct, "italic"),
        tok("Variables", ["variable", "variable.other", "variable.other.readwrite", "meta.definition.variable.name", "support.variable.property.dom"], c["var"]),
        tok("Strings", ["string", "punctuation.definition.string", "string.quoted", "string.template", "markup.inline.raw.string"], c["str"]),
        tok("Template expression delimiters", ["punctuation.definition.template-expression", "punctuation.section.embedded"], c["kw"]),
        tok("Escapes", ["constant.character.escape", "constant.character.format.placeholder", "constant.other.placeholder"], cyan),
        tok("Regex", ["string.regexp"], orange),
        tok("Numbers & language constants", ["constant.numeric", "constant.language", "constant.language.boolean", "constant.language.null", "constant.language.undefined", "support.constant", "keyword.other.unit"], c["num"]),
        tok("Other constants", ["constant.other", "variable.other.constant", "variable.other.enummember", "entity.name.constant"], c["num"]),
        tok("Characters", ["constant.character"], cyan),
        tok("Keywords", ["keyword", "keyword.control", "storage", "storage.type", "storage.modifier", "keyword.other", "keyword.operator.new", "keyword.operator.expression", "keyword.operator.word", "keyword.operator.logical.python", "keyword.operator.wordlike", "keyword.control.import", "keyword.control.from", "keyword.operator.instanceof", "keyword.operator.typeof", "keyword.operator.delete", "keyword.operator.in", "keyword.operator.of", "keyword.operator.sizeof", "keyword.operator.alignof"], c["kw"]),
        tok("Operators", ["keyword.operator", "keyword.operator.assignment", "keyword.operator.arithmetic", "keyword.operator.comparison", "keyword.operator.relational", "keyword.operator.logical", "keyword.operator.bitwise", "keyword.operator.ternary", "keyword.operator.spread", "keyword.operator.rest", "storage.type.function.arrow", "punctuation.accessor.optional"], c["op"]),
        tok("Punctuation", ["punctuation", "meta.brace", "punctuation.separator", "punctuation.terminator", "punctuation.accessor", "meta.delimiter", "punctuation.definition.parameters", "punctuation.definition.block", "punctuation.definition.tag"], punct),
        tok("Functions", ["entity.name.function", "support.function", "meta.function-call.generic", "variable.function", "meta.function-call entity.name.function", "entity.name.function.member", "support.function.builtin", "entity.name.method"], c["fn"]),
        tok("Macros & preprocessor", ["entity.name.function.macro", "entity.name.function.preprocessor", "meta.preprocessor", "keyword.control.directive", "punctuation.definition.directive"], c["kw"]),
        tok("Types & classes", ["entity.name.type", "entity.name.class", "support.class", "support.type", "entity.name.type.class", "entity.name.struct", "entity.name.enum", "entity.name.union", "entity.name.trait", "entity.name.interface", "entity.name.type.interface", "entity.name.namespace", "entity.name.type.module", "entity.name.type.namespace", "storage.type.primitive", "storage.type.built-in", "storage.type.java", "storage.type.object.array.java", "support.type.primitive", "support.type.builtin", "entity.name.type.primitive", "storage.type.numeric.go", "storage.type.string.go", "storage.type.boolean.go", "storage.type.byte.go", "storage.type.error.go"], c["type"]),
        tok("Inherited classes", ["entity.other.inherited-class"], c["type"], "italic"),
        tok("Generic type arguments", ["storage.type.generic", "entity.name.type.parameter"], c["type"], ""),
        tok("Parameters", ["variable.parameter", "meta.parameters variable", "variable.parameter.function", "meta.function.parameters variable.other"], c["param"], "italic"),
        tok("Language variables (this / self / super)", ["variable.language", "variable.language.this", "variable.language.self", "variable.language.super", "variable.parameter.function.language.special.self.python", "variable.parameter.function.language.special.cls.python"], c["self"], "italic"),
        tok("Built-in globals", ["support.variable", "support.constant.dom"], c["builtin"]),
        tok("Property access", ["variable.other.property", "variable.other.object.property", "support.variable.property", "variable.other.member", "variable.object.property", "meta.member.access.python variable.other", "meta.attribute.python"], c["prop"]),
        tok("Object keys & property definitions", ["meta.object-literal.key", "meta.object.member", "entity.name.variable.field", "meta.field.declaration variable.object.property", "meta.definition.property", "variable.other.property.declaration"], c["key"]),
        tok("Property names (JSON, CSS, TOML)", ["support.type.property-name", "support.type.property-name.json", "support.type.property-name.css", "support.type.vendored.property-name", "support.type.property-name.toml"], c["datakey"]),
        tok("Objects", ["variable.other.object"], fg),
        tok("Decorators", ["meta.decorator", "entity.name.function.decorator", "punctuation.decorator", "punctuation.definition.decorator", "meta.decorator entity.name.function", "meta.decorator meta.function-call entity.name.function", "meta.decorator variable.other.readwrite", "storage.type.annotation", "punctuation.definition.annotation", "entity.name.function.attribute.rust", "meta.attribute.rust"], c["deco"]),
        tok("Labels", ["entity.name.label", "entity.name.goto-label"], cyan),
        tok("Lifetimes", ["storage.modifier.lifetime", "entity.name.type.lifetime", "punctuation.definition.lifetime"], orange, "italic"),
        # Markup languages
        tok("Tags", ["entity.name.tag", "meta.tag.sgml"], c["tag"]),
        tok("Components", ["support.class.component", "entity.name.tag.tsx", "entity.name.tag.jsx"], c["type"]),
        tok("Attributes", ["entity.other.attribute-name"], c["attr"], "italic"),
        tok("CSS class selectors", ["entity.other.attribute-name.class.css", "entity.other.attribute-name.class", "entity.other.attribute-name.class.mixin.css"], c["type"], ""),
        tok("CSS id selectors", ["entity.other.attribute-name.id.css", "entity.other.attribute-name.id"], orange, ""),
        tok("CSS pseudo", ["entity.other.attribute-name.pseudo-class", "entity.other.attribute-name.pseudo-element", "entity.other.attribute-name.pseudo-class.css", "entity.other.attribute-name.pseudo-element.css"], cyan, ""),
        tok("CSS values", ["support.constant.property-value", "support.constant.font-name", "support.constant.color", "constant.other.color"], c["num"]),
        tok("CSS at-rules", ["keyword.control.at-rule", "punctuation.definition.keyword.css"], c["kw"]),
        tok("CSS variables", ["variable.css", "variable.argument.css", "variable.scss", "variable.other.less"], red),
        tok("YAML keys", ["entity.name.tag.yaml"], c["datakey"]),
        tok("TOML / INI sections", ["entity.name.section.group-title.ini", "support.type.property-name.table.toml", "punctuation.definition.table.toml"], c["type"]),
        tok("Shell variables", ["variable.other.normal.shell", "punctuation.definition.variable.shell", "variable.other.positional.shell", "variable.other.special.shell", "variable.other.bracket.shell"], red),
        tok("Shell commands", ["entity.name.command.shell", "support.function.builtin.shell"], c["fn"]),
        # Markdown
        tok("Heading (fallback)", ["markup.heading", "entity.name.section"], red, "bold"),
        tok("Heading 1", ["heading.1.markdown entity.name.section", "markup.heading.setext.1"], red, "bold"),
        tok("Heading 2", ["heading.2.markdown entity.name.section", "markup.heading.setext.2"], orange, "bold"),
        tok("Heading 3", ["heading.3.markdown entity.name.section"], yellow, "bold"),
        tok("Heading 4", ["heading.4.markdown entity.name.section"], green, "bold"),
        tok("Heading 5", ["heading.5.markdown entity.name.section"], blue, "bold"),
        tok("Heading 6", ["heading.6.markdown entity.name.section"], magenta, "bold"),
        tok("Heading punctuation", ["punctuation.definition.heading.markdown"], punct, ""),
        tok("Bold", ["markup.bold"], orange, "bold"),
        tok("Italic", ["markup.italic"], magenta, "italic"),
        tok("Strikethrough", ["markup.strikethrough"], comment, "strikethrough"),
        tok("Links", ["markup.underline.link", "string.other.link", "markup.link"], blue, "underline"),
        tok("Link text", ["string.other.link.title.markdown", "string.other.link.description.markdown"], lavender, ""),
        tok("Inline code", ["markup.inline.raw", "markup.fenced_code.block.markdown punctuation", "markup.raw"], green),
        tok("Fenced code language", ["fenced_code.block.language"], cyan),
        tok("Quotes", ["markup.quote"], cyan, "italic"),
        tok("List bullets", ["punctuation.definition.list.begin.markdown", "beginning.punctuation.definition.list.markdown", "markup.list.numbered.bullet"], orange),
        tok("Separators", ["meta.separator.markdown"], punct),
        # Diff
        tok("Inserted", ["markup.inserted", "punctuation.definition.inserted"], green),
        tok("Deleted", ["markup.deleted", "punctuation.definition.deleted"], red),
        tok("Changed", ["markup.changed", "punctuation.definition.changed"], yellow),
        tok("Diff headers", ["meta.diff.header", "meta.diff.range", "meta.diff.index", "meta.separator.diff"], blue),
        tok("Invalid", ["invalid", "invalid.illegal"], red, "underline"),
        tok("Deprecated", ["invalid.deprecated"], comment, "strikethrough"),
    ]

def semantic_colors(c, P):
    cyan, orange = P["cyan"], P["orange"]
    return {
        "parameter": {"foreground": c["param"], "italic": True},
        "property": c["prop"],
        "property.declaration": c["key"],
        "enumMember": c["num"],
        "namespace": c["type"],
        "type": c["type"],
        "class": c["type"],
        "interface": c["type"],
        "struct": c["type"],
        "enum": c["type"],
        "typeParameter": {"foreground": c["type"], "italic": True},
        "builtinType": c["type"],
        "function": c["fn"],
        "method": c["fn"],
        "macro": c["kw"],
        "decorator": c["deco"],
        "label": cyan,
        "lifetime": {"foreground": orange, "italic": True},
        "selfKeyword": {"foreground": c["self"], "italic": True},
        "selfParameter": {"foreground": c["self"], "italic": True},
        "variable.defaultLibrary": c["builtin"],
        "*.deprecated": {"strikethrough": True},
    }

# ---- Two variants: same window and terminal colours, different code colours ----
L = LIGHT
VARIANTS = [
    {   # purple keywords and operators, blue functions, yellow types
        "label": "Snappa Pastel Tuxedo", "file": "snappa-pastel-tuxedo-color-theme.json",
        "palette": DARK, "type": "dark",
        "roles": dict(kw=magenta, op=magenta, fn=blue, str=green, type=yellow, num=orange,
                      param=cyan, self=red, key=ice, prop=ice, deco=red, builtin=red,
                      tag=red, attr=orange, var=fg, datakey=blue),
    },
    {   # matches the AizenDark iTerm layout
        "label": "Snappa Pastel Tabby", "file": "snappa-pastel-tabby-color-theme.json",
        "palette": DARK, "type": "dark",
        "roles": dict(kw=blue, op=lilac, fn=yellow, str=red, type=magenta, num=green,
                      param=cyan, self=blue, key=cyan, prop=lilac, deco=orange, builtin=blue,
                      tag=blue, attr=orange, var=fg, datakey=cyan),
    },
    {   # warm-forward: oranges, yellows and pinks lead, cool colours used sparingly
        "label": "Snappa Pastel Calico", "file": "snappa-pastel-calico-color-theme.json",
        "palette": DARK, "type": "dark",
        "roles": dict(kw=orange, op=orange, fn=yellow, str=green, type=red, num=magenta,
                      param=ice, self=orange, key=fg, prop=fg, deco=orange, builtin=red,
                      tag=orange, attr=yellow, var=fg, datakey=orange),
    },
    {   # minimal: keywords, strings, numbers, functions and types; everything else is plain text
        "label": "Snappa Pastel Smoke", "file": "snappa-pastel-smoke-color-theme.json",
        "palette": DARK, "type": "dark",
        "roles": dict(kw=magenta, op=punct, fn=white, str=green, type=ice, num=orange,
                      param=fg, self=magenta, key=fg, prop=fg, deco=magenta, builtin=fg,
                      tag=magenta, attr=ice, var=fg, datakey=ice),
    },
    {   # Tuxedo's code colours on pure black, for OLED screens
        "label": "Snappa Pastel Bombay", "file": "snappa-pastel-bombay-color-theme.json",
        "palette": DARK, "type": "dark",
        "roles": dict(kw=magenta, op=magenta, fn=blue, str=green, type=yellow, num=orange,
                      param=cyan, self=red, key=ice, prop=ice, deco=red, builtin=red,
                      tag=red, attr=orange, var=fg, datakey=blue),
        "surfaces": {"#1a1a1a": "#000000", "#151515": "#000000", "#202020": "#121212",
                     "#222222": "#0f0f0f", "#262626": "#1f1f1f", "#2c2c2c": "#232323",
                     "#333333": "#2a2a2a", "#2a2a2a": "#1e1e1e"},
        # on pure black, the bars need hairlines to stay separate from the editor
        "overrides": {k: "#1f1f1f" for k in ("sideBar.border", "activityBar.border", "titleBar.border",
                      "statusBar.border", "editorGroupHeader.tabsBorder", "panel.border", "editorGroup.border")},
    },
    {   # light Tuxedo
        "label": "Snappa Pastel Cream", "file": "snappa-pastel-cream-color-theme.json",
        "palette": LIGHT, "type": "light",
        "roles": dict(kw=L["magenta"], op=L["magenta"], fn=L["blue"], str=L["green"], type=L["yellow"],
                      num=L["orange"], param=L["cyan"], self=L["red"], key=L["ice"], prop=L["ice"],
                      deco=L["red"], builtin=L["red"], tag=L["red"], attr=L["orange"], var=L["fg"],
                      datakey=L["blue"]),
    },
    {   # light Tabby
        "label": "Snappa Pastel Siamese", "file": "snappa-pastel-siamese-color-theme.json",
        "palette": LIGHT, "type": "light",
        "roles": dict(kw=L["blue"], op=L["lilac"], fn=L["yellow"], str=L["red"], type=L["magenta"],
                      num=L["green"], param=L["cyan"], self=L["blue"], key=L["cyan"], prop=L["lilac"],
                      deco=L["orange"], builtin=L["blue"], tag=L["blue"], attr=L["orange"], var=L["fg"],
                      datakey=L["cyan"]),
    },
]

themes = []
for v in VARIANTS:
    base = workbench(v["palette"])
    themes.append((v["file"], {
        "$schema": "vscode://schemas/color-theme",
        "name": v["label"],
        "type": v["type"],
        "semanticHighlighting": True,
        "colors": {**{k: v.get("surfaces", {}).get(val.lower(), val) for k, val in base.items()},
                   **v.get("overrides", {})},
        "tokenColors": token_colors(v["roles"], v["palette"]),
        "semanticTokenColors": semantic_colors(v["roles"], v["palette"]),
    }))

package = {
    "name": "snappa-pastel",
    "displayName": "Snappa Pastel",
    "description": "Pastel color themes for VS Code: five dark and two light, named after cat coats, with matching terminal colors.",
    "version": "1.1.0",
    "publisher": PUBLISHER,
    "license": "MIT",
    "icon": "images/icon.png",
    "galleryBanner": {"color": "#1a1a1a", "theme": "dark"},
    "engines": {"vscode": "^1.75.0"},
    "categories": ["Themes"],
    "keywords": ["theme", "dark theme", "light theme", "pastel", "color theme", "terminal", "minimal", "oled", "cat"],
    "main": "./extension.js",
    "activationEvents": ["onStartupFinished"],
    "contributes": {
        "themes": [{"label": v["label"], "uiTheme": "vs-dark" if v["type"] == "dark" else "vs",
                    "path": "./themes/" + v["file"]} for v in VARIANTS],
        "configuration": {
            "title": "Snappa Pastel",
            "properties": {
                "snappaPastel.accentColor": {
                    "type": "string",
                    "default": DEFAULT_ACCENT,
                    "enum": list(ACCENTS["dark"]),
                    "enumDescriptions": [f"{ACCENTS['dark'][k]} in dark themes, {ACCENTS['light'][k]} in light themes" for k in ACCENTS["dark"]],
                    "markdownDescription": "Accent color for notification badges, the active tab, panel and sidebar markers, buttons, focus outlines and the progress bar. Applies to every Snappa Pastel theme.",
                }
            },
        },
        "commands": [{"command": "snappaPastel.chooseAccent", "title": "Choose Accent Color", "category": "Snappa Pastel"}],
    },
    "scripts": {
        "generate": "python3 scripts/generate.py",
        "test": "node test/accent.test.js extension.js",
        "package": "vsce package",
    },
    "devDependencies": {"@vscode/vsce": "^4.1.1", "ovsx": "^1.5.0"},
}
if REPOSITORY:
    package["repository"] = {"type": "git", "url": REPOSITORY + ".git"}
    package["bugs"] = {"url": REPOSITORY + "/issues"}
    package["homepage"] = REPOSITORY + "#readme"

EXT_TEMPLATE = r"""// Snappa Pastel: applies the accent color chosen in the snappaPastel.accentColor setting.
// Generated by scripts/generate.py; edit that file instead.
//
// The accent is written as a block in workbench.colorCustomizations that only targets the
// Snappa Pastel themes, and removed again when the accent goes back to the default.
// It also moves people off the theme name used by version 1.0.0.
const vscode = require("vscode");

const ACCENTS = __ACCENTS__;
const DEFAULT_ACCENT = __DEFAULT__;
const THEME_KEYS = __THEME_KEYS__;
const RENAMED_THEMES = __RENAMED__;

function lum(hex) {
  const ch = (i) => {
    const c = parseInt(hex.slice(i, i + 2), 16) / 255;
    return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
  };
  return 0.2126 * ch(1) + 0.7152 * ch(3) + 0.0722 * ch(5);
}

function onColor(acc) {
  const l = lum(acc);
  return 1.05 / (l + 0.05) >= (l + 0.05) / (lum("#1a1a1a") + 0.05) ? "#ffffff" : "#1a1a1a";
}

function mix(c1, c2, t) {
  const p = (c, i) => parseInt(c.slice(i, i + 2), 16);
  return "#" + [1, 3, 5]
    .map((i) => Math.round(p(c1, i) + (p(c2, i) - p(c1, i)) * t).toString(16).padStart(2, "0"))
    .join("");
}

function accentColors(acc) {
  return {
    "focusBorder": acc + "66",
    "button.background": acc,
    "button.hoverBackground": mix(acc, "#ffffff", 0.2),
    "progressBar.background": acc,
    "badge.background": acc,
    "activityBarBadge.background": acc,
    "activityBar.activeBorder": acc,
    "tab.activeBorderTop": acc,
    "tab.unfocusedActiveBorderTop": acc + "66",
    "panelTitle.activeBorder": acc,
    "pickerGroup.foreground": acc,
    "settings.modifiedItemIndicator": acc,
    "button.foreground": onColor(acc),
    "badge.foreground": onColor(acc),
    "activityBarBadge.foreground": onColor(acc),
  };
}

// Every value this extension could have written, so a user's own override is never removed.
const OURS = {};
for (const mode of Object.keys(ACCENTS)) {
  for (const hex of Object.values(ACCENTS[mode])) {
    for (const [key, value] of Object.entries(accentColors(hex))) {
      (OURS[key] = OURS[key] || new Set()).add(value.toLowerCase());
    }
  }
}

async function applyAccent() {
  const name = vscode.workspace.getConfiguration("snappaPastel").get("accentColor", DEFAULT_ACCENT);
  const workbench = vscode.workspace.getConfiguration("workbench");
  const current = (workbench.inspect("colorCustomizations") || {}).globalValue || {};
  const next = { ...current };

  for (const mode of Object.keys(THEME_KEYS)) {
    const key = THEME_KEYS[mode];
    const block = { ...(current[key] || {}) };
    if (name === DEFAULT_ACCENT || !ACCENTS[mode][name]) {
      for (const k of Object.keys(OURS)) {
        if (typeof block[k] === "string" && OURS[k].has(block[k].toLowerCase())) delete block[k];
      }
    } else {
      Object.assign(block, accentColors(ACCENTS[mode][name]));
    }
    if (Object.keys(block).length) next[key] = block;
    else delete next[key];
  }

  if (JSON.stringify(next) === JSON.stringify(current)) return;
  await workbench.update("colorCustomizations", Object.keys(next).length ? next : undefined,
    vscode.ConfigurationTarget.Global);
}

// Version 1.0.0 shipped a single theme with a different name. Move anyone still using it.
async function migrateThemeNames() {
  const workbench = vscode.workspace.getConfiguration("workbench");
  for (const setting of ["colorTheme", "preferredDarkColorTheme"]) {
    const info = workbench.inspect(setting) || {};
    for (const [scope, target] of [["globalValue", vscode.ConfigurationTarget.Global],
                                   ["workspaceValue", vscode.ConfigurationTarget.Workspace]]) {
      const value = info[scope];
      if (typeof value === "string" && RENAMED_THEMES[value]) {
        await workbench.update(setting, RENAMED_THEMES[value], target);
      }
    }
  }
}

async function chooseAccent() {
  const config = vscode.workspace.getConfiguration("snappaPastel");
  const current = config.get("accentColor", DEFAULT_ACCENT);
  const items = Object.keys(ACCENTS.dark).map((name) => ({
    label: name.charAt(0).toUpperCase() + name.slice(1),
    description: (name === current ? "(current)  " : "") + ACCENTS.dark[name] + " dark · " + ACCENTS.light[name] + " light",
    name,
  }));
  const pick = await vscode.window.showQuickPick(items, { placeHolder: "Choose an accent color for Snappa Pastel" });
  if (pick) await config.update("accentColor", pick.name, vscode.ConfigurationTarget.Global);
}

function activate(context) {
  context.subscriptions.push(
    vscode.commands.registerCommand("snappaPastel.chooseAccent", chooseAccent),
    vscode.workspace.onDidChangeConfiguration((e) => {
      if (e.affectsConfiguration("snappaPastel.accentColor")) applyAccent();
    })
  );
  migrateThemeNames().then(applyAccent, applyAccent);
}

function deactivate() {}

module.exports = { activate, deactivate };
"""

readme = """# Snappa Pastel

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
| Text | `D_FG` | `L_FG` |
| Pink | `D_RED` | `L_RED` |
| Orange | `D_ORANGE` | `L_ORANGE` |
| Yellow | `D_YELLOW` | `L_YELLOW` |
| Green | `D_GREEN` | `L_GREEN` |
| Teal | `D_CYAN` | `L_CYAN` |
| Blue | `D_BLUE` | `L_BLUE` |
| Purple | `D_MAGENTA` | `L_MAGENTA` |
| Pale aqua | `D_ICE` | `L_ICE` |
| Lilac | `D_LILAC` | `L_LILAC` |

In the dark themes, the integrated terminal uses the original AizenDark iTerm2 values for its 16 colors.

## Credits

Dark palette adapted from the AizenDark iTerm2 color scheme. Icon and themes by Snappa-Alex. Released under the MIT License.
"""

changelog = """# Changelog

## 1.1.0

* Renamed to Snappa Pastel. The project now has light themes, so "Dark" no longer fit.
* Seven themes named after cat coats. Five dark: Tuxedo, Tabby (a classic terminal color layout), Calico (warm), Smoke (minimal) and Bombay (pure black). Two light: Cream (light Tuxedo) and Siamese (light Tabby).
* Anyone using the 1.0.0 theme, "Snappa Dark Pastel", is moved to Snappa Pastel Tuxedo automatically.
* Added an accent color setting with seven choices and a Choose Accent Color command.
* Notification badges, buttons, focus outlines, the progress bar, and the active tab, panel and sidebar markers use the accent color (purple by default).
* Neutral greys for comments, punctuation and sidebar text, and evened-out brightness across the code colors. The integrated terminal keeps the original iTerm2 values.
* Brighter comments and line numbers for easier reading: 4.3:1 and 3.3:1 contrast against the background.
* Markdown headings use a different color per level, and type names in Java, generics and C++ parameters are colored consistently.
* New tuxedo cat icon, Marketplace description and README.

## 1.0.0

* Initial release.
"""

os.makedirs(os.path.join(OUT, "themes"), exist_ok=True)
for fname, th in themes:
    with open(os.path.join(OUT, "themes", fname), "w") as f:
        json.dump(th, f, indent=2); f.write("\n")
THEME_KEYS = {mode: "".join(f"[{v['label']}]" for v in VARIANTS if v["type"] == mode) for mode in ("dark", "light")}
RENAMED = {"Snappa Dark Pastel": "Snappa Pastel Tuxedo"}
ext_js = EXT_TEMPLATE.replace("__ACCENTS__", json.dumps(ACCENTS, indent=2)) \
    .replace("__DEFAULT__", json.dumps(DEFAULT_ACCENT)) \
    .replace("__THEME_KEYS__", json.dumps(THEME_KEYS, indent=2)) \
    .replace("__RENAMED__", json.dumps(RENAMED, indent=2))
with open(os.path.join(OUT, "extension.js"), "w") as f:
    f.write(ext_js)
with open(os.path.join(OUT, "package.json"), "w") as f:
    json.dump(package, f, indent=2); f.write("\n")
for k in ("FG", "RED", "ORANGE", "YELLOW", "GREEN", "CYAN", "BLUE", "MAGENTA", "ICE", "LILAC"):
    readme = readme.replace(f"`D_{k}`", f"`{DARK[k.lower()]}`").replace(f"`L_{k}`", f"`{LIGHT[k.lower()]}`")
with open(os.path.join(OUT, "README.md"), "w") as f:
    f.write(readme)
with open(os.path.join(OUT, "CHANGELOG.md"), "w") as f:
    f.write(changelog)
with open(os.path.join(OUT, "LICENSE"), "w") as f:
    f.write("MIT License\n\nCopyright (c) 2026 Snappa-Alex\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the \"Software\"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:\n\nThe above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.\n\nTHE SOFTWARE IS PROVIDED \"AS IS\", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.\n")
print(f"wrote {OUT}: {len(themes)} themes, {len(themes[0][1]['colors'])} workbench colors, {len(themes[0][1]['tokenColors'])} token rules each")
