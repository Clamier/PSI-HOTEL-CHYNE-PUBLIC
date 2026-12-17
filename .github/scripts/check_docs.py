"""Check repository Markdown links and issue metadata without network requests."""
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

root = Path.cwd()
errors = []
for path in [*root.glob("*.md"), *root.glob("docs/**/*.md"), *root.glob(".github/**/*.md")]:
    body = path.read_text()
    for href in re.findall(r"\]\(([^()\s]+)\)", body):
        link = urlsplit(href)
        if link.scheme or link.netloc:
            continue
        target = (path.parent / unquote(link.path)).resolve() if link.path else path
        if not target.is_relative_to(root) or not target.exists():
            errors.append(f"{path.name}: missing {href}")
        elif link.fragment and target.suffix == ".md":
            headings = re.findall(r"^#{1,6}\s+(.+)$", target.read_text(), re.M)
            anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
            if unquote(link.fragment) not in anchors:
                errors.append(f"{path.name}: missing heading {href}")

templates = Path(".github/ISSUE_TEMPLATE")
if not Path(".github/PULL_REQUEST_TEMPLATE.md").read_text().strip():
    errors.append("Empty pull request template")
for path in templates.glob("*.md"):
    parts = path.read_text().split("---\n", 2)
    if len(parts) != 3 or parts[0] or not parts[2].strip():
        errors.append(f"{path}: missing front matter or body")
        continue
    for key in ("name", "about"):
        if not re.search(rf"^{key}:[ \t]+\S", parts[1], re.M):
            errors.append(f"{path}: missing {key}")
if errors:
    sys.exit("\n".join(errors))
