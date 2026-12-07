# 科技核代数定理库 · TechCore Algebra Theorem Library

Huang, Man · TCA6 v6.20 · 双语公开版 / Bilingual edition 1.0 · 2026-12-07

[中文九卷及附录](theorems/zh/README.md) · [English volumes and appendix](theorems/en/README.md) · [Zenodo record](https://zenodo.org/records/24926743) · [中文在线阅读](https://technocentrics.com/jiben-core-unfolding/zh/theorems/) · [Read online in English](https://technocentrics.com/jiben-core-unfolding/en/theorems/)

本库收录 **1,180 条**正典定理。中英文沿用相同的正典号，逐条给出前件、结论与完整证明。九卷按问题编排，附录登记开放事项、归并和资料。核证标记覆盖 135 条整条 Lean 核证、9 条修正版 Lean 核证和 1,036 条数学复核。

The library contains **1,180 canonical theorems** with assumptions, statements, and full proofs in Chinese and English. Both languages use the same identifiers. The nine thematic volumes are accompanied by an appendix of open obligations, merged entries, and supporting materials. The library records 135 whole-theorem Lean checks, nine checks of revised statements, and 1,036 results with mathematical review.

## 引用与勘误 · Citation and errata

引用单条定理时，同时给出本版 DOI [10.5281/zenodo.24926743](https://doi.org/10.5281/zenodo.24926743) 和正典号，例如 `TCA6.20-T-0967`。全部版次使用概念 DOI [10.5281/zenodo.24926742](https://doi.org/10.5281/zenodo.24926742)。

Cite a theorem by its canonical identifier and the version DOI above. The concept DOI leads to the edition series. [Citation metadata](CITATION.cff)

勘误请提交对应的版本 DOI、定理号、语言、段落和理由。正文修订通过原 Zenodo 系列发行新版，GitHub 标签与每个版本 DOI 一一对应。 [Report an erratum](https://github.com/huangmanresearch/techcore-algebra-theorems/issues/new?template=theorem-erratum.md) · [Edition history](CHANGELOG.md)

## 复建与校验 · Build and verify

The four files in [artifacts](artifacts/) match the Zenodo deposit byte for byte. The nine Markdown volumes and appendix in each language are also provided unpacked under [theorems](theorems/). The [machine index](artifacts/TCA6.20-theorem-index.json) records identifiers, families, axes, edition-specific provenance, and the SHA-256 digest of each language's entry. It preserves the public proof locators.

Requires Python 3.10 or later and Pandoc. Run from the checkout root.

```sh
(cd artifacts && shasum -a 256 -c SHA256SUMS.txt)
python3 build_site.py --artifacts artifacts --output site
python3 -m http.server 8765 --directory site
```

Open the local reader at `http://localhost:8765/jiben-core-unfolding/en/theorems/` or `/jiben-core-unfolding/zh/theorems/`. Build and verification tools are included with the edition. See [licensing and attribution](LICENSE.md) for the publication and bundled dependencies.
