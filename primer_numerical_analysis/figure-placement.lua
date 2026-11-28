-- Keep the power-iteration figure ahead of the deflation paragraph in PDF.
function Figure(figure)
  if pandoc.utils.stringify(figure.caption) == "Power iteration convergence: residual versus iteration count" then
    return {
      pandoc.RawBlock("latex", "\\begingroup\n\\floatplacement{figure}{H}"),
      figure,
      pandoc.RawBlock("latex", "\\endgroup"),
    }
  end
end
