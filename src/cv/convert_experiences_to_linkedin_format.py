#!/usr/bin/env python3
"""
Converts data/experience_log.md into a plain-text file formatted for pasting
into LinkedIn's Add Experience description field.

Each role is rendered with Unicode Mathematical Bold section labels (so they
appear bold when pasted into LinkedIn's rich-text editor) and • bullet points.

Usage:
    uv run linkedin-convert [--input data/experience_log.md] [--out linkedin_experience.txt]
"""

import argparse
import sys
from dataclasses import dataclass, field
from pathlib import Path

from mistletoe import Document
from mistletoe.block_token import Heading, List, ThematicBreak
from mistletoe.span_token import LineBreak, RawText


# ---------------------------------------------------------------------------
# Unicode bold helper
# ---------------------------------------------------------------------------

_BOLD_TABLE = str.maketrans(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
    "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳",
)


def bold(text: str) -> str:
    """Return text with ASCII letters replaced by Unicode Mathematical Bold equivalents."""
    return text.translate(_BOLD_TABLE)


# ---------------------------------------------------------------------------
# Data model
# ---------------------------------------------------------------------------

@dataclass
class Role:
    """Represents a single work experience entry parsed from the experience log."""

    title: str
    company: str
    dates: str
    summary: str = ""
    experiences: list[str] = field(default_factory=list)
    awards: list[str] = field(default_factory=list)
    tech: list[str] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Parser
# ---------------------------------------------------------------------------

_ROLE_HEADER_PARTS = " — "
_SECTION_DISPATCH = {"Summary", "Experiences", "Awards", "Tech Exposure"}


def _text_of(node) -> str:
    """Recursively extract plain text content from a mistletoe span node tree.

    LineBreak tokens (inserted by mistletoe for source-level line wrapping) are
    emitted as a space so that wrapped lines rejoin correctly.
    """
    if isinstance(node, RawText):
        return node.content
    if isinstance(node, LineBreak):
        return " "
    return "".join(_text_of(child) for child in (node.children or []))


def _normalise(text: str) -> str:
    """Collapse internal whitespace (including newlines from source line wrapping)."""
    return " ".join(text.split())


def _list_items(node: List) -> list[str]:
    """Extract the text of each item in a mistletoe List node."""
    items = []
    for item in node.children:
        # Each ListItem's children are block tokens; join and normalise whitespace.
        items.append(_normalise(" ".join(_text_of(child) for child in item.children)))
    return items


def _parse_role_header(heading_text: str) -> tuple[str, str, str] | None:
    """Split 'Title — Company (Dates)' into (title, company, dates), or None if no match."""
    if _ROLE_HEADER_PARTS not in heading_text:
        return None
    title, rest = heading_text.split(_ROLE_HEADER_PARTS, 1)
    if not (rest.endswith(")") and "(" in rest):
        return None
    company, _, dates = rest.rpartition(" (")
    return title.strip(), company.strip(), dates.rstrip(")")


def parse_experience_log(text: str) -> list[Role]:
    """Parse experience_log.md into a list of Role objects using mistletoe's AST.

    The document is a flat sequence of block tokens. H2 headings open a new role;
    ThematicBreak (---) closes one. H3 headings name subsections (Summary,
    Experiences, Awards, Tech Exposure) and are followed by their content tokens.
    """
    doc = Document(text)
    roles: list[Role] = []
    current: Role | None = None
    section: str | None = None  # active H3 subsection name

    for node in doc.children:
        if isinstance(node, Heading) and node.level == 2:
            if current is not None:
                roles.append(current)
            parsed = _parse_role_header(_text_of(node))
            current = Role(*parsed) if parsed else None
            section = None

        elif isinstance(node, ThematicBreak):
            if current is not None:
                roles.append(current)
                current = None
            section = None

        elif isinstance(node, Heading) and node.level == 3:
            label = _text_of(node)
            section = label if label in _SECTION_DISPATCH else None

        elif current is not None and isinstance(node, List):
            if section == "Experiences":
                current.experiences = _list_items(node)
            elif section == "Awards":
                current.awards = _list_items(node)
            elif section == "Tech Exposure":
                current.tech = _list_items(node)

        elif current is not None and section == "Summary":
            # Summary is a Paragraph (or multiple); accumulate and normalise whitespace.
            text_chunk = _normalise(_text_of(node))
            if text_chunk:
                current.summary = (current.summary + " " + text_chunk).strip()

    # Flush the final role if the file has no trailing ---
    if current is not None:
        roles.append(current)

    return roles


# ---------------------------------------------------------------------------
# Formatter
# ---------------------------------------------------------------------------

def format_description(role: Role) -> str:
    """Render the description-only content of a role (no title, company, or dates).

    This is what gets pasted into LinkedIn's description field and is used for
    character-limit validation against LinkedIn's 2,000-character cap.
    """
    parts: list[str] = []

    if role.summary:
        parts.append(f"{bold('Summary')}: {role.summary}")

    if role.experiences:
        bullets = "\n".join(f" \u2022 {exp}" for exp in role.experiences)
        parts.append(f"{bold('Experiences')}:\n{bullets}")

    if role.awards:
        bullets = "\n".join(f" \u2022 {award}" for award in role.awards)
        parts.append(f"{bold('Awards')}:\n{bullets}")

    if role.tech:
        parts.append(f"{bold('Tech Exposure')}: {', '.join(role.tech)}")

    return "\n\n".join(parts)


def format_role(role: Role) -> str:
    """Render a single Role as a LinkedIn-ready plain-text block.

    Section labels are rendered in Unicode Mathematical Bold so they appear
    visually bold when pasted into LinkedIn's rich-text editor.
    """
    parts: list[str] = []

    parts.append(f"=== {role.title} — {role.company} ({role.dates}) ===")

    if role.summary:
        parts.append(f"\n{bold('Summary')}: {role.summary}")

    if role.experiences:
        bullets = "\n".join(f" \u2022 {exp}" for exp in role.experiences)
        parts.append(f"\n{bold('Experiences')}:\n{bullets}")

    if role.awards:
        bullets = "\n".join(f" \u2022 {award}" for award in role.awards)
        parts.append(f"\n{bold('Awards')}:\n{bullets}")

    if role.tech:
        parts.append(f"\n{bold('Tech Exposure')}: {', '.join(role.tech)}")

    return "\n".join(parts)


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    """Parse experience_log.md and write a LinkedIn-formatted plain-text file."""
    repo_root = Path(__file__).parent.parent.parent

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input",
        default=str(repo_root / "data" / "experience_log.md"),
        help="Path to experience_log.md (default: data/experience_log.md)",
    )
    parser.add_argument(
        "--out",
        default=str(repo_root / "build" / "linkedin_experience.txt"),
        help="Output file path (default: linkedin_experience.txt)",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    out_path = Path(args.out)

    if not input_path.exists():
        sys.exit(f"Error: input file not found: {input_path}")

    roles = parse_experience_log(input_path.read_text(encoding="utf-8"))

    if not roles:
        sys.exit("Error: no roles found in the experience log.")

    linkedin_limit = 2000
    warnings: list[str] = []
    blocks: list[str] = []

    for role in roles:
        block = format_role(role)
        # Measure only the pasted content: summary, experiences, awards, tech exposure.
        # Title, company, and dates are entered in separate LinkedIn form fields.
        char_count = len(format_description(role))
        if char_count > linkedin_limit:
            warnings.append(
                f"WARNING: '{role.title} — {role.company}' description is {char_count} chars "
                f"({char_count - linkedin_limit} over the {linkedin_limit}-char LinkedIn limit)"
            )
        blocks.append(block)

    output = "\n\n".join(blocks)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(output + "\n", encoding="utf-8")
    print(f"Written {len(roles)} roles to: {out_path}")

    if warnings:
        print()
        for w in warnings:
            print(w)


if __name__ == "__main__":
    main()
