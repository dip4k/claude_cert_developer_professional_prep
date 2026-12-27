# 🌐 Local Study Wiki & Practice Exam Simulator (`CCDV-P`)

This folder contains a zero-dependency static web application that turns the entire `CCDV-P` repository—**`36` Study Wiki pages (`One-Doc Master Notes`, `D1`–`D8` guides, 20 scenarios, 8 cross-domain deep dives, 10 artifact diagnostics, cheat sheets, refreshers, and 8 Jupyter notebooks)** plus **`312` practice exam items**—into a browser-based Study Wiki and Exam Simulator.

## Features

- **Study Wiki (`36` pages):**
  - Open **Suite Home**, **Learning Action Plan**, or **📘 Master Notes** directly from the topbar or expanded **Overview & Blueprint** sidebar section.
  - **Per-Page Study Notes (`📝 My Notes`):** Save personal reminders, formulas, and traps per wiki page in browser `localStorage`.
  - Renders syntax-highlighted code, Mermaid diagrams (with Light/Dark `clusterBkg` support), interactive `.ipynb` Pyodide execution, search (`Ctrl+K` or `/`), and one-click domain drill buttons.
- **Exam Simulator (`312` items):** Timed Exam Mode, Study / Practice Mode (with pause/resume & AI prompt export), and Domain Drills with `720` scaled scoring.

## Running Locally

```powershell
python -m http.server 8001 --directory docs
```

Then open `http://localhost:8001` in your browser (or open [index.html](./index.html) directly via `file://`).

## Rebuilding After Markdown/Notebook Edits

```powershell
python scripts/build_exam_data.py
python scripts/build_wiki_data.py
```

## Hosting on GitHub Pages

1. Push to GitHub.
2. Open **Settings → Pages** and select **GitHub Actions** (uses [.github/workflows/pages.yml](../.github/workflows/pages.yml)) or **Deploy from a branch** (`main` → `/docs`).
