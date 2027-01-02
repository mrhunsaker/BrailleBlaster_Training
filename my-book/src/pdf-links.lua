-- pdf-links.lua
--
-- Makes links to downloadable files work in the PDF.
--
-- In the HTML book a link such as [word-source-sample.docx](word-source-sample.docx)
-- is a relative link to a file that sits beside the page. In the PDF there is no such
-- file, and Pandoc writes the link as a path inside the build folder
-- (docs/pandoc/tex/src/samples/word-01-well-structured.docx), which goes nowhere on a
-- reader's computer. This filter rewrites those links to the file's address on the
-- published site, so the link in the PDF downloads the same file.
--
-- Change SITE if the book is published somewhere else. It should match site-url in
-- book.toml.

local SITE = "https://mrhunsaker.github.io/BrailleBlaster_Training/"

function Link(el)
  local target = el.target
  -- Internal cross-references (#anchors) and real web addresses are left alone.
  if target:match("^#") or target:match("^%a[%w+.-]*:") then return nil end
  -- What is left is a path into the build folder; the part after /src/ is the
  -- same path the file has on the published site.
  local path = target:match("/src/(.+)$")
  if path then
    el.target = SITE .. path
    return el
  end
end
