# Resume & CV Generator

Generates a PDF CV from YAML source files using [RenderCV](https://github.com/rendercv/rendercv) (v2.8).
Personal details are kept out of version control via a gitignored `.env` file.

## Getting started

**Prerequisites:** [uv](https://docs.astral.sh/uv/) and Python 3.13+.

```bash
# Install dependencies
uv sync

# Set up your personal details
cp personal-info.env.example personal-info.env
# Edit personal-info.env with your real values
```

## How it works

1. Your personal details (name, email, phone, etc.) live only in `personal-info.env` (gitignored).
2. Edit content in the `data/` files — they are the source of truth for work history, summary, and personal
   details. Use the `.claude/prompts/update_cv_spec.prompt.md` prompt to sync changes into `templates/cv.yaml`.
3. `uv run load-personal-info` substitutes `{{PLACEHOLDER}}` tokens in `templates/cv.yaml` → `cv.yaml`.
4. `rendercv render cv.yaml` produces the PDF and other formats in `build/`.

## Commands

```bash
# Resolve personal details into cv.yaml (required before rendering)
uv run load-personal-info

# Render the CV (outputs to build/)
uv run rendercv render cv.yaml

# Export experience log as LinkedIn-ready plain text
uv run linkedin-convert

# Lint markdown files
uv run rumdl check .
```

## LinkedIn export

`uv run linkedin-convert` parses `data/experience_log.md` and writes `build/linkedin_experience.txt` — one block
per role, formatted for pasting directly into LinkedIn's Add Experience description field.

Section labels use Unicode bold characters so they render visually bold in LinkedIn's editor. Each role block
includes Summary, Experiences, Awards (if any), and Tech Exposure.

LinkedIn caps experience descriptions at 2,000 characters. The script prints a warning for any role that
exceeds this limit but always writes the output file regardless.
