"""Fail if a Markdown file links to a local file that does not exist."""
import re
import sys
from pathlib import Path

root = Path(__file__).parent
broken = []
for page in root.rglob("*.md"):
    for link in re.findall(r"\]\(([^)#\s]+)", page.read_text(encoding="utf-8")):
        if "://" not in link and not link.startswith("mailto:"):
            if not (page.parent / link).exists():
                broken.append(f"{page.relative_to(root)}: {link}")

print("\n".join(broken) or "All local links work.")
sys.exit(bool(broken))
