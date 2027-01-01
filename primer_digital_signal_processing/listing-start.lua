-- Reserve space before a language label, while allowing long listings to split.
function Div(group)
  if not group.classes:includes("code-group") then return end
  local blocks = pandoc.List()
  for index, block in ipairs(group.content) do
    local following = group.content[index + 1]
    if block.t == "Para" and following and following.t == "CodeBlock" then
      blocks:insert(pandoc.RawBlock("latex", "\\ListingStart"))
    end
    blocks:insert(block)
  end
  group.content = blocks
  return group
end
