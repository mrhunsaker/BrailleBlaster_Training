# Command-Line Reference: Converting Files with brailleblaster-cli

This page is a quick reference for the command-line tools in **BrailleBlaster 3.3**. It follows Appendix D of the 3.3 User Guide. The lessons that teach the ideas behind it are [Lesson 13](../lessons/13-paper-size-and-embossers.md) (producing a BRF or PEF), [Lesson 19](../lessons/19-ebraille.md) (eBraille), and [Lesson 49](../lessons/49-file-management-and-student-privacy.md) (running a batch safely).

> [!NOTE]
> Menu paths and commands change between releases. Run `brailleblaster-cli --help` on your own computer to confirm what your build offers. Where this page says the guide does not state something, treat it as unverified and test it with a small file.

## What the command line can do

From a terminal or command prompt you can:

- start BrailleBlaster with a file already open;
- convert a document to a **BRF** or a **PEF** without opening any window or dialog;
- choose the braille translation (a **braille profile**) for one conversion;
- show the version, or a summary of the commands.

Converting from the command line is the right tool when you have many files, or when a script does the work. For one file, **File > Export > Save BRF/PEF** is just as good ([Lesson 13](../lessons/13-paper-size-and-embossers.md)).

## Two launchers

BrailleBlaster installs two launchers.

| Launcher | Use it for |
| -------- | ---------- |
| `brailleblaster` | Starting BrailleBlaster as a normal desktop program. On Windows it prints nothing in a Command Prompt or PowerShell window, so you would not see help, version, or error messages. |
| `brailleblaster-cli` | Typing commands in a terminal. It shows messages, help, and errors in the terminal window. |

If your computer says `brailleblaster-cli` is "not found", use the full path to the launcher, or add its folder to your `PATH`. Where the launchers are installed depends on your operating system and how you installed BrailleBlaster.

## Command summary

```text
brailleblaster-cli [-h] [-v] [<input-file>]
brailleblaster-cli export brf [--braille-profile <profile>] <input-file> <output-file>
brailleblaster-cli export pef [--braille-profile <profile>] <input-file> <output-file>
```

| Command or option | What it does |
| ----------------- | ------------ |
| *(no command)* | Starts BrailleBlaster normally. |
| `<input-file>` | With no command, opens this file when BrailleBlaster starts. |
| `-h`, `--help` | Shows help for the command it follows, then exits. |
| `-v`, `--version` | Shows the version, build commit, and build date, then exits. |
| `export brf` | Converts a document to a Braille Ready File. |
| `export pef` | Converts a document to a Portable Embosser Format file. |
| `--braille-profile <profile>` | Sets the braille translation for one export. |

Type command and option names in **lowercase**.

## Getting help and the version

```text
brailleblaster-cli --help
brailleblaster-cli export --help
brailleblaster-cli export brf --help
brailleblaster-cli --version
```

`export --help` lists the export formats your build offers. Use it to check a format that this page does not list.

## Opening a file at start-up

```text
brailleblaster-cli "C:\Users\me\Documents\Chapter 1.docx"
brailleblaster-cli ~/books/history.bbz
```

Put quotation marks around any file name that contains spaces. If the file cannot be found, is a folder, or cannot be read, BrailleBlaster shows an **Unable to Open File** window. **Continue** starts with a blank document. **Exit** closes the program with exit code `1`, and so does closing the window any other way.

## Converting a file

```text
brailleblaster-cli export <format> <input-file> <output-file>
```

- The **input file** can be any type BrailleBlaster can open, such as BBZ, DOCX, EPUB, HTML, Markdown, or NIMAS XML. Files made with BrailleBlaster 1.x or 2.0 convert too.
- The **output file** is created. **An existing file with the same name is replaced without warning.**
- `export` must be followed by a format. Typing `export` alone shows an error and a list of formats.
- The document is translated and formatted as it would be if you opened it in BrailleBlaster. It uses the translation and page settings saved in the document, or your defaults if the document has none.
- Opening a document for conversion does not change it. The input file is never saved or modified.

**BRF.** `brailleblaster-cli export brf "Chapter 1.docx" "Chapter 1.brf"` makes the same file as **File > Export > Save BRF/PEF**.

**PEF.** `brailleblaster-cli export pef science.bbz science-unit-3.pef` makes a PEF holding **all volumes**. The title stored in the PEF is the output file name without its extension, so `science-unit-3.pef` has the title `science-unit-3`. Do not put a student's name in that file name ([Lesson 49](../lessons/49-file-management-and-student-privacy.md)).

## Braille profiles

By default an export uses the translation saved in the document, or your default from **Settings > Translation Settings**. To use a different translation for one conversion, add `--braille-profile` and a profile name. It may come before or after the file names.

```text
brailleblaster-cli export brf --braille-profile UEB-UNCONTRACTED story.docx story.brf
brailleblaster-cli export pef math.bbz math.pef --braille-profile UEB-PLUS-NEMETH
```

A profile is used **only for that conversion**. It takes priority over the document's translation, and it does not change the input file or your default.

| Profile name | Translation |
| ------------ | ----------- |
| `UEB` | UEB (contracted) |
| `UEB-UNCONTRACTED` | UEB Uncontracted |
| `UEB-PLUS-NEMETH` | UEB with Nemeth |
| `UEB-UNCONTRACTED-PLUS-NEMETH` | UEB Uncontracted with Nemeth |
| `EBAE` | EBAE (contracted) |
| `EBAE-UNCONTRACTED` | EBAE Uncontracted |
| `SPANISH-US` | Spanish US (uncontracted) |
| `SPANISH-US-CONTRACTED` | Spanish US contracted |
| `CHEROKEE-PLUS-NEMETH` | Cherokee Plus Nemeth |

Type the name exactly as shown, in capitals. These are the same names as the **Braille Standard** list in **Settings > Translation Settings** ([Lesson 29](../lessons/29-ueb-technical-and-numeric-material.md)). A name that is not recognized converts nothing and prints `No Braille profile of '<name>' exists.`

> [!IMPORTANT]
> There is no profile for a **Contraction Relaxer** level. The Relaxer is a setting inside **Translation Settings** ([Lesson 11](../lessons/11-contraction-relaxer.md)), and the guide does not say whether a command-line export applies it. Do not assume it does. Export one file both ways, compare the BRFs, and record what you find. For a relaxed learner file, the safest check is to export the same document with **File > Export > Save BRF/PEF** and compare.

## Results and exit codes

A successful conversion prints **nothing** and creates the output file. A failure prints a short message.

| Message | Meaning |
| ------- | ------- |
| `Unable to open file` | The input file could not be opened. |
| `There was a problem converting your file to BRF` | The BRF could not be created. |
| `Unable to convert to PEF` | The PEF could not be created. |
| `No Braille profile of '<name>' exists.` | The profile name is not recognized. |
| `Start BrailleBlaster once and accept the licence before exporting from the command line.` | The license has never been accepted, so nothing is converted. |

| Exit code | Meaning |
| --------- | ------- |
| `0` | Success. |
| `1` | The file could not be opened or converted, the profile was not found, or the license has not been accepted. |
| `2` | The command was typed incorrectly, such as a missing file name or an unknown option. BrailleBlaster prints what was wrong and then the help for that command. |

Scripts should check the exit code and write the failures to a log, because a success prints nothing.

## Before you convert from the command line

- **Run BrailleBlaster normally once first** and accept the license. `export` skips the first-run setup.
- **You must be logged in to a desktop.** No window appears, but BrailleBlaster loads the same components as usual, so the commands do not work over a text-only remote connection.
- **Nothing asks you a question.** Messages and errors go to the terminal and the BrailleBlaster log.
- **Your setup is unchanged.** An export does not ask to save, does not change saved window sizes, and leaves any auto-save recovery for the next normal start.
- **Output files are replaced.** Choose names carefully, especially in scripts.
- **Java 25 or later is required** if you run BrailleBlaster with a Java installation of your own. Check with `java -version`.

## Examples

Convert one Word file to a BRF:

```text
brailleblaster-cli export brf report.docx report.brf
```

Make both formats from one file:

```text
brailleblaster-cli export brf lesson.bbz lesson.brf
brailleblaster-cli export pef lesson.bbz lesson.pef
```

Make an uncontracted copy and a contracted copy:

```text
brailleblaster-cli export brf --braille-profile UEB-UNCONTRACTED story.docx story-uncontracted.brf
brailleblaster-cli export brf --braille-profile UEB story.docx story-contracted.brf
```

Convert every Word file in a folder (Windows PowerShell):

```powershell
Get-ChildItem *.docx | ForEach-Object {
    $out = [System.IO.Path]::ChangeExtension($_.FullName, ".brf")
    brailleblaster-cli export brf $_.FullName $out
    if ($LASTEXITCODE -ne 0) { Write-Warning "Failed: $($_.Name)" }
}
```

Convert every Word file in a folder (Windows Command Prompt):

```bat
for %f in (*.docx) do brailleblaster-cli export brf "%f" "%~nf.brf"
```

In a `.bat` file, type `%%f` and `%%~nf` instead of `%f` and `%~nf`.

Convert Spanish files to contracted Spanish BRF, and report failures (macOS or Linux):

```bash
mkdir -p out
for f in spanish/*.docx; do
    brailleblaster-cli export brf --braille-profile SPANISH-US-CONTRACTED \
        "$f" "out/$(basename "${f%.docx}").brf" || echo "Failed: $f"
done
```

## What this page does not cover

- **eBraille.** The 3.3 User Guide lists only `brf` and `pef`. [Lesson 19](../lessons/19-ebraille.md) describes the experimental eBraille exporter. Run `brailleblaster-cli export --help` to see whether your build lists an `ebraille` format.
- **Printing and embossing.** Those are done in the program ([Lesson 13](../lessons/13-paper-size-and-embossers.md)). The command line only creates files.
- **Editing.** Opening a file with `brailleblaster-cli <input-file>` starts the normal program. All editing happens there.

---

## Source Citations

### Other sources used

- BBUG3 (3.3 edition), "Appendix D: Using BrailleBlaster from the Command Line": the two launchers, the command summary, help and version, opening a file at start-up, exporting to BRF and PEF, braille profiles, results and exit codes, things to know before converting, and the examples.
- BBUG3 (3.3 edition), "Setting Up Your Document > Setting Braille Translation": the Braille Standard names that match the profile names.

### References

- **BBUG3.** American Printing House for the Blind. (n.d.). *BrailleBlaster user manual* (BrailleBlaster user documentation). American Printing House for the Blind. https://aphtech.github.io/brailleblaster-docs/
