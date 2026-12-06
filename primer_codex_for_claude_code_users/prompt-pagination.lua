-- Keep this short prompt and its lead-in together in the PDF.
function Pandoc(doc)
  if not FORMAT:match("latex") then return doc end
  local result = pandoc.List()
  local matches = 0
  for i, block in ipairs(doc.blocks) do
    if block.t == "Para" and pandoc.utils.stringify(block) == "A practical boundary looks like this:"
       and doc.blocks[i + 1] and doc.blocks[i + 1].t == "CodeBlock"
       and doc.blocks[i + 1].text:match("^Work only on the requested change%.") then
      matches = matches + 1
      result:insert(pandoc.RawBlock("latex", "\\newpage"))
      result:insert(block)
      result:insert(pandoc.RawBlock("latex", "\\vspace{0.5\\baselineskip}"))
    else
      result:insert(block)
    end
  end
  if matches ~= 1 then error("expected exactly one working-tree prompt for PDF pagination") end
  doc.blocks = result
  return doc
end
