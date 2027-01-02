#!/usr/bin/env python3
"""mdBook preprocessor: add the lesson work submission form to pages with exercises.

Registered in book.toml as [preprocessor.work-submission]. It runs for every renderer:

  * html      -> a "Submit your work" section with the OpnForm form embedded in an
                 iframe, plus a plain link to the same form.
  * pandoc    -> the same heading and a plain, printed address for the form (an iframe
  * markdown     cannot work on paper).

Which pages get the form is decided by the rules below, so the Markdown sources stay
clean and the form address lives in one place. To change the form, edit FORM_URL.

Why an inline form and not the floating popup button: the popup widget puts a <div> on
the page with no tabindex, no keyboard handler, and no accessible name, so keyboard-only
and screen-reader users cannot reach it. An iframe with a title, a real heading, and a
plain link can be reached by everyone.
"""
import json
import re
import sys

FORM_URL = "https://opnform.com/forms/lesson-work-submission-xc5jte"
SDK_URL = "https://opnform.com/widgets/opnform-sdk.min.js"
IFRAME_ID = "lesson-work-submission-xc5jte"

# Pages that get the form, as regular expressions matched against the chapter path.
INCLUDE = [
    r"^extra-drills/",
    r"^labs/lab-\d",
    r"^supplemental-practice/student-assignments/a\d\d-",
    r"^supplemental-practice/seeded-errors/E\d\d-",
    r"^supplemental-practice/seeded-errors/seeded-error-set\.md$",
    # mdBook renames README.md to index.md before preprocessors run, so exclude both names.
    r"^supplemental-practice/math-practice/(?!README|index)",
    r"^supplemental-practice/graphics-practice/(figure-decision-cases|description-rubric|tactile-graphic-brief)\.md$",
    r"^supplemental-practice/production-challenges/(multivolume-textbook|pagination-volume-planning-lab|production-handoff-checklist|capstone-production-brief)\.md$",
    r"^supplemental-practice/source-files/(word-source-sample|structured-content|emphasis-audit|special-structures|table-examples|glossary-index-sample|translation-edit-cases|ebraille-review-checklist|multi-format-source-pack-lab|word-opendocument-import-lab)\.md$",
    r"^capstone/capstone\.md$",
]
# Lessons are included when they have a practice, exercise, or drill heading.
LESSON_PATH = re.compile(r"^lessons/\d+-")
PRACTICE_HEADING = re.compile(r"(?im)^#{2,4}\s+.*\b(practice|exercise|drill|your turn|try it|hands-on)\b")
# Put this comment in a page to keep the form off it even though a rule would add it.
OPT_OUT = "<!-- no-work-submission -->"


def wants_form(path: str, content: str) -> bool:
    if OPT_OUT in content or not path:
        return False
    if LESSON_PATH.match(path):
        return bool(PRACTICE_HEADING.search(content))
    return any(re.search(pattern, path) for pattern in INCLUDE)


HEADING = "## Submit your work"
INTRO = "When you finish the practice on this page, send it in with the lesson work submission form."


def html_block() -> str:
    return (
        f"\n\n{HEADING}\n\n"
        f"{INTRO} If the form below does not appear, or you would rather use a full page, "
        f'<a href="{FORM_URL}" target="_blank" rel="noopener">open the lesson work submission form '
        f"in a new tab (opens in a new tab)</a>.\n\n"
        f'<iframe id="{IFRAME_ID}" title="Lesson work submission form" src="{FORM_URL}" '
        f'height="700" loading="lazy" style="border:none;width:100%;"></iframe>\n'
        f'<script src="{SDK_URL}"></script>\n'
    )


def text_block() -> str:
    return f"\n\n{HEADING}\n\n{INTRO} Address of the form: <{FORM_URL}>\n"


def walk(items, renderer):
    for item in items:
        chapter = item.get("Chapter")
        if not chapter:
            continue
        path = chapter.get("path") or ""
        if wants_form(path, chapter["content"]):
            block = html_block() if renderer == "html" else text_block()
            chapter["content"] = chapter["content"].rstrip("\n") + block
        walk(chapter.get("sub_items", []), renderer)


def main() -> None:
    if len(sys.argv) > 2 and sys.argv[1] == "supports":
        sys.exit(0)  # this preprocessor supports every renderer
    context, book = json.load(sys.stdin)
    walk(book.get("items", book.get("sections", [])), context.get("renderer", "html"))
    json.dump(book, sys.stdout)


if __name__ == "__main__":
    main()
