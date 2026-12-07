#!/usr/bin/env python3
"""Validate OpenShelf resource Markdown.

The script uses the Python standard library only. It checks structure:
required fields, URL shape, headings, duplicate names and websites, and
relative links. It does not request websites. A site that blocks automated
clients is not evidence that a contribution is wrong.

Human review is still required before a tool is accepted.
"""

from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
COLLECTIONS = ROOT / "collections"

# Path relative to the repository root -> category string that entries must use.
EXPECTED_CATEGORY = {
    "collections/developer-tools/code-editors.md": "Code Editors and IDEs",
    "collections/developer-tools/api-development.md": "API Development and Testing",
    "collections/developer-tools/database-tools.md": "Database Management Tools",
    "collections/developer-tools/git-version-control.md": "Git and Version Control",
    "collections/developer-tools/terminals-shell.md": "Terminals and Shells",
    "collections/developer-tools/testing-debugging.md": "Testing and Debugging",
    "collections/developer-tools/devops-infrastructure.md": "DevOps and Infrastructure",
    "collections/developer-tools/developer-utilities.md": "Developer Utilities",
    "collections/ai-and-agents/model-api-providers.md": "Model and API Providers",
    "collections/ai-and-agents/local-models-and-runtimes.md": "Local Models and Runtimes",
    "collections/ai-and-agents/chat-apps-and-interfaces.md": "Chat Apps and Interfaces",
    "collections/ai-and-agents/agent-builders.md": "Agent Builders",
    "collections/ai-and-agents/retrieval-and-knowledge.md": "Retrieval and Knowledge",
    "collections/ai-and-agents/tool-use-and-gateways.md": "Tool Use and Gateways",
    "collections/ai-and-agents/evaluation-and-safety.md": "Evaluation and Safety",
    "collections/ai-and-agents/debugging-and-tracing.md": "Debugging and Tracing",
}

REQUIRED_FIELDS = (
    "Official Website",
    "Category",
    "Type",
    "Pricing",
    "License",
    "Platforms",
    "Documentation",
)

REQUIRED_SECTIONS = ("Description", "Key Features", "Best For", "Last Verified")

FIELD_RE = re.compile(r"^- ([A-Za-z][A-Za-z ]*):(?: (.*))?$")
HEADING_RE = re.compile(r"^## (.+?)\s*$")
SECTION_RE = re.compile(r"^### (.+?)\s*$")
DATE_RE = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")
LINK_RE = re.compile(r"\]\(([^)]+)\)")
VAGUE_LICENSE_RE = re.compile(
    r"(?i)^(open[- ]?source|yes|no|free|free software|n/?a|unknown|tbd|todo|none)\.?$"
)
PRICING_RE = re.compile(r"^(Free|Freemium|Paid)(\s.*)?$")


@dataclass
class Issue:
    severity: str
    path: Path
    line: int
    message: str

    def format(self) -> str:
        location = self.path.as_posix()
        try:
            location = self.path.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            pass
        return f"{location}:{self.line}: {self.severity}: {self.message}"


def _rel(path: Path) -> str:
    return path.resolve().relative_to(ROOT).as_posix()


def validate_url(value: str) -> str | None:
    """Return an error message when the URL shape is unusable."""
    raw = value.strip()
    if not raw:
        return "URL is empty"
    parsed = urlparse(raw)
    if parsed.scheme not in {"http", "https"}:
        return "URL must start with http:// or https://"
    if not parsed.netloc or " " in parsed.netloc:
        return "URL is missing a host name"
    host = parsed.netloc.lower().split("@")[-1]
    if host.startswith("www."):
        host = host[4:]
    if ":" in host:
        host = host.rsplit(":", 1)[0]
    if host in {"example.com", "example.org", "example.net", "localhost"}:
        return f"replace the placeholder host {host}"
    return None


def normalize_url(value: str) -> str:
    parsed = urlparse(value.strip())
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = parsed.path.rstrip("/")
    return f"{parsed.scheme.lower()}://{host}{path}"


def normalize_name(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip().casefold()


def validate_resource(path: Path, title: str, title_line: int, body: list[tuple[int, str]], expected_category: str) -> list[Issue]:
    issues: list[Issue] = []
    if not title.strip():
        issues.append(Issue("error", path, title_line, "resource heading is empty"))
        return issues
    if normalize_name(title) == "tool name":
        issues.append(Issue("error", path, title_line, "replace the template heading 'Tool Name'"))

    fields: dict[str, tuple[int, str]] = {}
    sections: dict[str, tuple[int, list[tuple[int, str]]]] = {}
    current_section: str | None = None
    seen_section = False
    field_order: list[str] = []

    for line_no, text in body:
        section_match = SECTION_RE.match(text)
        if section_match:
            seen_section = True
            current_section = section_match.group(1).strip()
            sections[current_section] = (line_no, [])
            continue
        if not seen_section:
            field_match = FIELD_RE.match(text)
            if field_match and field_match.group(1) in REQUIRED_FIELDS:
                name = field_match.group(1)
                value = (field_match.group(2) or "").strip()
                if name in fields:
                    issues.append(Issue("error", path, line_no, f"duplicate field '{name}'"))
                else:
                    fields[name] = (line_no, value)
                    field_order.append(name)
                continue
        if current_section and current_section in sections:
            sections[current_section][1].append((line_no, text))

    for name in REQUIRED_FIELDS:
        if name not in fields:
            issues.append(Issue("error", path, title_line, f"missing field '{name}'"))
        elif not fields[name][1]:
            issues.append(Issue("error", path, fields[name][0], f"field '{name}' is empty"))

    expected_order = [name for name in REQUIRED_FIELDS if name in field_order]
    if field_order and field_order != expected_order:
        issues.append(
            Issue(
                "warning",
                path,
                title_line,
                "fields are not in the template order: " + ", ".join(REQUIRED_FIELDS),
            )
        )

    if "Official Website" in fields and fields["Official Website"][1]:
        problem = validate_url(fields["Official Website"][1])
        if problem:
            issues.append(Issue("error", path, fields["Official Website"][0], f"Official Website: {problem}"))
    if "Documentation" in fields and fields["Documentation"][1]:
        problem = validate_url(fields["Documentation"][1])
        if problem:
            issues.append(Issue("error", path, fields["Documentation"][0], f"Documentation: {problem}"))

    if "Category" in fields and fields["Category"][1] and fields["Category"][1] != expected_category:
        issues.append(
            Issue(
                "error",
                path,
                fields["Category"][0],
                f"category is '{fields['Category'][1]}', expected '{expected_category}'",
            )
        )

    if "Pricing" in fields and fields["Pricing"][1] and not PRICING_RE.match(fields["Pricing"][1]):
        issues.append(
            Issue(
                "error",
                path,
                fields["Pricing"][0],
                "pricing must start with Free, Freemium, or Paid",
            )
        )

    if "License" in fields and fields["License"][1] and VAGUE_LICENSE_RE.match(fields["License"][1]):
        issues.append(
            Issue(
                "error",
                path,
                fields["License"][0],
                "name the license, or use Proprietary or Not applicable",
            )
        )

    for section in REQUIRED_SECTIONS:
        if section not in sections:
            issues.append(Issue("error", path, title_line, f"missing section '### {section}'"))

    description = sections.get("Description")
    if description:
        text = " ".join(line.strip() for _, line in description[1] if line.strip())
        if len(text) < 80:
            issues.append(Issue("error", path, description[0], "description needs at least a short paragraph (80 characters)"))

    features = sections.get("Key Features")
    if features:
        items = [line for _, line in features[1] if line.startswith("- ")]
        if len(items) < 2:
            issues.append(Issue("error", path, features[0], "key features need at least two bullet points"))

    best_for = sections.get("Best For")
    if best_for:
        text = " ".join(line.strip() for _, line in best_for[1] if line.strip())
        if len(text) < 40:
            issues.append(Issue("error", path, best_for[0], "Best For needs a sentence about who benefits"))

    verified = sections.get("Last Verified")
    if verified:
        blob = "\n".join(line for _, line in verified[1])
        match = DATE_RE.search(blob)
        if not match:
            issues.append(Issue("error", path, verified[0], "Last Verified needs a YYYY-MM-DD date"))
        else:
            try:
                verified_on = date.fromisoformat(match.group(1))
            except ValueError:
                issues.append(Issue("error", path, verified[0], f"invalid date {match.group(1)}"))
            else:
                if verified_on > date.today() + timedelta(days=2):
                    issues.append(Issue("error", path, verified[0], "verification date is in the future"))
                elif verified_on < date.today() - timedelta(days=550):
                    issues.append(Issue("warning", path, verified[0], "verification date is older than 18 months"))

    return issues


def parse_resources(path: Path, text: str) -> tuple[list[Issue], list[dict[str, str]]]:
    expected = EXPECTED_CATEGORY[_rel(path)]
    lines = text.splitlines()
    issues: list[Issue] = []
    resources: list[dict[str, str]] = []
    current_title: str | None = None
    current_line = 0
    current_body: list[tuple[int, str]] = []

    def flush() -> None:
        nonlocal current_title, current_body
        if current_title is None:
            return
        issues.extend(validate_resource(path, current_title, current_line, current_body, expected))
        website = ""
        for line_no, line in current_body:
            match = FIELD_RE.match(line)
            if match and match.group(1) == "Official Website":
                website = (match.group(2) or "").strip()
                break
        resources.append({"title": current_title, "line": str(current_line), "website": website, "path": _rel(path)})
        current_title = None
        current_body = []

    for index, line in enumerate(lines, start=1):
        heading = HEADING_RE.match(line)
        if heading:
            flush()
            current_title = heading.group(1).strip()
            current_line = index
            current_body = []
            continue
        if current_title is not None:
            current_body.append((index, line))
    flush()

    if not resources:
        issues.append(Issue("error", path, 1, "category file has no resource entries"))
    return issues, resources


def check_duplicates(resources: list[dict[str, str]]) -> list[Issue]:
    issues: list[Issue] = []
    by_name: dict[str, dict[str, str]] = {}
    by_url: dict[str, dict[str, str]] = {}
    for resource in resources:
        path = ROOT / resource["path"]
        line = int(resource["line"])
        key = normalize_name(resource["title"])
        if key in by_name:
            previous = by_name[key]
            issues.append(
                Issue(
                    "error",
                    path,
                    line,
                    f"duplicate resource name '{resource['title']}' (also in {previous['path']}:{previous['line']})",
                )
            )
        else:
            by_name[key] = resource
        website = resource["website"]
        if website and validate_url(website) is None:
            url_key = normalize_url(website)
            if url_key in by_url:
                previous = by_url[url_key]
                issues.append(
                    Issue(
                        "error",
                        path,
                        line,
                        f"duplicate official website (also used by {previous['title']} in {previous['path']})",
                    )
                )
            else:
                by_url[url_key] = resource
    return issues


def check_internal_links(path: Path, text: str) -> list[Issue]:
    issues: list[Issue] = []
    for index, line in enumerate(text.splitlines(), start=1):
        for raw in LINK_RE.findall(line):
            target = raw.strip()
            if target.startswith("<") and target.endswith(">"):
                target = target[1:-1].strip()
            target = target.split()[0] if target else target
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            file_part, _, _anchor = target.partition("#")
            if not file_part:
                continue
            if file_part.startswith("/"):
                resolved = (ROOT / file_part.lstrip("/")).resolve()
            else:
                resolved = (path.parent / file_part).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                issues.append(Issue("error", path, index, f"link escapes the repository: {target}"))
                continue
            if not resolved.exists():
                issues.append(Issue("error", path, index, f"broken relative link: {target}"))
    return issues


def iter_markdown(folder: Path) -> list[Path]:
    return sorted(path for path in folder.rglob("*.md") if path.is_file())


def collect_issues() -> tuple[list[Issue], int]:
    issues: list[Issue] = []
    resources: list[dict[str, str]] = []
    seen_category_files: set[str] = set()

    if not COLLECTIONS.exists():
        issues.append(Issue("error", COLLECTIONS, 1, "collections directory is missing"))
        return issues, 0

    for path in iter_markdown(COLLECTIONS):
        relative = _rel(path)
        text = path.read_text(encoding="utf-8")
        issues.extend(check_internal_links(path, text))
        if path.name == "README.md":
            continue
        if relative not in EXPECTED_CATEGORY:
            issues.append(Issue("error", path, 1, "category file is not registered in scripts/validate_resources.py"))
            continue
        seen_category_files.add(relative)
        file_issues, found = parse_resources(path, text)
        issues.extend(file_issues)
        resources.extend(found)

    missing = sorted(set(EXPECTED_CATEGORY) - seen_category_files)
    for relative in missing:
        issues.append(Issue("error", ROOT / relative, 1, "registered category file is missing"))

    readme_text: dict[Path, str] = {}
    for relative in EXPECTED_CATEGORY:
        readme = ROOT / Path(relative).parent / "README.md"
        if not readme.exists():
            continue
        if readme not in readme_text:
            readme_text[readme] = readme.read_text(encoding="utf-8")
        if Path(relative).name not in readme_text[readme]:
            issues.append(Issue("error", readme, 1, f"collection index does not link to {Path(relative).name}"))

    issues.extend(check_duplicates(resources))

    for path in iter_markdown(ROOT):
        if path == COLLECTIONS or COLLECTIONS in path.parents:
            continue
        issues.extend(check_internal_links(path, path.read_text(encoding="utf-8")))

    return issues, len(resources)


def main() -> int:
    issues, resource_count = collect_issues()
    errors = [issue for issue in issues if issue.severity == "error"]
    warnings = [issue for issue in issues if issue.severity == "warning"]
    for issue in errors + warnings:
        print(issue.format())
    print()
    print(f"Validated {resource_count} resources.")
    print(f"Errors: {len(errors)}")
    print(f"Warnings: {len(warnings)}")
    if warnings and not errors:
        print("Warnings do not fail the check. Maintainers still read them.")
    if errors:
        print("Validation failed. Formatting problems are listed above.")
        print("This check does not approve resources. A maintainer still reviews the content.")
        return 1
    print("Structure check passed. A maintainer still reviews every resource before it is accepted.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
