-- Keep figures ahead of the explanatory paragraphs that follow them in PDF.
function Figure(figure)
  local caption = pandoc.utils.stringify(figure.caption)
  if caption == "Power iteration convergence: residual versus iteration count" or
     caption == "Stability regions: forward Euler vs backward Euler in the complex plane" or
     caption == "Convex vs nonconvex optimisation landscapes" then
    return {
      pandoc.RawBlock("latex", "\\begingroup\n\\floatplacement{figure}{H}"),
      figure,
      pandoc.RawBlock("latex", "\\endgroup"),
    }
  end
end
