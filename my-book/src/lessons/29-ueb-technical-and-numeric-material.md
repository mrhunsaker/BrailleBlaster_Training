# Lesson 29: UEB Technical Material, Numeric Passages, and Other Codes

**Lesson at a glance**

- **Unit:** Unit 4: Specialized Content
- **Suggested time:** about 2 hours
- **Prerequisites:** [Lesson 7](07-math-translation-toggle.md), [Lesson 8](08-ascii-math-hub.md)
- **You will need:** BrailleBlaster open and ready, and a way to copy text from this page.

## Learning objectives

By the end of this lesson you will be able to:

- Name the braille codes BrailleBlaster can translate with, and find them under **Settings > Translation Settings**.
- Explain the difference between **UEB Technical Material** and **Nemeth within UEB contexts**, and who decides which to use.
- Choose the right indicator tools for each: Nemeth Block and Inline, or Numeric Passage Block and Inline.
- Apply **Numeric Series** to insert dot 5 spaces in a series of numbers.
- Use **Math Help** to look up a tool or button.

> [!IMPORTANT]
> Do not switch between Nemeth within UEB and UEB Technical Material within a single job based on convenience. Confirm the student's required code and the applicable agency or school specification before setting translation options.

## Why this matters

[Lesson 7](07-math-translation-toggle.md) and [Lesson 8](08-ascii-math-hub.md) used Nemeth indicators for math. That is one of **two** ways BrailleBlaster supports math inside a UEB document. The other is **UEB Technical Material**, which writes math with UEB symbols and its own indicators. Which one a student uses is a decision for their team, their teacher, and their curriculum, not for the transcriber. A transcriber's job is to know that both exist, to set up the document for the one required, and to use the right tools for it.

Likewise, UEB is BrailleBlaster's default, but it is not the only code the program translates. If your agency serves learners who use another code, you need to know where to look.

---

## How to use this lesson

This lesson is more about **choosing and setting up** than about braille-code rules. It tells you where the controls are and how the tools behave. For the braille code itself, rely on *The Rules of Unified English Braille* and the *Nemeth Code* book, and always confirm the result in the Braille View.

> [!IMPORTANT]
> Do not guess which math code a student reads. Ask. The wrong code makes the whole transcription wrong, however carefully it was formatted.

---

## The Concept

### Codes BrailleBlaster can translate with

Go to **Settings > Translation Settings**. The default **Braille Standard** is **UEB**. The 3.3 list has these choices:

- **UEB**
- **UEB-UNCONTRACTED**
- **UEB-PLUS-NEMETH**
- **UEB-UNCONTRACTED-PLUS-NEMETH**
- **SPANISH-US** and **SPANISH-US-CONTRACTED**
- **CHEROKEE-PLUS-NEMETH**
- **EBAE** and **EBAE-UNCONTRACTED**, marked **(Legacy)** because they are older translations (English Braille, American Edition)

The same tab lets you choose your **default math translation table**. It also holds the **Contraction Relaxer** group, which adds contractions back to uncontracted UEB a few units at a time and is available only with **UEB-UNCONTRACTED** or **UEB-UNCONTRACTED-PLUS-NEMETH** ([Lesson 11](11-contraction-relaxer.md)). When you choose a Nemeth standard for a learner who is also being taught contractions, choose the uncontracted-plus-Nemeth standard so the Relaxer stays available.

> [!NOTE]
> Choosing a code sets the *default*. You can still change the translation of individual selections ([Lesson 28](28-editing-the-translation.md)), but changing the whole document's code is a decision to make once, at the start. Click **OK** to apply it to this document, or **Make Default** to apply it to future documents too.

### Two ways to write math inside UEB

| | **UEB Technical Material** | **Nemeth within UEB contexts** |
| - | -------------------------- | ------------------------------ |
| What it is | Math and science written with UEB symbols and UEB's technical indicators | Math written in the Nemeth Code, set off inside a UEB document by Nemeth indicators |
| Tools you use | **Math > Numeric Passage Block** or **Numeric Passage Inline** when needed | **Math > Nemeth Block** or **Nemeth Inline** |
| Where you set the default | **Settings > Translation Settings**, the default math table | The same place |

Both rely on the same first step, **Toggle Math Translation** (`Ctrl+M`), which marks the text as math and highlights it **bright pink** in the Print View. Both can be built with the **ASCII Math Hub** and the **Spatial Math Editor**.

> [!WARNING]
> **Block** and **Inline** work the same way in each family: *Block* puts the indicators on the line before and after the material, and *Inline* puts them directly before and after it, separated only by a space. But the indicators are **different**. Do not mix a Nemeth indicator into a UEB Technical document or the other way around.

### Numeric passages and series

For UEB Technical Material, the guide describes two related tools:

- **Numeric Passage Block** and **Numeric Passage Inline** wrap the selected material in a numeric passage, either on the lines before and after it (Block), or directly around it (Inline).
- **Numeric Series** places **dot 5** where spaces used to be in a series of numbers. If there were two spaces, there are two dot 5 cells.

### Math Help

**Math > Math Help** opens a quick list of definitions for the math tools and their button icons. Use it whenever you meet an unfamiliar button, especially after turning on **View > Toolbar > Math**.

---

## Step by step

### Choose the code and the math table

1. Go to **Settings > Translation Settings**.
2. Choose the code (UEB, UEB with Nemeth, and so on) and, if offered, the default math translation table.
3. Click **OK** for this document, or **Make Default** for future documents. **Cancel** leaves everything unchanged.

### Mark and wrap math

1. Select the text that is mathematics.
2. Press `Ctrl+M` (**Math > Toggle Math Translation**). The text turns pink.
3. For **Nemeth within UEB**, choose **Math > Nemeth Block** or **Nemeth Inline**.
4. For **UEB Technical Material**, choose **Math > Numeric Passage Block** or **Numeric Passage Inline** *where a numeric passage is needed*.

### Add numeric spaces to a series

1. Highlight the series of numbers.
2. Go to **Math > Numeric Series**.

Each space is replaced by a dot 5. Two spaces become two dot 5 cells.

---

## Worked Demonstration

```text
The scores were 12 15 18 21 and the total was 66.
```

1. Paste the text into a document set to **UEB with Nemeth**. Highlight *12 15 18 21* and press `Ctrl+M`. It should turn pink.
2. With the text still selected, choose **Math > Numeric Series**. Look at the Braille View. Each space in the series should now be a dot 5 cell.
3. Undo, and then choose **Math > Nemeth Inline** and look at the indicators around the numbers. Undo again.
4. Change **Settings > Translation Settings** to the UEB Technical math table. Repeat the step with **Math > Numeric Passage Inline**.
5. Note which indicators appear in each case.

---

## Practice Document

```text
Use a document set to your agency's math code.

1. The sum 3 + 4 = 7 is true.
2. The expression x squared minus 5x plus 6 equals 0 is written x^2 - 5x + 6 = 0.
3. The first four prime numbers are 2 3 5 7.
4. Half plus a third is 1/2 + 1/3.
```

### Tasks

1. Mark the math in sentences 1, 2 and 4 with `Ctrl+M`. Choose **Nemeth Inline** for each. Read the Braille View and record the indicators.
2. Mark the same sentences again after switching the default math table to **UEB Technical Material**. Use **Numeric Passage Inline** where you think a numeric passage is needed. Compare the Braille View with Task 1.
3. Apply **Numeric Series** to the numbers in sentence 3. How many dot 5 cells appear between the numbers?
4. Open **Math > Math Help** and find the definition of one button you had not used before. Write it down.
5. Your agency says the student reads Nemeth. Which of Tasks 1 and 2 matches, and what do you do about the other?
6. List the code options that appear under **Settings > Translation Settings**.

### Answer Key

1. Nemeth Inline puts Nemeth indicators directly before and after each marked expression, separated only by a space. The exact cells depend on your code table, so confirm them in your Nemeth reference.
2. The braille differs from Task 1, because UEB Technical Material and Nemeth are different codes with different indicators. A transcriber does not choose between them for style. The student's code decides.
3. There is **one** dot 5 cell for each single space, so the series of four numbers has **three** dot 5 cells between the numbers.
4. Any button's definition from Math Help is correct, as long as you read it from the list.
5. **Task 1**, because the student reads Nemeth. Delete the UEB Technical version, reset the default math table to the Nemeth context, and never leave both in a document.
6. UEB (the default), UEB Uncontracted, UEB with Nemeth (contracted and uncontracted), EBAE (contracted and uncontracted), Spanish US, and Cherokee Plus Nemeth.

> [!TIP]
> Write the required math code at the top of your job notes before you start. It is the single fact that decides everything in this lesson.

---

## Key takeaways

- **Settings > Translation Settings** controls the braille code and the default math table. UEB is the default.
- BrailleBlaster supports both **UEB Technical Material** and **Nemeth within UEB contexts**. The student's code decides which to use.
- `Ctrl+M` marks math in either case. **Nemeth Block and Inline** belong to Nemeth. **Numeric Passage Block and Inline** belong to UEB Technical Material.
- **Numeric Series** replaces spaces in a series of numbers with dot 5.
- **Math Help** explains every math tool and button.

---

## Source Citations

**How to read the citations.** Standards are cited in the text by abbreviation and section number, for example BF2016 Sec. 5.3.1 or UEB3 Sec. 9.3. The Reference Key below expands each abbreviation, and the References list gives the complete entry. The [Citation Key](../reference/citation-key.md) lists every abbreviation used in the course.

### Sections cited in this lesson

- **UEB3 Sec. 6.1–6.10** — Numeric Mode, including the numeric space (6.6).
- **UEB3 Sec. 11.1–11.2** — Technical Material: Introduction; Signs of operation and comparison.
- **UEB3 Sec. 14.1–14.3, 14.6** — Code Switching; Nemeth Code within UEB text.
- **NEM2022 Sec. 3.3–3.4** — Rule 3: Use of the Numeric Indicator; Non-Use of the Numeric Indicator.
- **NEM2022 Sec. 4.2, 4.4–4.6, 4.8** — Rule 4 Code Switching: Code Switch Indicators; When Nemeth Is Required; When UEB Is Used; When Code Switching Depends on Context; Placement of Switch Indicators.
- **NFB-MATH Preliminary Lesson, Sec. P4** — Numeric Indicator.
- **NFB-MATH Lesson 1, Sec. 1.2–1.3, 1.5** — Use of the Code Switch Indicators; Which Code?; Format: Keep Together (Placement of the Switch Indicators).

### Other sources used

- BBUG3, "Setting Up Your Document > Setting Braille Translation" and "Making Math" (Add Nemeth Indicators, Add Numeric Passages, Add Numeric Spaces to a Series of Numbers, Get Math Help).

### Reference Key

| Abbreviation | Full Citation | Governing Standard |
| --- | --- | --- |
| UEB3 Sec. X | *The Rules of Unified English Braille*, 3rd ed. (2024). International Council on English Braille (ICEB). Section number. | Primary operative UEB literary braille standard. All UEB literary braille citations in this course refer to this edition unless explicitly noted otherwise. |
| NEM2022 Sec. X | *The Nemeth Braille Code for Mathematics and Science Notation* (2022). Braille Authority of North America (BANA). Rule and section number (for example, Sec. 13.2 is in Rule 13). | Nemeth Code mathematics and science notation within UEB contexts. Replaces the 1972 Revision and its updates. |
| NFB-MATH Lesson N, Sec. N.N | *An Introduction to Braille Mathematics Using UEB with Nemeth*, 2nd ed. (2025; rev. 2026). Revised by L. B. Walton. NFB for the National Library Service. Lesson and section number. | Practical training reference for UEB with Nemeth. Secondary to the standards above. |

*Note on UEB editions:* All UEB literary braille citations in this course default to the 3rd edition (UEB3, 2024), which is the current operative standard. The 2nd edition (UEB2, 2013) is retained only for legacy use, such as proofreading documents transcribed before 2024 or when a section number does not correspond to the same content in the 3rd edition. When in doubt, verify against UEB3.

### References

- International Council on English Braille. (2024). *The rules of Unified English Braille* (3rd ed.). International Council on English Braille. https://iceb.org/wp-content/uploads/2025/10/Rules-of-Unified-English-Braille-2024.pdf
- Braille Authority of North America. (2022). *The Nemeth braille code for mathematics and science notation 2022*. Braille Authority of North America. https://brailleauthority.org/nemeth-code
- Walton, L. B. (2025). *An introduction to braille mathematics using UEB with Nemeth: A course for transcribers* (2nd ed.; B. Taffet, advisor; 2026 revision incorporating errata). National Library Service for the Blind and Print Disabled, Library of Congress; National Federation of the Blind. https://www.nfb.org/programs-services/braille-certification/mathematics-braille-transcribing
- **BBUG3.** American Printing House for the Blind. (n.d.). *BrailleBlaster user manual* (BrailleBlaster user documentation 3.0). American Printing House for the Blind. https://aphtech.github.io/brailleblaster-docs/
