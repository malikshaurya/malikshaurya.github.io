# Shaurya Malik · Computer Science Portfolio

[![CI](https://github.com/malikshaurya/malikshaurya.github.io/actions/workflows/ci.yml/badge.svg)](https://github.com/malikshaurya/malikshaurya.github.io/actions/workflows/ci.yml)

**Live site:** https://malikshaurya.github.io
**CV (PDF):** [docs/assets/cv.pdf](docs/assets/cv.pdf)

This repository holds everything in my portfolio for a working student application:
the website, my LaTeX CV, the LaTeX project report and the technical exercises the
website links to.

## Repository structure

```
.
├── docs/                     Website served by GitHub Pages
│   ├── index.html            Single page: about, skills, projects, experience, contact
│   └── assets/
│       ├── css/style.css     Design tokens, light/dark themes, responsive layout
│       ├── js/main.js        Renders JSON data, theme toggle, filters, mobile menu
│       ├── data/*.json       Projects and skills (edit these, not the HTML)
│       ├── img/              Favicon
│       └── cv.pdf            Compiled CV, linked from the site
├── cv/                       LaTeX source of the CV
├── report/                   LaTeX source of the project report
├── exercises/                Technical exercises, each with README, code and tests
│   ├── 01-sorting-benchmark/
│   ├── 02-lru-cache/
│   └── 03-route-planner/
├── .github/workflows/ci.yml  Tests, HTML validation and LaTeX build on every push
├── requirements-dev.txt      Pinned Python test dependencies
└── LICENSE                   MIT
```

## Running things locally

```bash
# Website (any static server works; fetch() needs http://, not file://)
python -m http.server --directory docs 8000     # then open http://localhost:8000

# Exercises
pip install -r requirements-dev.txt
pytest --cov=exercises exercises

# LaTeX (needs a TeX distribution such as TeX Live or MiKTeX)
cd cv && latexmk -pdf cv.tex
cd report && latexmk -pdf report.tex
```

## Adding a project

Add an entry to `docs/assets/data/projects.json`. The card and its filter tag appear
automatically; no HTML changes are needed.

## Technical exercises

| Exercise | What it shows | Tests |
|---|---|---|
| [Sorting benchmark](exercises/01-sorting-benchmark) | Three sorts from scratch, measured against theory | 29 |
| [LRU cache](exercises/02-lru-cache) | O(1) cache from a hash map and linked list | 7 |
| [Route planner](exercises/03-route-planner) | Dijkstra's algorithm as a CLI tool | 7 |

## Licence

Code is released under the MIT licence. The CV and report content are © Shaurya Malik.
