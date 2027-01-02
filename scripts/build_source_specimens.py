#!/usr/bin/env python3
"""Generate the downloadable Word source specimens for the practice library.

Run from the repository root:   python3 scripts/build_source_specimens.py
Check only (no writing):        python3 scripts/build_source_specimens.py --check
Requires: python-docx. The check also uses Pandoc, the same reader BrailleBlaster uses.

Why this exists: several practice pages (the Word source sample, the emphasis audit,
the table samples, and so on) used to show their document as text on the web page
only. A student has to open a real file in BrailleBlaster, so every specimen here is
a genuine .docx that uses real Word styles: Heading 1 to 3, list numbering that
Pandoc reads as lists, character styles for bold and italic, and a table with a
header row. Every file is generated, so edit this script and re-run it instead of
editing the output files by hand.

Output goes next to the page that links to it, so the page can link the file with a
plain relative name.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "my-book" / "src"
SF = SRC / "supplemental-practice" / "source-files"
MP = SRC / "supplemental-practice" / "math-practice"
AUTHOR = "BrailleBlaster Training Course"


# --------------------------------------------------------------------------- helpers
def new_document(title: str) -> docx.document.Document:
    d = docx.Document()
    d.core_properties.title = title
    d.core_properties.author = AUTHOR
    d.core_properties.comments = "Practice file. Synthetic content for training only."
    return d


def runs(paragraph, *parts):
    """Add text. A part is a string, ('b', text) for bold, or ('i', text) for italic.

    Bold and italic use the real Word character styles Strong and Emphasis, the same
    way the course's other sample files do.
    """
    for part in parts:
        if isinstance(part, str):
            paragraph.add_run(part)
        else:
            kind, text = part
            run = paragraph.add_run(text)
            run.style = {"b": "Strong", "i": "Emphasis"}[kind]
    return paragraph


def para(d, *parts, style=None):
    p = d.add_paragraph(style=style)
    return runs(p, *parts)


def _numbering(d):
    return d.part.numbering_part.numbering_definitions._numbering


def new_list(d, formats):
    """Create a multilevel list and return its numId.

    formats is one Word number format per level, for example ["decimal", "bullet"]
    for a numbered list whose sub-items are bullets. Every call starts at 1, so two
    numbered lists in one file each begin at "1." instead of continuing.
    """
    numbering = _numbering(d)
    abstract_ids = [int(a.get(qn("w:abstractNumId"))) for a in numbering.findall(qn("w:abstractNum"))]
    num_ids = [int(n.get(qn("w:numId"))) for n in numbering.findall(qn("w:num"))]
    aid, nid = max(abstract_ids) + 1, max(num_ids) + 1

    abstract = OxmlElement("w:abstractNum")
    abstract.set(qn("w:abstractNumId"), str(aid))
    kind = OxmlElement("w:multiLevelType")
    kind.set(qn("w:val"), "hybridMultilevel")
    abstract.append(kind)
    for level, fmt in enumerate(formats):
        lvl = OxmlElement("w:lvl")
        lvl.set(qn("w:ilvl"), str(level))
        start = OxmlElement("w:start")
        start.set(qn("w:val"), "1")
        num_fmt = OxmlElement("w:numFmt")
        num_fmt.set(qn("w:val"), fmt)
        text = OxmlElement("w:lvlText")
        text.set(qn("w:val"), "\u2022" if fmt == "bullet" else f"%{level + 1}.")
        jc = OxmlElement("w:lvlJc")
        jc.set(qn("w:val"), "left")
        ppr = OxmlElement("w:pPr")
        ind = OxmlElement("w:ind")
        ind.set(qn("w:left"), str(720 * (level + 1)))
        ind.set(qn("w:hanging"), "360")
        ppr.append(ind)
        for child in (start, num_fmt, text, jc, ppr):
            lvl.append(child)
        abstract.append(lvl)
    # Word requires every abstractNum to come before the first num element.
    first_num = numbering.find(qn("w:num"))
    first_num.addprevious(abstract)

    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(nid))
    ref = OxmlElement("w:abstractNumId")
    ref.set(qn("w:val"), str(aid))
    num.append(ref)
    numbering.append(num)
    return nid, tuple(formats)


def item(d, the_list, level, *parts):
    """A list paragraph at the given level of a list made with new_list().

    The paragraph uses Word's own List Bullet / List Number styles (and the "2" styles
    for the second level). The numbering itself comes from this list, so a second
    numbered list in the same file restarts at 1.
    """
    num_id, formats = the_list
    base = "List Bullet" if formats[level] == "bullet" else "List Number"
    p = d.add_paragraph(style=base if level == 0 else f"{base} {level + 1}")
    num_pr = p._p.get_or_add_pPr().get_or_add_numPr()
    num_pr.get_or_add_ilvl().val = level
    num_pr.get_or_add_numId().val = num_id
    return runs(p, *parts)


def box(paragraph):
    """Draw a single-line box around a paragraph. Neighboring boxed paragraphs join."""
    ppr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    for side in ("top", "left", "bottom", "right"):
        edge = OxmlElement(f"w:{side}")
        edge.set(qn("w:val"), "single")
        edge.set(qn("w:sz"), "8")
        edge.set(qn("w:space"), "6")
        edge.set(qn("w:color"), "auto")
        borders.append(edge)
    ppr.insert_element_before(
        borders, "w:shd", "w:tabs", "w:suppressAutoHyphens", "w:kinsoku", "w:wordWrap",
        "w:overflowPunct", "w:topLinePunct", "w:autoSpaceDE", "w:autoSpaceDN", "w:bidi",
        "w:adjustRightInd", "w:snapToGrid", "w:spacing", "w:ind", "w:contextualSpacing",
        "w:mirrorIndents", "w:suppressOverlap", "w:jc", "w:textDirection", "w:textAlignment",
        "w:textboxTightWrap", "w:outlineLvl", "w:divId", "w:cnfStyle", "w:rPr", "w:sectPr",
        "w:pPrChange",
    )


def table(d, header, rows, right_align=()):
    """A real Word table whose first row is marked as the header row."""
    t = d.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    head = t.rows[0]
    tr_pr = head._tr.get_or_add_trPr()
    flag = OxmlElement("w:tblHeader")
    flag.set(qn("w:val"), "true")
    tr_pr.append(flag)
    for cell, text in zip(head.cells, header):
        cell.paragraphs[0].text = ""
        runs(cell.paragraphs[0], ("b", text))
    for row in rows:
        cells = t.add_row().cells
        for cell, text in zip(cells, row):
            cell.paragraphs[0].text = text
    for index in right_align:
        for row in t.rows:
            row.cells[index].paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.RIGHT
    d.add_paragraph()
    return t


# --------------------------------------------------------------------------- specimens
def word_source_sample():
    d = new_document("Community Garden Orientation")
    d.add_heading("Community Garden Orientation", level=1)
    para(d, ("b", "Welcome"))
    para(d, "The community garden has three work areas. Volunteers should sign in before beginning work.")
    d.add_heading("Safety", level=2)
    para(d, "Wear gloves when handling soil or compost. Do not use tools that are damaged.")
    d.add_heading("Weekly tasks", level=2)
    steps = new_list(d, ["decimal", "decimal"])
    item(d, steps, 0, "Check the watering schedule.")
    item(d, steps, 0, "Remove weeds from assigned beds.")
    item(d, steps, 1, "Place weeds in the green bin.")
    item(d, steps, 1, "Leave established plants undisturbed.")
    item(d, steps, 0, "Return tools to the storage cabinet.")
    para(d, ("b", "Important:"), " Report a broken hose to the site coordinator.")
    d.add_heading("Contact", level=2)
    para(d, "For this exercise, contact the fictional coordinator at garden@example.invalid.")
    return d


def structured_content():
    d = new_document("Field Guide: Seed Starting")
    d.add_heading("Field Guide: Seed Starting", level=1)
    d.add_heading("Before planting", level=2)
    d.add_heading("Materials", level=3)
    bullets = new_list(d, ["bullet"])
    for text in ("Seed trays", "Growing medium", "Labels", "Watering container"):
        item(d, bullets, 0, text)
    d.add_heading("Prepare the trays", level=3)
    steps = new_list(d, ["decimal"])
    for text in ("Clean each tray.", "Add growing medium.", "Moisten the medium without flooding it."):
        item(d, steps, 0, text)
    d.add_heading("After planting", level=2)
    after = new_list(d, ["decimal", "bullet"])
    item(d, after, 0, "Label each tray with:")
    for text in ("Plant name", "Date planted", "Variety"):
        item(d, after, 1, text)
    item(d, after, 0, "Place trays in the designated area.")
    item(d, after, 0, "Record germination observations.")
    d.add_heading("Observation schedule", level=2)
    table(d, ["Day", "Observation"], [
        ["1", "Record initial condition"],
        ["5", "Check for emergence"],
        ["10", "Record percentage emerged"],
    ])
    return d


def emphasis_audit():
    d = new_document("Emphasis and Search Audit")
    d.add_heading("Emphasis and Search Audit", level=1)
    para(d, "Source convention: bold text is marked for emphasis; quoted labels are literal text.")
    para(d, 'The label "TEMP-CODE" appears in the heading, note, and final paragraph. Replace only exact '
            'occurrences with "REVIEW-CODE" in the working copy.')
    para(d, ("b", "Do not"), ' replace the word "temporary" or the phrase "code review."')
    para(d, 'Negative control: the phrase "temporary code review" is not a match.')
    para(d, "Final check: search for TEMP-CODE again. The expected result after a complete replacement is zero matches.")
    return d


def special_structures():
    d = new_document("Special Structures Studio")
    d.add_heading("Special Structures Studio", level=1)
    d.add_heading("Short play: The Greenhouse", level=2)
    para(d, ("b", "Characters:"), " Mira, Jo")
    para(d, ("b", "Mira:"), " Did you label the seedlings?")
    para(d, ("b", "Jo:"), " Yes. The labels include the variety and planting date.")
    para(d, ("i", "[They inspect the trays.]"))
    para(d, ("b", "Mira:"), " This tray needs more light.")
    d.add_heading("Poem: Rain on the Roof", level=2)
    poem = d.add_paragraph()
    lines = ["Rain taps softly on the pane,", "Then gathers, runs, and starts again.",
             "The garden drinks; the pathways shine,", "And every leaf reflects the line."]
    for number, line in enumerate(lines):
        run = poem.add_run(line)
        if number < len(lines) - 1:
            run.add_break()
    d.add_heading("Boxed note", level=2)
    first = para(d, ("b", "REMINDER"), style="Quote")
    second = para(d, "Keep the seed inventory updated after each planting session. Record unused packets and "
                     "their storage location.", style="Quote")
    box(first)
    box(second)
    return d


def table_examples():
    d = new_document("Table Analysis Samples")
    d.add_heading("Table Analysis Samples", level=1)
    d.add_heading("Table A: Weekly rota", level=2)
    table(d, ["Day", "Opening", "Closing"], [
        ["Monday", "Lee", "Morgan"], ["Tuesday", "Sam", "Lee"], ["Wednesday", "Morgan", "Sam"]])
    d.add_heading("Table B: Supply inventory", level=2)
    table(d, ["Item", "Quantity", "Storage", "Reorder threshold"], [
        ["Seed trays", "24", "Cabinet A", "8"],
        ["Plant labels", "150", "Drawer 2", "40"],
        ["Gloves", "36 pairs", "Cabinet B", "12 pairs"]], right_align=(1, 3))
    d.add_heading("Table C: Comparison", level=2)
    table(d, ["Feature", "Method North", "Method South"], [
        ["Setup time", "15 minutes", "25 minutes"],
        ["Water use", "Low", "Moderate"],
        ["Best use", "Small trays", "Large beds"]])
    para(d, "For each table, identify header relationships and whether a table layout or clearly structured "
            "linear presentation best serves the reader. Do not assume a visual grid must be reproduced unchanged.")
    return d


def glossary_index_sample():
    d = new_document("Glossary and Index Production Sample")
    d.add_heading("Glossary and Index Production Sample", level=1)
    d.add_heading("Glossary", level=2)
    terms = new_list(d, ["bullet"])
    item(d, terms, 0, ("b", "Germination:"), " The process by which a seed begins to grow.")
    item(d, terms, 0, ("b", "Hardening off:"), " Gradually exposing indoor-grown plants to outdoor conditions.")
    item(d, terms, 0, ("b", "Mulch:"), " Material placed on soil to conserve moisture and suppress weeds.")
    d.add_heading("Index entries", level=2)
    entries = [("Compost, 12\u201314", ["finished, 13", "temperature, 14"]),
               ("Seedlings, 4, 8\u201310", ["spacing, 9", "transplanting, 10"]),
               ("Watering, 5\u20137", ["schedule, 6", "troubleshooting, see also Plant health"])]
    for main, subs in entries:
        para(d, main)
        for sub in subs:
            p = para(d, sub)
            p.paragraph_format.left_indent = Inches(0.35)
    d.add_heading("Production questions", level=2)
    questions = new_list(d, ["decimal"])
    for text in ("Which terms require cross-reference handling?",
                 "Are page references meaningful only within one volume or across a set?",
                 "What additional information is needed before finalizing the index?"):
        item(d, questions, 0, text)
    return d


def translation_edit_cases():
    d = new_document("Translation-Edit Decision Cases")
    d.add_heading("Translation-Edit Decision Cases", level=1)
    para(d, "For each case, identify context, applicable guidance, least-invasive corrective action, and "
            "verification step. Do not apply a global change to solve a local problem without evidence.")
    cases = new_list(d, ["decimal"])
    for text in ("A technical term is correct in most of a chapter but incorrect in one occurrence.",
                 "A symbol appears differently in a displayed equation and ordinary prose.",
                 "A proper name is contracted in a way that obscures intended spelling.",
                 "A recurring pattern appears throughout a document and may reflect an import or style issue.",
                 "A source contains an apparent typographical error that affects meaning.",
                 "A requested change conflicts with the stated production specification."):
        item(d, cases, 0, text)
    para(d, "Record whether the case calls for a local edit, source correction request, document-level setting "
            "review, transcriber's note, or supervisor consultation. Justify the choice.")
    d.add_heading("Your decisions", level=2)
    table(d, ["Case", "Context", "Guidance", "Action", "Verification", "Justification"],
          [[str(n), "", "", "", "", ""] for n in range(1, 7)])
    return d


def mixed_math_literary():
    d = new_document("Mixed Literary and Mathematical Passage")
    d.add_heading("Mixed Literary and Mathematical Passage", level=1)
    para(d, "The class measured three garden beds. Bed A was 2 meters long. Bed B was 3 meters long. "
            "The total length was 2 + 3 = 5 meters.")
    para(d, "The teacher wrote, \u201cAdd the lengths: 2 + 3.\u201d The plus sign in this sentence is being "
            "discussed as a symbol, not used as an operation.")
    para(d, "For a rectangle, area is calculated by multiplying length by width. If length is l and width is w, "
            "then A = lw. For a bed measuring 4 meters by 1.5 meters, the area is 4 \u00d7 1.5 = 6 square meters.")
    para(d, "A student wrote the expression x + 2 in a notebook. Later, the student wrote, \u201cThe letter x is "
            "used as a variable.\u201d")
    return d


def technical_numeric_set():
    d = new_document("UEB Technical and Numeric Practice Set")
    d.add_heading("UEB Technical and Numeric Practice Set", level=1)
    items = new_list(d, ["decimal"])
    for text in ("Measurement: 0.075 millimeters.", "Temperature range: -4\u00b0C to 12\u00b0C.", "Ratio: 3:5.",
                 "Date: 11/25/2026.", "Web address: https://example.invalid/path?q=2.",
                 "Formula for context recognition: H2O.", "Expression: (a + b) / c.",
                 "File name: lesson_07_math.md.", "Software version: v2.10.4.",
                 "A mixed passage in which a symbol is first discussed as a character and then used mathematically."):
        item(d, items, 0, text)
    return d


# page (markdown) -> (output file, builder, section, stop_at)
#   section: the part of the page the file must match (None means the whole preview).
#   stop_at: text in the file after which extra, file-only material begins (a blank worksheet table).
SPECIMENS = {
    SF / "word-source-sample.md": (SF / "word-source-sample.docx", word_source_sample, None, None),
    SF / "structured-content.md": (SF / "structured-content.docx", structured_content, None, None),
    SF / "emphasis-audit.md": (SF / "emphasis-audit.docx", emphasis_audit, None, None),
    SF / "special-structures.md": (SF / "special-structures.docx", special_structures, None, None),
    SF / "table-examples.md": (SF / "table-examples.docx", table_examples, None, None),
    SF / "glossary-index-sample.md": (SF / "glossary-index-sample.docx", glossary_index_sample, None, None),
    SF / "translation-edit-cases.md": (SF / "translation-edit-cases.docx", translation_edit_cases, None, "Your decisions"),
    MP / "mixed-math-literary.md": (MP / "mixed-math-literary.docx", mixed_math_literary, "Passage", None),
    MP / "technical-numeric-set.md": (MP / "technical-numeric-set.docx", technical_numeric_set, "items", None),
}


# --------------------------------------------------------------------------- checking
PREVIEW = "**Preview of the file.**"


def words(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


def page_words(md: str, section: str | None) -> list[str]:
    """The words of the page that the downloadable file must contain."""
    if section == "Passage":
        return words(re.search(r"(?s)## Passage\n(.*?)(?=\n## )", md).group(1))
    if section == "items":
        return words("\n".join(re.findall(r"(?m)^\d+\. .*$", md)))
    # a whole-specimen page: everything after the preview line
    return words(md.split(PREVIEW, 1)[1].split("\n", 1)[1])


def pandoc_command() -> str:
    """Pandoc on the PATH, or the copy that the pypandoc_binary package installs."""
    found = shutil.which("pandoc")
    if found:
        return found
    import pypandoc  # installed by: pip install pypandoc_binary
    return pypandoc.get_pandoc_path()


def docx_words(path: Path, drop_title: bool, stop_at: str | None) -> list[str]:
    done = subprocess.run([pandoc_command(), "-f", "docx", "-t", "plain", "--wrap=none", str(path)],
                          capture_output=True, text=True, check=True)
    text = done.stdout
    if drop_title:
        text = text.split("\n", 1)[1]
    if stop_at:
        text = text.split(stop_at, 1)[0]
    return words(text)


def check(page: Path, out: Path, section: str | None, stop_at: str | None) -> list[str]:
    if not out.exists():
        return [f"{out.name} does not exist"]
    md = page.read_text(encoding="utf-8")
    if section is None and PREVIEW not in md:
        return [f"{page.name}: missing the '{PREVIEW}' line that starts the preview"]
    expected = page_words(md, section)
    actual = docx_words(out, drop_title=section is not None, stop_at=stop_at)
    if expected == actual:
        return []
    missing = [w for w in expected if w not in actual][:8]
    extra = [w for w in actual if w not in expected][:8]
    return [f"{out.name}: text differs from {page.name} (missing {missing}, extra {extra}, "
            f"{len(expected)} words on the page and {len(actual)} in the file)"]


def main() -> int:
    check_only = "--check" in sys.argv
    problems = []
    for page, (out, builder, section, stop_at) in SPECIMENS.items():
        if not check_only:
            builder().save(out)
            print(f"wrote {out.relative_to(ROOT)}")
        problems += check(page, out, section, stop_at)
    for line in problems:
        print("PROBLEM:", line)
    if not problems:
        print("all specimen files exist and match their pages" if check_only else "checked: files match their pages")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
