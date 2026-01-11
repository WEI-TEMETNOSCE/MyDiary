# ResearchLog-Pro (PhD Academic Edition)

**Developer:** Wei, PhD Researcher
**Version:** v2.7.4.8 (Integrated Productivity Suite)

---

## 1. Project Overview

**ResearchLog-Pro** is a professional-grade automated logging system engineered specifically for doctoral-level research. By leveraging a decoupled architecture—separating Python-based file management from LaTeX-based typographic styling—this tool ensures a high-efficiency, standardized workflow for daily academic recording.

---

## 2. Key Features

- **Asynchronous GUI Engine**
  Utilizes Python `threading` to handle LaTeX compilation in the background, preventing interface freezing during document generation.

- **Intelligent Hierarchical Archiving**
  Automatically organizes research logs into a `Year/Month` directory structure (e.g., `2025/12/`).

- **Standardized Filename Convention**
  Generates unique, searchable filenames using the `Date-Serial-Keyword` format.

- **Latin Modern Roman Typography**
  Enforces the classical *Latin Modern Roman* font for all English headings and body text via `\normalfont\bfseries` to ensure top-tier academic aesthetics.

- **Native Academic Macros**
  Built-in support for:
  - `mhchem` (chemical formulas)
  - `siunitx` (international unit standards)
  - `booktabs` (professional three-line tables)

- **Bilingual Optimization**
  Seamlessly integrates Chinese `ctexart` layout with English-style header dates (American Style: Month Day, Year).

- **Sublime Text 4 Integration**
  Automatic file launch in ST4 upon generation for immediate data entry.

---

## 3. System Requirements & Prerequisites

To maintain full functionality, the following environment must be present:

- **LaTeX Distribution**
  TeX Live 2025 or newer (must include `xelatex` in system `PATH`).

- **Primary Fonts**
  Latin Modern Roman and Latin Modern Math.

- **Editor**
  Sublime Text 4 (with LaTeXTools and MarkdownPreview installed).

- **Python Dependencies**
  Compiled via PyInstaller for standalone execution.

---

## 4. Professional Directory Structure

The system operates based on a **“Single Source of Truth”** architecture:

```plaintext
D:/MyDiary/
├── LogManager.exe        # Multi-threaded management executable
├── phd-diary.cls         # v4.8 Global template (Style source)
├── refs.bib              # Optional global bibliography file
├── README.md             # Documentation (You are here)
└── 2025/                 # Auto-generated Year directory
    └── 12/               # Monthly sub-directory
        ├── 2025-12-20-01-Keyword.tex
        └── phd-diary.cls # Auto-synced template copy
