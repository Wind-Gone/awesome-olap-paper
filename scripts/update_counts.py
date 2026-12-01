import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parents[1]

CONFIGS = [
    {
        "path": BASE / "README.md",
        "categories": [
            "Architecture Design",
            "Query",
            "Storage",
            "Database Kernel",
            "Testing",
            "Benchmarking",
            "Data Management",
        ],
    },
    {
        "path": BASE / "Ai4DB-Paper/README.md",
        "categories": [
            "Learning-based Query Optimization",
            "Semantic Query Optimization",
            "Learned Storage and Index",
            "Tuning and Configuration",
            "Database System Safety",
            "LLM Infrastructure",
        ],
    },
]


def hinfo(line):
    m = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
    return (len(m.group(1)), m.group(2)) if m else None


def is_paper(line):
    m = re.match(r"^\s*(?:\d+\.|-)\s+\[(.+?)\]\((.*?)\)", line)
    return bool(m and not m.group(2).startswith("#") and m.group(1).strip())


def section_end(lines, idx):
    level = hinfo(lines[idx])[0]
    j = idx + 1
    while j < len(lines):
        info = hinfo(lines[j])
        if info and info[0] <= level:
            return j
        j += 1
    return len(lines)


def count_category(lines, title):
    for i, line in enumerate(lines):
        if hinfo(line) == (2, title):
            return sum(1 for x in lines[i + 1:section_end(lines, i)] if is_paper(x))
    raise ValueError("category not found: " + title)


def anchor(text):
    a = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text).lower()
    a = re.sub(r"[^\w\s-]", "", a)
    return re.sub(r"\s+", "-", a.strip())


def update_quick_links(lines, categories):
    start = next(i for i, l in enumerate(lines) if l.strip() == "<summary><b>Quick Links</b></summary>")
    end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == "</details>")
    rows = ["", "| Section | Papers |", "| --- | ---: |"]
    for title in categories:
        rows.append(f"| [{title}](#{anchor(title)}) | {count_category(lines, title)} |")
    rows.append("")
    lines[start + 1:end] = rows


def update(path, categories):
    lines = path.read_text().splitlines()
    total = sum(1 for line in lines if is_paper(line))

    for i, line in enumerate(lines):
        if "readme-typing-svg" in line:
            lines[i] = re.sub(r";\d+\+papers\+indexed", f";{total}+papers+indexed", line)
        if "img.shields.io/badge/papers-" in line:
            lines[i] = re.sub(r"papers-\d+-blue", f"papers-{total}-blue", lines[i])
        if "img.shields.io/badge/categories-" in line:
            lines[i] = re.sub(r"categories-\d+-purple", f"categories-{len(categories)}-purple", lines[i])

    update_quick_links(lines, categories)
    new_text = "\n".join(lines) + "\n"
    if path.read_text() != new_text:
        path.write_text(new_text)
    print(f"{path.relative_to(BASE)}: {total} papers, {len(categories)} categories")


if __name__ == "__main__":
    for config in CONFIGS:
        if config["path"].exists():
            update(config["path"], config["categories"])
