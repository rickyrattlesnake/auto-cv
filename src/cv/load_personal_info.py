#!/usr/bin/env python3
"""
Resolves {{PLACEHOLDER}} tokens in templates/cv.yaml using values from personal-info.env,
writing the result to cv.yaml in the repo root (gitignored).

Usage:
    uv run load-personal-info [--env personal-info.env] [--out cv.yaml]
"""

import argparse
import re
import sys
from pathlib import Path

from dotenv import dotenv_values


def main() -> None:
    repo_root = Path(__file__).parent.parent.parent

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--env", default=str(repo_root / "personal-info.env"), help="Path to .env file")
    parser.add_argument("--out", default=str(repo_root / "cv.yaml"), help="Output YAML path")
    args = parser.parse_args()

    env_path = Path(args.env)
    template_path = repo_root / "templates" / "cv.yaml"
    out_path = Path(args.out)

    if not env_path.exists():
        sys.exit(f"Error: env file not found: {env_path}\nCopy personal-info.env.example to personal-info.env and fill in your details.")

    env = dotenv_values(env_path)
    template = template_path.read_text()

    missing: list[str] = []

    def replace(match: re.Match) -> str:
        key = match.group(1)
        if key not in env:
            missing.append(key)
            return match.group(0)
        return env[key]

    output = re.sub(r"\{\{(\w+)\}\}", replace, template)

    if missing:
        sys.exit(f"Error: missing env vars for placeholders: {', '.join(missing)}")

    out_path.write_text(output)
    print(f"Written: {out_path}")


if __name__ == "__main__":
    main()
