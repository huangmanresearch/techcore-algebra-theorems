"use strict";

if (window.katex) {
  for (const node of document.querySelectorAll(".math")) {
    const formula = node.textContent.trim();
    const displayMode = node.classList.contains("display");
    const open = displayMode ? "\\[" : "\\(";
    const close = displayMode ? "\\]" : "\\)";
    if (!formula.startsWith(open) || !formula.endsWith(close)) continue;
    try {
      katex.render(formula.slice(2, -2), node, { displayMode, throwOnError: true, strict: false, trust: false });
    } catch {
      node.textContent = formula;
    }
  }
}
