---
description: "Update templates/cv.yaml CV from the work experience log. Use when: refreshing CV content, adding new roles or achievements, syncing experience log to CV."
agent: "agent"
argument-hint: "Optional: specific section, role, or type of update (e.g. 'TrendAI highlights', 'summary', 'all')"
---

Update the CV template at [templates/cv.yaml](../../templates/cv.yaml) by reviewing source data files in
[data](../../data).

## Step 1 — Load the RenderCV Skill

Read the skill at [skills/rendercv/SKILL.md](../skills/rendercv/SKILL.md) to understand valid rendercv YAML syntax,
supported entry types, field names, and formatting rules before making any edits.

## Step 2 — Review Source Material

Read both files in full:

- [data/experience_log.md](../../data/experience_log.md) — source of truth for experiences, achievements, and tech
  exposure
- [data/profile_summary.md](../../data/profile_summary.md) — source of truth for the professional summary
- [data/personal_details.md](../../data/personal_details.md) — source of truth for personal details and contact
  information (contains `{{PLACEHOLDER}}` tokens — do not replace them)
- [data/education_log.md](../../data/education_log.md) — source of truth for education history

## Step 3 — Review the Current CV Template

Read [templates/cv.yaml](../../templates/cv.yaml) to understand what's already present, identify outdated content,
and avoid removing anything not referenced by the update.

Note: the `cv` header fields (`name`, `email`, `phone`, etc.) use `{{PLACEHOLDER}}` tokens sourced from
`personal-info.env`. Do not replace these tokens with real values.

## Step 4 — Apply Updates

Edit `templates/cv.yaml` to reflect the updated source data. Follow these rules:

- Use valid rendercv YAML syntax as defined by the skill
- The `education` section should reflect [data/education_log.md](../../data/education_log.md). Only update it
  if the education log has changed.
- Do not change the `design`, `locale`, or `settings` sections
- Do not modify or replace any `{{PLACEHOLDER}}` tokens in the cv header fields
- You are allowed to completely change the `work_experience` section, but each experience must reference the experience
  log and follow the rules below:
  - Each experience should include a summary and impact-oriented highlights that reference the experience log. The
    summary and highlights can be rephrased to be more concise and impactful, but do not add experiences not present in
    the log. Do not over emphasise achievements, or assume more responsibility than is supported by the experience log,
    try to stick to the same phrasing.
  - Include references to tech and example only if necessary. They can be reduced to save space
  - Do not bold or italicise text within the highlights section
  - Do not use unicode symbols (e.g. emojis, icons, →) in any of the sections. The CV should be fluent in plain text and
    human readable.
  - Experiences in the experience log are in order of importance, this should be reflected in the CV.
- The `skills` section of the CV should be sourced from the "Tech exposure" sections of the experience log and
  aggregated into the following labels (Languages & Runtimes, Frameworks and Tools, Cloud Technologies) remove
  duplicates and only include items that are referenced in the experience log.
- The more recent work experiences are more relevant and should be more detailed than older ones. If space is needed,
  reduce content from older roles before removing content from recent roles. Experiences for each section of the
  experience log are in order of importance, you can take this into account when deciding what to remove if space is
  needed.

## Step 5 — Confirm Changes

After editing, briefly summarise what was changed and why — one line per section updated. Run
`scripts/load_personal_info.py` to produce `cv.yaml` from the template, then run the rendercv command to
create the PDF and review structure and size limits.

The CV should not exceed 2 pages in length, revisit step 4 if it does.
