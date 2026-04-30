# CLAUDE.md

This is a personal CV project using [RenderCV](https://github.com/rendercv/rendercv) (v2.8) to produce a
PDF from a YAML source file.

## Repo layout

```text
templates/cv.yaml          # CV template — edit this; contains {{PLACEHOLDER}} tokens for PII
data/
  personal_details.md      # source of truth for contact info (uses same {{PLACEHOLDER}} tokens)
  experience_log.md        # source of truth for work history and achievements
  profile_summary.md       # source of truth for the professional summary
  education_log.md         # source of truth for education history
src/cv/
  load_personal_info.py    # resolves {{PLACEHOLDER}} tokens → cv.yaml (entry: uv run load-personal-info)
personal-info.env.example  # committed; copy to personal-info.env and fill in real values
personal-info.env          # gitignored — never commit this
cv.yaml                    # gitignored generated file; produced by uv run load-personal-info
build/                     # gitignored rendered PDFs/HTML/Markdown
images/                    # profile photo and other assets
```

## Rendering the CV

```bash
# One-time setup
cp personal-info.env.example personal-info.env
# edit personal-info.env with real values

# Every render
uv run load-personal-info   # produces cv.yaml from templates/cv.yaml + personal-info.env
uv run rendercv render cv.yaml
```

Output lands in `rendercv_output/`.

## PII / placeholder convention

Personal details (name, email, phone, location, photo path, GitHub/LinkedIn usernames) are stored only in
`personal-info.env` (gitignored). The template at `templates/cv.yaml` and the source file
`data/personal_details.md` use `{{CV_NAME}}`, `{{CV_EMAIL}}`, etc. as placeholders.

**Never replace placeholder tokens with real values in any committed file.**
`uv run load-personal-info` performs the substitution at render time.

Available placeholders — must match keys in `personal-info.env`:

| Placeholder            | Description                  |
|------------------------|------------------------------|
| `{{CV_NAME}}`          | Full name                    |
| `{{CV_HEADLINE}}`      | Job title / headline         |
| `{{CV_LOCATION}}`      | City, Country                |
| `{{CV_EMAIL}}`         | Email address                |
| `{{CV_PHONE}}`         | Phone number (E.164 format)  |
| `{{CV_PHOTO}}`         | Relative path to photo       |
| `{{CV_GITHUB_USERNAME}}` | GitHub username            |
| `{{CV_LINKEDIN_USERNAME}}` | LinkedIn username        |

## Updating CV content

Use the prompt at `.claude/prompts/update_cv_spec.prompt.md`. It walks through:

1. Load the RenderCV skill from `.claude/skills/rendercv/SKILL.md`
2. Read `data/experience_log.md`, `data/profile_summary.md`, `data/personal_details.md`
3. Read the current `templates/cv.yaml`
4. Apply updates (work_experience, summary, skills) — do not touch education, design, locale, settings, or
   placeholder tokens
5. Run `uv run load-personal-info` then `uv run rendercv render cv.yaml`; CV must stay within 2 pages

## Constraints

- **2-page limit** — reduce older role content before cutting recent roles
- **No unicode symbols** in CV sections (no emojis, arrows, icons)
- **No bold/italic** within highlights
- **Skills** must be sourced only from "Tech exposure" sections of the experience log, aggregated under:
  `Languages & Runtimes`, `Frameworks and Tools`, `Cloud Technologies`
- Do not modify `design`, `locale`, or `settings` sections in `templates/cv.yaml`
- Do not modify the `education` section without explicit instruction

## Dependencies

Managed with [uv](https://docs.astral.sh/uv/). Python ≥ 3.13 required.

```bash
uv sync          # install deps
uv run rendercv  # run rendercv via uv
```
