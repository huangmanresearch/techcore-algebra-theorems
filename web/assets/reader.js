"use strict";

function filterTheorems() {
  const form = document.querySelector("[data-theorem-search]");
  const list = document.querySelector("#theorem-results");
  if (!form) return;
  const url = new URL(window.location.href);
  for (const field of form.elements) {
    if (field.name && url.searchParams.has(field.name)) {
      field.value = url.searchParams.get(field.name);
    }
  }
  if (!list) {
    if (url.searchParams.get("q")) {
      const target = new URL(form.action);
      target.search = url.search;
      window.location.replace(target.href);
    }
    return;
  }
  const rows = Array.from(list.querySelectorAll("[data-theorem-row]"), (node) => ({
    node,
    text: [node.textContent, node.dataset.aliases || ""].join(" ").normalize("NFKC").toLowerCase(),
    family: node.dataset.family,
    premise: node.dataset.premise.split(" "),
    conclusion: node.dataset.conclusion.split(" "),
    status: node.dataset.status,
  }));
  const count = document.querySelector("#result-count");
  const keys = ["q", "family", "premise", "conclusion", "status"];
  function update() {
    const values = Object.fromEntries(keys.map((key) => [key, form.elements.namedItem(key).value.trim()]));
    const terms = values.q.normalize("NFKC").toLowerCase().split(/\s+/).filter(Boolean);
    let total = 0;
    for (const entry of rows) {
      const visible = terms.every((term) => entry.text.includes(term))
        && (!values.family || entry.family === values.family)
        && (!values.premise || entry.premise.includes(values.premise))
        && (!values.conclusion || entry.conclusion.includes(values.conclusion))
        && (!values.status || entry.status === values.status);
      entry.node.hidden = !visible;
      total += Number(visible);
    }
    count.textContent = count.dataset.format.replace("{n}", String(total));
    for (const [key, value] of Object.entries(values)) {
      if (value) url.searchParams.set(key, value);
      else url.searchParams.delete(key);
    }
    window.history.replaceState(window.history.state, "", url);
  }
  form.addEventListener("input", update);
  form.addEventListener("change", update);
  form.addEventListener("submit", (event) => { event.preventDefault(); update(); });
  update();
}

function copyCitations() {
  for (const button of document.querySelectorAll("[data-copy-citation]")) {
    if (!navigator.clipboard) continue;
    const citation = button.parentElement.querySelector("[data-copy-text]");
    button.hidden = false;
    button.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(citation.textContent.trim());
        const before = button.textContent;
        button.textContent = button.dataset.copied;
        window.setTimeout(() => { button.textContent = before; }, 1400);
      } catch {
        const range = document.createRange();
        range.selectNodeContents(citation);
        const selection = window.getSelection();
        selection.removeAllRanges();
        selection.addRange(range);
      }
    });
  }
}

filterTheorems();
copyCitations();
