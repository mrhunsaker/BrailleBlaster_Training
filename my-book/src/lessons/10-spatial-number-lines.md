# Lesson 10: Spatial Number Lines

**Lesson at a glance**

- **Unit:** Unit 1: Universal Lessons
- **Suggested time:** about 2 hr 30 min
- **Prerequisites:** [Lesson 9](09-spatial-math-editor.md)
- **You will need:** BrailleBlaster open and ready, and a way to copy text from this page.

## Learning objectives

By the end of this lesson you will be able to:

- Choose between Math Entry and User Text for number-line labels.
- Show single points, open intervals, closed intervals, and mixed endpoints correctly.
- Build a number line with the Number Line Editor.
- Check the translation of the finished number line.

> [!IMPORTANT]
> An open endpoint and a closed endpoint are not interchangeable: they communicate whether the boundary value is excluded or included. Confirm each endpoint, arrow, interval, and label against the source before accepting the number line.

## Why this matters

Number lines look simple and are anything but, once you start transcribing them. A print number line encodes information in position (where a point sits between labeled marks), in symbol (open vs. filled circles, arrows), and often in fraction form that print textbooks show in a "nice," pre-reduced way for pedagogical reasons. All of that has to survive translation into a linear braille format that a reader explores with their fingertip rather than their eye, moving left to right one cell at a time. This lesson builds directly on [Lesson 9](09-spatial-math-editor.md) — the Number Line Editor is one of the four container types inside the Spatial Math Editor — and deserves its own dedicated lesson because number lines show up constantly in early-grades math materials and have enough of their own settings to warrant close attention.

---

## How to use this lesson

The first half explains the Number Line Editor as a specialized spatial-math structure. The second half is a practice document — create each number line in BrailleBlaster and select the appropriate view, points or interval, endpoint symbols, and labels.

---

## The Concept

### A number line is more than a sequence of numbers

A number line communicates two kinds of information simultaneously:

1. **Values and labels**
2. **Position and relationship along a line**

BrailleBlaster's Spatial Math Editor includes a **Number Line Editor** specifically for this purpose.

### Math Entry and User Text are different choices

Current BrailleBlaster documentation describes two number-line views:

- **Math Entry** — for sequential number-line information entered as math.
- **User Text** — for labels that are not entered as mathematical expressions.

User Text also provides a Line Marker option for placing multiple labeled markers along the line.

### Points and intervals communicate different mathematics

The editor distinguishes:

- **Points** — discrete locations.
- **Interval** — a line segment.
- **None** — no points or interval.

An interval can also have an endpoint type:

- Empty Circle
- Full Circle
- None

These choices should reflect the mathematical meaning of the source, not the teacher's preference for how the graphic looks.

---

## Step by step

1. Place the cursor where the number line belongs; open **Math > Spatial Math Editor**.
2. Choose **Number Line Editor** as the Container Type.
3. Review and set the settings above — Reduce Fraction, Beveled Fraction, Add Arrows to Line, Stretch Across Page, Remove Leading Zeros, and Number Line View — to match the print original *before* entering values, since several of these change how the values you're about to enter will be interpreted and displayed.
4. If you chose *Interval* under Interval/Points, also set Start Interval Type and End Interval Type to match the print circles.
5. Fill in the core values: **Count By** (the increment between labeled numbers), **Line Start**, **Line End**, and — if using an Interval — **Interval Start** and **Interval End**. BrailleBlaster calculates the full number line automatically once these are filled in with mathematically consistent values.
6. Click **Insert** to place the completed number line into the document.

---

## Worked Demonstration (small, fully correct)

Create the number line for:

```text
0    1    2    3    4    5
          ●
```

The marked point is at 2.

Correct setup:

- Open **Math > Spatial Math Editor**.
- Choose **Number Line Editor**.
- Use Math Entry if the labels are mathematical values.
- Set the appropriate range.
- Choose **Points**.
- Place the point at 2.
- Insert the number line.
- Check the Braille View.

If the exercise instead represents the interval `2 ≤ x ≤ 4`, the structure is different: use an interval with the appropriate endpoint symbols rather than a single point.

---

## Practice Document

### 1. Single point

```text
0  1  2  3  4  5
      ●
```

### 2. Open interval

```text
0  1  2  3  4  5
      ○────────○
```

Interpret the endpoints as open.

### 3. Closed interval

```text
0  1  2  3  4  5
      ●────────●
```

Interpret the endpoints as closed.

### 4. Mixed endpoints

```text
0  1  2  3  4  5
      ○────────●
```

### 5. User-text labels

```text
cold       comfortable       hot
 |-------------|--------------|
```

Use labels that are not merely numerical math expressions. (Note, this one has an error and I leave it to your discretion to fix it)

---

## Answer Key

### 1. Single point

Use **Points** and place one point at the designated value.

### 2. Open interval

Use **Interval**, with **Empty Circle** at both ends.

### 3. Closed interval

Use **Interval**, with **Full Circle** at both ends.

### 4. Mixed endpoints

Use **Interval**, with an Empty Circle at the open endpoint and Full Circle at the closed endpoint.

### 5. User-text labels

Use **User Text** because the labels are words rather than mathematical values. The Line Marker option may be used when multiple labeled locations are needed. 

The trick here was using the word comfortable makes the numberline too long. I personally replaced it with "comfy" and it worked great. 

### Translation check

The documentation notes that decimal values can require attention to translation. For example, `0.5` appears as `.5` in braille. Always verify number-line labels in Braille View rather than assuming the Print View gives the final code.

---

---

## Key takeaways

- Number lines are one of the four container types inside the Spatial Math Editor, with settings specific to fractions, arrows, page width, interval markers, and endpoint symbols.
- Set the descriptive options (Reduce Fraction, Beveled Fraction, Number Line View, and so on) before entering the numeric values, since they affect how those values are interpreted.
- BrailleBlaster calculates the full sequence of labeled points automatically from Count By, Line Start, and Line End — you don't type each label individually.
- Match Start/End Interval Type to the print original's open vs. filled circles to preserve the mathematical meaning of the interval, not just its visual appearance.

---

## Integrated practice: Reading Number Lines

This is extra practice with new content that tests the same ideas as the lesson. Work it without looking at the lesson's own worked examples.

Match each print description to the Number Line Editor settings.

### Practice Document

```text
A. A line from 0 to 10, labels every 2, a solid dot at 4
B. A line from -3 to 3, labels every 1, open circle at -1, arrow to the right
C. A line from 0 to 1, labels every 1/4, solid dots at 1/4 and 3/4
D. The interval 2 < x <= 8, open at 2 and closed at 8
```

### Tasks

1. For each, give Line Start, Line End, and Count By.
2. State the endpoint type for each marked point.
3. Which uses a fraction option, and which option?
4. Why must open and closed endpoints be confirmed against the source?

### Answer Key

1. A: 0, 10, 2. B: -3, 3, 1. C: 0, 1, 1/4. D: choose a start and end that include 2 and 8, such as 0 to 10, Count By 1.
2. A: closed at 4. B: open at -1. C: closed at both. D: open at 2, closed at 8.
3. C. Set fraction options (Reduce Fraction or Beveled Fraction) before entering values.
4. They state whether the boundary value is included, which changes the mathematics.

---

## Source Citations

**How to read the citations.** Standards are cited in the text by abbreviation and section number, for example BF2016 Sec. 5.3.1 or UEB3 Sec. 9.3. The Reference Key below expands each abbreviation, and the References list gives the complete entry. The [Citation Key](../reference/citation-key.md) lists every abbreviation used in the course.

### Sections cited in this lesson

- **GSTG Sec. 6.5, p. 6-16** — Line Formations, including the number-line examples (Examples 6-3 to 6-8).
- **UEB3 Sec. 11.3** — Fractions in number-line labels.
- **NFB-MATH Lesson 18, Sec. 18.8–18.10** — Figures and Diagrams: Which Code?; Switch Indicators and Tactile Graphics; Number Lines.

### Other sources used

- BBUG3, "Making Math > Making Spatial Math > Editing Math Number Lines": Settings Specific to Number Lines (Reduce Fraction, Beveled Fraction, Add Arrows to Line, Stretch Across Page, Remove Leading Zeros, Number Line View, Interval/Points, Start and End Interval Type) and Create a Number Line.

### Reference Key

| Abbreviation | Full Citation | Governing Standard |
| --- | --- | --- |
| UEB3 Sec. X | *The Rules of Unified English Braille*, 3rd ed. (2024). International Council on English Braille (ICEB). Section number. | Primary operative UEB literary braille standard. All UEB literary braille citations in this course refer to this edition unless explicitly noted otherwise. |
| GSTG Sec. X.X, p. NNN | *Guidelines and Standards for Tactile Graphics*, 2022 ed. Braille Authority of North America (BANA). Section number and page number. | Governing standard for all tactile graphic production and proofreading. |
| NFB-MATH Lesson N, Sec. N.N | *An Introduction to Braille Mathematics Using UEB with Nemeth*, 2nd ed. (2025; rev. 2026). Revised by L. B. Walton. NFB for the National Library Service. Lesson and section number. | Practical training reference for UEB with Nemeth. Secondary to the standards above. |

*Note on UEB editions:* All UEB literary braille citations in this course default to the 3rd edition (UEB3, 2024), which is the current operative standard. The 2nd edition (UEB2, 2013) is retained only for legacy use, such as proofreading documents transcribed before 2024 or when a section number does not correspond to the same content in the 3rd edition. When in doubt, verify against UEB3.

### References

- Braille Authority of North America. (2022). *Guidelines and standards for tactile graphics* (2022 ed.). Braille Authority of North America. https://www.brailleauthority.org/guidelines-and-standards-tactile-graphics
- International Council on English Braille. (2024). *The rules of Unified English Braille* (3rd ed.). International Council on English Braille. https://iceb.org/wp-content/uploads/2025/10/Rules-of-Unified-English-Braille-2024.pdf
- Walton, L. B. (2025). *An introduction to braille mathematics using UEB with Nemeth: A course for transcribers* (2nd ed.; B. Taffet, advisor; 2026 revision incorporating errata). National Library Service for the Blind and Print Disabled, Library of Congress; National Federation of the Blind. https://www.nfb.org/programs-services/braille-certification/mathematics-braille-transcribing
- **BBUG3.** American Printing House for the Blind. (n.d.). *BrailleBlaster user manual* (BrailleBlaster user documentation 3.0). American Printing House for the Blind. https://aphtech.github.io/brailleblaster-docs/
