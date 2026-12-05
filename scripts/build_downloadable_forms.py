#!/usr/bin/env python3
"""Build printable/editable DOCX and spreadsheet versions of course forms.

The Markdown files remain the authoritative source. During site builds this script
creates the downloadable files, rewrites form-only HTML pages as download indexes,
and redirects cross-references to the actual working files.
"""
from __future__ import annotations

import argparse
import re
import posixpath
from pathlib import Path, PurePosixPath
from typing import Iterable

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parents[1]
BOOK_SRC = ROOT / "my-book" / "src"
DOWNLOADS = BOOK_SRC / "downloads"
SOURCE_BACKUPS = ROOT / "scripts" / ".form_sources"

# These pages contain records, forms, checklists, rubrics, or worksheets that
# learners/instructors are expected to complete. Their Markdown is the source
# for the downloadable files; the published HTML page becomes a download index.
FORM_PAGES = [
    "reference/job-aids.md",
    "reference/student-job-aids-and-logbooks.md",
    "instructor/course-delivery-toolkit.md",
    "instructor/cohort-pacing-tracker.md",
    "instructor/cohort-session-record.md",
    "instructor/cohort-skills-dashboard.md",
    "instructor/cohort-management/delivery-pacing-tracker.md",
    "instructor/cohort-management/learner-progress-register.md",
    "instructor/end-of-course-cohort-report.md",
    "instructor/learner-progress-register.md",
    "instructor/assessment-rubrics/evaluator-score-sheet.md",
    "instructor/assessment-rubrics/observation-checklist.md",
    "instructor/assessment-rubrics/remediation-retest-form.md",
    "instructor/assessment-rubrics/applied-import-assessment-rubric.md",
    "instructor/assessment-rubrics/conversion-rubric.md",
    "instructor/assessment-rubrics/practice-assignment-rubric.md",
    "instructor/assessment-rubrics/proofreading-qa-rubric.md",
    "instructor/capstone-rubric.md",
    "supplemental-practice/production-challenges/production-handoff-checklist.md",
    "supplemental-practice/production-challenges/production-qa-scorecard.md",
    "supplemental-practice/production-challenges/production-worklog-template.md",
    "supplemental-practice/production-challenges/capstone-production-brief.md",
    "supplemental-practice/production-challenges/pagination-volume-planning-lab.md",
    "supplemental-practice/seeded-errors/error-log-template.md",
    "supplemental-practice/source-files/ebraille-review-checklist.md",
    "supplemental-practice/student-assignments/applied-import-assessment-pack.md",
    "supplemental-practice/student-assignments/capstone-intake-packet.md",
    "supplemental-practice/student-assignments/competency-evidence-log.md",
    "supplemental-practice/student-assignments/competency-skills-signoff.md",
    "supplemental-practice/student-assignments/course-completion-checklist.md",
    "supplemental-practice/student-assignments/instructor-led-practical-assessment.md",
    "supplemental-practice/student-assignments/practical-assessment-results-record.md",
    "supplemental-practice/student-assignments/production-handoff-template.md",
    "supplemental-practice/student-assignments/peer-review-protocol.md",
    "supplemental-practice/student-assignments/project-review-record.md",
    "supplemental-practice/graphics-practice/description-rubric.md",
]

BLUE = "DCEAF7"
PALE_BLUE = "EFF5FB"
DARK_BLUE = "24476A"
THIN_BLUE = "B7CDE2"


def slug_for(rel: str) -> str:
    return PurePosixPath(rel).with_suffix("").as_posix().replace("/", "--")


def clean_inline(text: str) -> str:
    text = re.sub(r"\\([*_#|])", r"\1", text)
    text = re.sub(r"!\[([^]]*)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"\[([^]]+)\]\[[^]]*\]", r"\1", text)
    text = re.sub(r"\*\*(.*?)\*\*", r"\1", text)
    text = re.sub(r"__(.*?)__", r"\1", text)
    text = re.sub(r"(?<!\\)\*(.*?)\*", r"\1", text)
    text = re.sub(r"(?<!\\)_(.*?)_", r"\1", text)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"<[^>]+>", "", text)
    return text.strip()


def split_table_row(line: str) -> list[str]:
    value = line.strip().strip("|")
    # Course tables do not use literal unescaped pipe characters in cells.
    return [clean_inline(cell.strip()) for cell in value.split("|")]


def parse_tables(markdown: str) -> list[tuple[str, list[list[str]]]]:
    lines = markdown.splitlines()
    tables: list[tuple[str, list[list[str]]]] = []
    heading = "Working form"
    i = 0
    while i < len(lines):
        if re.match(r"^#{1,6}\s+", lines[i]):
            heading = clean_inline(re.sub(r"^#{1,6}\s+", "", lines[i]))
        if i + 1 < len(lines) and "|" in lines[i] and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            rows = [split_table_row(lines[i])]
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                rows.append(split_table_row(lines[i]))
                i += 1
            if rows:
                width = max(len(row) for row in rows)
                rows = [row + [""] * (width - len(row)) for row in rows]
                tables.append((heading, rows))
            continue
        i += 1
    return tables


def set_cell_shading(cell, fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = tc_pr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        tc_pr.append(shd)
    shd.set(qn("w:fill"), fill)


def set_repeat_table_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)


def add_docx_table(doc: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    width = max(len(row) for row in rows)
    table = doc.add_table(rows=1, cols=width)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for row_index, values in enumerate(rows):
        cells = table.rows[0].cells if row_index == 0 else table.add_row().cells
        for col_index in range(width):
            cell = cells[col_index]
            cell.text = values[col_index] if col_index < len(values) else ""
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            for paragraph in cell.paragraphs:
                paragraph.paragraph_format.space_after = Pt(2)
                for run in paragraph.runs:
                    run.font.size = Pt(8.5)
                    if row_index == 0:
                        run.bold = True
                        run.font.color.rgb = RGBColor(36, 71, 106)
            set_cell_shading(cell, BLUE if row_index == 0 else (PALE_BLUE if row_index % 2 == 0 else "FFFFFF"))
        if row_index == 0:
            set_repeat_table_header(table.rows[0])
    doc.add_paragraph()


def build_docx(title: str, markdown: str, output: Path) -> None:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.55)
    section.bottom_margin = Inches(0.55)
    section.left_margin = Inches(0.62)
    section.right_margin = Inches(0.62)
    styles = doc.styles
    styles["Normal"].font.name = "Aptos"
    styles["Normal"].font.size = Pt(9)
    styles["Normal"].paragraph_format.space_after = Pt(4)
    for style_name, size in (("Title", 20), ("Heading 1", 16), ("Heading 2", 13), ("Heading 3", 11)):
        styles[style_name].font.name = "Aptos Display"
        styles[style_name].font.size = Pt(size)
        styles[style_name].font.color.rgb = RGBColor(36, 71, 106)

    lines = markdown.splitlines()
    i = 0
    title_written = False
    while i < len(lines):
        line = lines[i].rstrip()
        if not line or line in ("---", "{HB}"):
            i += 1
            continue
        if i + 1 < len(lines) and "|" in line and re.match(r"^\s*\|?\s*:?-{3,}", lines[i + 1]):
            rows = [split_table_row(line)]
            i += 2
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                rows.append(split_table_row(lines[i]))
                i += 1
            add_docx_table(doc, rows)
            continue
        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            text = clean_inline(heading.group(2))
            if level == 1 and not title_written:
                p = doc.add_paragraph(style="Title")
                p.add_run(text)
                title_written = True
            else:
                doc.add_heading(text, level=min(level, 3))
            i += 1
            continue
        if line.startswith(">"):
            quote = clean_inline(re.sub(r"^>\s?", "", line))
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.18)
            run = p.add_run(quote)
            run.italic = True
            i += 1
            continue
        if re.match(r"^\s*[-*+]\s+", line):
            raw = re.sub(r"^\s*[-*+]\s+", "", line)
            marker = "☐ " if re.match(r"\[[ ]\]\s*", raw) else ("☒ " if re.match(r"\[[xX]\]\s*", raw) else "• ")
            raw = re.sub(r"^\[[ xX]\]\s*", "", raw)
            p = doc.add_paragraph(style="List Bullet")
            p.add_run(marker + clean_inline(raw))
            i += 1
            continue
        if re.match(r"^\s*\d+[.)]\s+", line):
            raw = re.sub(r"^\s*\d+[.)]\s+", "", line)
            p = doc.add_paragraph(style="List Number")
            p.add_run(clean_inline(raw))
            i += 1
            continue
        if line.strip() in ("**",):
            i += 1
            continue
        p = doc.add_paragraph(clean_inline(line))
        if line.startswith("**") and line.endswith("**"):
            for run in p.runs:
                run.bold = True
        i += 1

    # Add restrained form-use footer and document properties.
    for sec in doc.sections:
        footer = sec.footer.paragraphs[0]
        footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = footer.add_run("BrailleBlaster v3 Training • Working copy — retain completed records securely")
        r.font.size = Pt(8)
        r.font.color.rgb = RGBColor(100, 110, 120)
    doc.core_properties.title = title
    doc.core_properties.subject = "Printable and editable BrailleBlaster training form"
    doc.save(output)


def safe_sheet_name(value: str, index: int, used: set[str]) -> str:
    name = re.sub(r"[\\/*?:\[\]]", "", value).strip() or "Form"
    name = name[:24]
    candidate = f"{index:02d} {name}"[:31]
    suffix = 1
    while candidate in used:
        suffix += 1
        candidate = f"{index:02d} {name[:26-len(str(suffix))]} {suffix}"[:31]
    used.add(candidate)
    return candidate


def build_xlsx(title: str, markdown: str, output: Path) -> int:
    tables = parse_tables(markdown)
    if not tables:
        return 0
    wb = Workbook()
    wb.remove(wb.active)
    used: set[str] = set()
    thin = Side(style="thin", color=THIN_BLUE)
    for idx, (heading, rows) in enumerate(tables, 1):
        ws = wb.create_sheet(safe_sheet_name(heading, idx, used))
        width = max(len(row) for row in rows)
        ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=width)
        ws.cell(1, 1, f"{title} — {heading}")
        ws.cell(1, 1).font = Font(name="Aptos Display", size=14, bold=True, color=DARK_BLUE)
        ws.cell(1, 1).fill = PatternFill("solid", fgColor=BLUE)
        ws.cell(1, 1).alignment = Alignment(wrap_text=True, vertical="center")
        ws.row_dimensions[1].height = 30
        for r_index, values in enumerate(rows, 2):
            for c_index, value in enumerate(values, 1):
                cell = ws.cell(r_index, c_index, value)
                cell.alignment = Alignment(wrap_text=True, vertical="top")
                cell.border = Border(bottom=thin)
                if r_index == 2:
                    cell.font = Font(name="Aptos", size=10, bold=True, color=DARK_BLUE)
                    cell.fill = PatternFill("solid", fgColor=BLUE)
                else:
                    cell.font = Font(name="Aptos", size=10)
                    if r_index % 2 == 1:
                        cell.fill = PatternFill("solid", fgColor=PALE_BLUE)
            ws.row_dimensions[r_index].height = 32 if r_index == 2 else 42
        ws.freeze_panes = "A3"
        ws.auto_filter.ref = f"A2:{get_column_letter(width)}{len(rows)+1}"
        for col in range(1, width + 1):
            values = [str(ws.cell(row, col).value or "") for row in range(2, len(rows)+2)]
            max_len = max([len(v) for v in values] + [12])
            ws.column_dimensions[get_column_letter(col)].width = min(max(max_len + 3, 16), 42)
        ws.sheet_view.showGridLines = False
        ws.page_setup.orientation = "landscape"
        ws.page_setup.fitToWidth = 1
        ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr.fitToPage = True
        ws.print_title_rows = "1:2"
        ws.sheet_properties.tabColor = DARK_BLUE
    wb.properties.title = title
    wb.properties.subject = "Editable BrailleBlaster training forms and registers"
    wb.save(output)
    return len(tables)


def page_title(markdown: str, fallback: str) -> str:
    for line in markdown.splitlines():
        match = re.match(r"^#\s+(.+)", line)
        if match:
            return clean_inline(match.group(1))
    return fallback


def make_description(rel: str, title: str, docx_name: str, xlsx_name: str | None,
                     headings: list[str]) -> str:
    rel_downloads = Path("downloads")
    page_dir = Path(rel).parent
    docx_link = Path(__import__("os").path.relpath(rel_downloads / docx_name, page_dir)).as_posix()
    lines = [
        f"# {title}",
        "",
        "This page is the online description and access point for the working forms. The downloadable files are designed for printing, handwriting, or completing electronically; use those files rather than trying to print the web page.",
        "",
        "## Download the working materials",
        "",
        f"- [Download the printable and editable Word document (DOCX)]({docx_link})",
    ]
    if xlsx_name:
        xlsx_link = Path(__import__("os").path.relpath(rel_downloads / xlsx_name, page_dir)).as_posix()
        lines.append(f"- [Download the Excel workbook (XLSX)]({xlsx_link})")
    lines += [
        "",
        "The DOCX is formatted for printing and handwriting or for editing in a word processor. The XLSX provides structured worksheets for digital entry, sorting, and tracking where the material contains tabular records.",
        "",
    ]
    if headings:
        lines += ["## Included materials", ""]
        lines.extend(f"- {heading}" for heading in headings[:30])
        lines.append("")
    lines += [
        "> [!IMPORTANT]",
        "> Download a fresh working copy for each job, learner, assessment, or cohort. Store completed records in your organization's approved location. Do not upload identifiable learner records or completed assessment evidence to this public repository.",
        "",
    ]
    return "\n".join(lines)


def title_and_headings(markdown: str, fallback: str) -> tuple[str, list[str]]:
    title = page_title(markdown, fallback)
    headings = []
    for line in markdown.splitlines():
        m = re.match(r"^#{2,4}\s+(.+)", line)
        if m:
            headings.append(clean_inline(m.group(1)))
    return title, headings


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--render", action="store_true", help="Also replace form pages with download indexes and redirect cross-links.")
    parser.add_argument("--restore", action="store_true", help="Restore source Markdown after the site build.")
    args = parser.parse_args()
    if args.restore:
        restored = 0
        for rel in FORM_PAGES:
            backup = SOURCE_BACKUPS / rel
            if backup.exists():
                target = BOOK_SRC / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(backup.read_text(encoding="utf-8"), encoding="utf-8")
                restored += 1
        print(f"Restored {restored} original form source pages.")
        return
    DOWNLOADS.mkdir(parents=True, exist_ok=True)
    SOURCE_BACKUPS.mkdir(parents=True, exist_ok=True)
    artifact_map: dict[str, tuple[str, str | None, str]] = {}
    source_cache: dict[str, str] = {}

    for rel in FORM_PAGES:
        source = BOOK_SRC / rel
        if not source.exists():
            print(f"SKIP missing form source: {rel}")
            continue
        backup = SOURCE_BACKUPS / rel
        if backup.exists():
            markdown = backup.read_text(encoding="utf-8")
        else:
            markdown = source.read_text(encoding="utf-8")
            backup.parent.mkdir(parents=True, exist_ok=True)
            backup.write_text(markdown, encoding="utf-8")
        source_cache[rel] = markdown
        title, headings = title_and_headings(markdown, Path(rel).stem.replace("-", " ").title())
        slug = slug_for(rel)
        docx_name = f"{slug}.docx"
        xlsx_name = f"{slug}.xlsx"
        build_docx(title, markdown, DOWNLOADS / docx_name)
        table_count = build_xlsx(title, markdown, DOWNLOADS / xlsx_name)
        if table_count == 0:
            xlsx_name = None
        artifact_map[rel] = (docx_name, xlsx_name, title)
        print(f"BUILT {rel}: DOCX" + (f", XLSX ({table_count} worksheets)" if xlsx_name else ""))

    if args.render:
        # Replace links to Markdown form pages with direct links to their files.
        link_pattern = re.compile(r"\[([^\]]+)\]\(([^)]+\.md(?:#[^)]*)?)\)")
        for md_path in BOOK_SRC.rglob("*.md"):
            rel_from_src = md_path.relative_to(BOOK_SRC).as_posix()
            # Keep navigation/index links intact so SUMMARY and index pages still
            # lead to the download-description pages. Instructional links in
            # lessons/labs/instructor guidance are redirected to the actual files.
            if rel_from_src in artifact_map or md_path.name.lower() in {"readme.md", "summary.md"}:
                continue
            original = md_path.read_text(encoding="utf-8")

            def replace_link(match: re.Match[str]) -> str:
                label, target = match.group(1), match.group(2)
                path_part, anchor = (target.split("#", 1) + [""])[:2]
                if path_part.startswith(("http:", "https:", "mailto:")):
                    return match.group(0)
                resolved = (PurePosixPath(rel_from_src).parent / path_part)
                normalized = posixpath.normpath(str(resolved))
                if normalized not in artifact_map:
                    return match.group(0)
                docx_name, xlsx_name, _ = artifact_map[normalized]
                target_dir = PurePosixPath(rel_from_src).parent
                docx_target = Path(__import__("os").path.relpath(DOWNLOADS / docx_name, md_path.parent)).as_posix()
                links = [f"[{label} (DOCX)]({docx_target})"]
                if xlsx_name:
                    xlsx_target = Path(__import__("os").path.relpath(DOWNLOADS / xlsx_name, md_path.parent)).as_posix()
                    links.append(f"[XLSX workbook]({xlsx_target})")
                return " · ".join(links)

            rewritten = link_pattern.sub(replace_link, original)
            if rewritten != original:
                md_path.write_text(rewritten, encoding="utf-8")

        # Turn form-only pages into compact, useful download indexes.
        for rel, (docx_name, xlsx_name, title) in artifact_map.items():
            markdown = source_cache[rel]
            _, headings = title_and_headings(markdown, title)
            description = make_description(rel, title, docx_name, xlsx_name, headings)
            (BOOK_SRC / rel).write_text(description, encoding="utf-8")

    print(f"Generated {len(artifact_map)} DOCX files and {sum(1 for x in artifact_map.values() if x[1])} XLSX workbooks in {DOWNLOADS}")


if __name__ == "__main__":
    main()
