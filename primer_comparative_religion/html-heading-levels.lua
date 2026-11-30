-- The source's numbered title is a section beneath the template's title.
-- Keep native levels for numbering, styling, contents and fragment IDs.
function Header(header)
  if FORMAT:match("html") then
    header.attributes["aria-level"] = tostring(header.level + 1)
  end
  return header
end
