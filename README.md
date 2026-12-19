# woshinailong

## Add a math note

From this folder, run the following command with the path to your document.
On a Mac, type `python3 add_note.py ` and drag the file into Terminal to fill in its path.

```sh
python3 add_note.py ~/Desktop/sfh.pdf
```

The first two notes already have filenames reserved. Adding `sfh.pdf` or
`burnside.pdf` attaches it to the existing entry. For a new filename the
script asks for a title and optional description, assigns the next number and
today's date, and copies the document into the site. It leaves your original
file alone. To revise a PDF, replace the copy in the site under the same name.

To preview, run `python3 preview.py` and open
[Notes](http://127.0.0.1:8000/math/notes/). The page updates on refresh.
Commit both the document and its entry when you are ready to publish.

## Edit by hand

Edit the entry in `_notes/` to change the title or description. For a new note
you can also copy an existing entry and change its fields. Keep the two
`---` lines. Use a unique number and a date in YYYY-MM-DD format.

```yaml
---
title: 'Homology of a chain complex'
date: 2026-12-19
number: 3
file: 'chain complex.pdf'
description: |
  The differential \(\partial\) satisfies
  \begin{align*}
    \partial^2 &= 0, \\
    H_k(C) &= \frac{\ker \partial_k}{\operatorname{im}\partial_{k+1}}.
  \end{align*}
---
```

| Section | Entry | Document folder |
| --- | --- | --- |
| Notes | `_notes/*.md` | `math/notes/files/` |
| Reading notes | `_reading_notes/*.md` | `math/reading-notes/files/` |

- Enter only the filename, including the extension. Match the case exactly.
  Spaces are fine. You can also use a full `https://` link for a hosted file.
- Local titles link to documents once the files exist. Omit `file` or
  `description` when you don't need them. Reading notes show the date in
  place of a number. The Math homepage shows the latest entry from each list.
  When several numbered notes share a date, the highest number comes first.
- Indent all lines of a multiline description by at least two spaces under
  `description: |`. Type plain text and TeX directly, including `&` and
  `<`. The template escapes HTML. For short formulas use single quotes,
  e.g. `description: 'The group \(B(m,n)\) for odd \(n\).'`

## LaTeX in HTML

All Math pages load the shared MathJax configuration in
`assets/js/mathjax-config.js`. The browser fetches MathJax from jsDelivr.
Use `\(...\)` or `$...$` for inline math, `\[...\]` or `$$...$$` for displays.
Write `align` directly for numbered equations and `align*` for unnumbered
ones. Inside a display, use `aligned`. In **raw HTML**, encode `&` as
`&amp;` and `<` as `&lt;`.

```html
<p>Let \(C_*\) be a chain complex.</p>
<div>
  \begin{align*}
    Z_k &amp;= \ker \partial_k, \\
    B_k &amp;= \operatorname{im}\partial_{k+1}.
  \end{align*}
</div>
```

The [AMS extension](https://docs.mathjax.org/en/v3.2/input/tex/extensions/ams.html)
is built into this MathJax bundle. Skip the LaTeX preamble. Use HTML for
paragraphs and headings. For the available math commands, see the
[MathJax list](https://docs.mathjax.org/en/v3.2/input/tex/macros/index.html).
