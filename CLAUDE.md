# CLAUDE.md

Guidance for Claude Code when working in this repository.

## What this is

The Computational Chemistry Guide, a public bilingual site (English and Japanese) for chemists who run calculations: https://hiroyokoyama.github.io/moleditpy-compchem-guide/. GitHub Pages builds it with Jekyll from `main`, so a merge to `main` publishes it. There is no test suite and no CI.

The scope is the chemistry of molecules, aggregates and crystals. Mesoscale and continuum models are only named.

## Layout

| Path | Content |
| :--- | :--- |
| `index.html`, `index_JP.html` | Start pages, edited directly. Keep them simple |
| `docs/NAME.md`, `docs/NAME_JP.md` | One page in both languages |
| `docs/*_DETAILS*.md` | Longer explanations, linked from the short overview pages |
| `docs/INPUT_*.md` | How to write inputs. Theory pages do not explain programs |
| `docs/INDEX_TERMS*.md` | Index of terms, in alphabetical (Japanese: a-i-u-e-o) order |
| `_includes/chapters.html` | List of chapters at the bottom of every page |
| `img/` | Figures |
| `tools/figures.py` | Plots and diagrams (matplotlib, RDKit) |
| `tools/draw_structures.py`, `tools/draw_movies.py` | Molecules, drawn in the running MoleditPy (needs a display) |
| `assets/css/guide.css` | Styles of this site. `plugin-docs.css` is a copy from `moleditpy-common-tools`: do not edit it here |
| `examples/` | Inputs and outputs behind the numbers, one row per folder in `examples/README.md` |

`_config.yml` excludes `tools`, `examples` and files for maintainers from the site. Any other Markdown file becomes a page.

## Pages

- Order at the top: title, line with the language and start-page links, introduction, contents. The introduction becomes the meta description
- Link the start page as `../index.html` or `../index_JP.html`, other pages by their `.md` name
- A new page also needs rows in `README.md` and `_includes/chapters.html`, and entries in both indexes. A new section needs index entries too
- English and Japanese have the same sections, tables, formulas, numbers, figures and references, block by block. Change both in the same commit
- Changing a heading changes its anchor: search `docs/` and `index*.html` for links to it

## Writing

- Short and plain. Readers already run calculations, so leave out general remarks. Move long material to a details page, and inputs into `<details markdown="1">` blocks
- Prefer tables for comparisons. Make a general point on one page only and link to it
- No promotional wording. Plugins appear in figure captions, in `SOFTWARE`, and in short tables at the end of the usage pages, not in theory text
- A page, commit or pull request must make sense to a reader who knows nothing of how it came about
- American spelling. Text inside figures is English
- In Japanese, use the terms Japanese chemists use (トラジェクトリ, スケーリング係数, 混合則), never literal translations
- Variables are italic, vectors bold italic, operators, units and abbreviations upright. Little bold
- Levels of theory are written as method/basis set: `PBE/def2-QZVPP`, not "PBE and def2-QZVPP"
- Do not use `|` in running text: kramdown can read it as a table
- Number figures and references by first appearance on the page. Inserting one means renumbering the rest in both languages

## Figures

- Make figures of molecules, crystals, orbitals, surfaces and trajectories with MoleditPy. If a plugin can draw or build it, use the plugin first: ORCA Result Analyzer for orbitals and vibrations, CIF Viewer for crystals, Slab Builder for surfaces, Large System Viewer for proteins, the analyzers for QTAIM, NCI, IGMH, ESP, ELF and Fukui functions
- Use matplotlib only for plots and diagrams, and RDKit only for 2D structural formulas
- Name the plugin once in the caption, with a link to its page in the [Plugin Explorer](https://hiroyokoyama.github.io/moleditpy-plugins/explorer/)
- Plots, diagrams and most structures come from scripts in `tools/`; add new ones there so that they can be drawn again. Others are pictures taken in the running MoleditPy, with a real result loaded

## Numbers and sources

- Show only values that were calculated here or come from a cited source. Never fill a gap with a typical or assumed value; write "—"
- State the level of theory, and what differs between calculation and experiment (gas phase or crystal, vertical or 0-0)
- Check each reference (authors, year, pages, DOI) against the publisher or Crossref. Keep references few
- Do not reproduce tables, figures or long passages from papers
- Use common molecules as examples

## Calculations and example files

- Examples mainly use ORCA, Quantum ESPRESSO and GROMACS. Gaussian outputs are fine once they are sanitized (see below). VASP is not available for this project, so do not plan calculations with it
- Do not run quantum chemistry on the local computer. Submit it to a compute host with MoleditPy's Job Manager
- Check for an existing output in `examples/` before starting a new calculation
- Before quoting a result, check normal termination, convergence, ⟨*S*²⟩ for open shells, and imaginary frequencies
- Figures read their numbers from `examples/`, and tables must agree with the same files
- Before committing outputs, remove login names, host names, IP addresses and local paths. In NBO outputs the licensee's name may stay, but not the user ID

## Changing the site

Work on a branch and open a pull request. Merge with a merge commit, not squash. Changes to pages need no waiting.

Redraw one figure from `tools/`:

```bash
python -c "import figures as f; f.franck_condon()"
```

Before merging, check that

- headings, tables, formulas and references match between the two languages
- every internal link and anchor exists, and citations are in order
- new figures have no overlapping text

After merging, wait until the new text is on the live page (about a minute), then look at it in a browser, including formulas and tables.
