# Adding a finding

Edit a file, commit to `main`, done. The pages read the files in `content/` and `data/` each time they are opened, so there is nothing to build. GitHub redeploys the changed files by itself, usually within a few minutes.

You can do all of this in the GitHub website or app: open the file, tap the pencil, commit to `main`.

This repository is public. Before committing, leave out private links, local file paths, names and handles.

## 1. Which file

| What changed | Edit |
|---|---|
| The main article (home page): a short, encyclopedia-style summary | `content/article.md` |
| Disclaimers and caveats (footer link only; keep them out of the article) | `content/disclaimers.md` |
| Mission, rules, course | `content/mission.md` |
| Aircraft layout, mass, sizing, transition | `content/vehicle.md` |
| Rotor pair, hub, duct, blade, loads | `content/pod-baseline.md` |
| Rotor trade results | `content/rotor-trade.md` |
| Motor, ESC, torque | `content/motor.md` |
| Sub-scale test stand, stand rotors, nacelle, CFD | `content/test-stand.md` |
| Audit or verification results | `content/audit.md` |
| Models and scripts | `content/code.md` |
| An open decision or task | `content/open-items.md` |
| A decision made, or a value replaced | `content/history.md` |
| A headline number | `data/baseline.json` (the Baseline data page) and, if it is in the article's infobox, the `infobox` block at the top of `content/article.md` |
| An assumption | `content/assumptions.md` and `data/site.json` |

The design log is the source of truth. Where another document disagrees with it, the log wins.

Every page is written as an encyclopedia article: open with a short lead that says what the topic is, then explain each figure in plain sentences, including the high-level reason behind it ("due to…", "because…"). Leave derivations and detail to the cited source, and keep caveats and disclaimers out of the body (they go in `content/disclaimers.md`). A replaced value goes on the decision history page, not in the topic page.

## 2. Format

Plain Markdown. Every number keeps its unit and carries a source tag.

```
## Hover bench result {{!fm}}

Measured hover torque at 70 lbf: 9.8 N·m at 4,600 rpm. {{log#10}}
```

(The numbers above are made up to show the format.)

### Source tags

Every tag becomes a numbered footnote, `[1]`, and is listed under **References** at the bottom of the page with a link to the passage it cites. Put the tag straight after the sentence or number it supports. Don't use a tag as a word in a sentence; name the file or document in the text and cite it after.

`{{alias#section}}` cites a passage in a source document. `{{>page#section}}` cites a section of another page on the site, for example `{{>rotor-trade#cfd-check}}`; the main article cites the topic pages this way, so each statement links to its derivation.

| Alias | Document |
|---|---|
| `log` | Pod Propulsion Design Log |
| `standdoc` | Low-cost 6 in stand: design and bill of materials |
| `trade` | Dual-rotor trade study |
| `vf` | Verified findings |
| `audit` | Verification audit |
| `motor` | Motor selection study |
| `rules` | DARPA rules |
| `brief` | Mission and course brief |
| `model`, `validation`, `motorreq`, `lane`, `macro` | Code files |
| `subscale`, `motorcmp`, `stand`, `testplan`, `ductvar`, `rotormacro`, `nacellemacro` | Test-stand code and macros |
| `cfdgeom`, `cfdcase`, `cfdsolve`, `pvcompare`, `pvsave` | CFD scripts (FreeCAD/CfdOF/OpenFOAM, ParaView) |
| `csv`, `vcsv`, `tpcsv` | Data files |

- `section` is the heading in lower case with every run of other characters turned into `-`. The start of it is enough: `{{log#10}}` finds "10. Motor selection". Click a heading in the Contents list on the site and its name appears in the address bar.

### Assumption tags

Put these next to any result that depends on one. They become lettered notes, `[a]`, listed under **Notes**.

| Tag | Meaning |
|---|---|
| `{{!fm}}` | FM 0.80 sizing assumption |
| `{{!course}}` | Provisional course geometry |
| `{{!res}}` | Thrust differences under about 1% are not resolved |
| `{{!gross}}` | Gross weight, 280 or 275 lb |

### Conflicts

When two documents disagree, show both values and flag it (it renders as a message box):

```
> [conflict] **Rotor spacing.** The baseline is 0.20 D {{trade#baseline}}; the motor packaging gives about 0.28 D {{log#10}}.
```

Add it to the list in `content/open-items.md` too.

### Replacing a value

Never delete the old value.

1. Put the new value on the topic page (and in `data/baseline.json` if it is a headline number).
2. In `content/history.md`, add a row to **Superseded values**:

```
| {{superseded}} | 2027-01-15 | old value | new value | why | {{log#10}} |
```

3. Add a row to the **Decisions** table if a decision was made.

`{{superseded 2027-01-15}}` can also mark a single paragraph as old.

### Charts

A `chart` block draws a line chart from the next table below it:

````
```chart
{"type":"line","title":"Aircraft mass by duct diameter",
 "x":{"column":"Dia.","label":"Duct diameter (in)"},
 "y":{"label":"Aircraft mass (lb)","unit":"lb","min":50},
 "series":[{"column":"Aircraft total","name":"Aircraft total"}],
 "ref":{"value":55,"label":"55 lb cap"}}
```
````

- `column` matches the start of a table header.
- When `unit` is given, cells without that unit are skipped.
- `ref` draws a dashed limit line and is optional.

The 108-case plot and table are one block, in `content/rotor-trade.md`:

````
```cases
{"file":"data/coax_duct_cases.csv","practical":"<case_id>","best":"<case_id>"}
```
````

## 3. Home page numbers (`data/baseline.json`)

Change `as_of` whenever you change a number. Each row looks like this:

```json
{"cells": ["Loaded hover", "70 lbf (311 N)"], "src": ["log#2"], "assume": ["gross"]}
```

| Field | Meaning |
|---|---|
| `cells` | Label first, then one value per column in the group's `columns` |
| `src` | Source tags without the braces |
| `assume` | Any of `fm`, `course`, `res`, `gross` (optional) |
| `note` | Small text under the value (optional) |
| `at` | Which cell gets the assumption tags, counting from 0 (optional; default is the last) |

`status` is the line at the top and `next` is the list at the bottom.

A missing comma stops the home page from loading. GitHub's editor will not warn you, so reload the home page after committing. On a computer you can check first:

```
python3 -m json.tool data/baseline.json > /dev/null
```

## 4. Commit messages

The Changelog page is built from the commits that touch `content/` or `data/`. Start the first line with one of:

| Prefix | Use for | Example |
|---|---|---|
| `finding:` | A new result or measurement | `finding: bench hover torque at 70 lbf` |
| `decision:` | A choice made or changed | `decision: keep the practical pick` |
| `supersede:` | A value replaced | `supersede: unloaded leg 10 nm -> 2 nm` |

Anything else is listed as "other". Extra lines in the message show under the entry.

## 5. Adding a source document or a page

- **Source document:** put a public copy in `sources/`, then add an entry under `sources` in `data/site.json` with `title`, `short` and `file`. Add `"numbered": true` if its headings start with section numbers, or `"code": true` for code and data. Commits that only touch `sources/` do not appear in the Changelog.
- **Topic page:** create `content/<name>.md`, then add `{"id": "<name>", "title": "...", "file": "content/<name>.md"}` to `pages` in `data/site.json`.

The files in `sources/` are copies. Editing a document elsewhere does not change the site until the copy here is updated.

## 6. If a change does not appear

- Wait a few minutes, then reload. The repository's **Actions** tab shows whether the Pages deployment finished.
- "Last updated" and the Changelog come from GitHub's public API, which allows about 60 requests an hour from one network. Over that limit they say so; the content itself still loads.
