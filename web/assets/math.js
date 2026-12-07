"use strict";

function compatibleTex(tex) {
  // Display equivalents for KaTeX. The HTML DOM retains the source TeX for each transformation.
  let displayTex = tex
    .replace(/\\big\\cap(?=[^A-Za-z]|$)/g, "\\bigcap")
    .replace(/\\begin\{psmallmatrix\}/g, "\\left(\\begin{smallmatrix}")
    .replace(/\\end\{psmallmatrix\}/g, "\\end{smallmatrix}\\right)");
  // Close the box around the displayed inequality before its equation tag.
  if (displayTex.includes("\\boxed{J_{C2,+},J_{C2,-}\\ge") && displayTex.endsWith("\\tag{52.12}")) {
    displayTex = displayTex.replace(">0. \\tag{52.12}", ">0.} \\tag{52.12}");
  }
  return displayTex;
}

if (typeof module !== "undefined" && module.exports) {
  module.exports = compatibleTex;
}

if (typeof window !== "undefined" && window.katex) {
  for (const node of document.querySelectorAll(".math")) {
    const formula = node.textContent.trim();
    const displayMode = node.classList.contains("display");
    const open = displayMode ? "\\[" : "\\(";
    const close = displayMode ? "\\]" : "\\)";
    if (!formula.startsWith(open) || !formula.endsWith(close)) continue;
    const tex = formula.slice(2, -2);
    const displayTex = compatibleTex(tex);
    if (displayTex !== tex) node.dataset.sourceTex = tex;
    try {
      katex.render(displayTex, node, { displayMode, throwOnError: true, strict: false, trust: false });
    } catch {
      node.textContent = formula;
    }
  }
}
