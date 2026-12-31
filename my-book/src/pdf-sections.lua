-- pdf-sections.lua
--
-- Starts every numbered section on a new page.
--
-- In this book a "section" is a lesson, or an item that is nested directly
-- under a chapter in SUMMARY.md (an appendix topic or a capstone record).
-- The items nested one level deeper (the extra drills, labs, assignments, and
-- exercises that follow a lesson) are subsections, and they also start on a
-- new page so that each can be printed and handed out on its own. Turn that
-- off by setting BREAK_SUBSECTIONS to false.
--
-- The page break is added to the document before the heading, so the
-- heading's link target (the \hypertarget that Pandoc writes around it) lands
-- on the new page and internal links jump to the right place. Putting
-- \clearpage inside the LaTeX \section command would put that target at the
-- bottom of the previous page.
--
-- Headings inside a file (unnumbered and unlisted) are not sections in this
-- sense and never start new pages.

local BREAK_SUBSECTIONS = true

function Header(el)
  if el.classes:includes("unnumbered") then return nil end
  if el.level == 2 or (BREAK_SUBSECTIONS and el.level == 3) then
    return { pandoc.RawBlock("latex", "\\clearpage"), el }
  end
end
