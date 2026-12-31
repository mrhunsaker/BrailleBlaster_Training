-- pdf-tables.lua
--
-- Sizes table columns from what the cells actually contain.
--
-- Why this exists: Pandoc takes pipe-table column widths from the number of
-- dashes in the separator row (| ---- | ------ |). Those dashes are only
-- Markdown padding, so they say nothing about the content. A column that holds
-- most of the text can end up thin, and a table whose separator dashes are all
-- the same length is typeset with plain "l" columns that cannot wrap at all.
--
-- What it does, in the same way a web browser lays out an auto-width table:
--   * every column gets at least the width of its longest unbreakable word, and
--     short cells (such as "Lesson 12" or "Yes") are never forced to wrap;
--   * if all the content fits on one line, the table is left compact;
--   * otherwise the width that remains is shared in proportion to how much more
--     room each column's content wants beyond its minimum.
--
-- Widths are estimated in "average characters". Code is wider than prose, so
-- it is weighted a little more. All numbers below can be tuned.

local PAGE_CHARS   = 78    -- text-block width, in average characters
local PAD_CHARS    = 2.4   -- left + right cell padding (2 * \tabcolsep), in characters
local SHORT_CELL   = 14    -- cells no longer than this are never wrapped
local COMPACT_FILL = 0.78  -- tables using less than this share of the page stay compact
local CODE_WEIGHT  = 1.15  -- code is wider than prose
local BOLD_WEIGHT  = 1.06  -- bold is a little wider than regular text

local function ulen(s)
  return utf8.len(s) or #s
end

-- Plain text of a list of blocks, plus how many of its characters are code.
local function measure_blocks(blocks)
  local code_chars, bold_chars = 0, 0
  local walker = {
    Code   = function(c) code_chars = code_chars + ulen(c.text or "") end,
    Strong = function(s) bold_chars = bold_chars + #pandoc.utils.stringify(s) end,
  }
  for _, b in ipairs(blocks) do pandoc.walk_block(b, walker) end
  local text = pandoc.utils.stringify(pandoc.Div(blocks))
  return text, code_chars, bold_chars
end

-- Longest piece of text that LaTeX cannot break: it breaks at spaces and after
-- hyphens, but not inside a word, a path, or a command name.
local function longest_unbreakable(text)
  local longest = 0
  for word in text:gmatch("%S+") do
    for piece in word:gmatch("[^%-]+%-?") do
      local n = ulen(piece)
      if n > longest then longest = n end
    end
  end
  return longest
end

-- Width of the widest line in a cell (a cell may hold several paragraphs).
local function widest_line(text, code_chars, bold_chars, total_chars)
  local widest = 0
  for line in (text .. "\n"):gmatch("(.-)\n") do
    local n = ulen(line)
    if n > widest then widest = n end
  end
  if total_chars > 0 then
    local code_share = math.min(1, code_chars / total_chars)
    local bold_share = math.min(1, bold_chars / total_chars)
    widest = widest * (1 + (CODE_WEIGHT - 1) * code_share + (BOLD_WEIGHT - 1) * bold_share)
  end
  return widest
end

local function each_row(tbl, fn)
  for _, row in ipairs(tbl.head.rows) do fn(row) end
  for _, body in ipairs(tbl.bodies) do
    for _, row in ipairs(body.head) do fn(row) end
    for _, row in ipairs(body.body) do fn(row) end
  end
  for _, row in ipairs(tbl.foot.rows) do fn(row) end
end

function Table(tbl)
  local ncols = #tbl.colspecs
  if ncols == 0 then return nil end

  local natural, minimum = {}, {}
  for i = 1, ncols do natural[i], minimum[i] = 0, 0 end

  each_row(tbl, function(row)
    local col = 1
    for _, cell in ipairs(row.cells) do
      -- mdbook-pandoc writes a column span of 0 for ordinary cells, so treat
      -- anything below 1 as a single column.
      local span = math.max(cell.col_span or 1, 1)
      local text, code_chars, bold_chars = measure_blocks(cell.contents)
      local total = ulen(text)
      local width = widest_line(text, code_chars, bold_chars, total)
      if span == 1 and col <= ncols then
        if width > natural[col] then natural[col] = width end
        local word = longest_unbreakable(text)
        if code_chars > 0 then word = word * CODE_WEIGHT end
        if word > minimum[col] then minimum[col] = word end
        -- A short cell is never wrapped.
        local keep = math.min(width, SHORT_CELL)
        if keep > minimum[col] then minimum[col] = keep end
      else
        -- A cell that spans columns shares its width among them.
        for k = col, math.min(col + span - 1, ncols) do
          local share = width / span
          if share > natural[k] then natural[k] = share end
        end
      end
      col = col + span
    end
  end)

  local capacity = PAGE_CHARS - ncols * PAD_CHARS
  local sum_nat, sum_min = 0, 0
  for i = 1, ncols do
    if natural[i] < 2 then natural[i] = 2 end
    if minimum[i] > natural[i] then minimum[i] = natural[i] end
    if minimum[i] < 2 then minimum[i] = 2 end
    sum_nat = sum_nat + natural[i]
    sum_min = sum_min + minimum[i]
  end

  local widths = {}
  if sum_nat <= COMPACT_FILL * capacity and ncols > 1 then
    -- Everything fits on one line with room to spare: keep the table compact
    -- by leaving Pandoc's default (content-sized) columns.
    for i = 1, ncols do tbl.colspecs[i] = { tbl.colspecs[i][1], nil } end
    return tbl
  elseif sum_nat <= capacity then
    -- Fits on one line: give every column its natural width plus its share of
    -- the spare room.
    local spare = capacity - sum_nat
    for i = 1, ncols do widths[i] = natural[i] + spare * natural[i] / sum_nat end
  elseif sum_min >= capacity then
    -- Even the minimums do not fit (many columns or very long words). Scale
    -- them down evenly; the longest words will hyphenate or wrap.
    for i = 1, ncols do widths[i] = capacity * minimum[i] / sum_min end
  else
    -- Browser-style distribution of the room above each column's minimum.
    local room = capacity - sum_min
    local want = 0
    for i = 1, ncols do want = want + (natural[i] - minimum[i]) end
    for i = 1, ncols do
      if want > 0 then
        widths[i] = minimum[i] + room * (natural[i] - minimum[i]) / want
      else
        widths[i] = minimum[i] + room / ncols
      end
    end
  end

  local total = 0
  for i = 1, ncols do total = total + widths[i] end
  for i = 1, ncols do
    tbl.colspecs[i] = { tbl.colspecs[i][1], widths[i] / total }
  end
  return tbl
end
