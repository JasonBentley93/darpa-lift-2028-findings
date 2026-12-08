# DARPA Lift 2028: quad tilt-duct findings

A static reference site for a DARPA Lift Challenge 2028 entry: 225 lb payload over 8 nm, and 2 nm unloaded.

Live site: https://jasonbentley93.github.io/darpa-lift-2028-findings/

To add or change a finding, read [UPDATING.md](UPDATING.md).

## Layout

| Path | Contents |
|---|---|
| `content/` | The main article (`article.md`), one Markdown file per topic, the assumptions table, About and Disclaimers |
| `data/` | Home page numbers (`baseline.json`), site settings (`site.json`), model CSVs |
| `sources/` | Public copies of the source documents, rules PDF and code |
| `sources/code/cfd/` | CFD scripts for the 6 in nacelle (FreeCAD/CfdOF/OpenFOAM) and ParaView image scripts |
| `assets/img/` | Images shown on topic pages (CFD sections) |
| `assets/`, `index.html` | The shell that fetches and renders the files above |

Private links, local file paths and personal handles are removed from the copies in `sources/`.

## Preview on a computer

```
python3 -m http.server 8000
```

Then open `http://localhost:8000`. Opening `index.html` straight from disk will not work, because the pages are fetched.

## Hosting

GitHub Pages, deploying from the `main` branch, root folder: **Settings → Pages → Deploy from a branch → main → / (root)**. The empty `.nojekyll` file stops GitHub from processing the files.

The site works out the repository name from its `github.io` address. On a custom domain, set `"repo": "owner/name"` in `data/site.json`.

## Third-party files

- [marked](https://github.com/markedjs/marked) in `assets/vendor/` (license alongside)
- IBM Plex Sans and Mono in `assets/fonts/` (SIL Open Font License, alongside)
