# Keyboard Shortcuts and Menu Paths

Shortcuts follow **Appendix B** of the BrailleBlaster 3.x User Guide, with the line-numbering and emphasis-removal shortcuts from the guide's own chapters. Menu paths were also checked against the application's source. If something differs in your version, check the **BrailleBlaster User Guide** (`F1`).

## File and view

| Shortcut | Action |
| -------- | ------ |
| `Ctrl+N` | New document |
| `Ctrl+O` | Open a document |
| `Ctrl+W` | Close a document |
| `Alt+F4` | Quit BrailleBlaster |
| `Ctrl+S` | Save |
| `Ctrl+Shift+S` | Save As (save in a custom location) |
| `Ctrl+P` | Print the Print View to a printer |
| `Ctrl+E` | Emboss |
| `Alt+Home` | Open the Braille Preview |
| `Alt+P` | Toggle the Print View |
| `Ctrl` plus the plus key / minus key | Increase / decrease font size by 1 point |
| `Shift+F10` | Open the context menu (same as a right click) |
| `F1` | Open the BrailleBlaster User Guide |

## Editing

| Shortcut | Action |
| -------- | ------ |
| `Ctrl+Z` / `Ctrl+Y` | Undo / redo |
| `Ctrl+X`, `Ctrl+C`, `Ctrl+V` | Cut, copy, paste |
| `Ctrl+F` | Open Find and Replace ([Lesson 12](../lessons/12-find-and-replace.md)) |
| `F3` / `Shift+F3` | Find the next / previous instance of the last search |
| `F6` / `Shift+F6` | Go to the next / previous open document (BrailleBlaster 3.3 can have up to 10 open) |
| `F7` | Spell check |
| `Shift+Enter` | Insert a line break |
| `Ctrl+Enter` | Insert a page break |
| `Ctrl+5` | Convert selected text to a print page number |
| `Ctrl+Space` | Insert a non-breaking space |
| `Ctrl+R` | Repeat the last style applied |

## Translation and math

| Shortcut | Action |
| -------- | ------ |
| `Ctrl+M` | Toggle Math Translation ([Lesson 7](../lessons/07-math-translation-toggle.md)) |
| `Ctrl+Shift+T` | **Change Translation: Uncontracted**, for the selected text ([Lesson 11](../lessons/11-contraction-relaxer.md)) |
| `Ctrl+D` | **Change Translation: Direct**, for the selected text |
| `Ctrl+T` | Correct Braille Translation ([Lesson 28](../lessons/28-editing-the-translation.md)) |
| `Alt+X` | Six Key Mode on and off. It works in the Print View and in the Table Editor, and it is one shared setting ([Lesson 25](../lessons/25-tables.md)) |
| `Ctrl+Shift+` ` | Show or hide the **Debug** menu |

The **Contraction Relaxer** has no shortcut. In BrailleBlaster 3.3 it is in **Settings > Translation Settings**. In the Table Editor, the shortcuts for emphasis and translation (`Ctrl+Shift+T`, `Ctrl+D`, `Ctrl+M`, `Alt+X`) are the same as in the Print View.

## Navigation

| Shortcut | Action |
| -------- | ------ |
| `Ctrl+G` | Open the page selection options (**Navigate > Go To Page**) |
| `Ctrl+Home` / `Ctrl+End` | First / last page of the document |
| `Ctrl+Down` / `Ctrl+Up` | Next / previous element |
| `Page Up` / `Page Down` | Next / previous page, as listed in the guide |
| `Alt+End` | Open the Book Tree (NIMAS files) |

## Typeforms and emphasis ([Lesson 3](../lessons/03-typeface-emphasis.md))

| Shortcut | Action |
| -------- | ------ |
| `Ctrl+B` | Bold |
| `Ctrl+I` | Italic |
| `Ctrl+U` | Underline |
| `Alt+Shift+S` | Script |
| `Shift+Alt+1` to `Shift+Alt+5` | Transcriber-Defined Typeforms 1 to 5 |
| `Ctrl+Shift+R` | Remove Emphasis from Section |

## Line numbers ([Lesson 30](../lessons/30-line-numbers.md))

| Shortcut | Action |
| -------- | ------ |
| `Ctrl+F2` | Wrap Prose |
| `F2` | Insert a line number |
| `Ctrl+Shift+F2` | Edit a line number |

## Style loadouts

A **loadout** (see [Lesson 4](../lessons/04-layout-styles.md)) is a set of styles on the number keys. Choose the loadout with `Ctrl+Shift` plus a letter, then press `Alt` plus a number from 1 to 8 to apply the style level in that loadout.

| Shortcut | Loadout |
| -------- | ------- |
| `Ctrl+Shift+B` | Basic |
| `Ctrl+Shift+H` | Heading |
| `Ctrl+Shift+L` | Lists |
| `Ctrl+Shift+P` | Poetry |
| `Ctrl+Shift+A` | Plays |
| `Ctrl+Shift+G` | Glossary |
| `Ctrl+Shift+I` | Index |
| `Ctrl+Shift+E` | Exercise Material |
| `Ctrl+Shift+C` | Caption |
| `Ctrl+Shift+N` | Notes |
| `Ctrl+Shift+U` | Numeric |
| `Alt+1` to `Alt+8` | Apply the style level for the current loadout |

> [!NOTE]
> The **Miscellaneous** loadout has **no keyboard shortcut**. The User Guide lists one, but the program's code does not define it. Choose those styles from the **Styles** menu or the Styles toolbar (for example **Styles > Miscellaneous > Page**, used in [Lesson 21](../lessons/21-running-heads-and-page-numbers.md)).

## Where tools live

| Task | Menu path | Lesson |
| ---- | --------- | ------ |
| Show, hide, or rearrange views | **View > Toggle Views** | [1](../lessons/01-navigating-the-interface.md) |
| Breadcrumbs | **View > Toggle Views > Breadcrumbs** | [4](../lessons/04-layout-styles.md) |
| Remove a container style | Click the **CONTAINER** button in Breadcrumbs to highlight everything in it, then apply **Body Text** | [4](../lessons/04-layout-styles.md) |
| Style levels | **Styles > Configure > Style Levels** | [4](../lessons/04-layout-styles.md) |
| Math toolbar | **View > Toolbar > Math** | [7](../lessons/07-math-translation-toggle.md) |
| Nemeth Block / Inline | **Math > Nemeth Block**, **Nemeth Inline** | [7](../lessons/07-math-translation-toggle.md) |
| ASCII Math Hub | **Math > ASCII Math Hub** | [8](../lessons/08-ascii-math-hub.md) |
| Spatial Math Editor | **Math > Spatial Math Editor** | [9](../lessons/09-spatial-math-editor.md) |
| Contraction Relaxer | **Settings > Translation Settings > Contraction Relaxer** (needs UEB-UNCONTRACTED or UEB-UNCONTRACTED-PLUS-NEMETH) | [11](../lessons/11-contraction-relaxer.md) |
| Change translation | **Tools > Change Translation** | [11](../lessons/11-contraction-relaxer.md) |
| Find and Replace | **Edit > Find and Replace** | [12](../lessons/12-find-and-replace.md) |
| Page properties | **Settings > Page Properties** | [13](../lessons/13-paper-size-and-embossers.md) |
| Embosser settings | **Settings > Embosser Settings** | [13](../lessons/13-paper-size-and-embossers.md) |
| Save a BRF or PEF | **File > Export > Save BRF/PEF** | [13](../lessons/13-paper-size-and-embossers.md) |
| Convert files without opening a window | `brailleblaster-cli export brf` or `export pef` in a terminal | [Command-Line Reference](command-line.md) |
| Go to a page | **Navigate > Go To Page** | [1](../lessons/01-navigating-the-interface.md) |
| Braille Preview | **File > Braille Preview** | [1](../lessons/01-navigating-the-interface.md) |
| Translation code and grade | **Settings > Translation Settings > Braille Standard** | [7](../lessons/07-math-translation-toggle.md), [29](../lessons/29-ueb-technical-and-numeric-material.md) |
| Type braille into a table cell | **Table Editor > Translation > Six Key Mode** (`Alt+X`) | [25](../lessons/25-tables.md) |
| Volume breaks | **Volume Manager > Insert** (Debug menu in 3.x) | [23](../lessons/23-toc-and-volumes.md) |
| Table of Contents | **TOC Builder** (Debug menu in 3.x) | [23](../lessons/23-toc-and-volumes.md) |
| T-pages | **T-Page Generator** (Debug menu in 3.x) | [24](../lessons/24-t-page-generator.md) |
| Running head | **Insert > Running Head** | [21](../lessons/21-running-heads-and-page-numbers.md) |
| Page number settings | **Settings > Page Numbers** | [21](../lessons/21-running-heads-and-page-numbers.md) |
| Edit a page number | **Edit > Edit Page Number** | [21](../lessons/21-running-heads-and-page-numbers.md) |
