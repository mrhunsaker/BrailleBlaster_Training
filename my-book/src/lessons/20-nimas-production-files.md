# Lesson 20: Importing and Working with NIMAS Files

**Lesson at a glance**

- **Unit:** Unit 3: Transcriber-Focused Lessons
- **Suggested time:** about 2 hr 30 min
- **Prerequisites:** [Lesson 4](04-layout-styles.md), [Lesson 15](15-importing-latex-xml-nimas-epub.md)
- **You will need:** BrailleBlaster open and ready, and a way to copy text from this page.

## Learning objectives

By the end of this lesson you will be able to:

- Explain what structure NIMAS carries and what BrailleBlaster can infer from it.
- Navigate a long textbook with the Book Tree.
- Decide whether each publisher production note should be kept, hidden, or removed.
- Proofread an imported NIMAS file for missing headings and nested lists.

> [!NOTE]
> **Handbook:** [Lessons 37](37-reading-xml.md), [38](38-dtbook-nimas-and-mathml.md), and [39](39-inside-the-packages.md) teach how to read XML, the DTBook element map, and the inside of the package files.

> [!TIP]
> **More practice:** [Lab 4: A NIMAS-Style File](../labs/lab-4-nimas-style-file.md), and the legal context in [Policy and Standards Background](../reference/policy-background.md).

> [!WARNING]
> A valid NIMAS file set is a source package, not a finished braille book. Check that the OPF manifest and spine point to the intended files, and inspect the imported content for missing structure, images, math, page markers, and production notes.

## Why this matters

**NIMAS** (the National Instructional Materials Accessibility Standard) is, for many production transcribers, the single most common source format they'll open — it's the XML-based format publishers submit to the National Instructional Materials Access Center (NIMAC) so that accessible formats, including braille, can be produced for K-12 students with qualifying print disabilities under IDEA 2004. BrailleBlaster was built from the start around taking advantage of NIMAS's rich markup, which is why NIMAS files typically arrive in BrailleBlaster far more pre-formatted than an average Word document ([Lesson 2](02-opening-word-documents.md)) — but "more pre-formatted" is not the same as "finished," and this lesson covers both the shortcuts NIMAS gives you and the manual review it still requires.

---

## How to use this lesson

The first half explains what makes NIMAS different from a flat text source. The second half is a practice document — inspect the supplied XML-style scenarios and decide what BrailleBlaster may infer automatically and what still requires human review.

---

## The Concept

### NIMAS is structural XML

NIMAS (National Instructional Materials Accessibility Standard) is an XML-based format used for accessible instructional materials. Unlike a plain text file, NIMAS can carry structural information about the source document.

That structure may help BrailleBlaster identify:

- headings;
- sections;
- lists;
- tables;
- print page information;
- other source structure.

### Importing NIMAS can save work, but it does not remove proofreading

BrailleBlaster's NIMAS workflow can automatically apply some formatting from the source. The current documentation specifically notes that NIMAS files may arrive with print and braille page information, heading designations, tables, lists, and other structure.

The transcriber/teacher still needs to inspect the result because source markup may be incomplete, inconsistent, or based on a publisher's production choices.

### Production notes are not ordinary body text

NIMAS files may contain publisher production notes intended to help with physical production. BrailleBlaster includes tools for viewing and deciding whether production notes should be kept, hidden, or removed.

The key question is: **Does the note help produce the braille material, or is it irrelevant to the student's reading document?**

### Book Tree is a navigation aid

NIMAS files can be navigated with the Book Tree, which reflects section and heading structure. This is especially useful for long textbook files.

---

## Step by step: Opening and Reviewing a NIMAS File

1. Go to **File > Open** (`Ctrl+O`) and select the NIMAS XML file, or the zipped NIMAS package.
2. Once open, use the **Book Tree** to get an overview of the book's structure before diving into detailed editing.
3. Check for and read any **Publisher's Production Notes** included in the file.
4. Review headings, lists, tables, and emphasis with Breadcrumbs turned on, watching specifically for print-only formatting (like bold headings) that came through technically correctly mapped but doesn't belong in the final braille.
5. If the file contains MathML, spot-check a few converted math elements in the Braille View to confirm the automatic ASCII Math conversion translated as expected, especially for anything mathematically unusual.
6. For a large textbook being split across multiple transcribers, use the file-dividing tools to break the book along its publisher-designated sections before assigning work.

---

## Worked Demonstration (small, fully correct)

Suppose a NIMAS source contains:

```xml
<section>
  <h1>Chapter 4: Energy</h1>
  <p>Energy is the ability to do work.</p>
  <ol>
    <li>Potential energy</li>
    <li>Kinetic energy</li>
  </ol>
</section>
```

After opening the NIMAS file:

- Inspect the Book Tree.
- Confirm that "Chapter 4: Energy" is recognized as a heading.
- Confirm that the two items are a list rather than two ordinary paragraphs.
- Check the style hierarchy.
- Check print-page information.
- Inspect Braille View.
- Do not manually reproduce the XML tags inside the braille document.

The XML is the source structure; BrailleBlaster's styles are the working transcription structure.

---

## Practice Document

**Production notes.** Publishers add *production notes* to NIMAS files. Some help the transcriber and others do not. Go to **Tools > Production Note Manager** to **Keep**, **Hide**, or **Remove** each kind. The default is **Hide**. Open the Book Tree from **Navigate > Book Tree**, or press `Alt+End`.

### Scenario 1 — clean NIMAS structure

```xml
<section>
  <h1>Plants</h1>
  <h2>Roots</h2>
  <p>Roots anchor a plant and absorb water.</p>
</section>
```

### Scenario 2 — missing heading tag

```xml
<p>Chapter 6: Weather</p>
<p>Weather describes short-term atmospheric conditions.</p>
```

### Scenario 3 — production note

```text
Publisher production note:
"Place the color plate after page 42 in the final print edition."
```

### Scenario 4 — nested list

```xml
<ol>
  <li>Mammals
    <ol>
      <li>Dogs</li>
      <li>Cats</li>
    </ol>
  </li>
</ol>
```

### Scenario 5 — long textbook

```text
A 700-page NIMAS file has imported successfully.
The Book Tree contains hundreds of sections.
```

---

## Answer Key

### Scenario 1

The heading hierarchy and paragraph should be recognized from the XML structure. Verify the imported styles and resulting braille.

### Scenario 2

The text may look like a heading in Print View, but the XML structure does not identify it as one. Human review is required.

### Scenario 3

Treat it as a production note, not as ordinary body text. Decide whether it should be kept, hidden, or removed based on its usefulness to the production workflow.

### Scenario 4

The nested list structure is meaningful and should be preserved as a nested list in BrailleBlaster.

### Scenario 5

Use the Book Tree and other navigation tools rather than scrolling linearly. A successful import still requires systematic inspection of headings, lists, tables, page numbers, and production notes.

### Core principle

**NIMAS gives BrailleBlaster structure to work with; it does not give the transcriber permission to stop checking the work.**

---

---

## Key takeaways

- NIMAS is an XML-based format publishers use to submit accessible-format-ready textbooks to NIMAC under IDEA 2004; it's the source format BrailleBlaster was originally built around.
- Rich NIMAS tagging lets BrailleBlaster automatically map most structural elements (headings, lists, tables, page numbers) onto the correct styles — but print-only formatting (like bold headings) can still come through attached to a correctly-identified element and needs manual review.
- MathML embedded in a NIMAS file is automatically converted to ASCII Math and translated into the document's braille math code.
- The Book Tree is the fastest way to get a structural overview of a NIMAS book; Publisher's Production Notes are a valuable, easily-overlooked source of context.
- Large NIMAS textbooks can be divided along publisher-designated sections for parallel work by multiple transcribers, then rejoined into one final file.

---

## Integrated practice: Working with a NIMAS File

This is extra practice with new content that tests the same ideas as the lesson. Work it without looking at the lesson's own worked examples.

Work through these decisions on a new NIMAS book.

### Practice Document

```text
1. The Book Tree shows chapters 1 to 12 but chapter 7 has no heading text.
2. A Publisher's Production Note says "Image reviewed by editor."
3. A nested list shows only one level after import.
4. The book is 600 pages and two transcribers share the work.
```

### Tasks

1. What do you do for each situation?
2. Should every production note be kept?
3. How is a long NIMAS file divided and rejoined?

### Answer Key

1. Compare chapter 7 with the print and repair the heading; check the production note for context; correct the list levels; divide the file at publisher-designated sections.
2. No. Decide whether each note should be kept, hidden, or removed.
3. Use the NIMAS division feature along designated sections, then rejoin into one final file.

---

## Source Citations

**How to read the citations.** Standards are cited in the text by abbreviation and section number, for example BF2016 Sec. 5.3.1 or UEB3 Sec. 9.3. The Reference Key below expands each abbreviation, and the References list gives the complete entry. The [Citation Key](../reference/citation-key.md) lists every abbreviation used in the course.

### Sections cited in this lesson

- **BF2016 Sec. 4.1, 8.5** — Headings: Fundamentals; Nested Lists. Structures to proofread after import.

### Other sources used

- BBUG3, "Opening Files > Using a NIMAS XML File," and "Operations Specific to NIMAS Files" (Using Publisher's Production Notes; Navigating a NIMAS File with the Book Tree).
- IDEA, 20 U.S.C. § 1412(a)(23).
- 34 C.F.R. § 300.172.
- Policy and Standards Background (course document).
- BBUM2, "Opening Files > Using a NIMAS XML File," and "Operations Specific To NIMAS Files" (Using Publisher's Production Notes; Navigating A NIMAS File with the Book Tree).
- BBUG21, "Operations Specific To NIMAS Files" (Describing Images with the Image Describer; Dividing a NIMAS file into Multiple Files; Book Tree; Alphabetic Reference), and "Saving Files > Creating Multiple Saved Files." In 3.x this tool is reached through the Debug menu. The 2.1 manual no longer includes these sections.

### Reference Key

| Abbreviation | Full Citation | Governing Standard |
| --- | --- | --- |
| BF2016 Sec. X.X | *Braille Formats: Principles of Print-to-Braille Transcription* (2016). Braille Authority of North America (BANA). Section and subsection number. | Literary/text formatting for all embossed braille transcription in the US. |

### References

- Braille Authority of North America. (2016). *Braille formats: Principles of print-to-braille transcription*. Braille Authority of North America. https://www.brailleauthority.org/braille-formats-principles-print-braille-transcription-2016 (Section-by-section online edition: https://www.brailleauthority.org/formats/2016manual-web/frontmatter.html)
- **BBUG3.** American Printing House for the Blind. (n.d.). *BrailleBlaster user manual* (BrailleBlaster user documentation 3.0). American Printing House for the Blind. https://aphtech.github.io/brailleblaster-docs/
- Individuals with Disabilities Education Act, 20 U.S.C. § 1412(a)(23) (2004).
- Access to instructional materials, 34 C.F.R. § 300.172 (2006).
- Course document: *Policy and Standards Background* (../reference/policy-background.md).
- **BBUM2.** American Printing House for the Blind. (2023). *BrailleBlaster user manual* (Version 2.1, February 2023). American Printing House for the Blind. https://brailleblaster.org/docs/manual/manualV2_1.php (Archived copy: https://web.archive.org/web/20250119222047/https://brailleblaster.org/docs/manual/manualV2_1.php)
- **BBUG21.** American Printing House for the Blind. (2021). *BrailleBlaster user guide* (January 6, 2021 ed.). American Printing House for the Blind. https://brailleblaster.org/docs/manual/manual.php
