#!/usr/bin/env python3
"""Compare the names, values and tables of the pages with the source files.

Reads pyproject.toml and the plugin module as text and as an AST. Imports no
package code and downloads nothing.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE = "ovos_lang_detector_fasttext_plugin"
PAGES = ["README.md", "AGENTS.md", "docs/index.md", "docs/model.md", "docs/python.md"]
WORDS = {"three": 3, "four": 4, "five": 5, "six": 6, "ten": 10}

errors = []
compared = 0


def compare(what, found, expected):
    global compared
    compared += 1
    if found != expected:
        errors.append(f"{what}: page has {found!r}, source has {expected!r}")


def rows(page, header):
    """First-column value and second-column value of the table with this header."""
    lines = iter(pages[page].splitlines())
    for line in lines:
        if line.startswith(f"| {header} |"):
            break
    else:
        errors.append(f"{page}: no table with the header {header}")
        return []
    next(lines)
    out = []
    for line in lines:
        if not line.startswith("|"):
            break
        cells = [c.strip() for c in line.strip("|").split("|")]
        out.append((cells[0].strip("`"), cells[1].strip("`")))
    return out


pages = {p: (ROOT / p).read_text(encoding="utf-8") for p in PAGES}
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
source = (ROOT / MODULE / "__init__.py").read_text(encoding="utf-8")
tree = ast.parse(source)

(group, entries), = project["entry-points"].items()
(plugin, target), = entries.items()
cls = next(n for n in tree.body if isinstance(n, ast.ClassDef))
compare("entry point target", f"{MODULE}:{cls.name}", target)

calls = {n.func.attr if isinstance(n.func, ast.Attribute) else getattr(n.func, "id", ""): n
         for n in ast.walk(cls) if isinstance(n, ast.Call)}
download = {k.arg: k.value.value for k in calls["hf_hub_download"].keywords}
top_k = next(k.value.value for k in calls["predict"].keywords if k.arg == "k")

members = {}
for node in cls.body:
    if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
        if node.decorator_list:
            members[node.name] = node.name
        else:
            args = ", ".join(a.arg for a in node.args.args[1:])
            members[f"{node.name}({args})"] = node.name

compare("members table", [m for m, _ in rows("docs/python.md", "Member")], list(members))
compare("model table", rows("docs/model.md", "Item"),
        [("Hugging Face repository", download["repo_id"]), ("File", download["filename"])])
compare("configuration table keys", [k for k, _ in rows("README.md", "Key")],
        ["language.detection_module"])
compare("source reads a config key", "self.config" in source, False)

returns_empty = any(isinstance(n, ast.Return) and ast.unparse(n.value) == "set()"
                    for f in cls.body if isinstance(f, ast.FunctionDef)
                    and f.name == "available_languages" for n in ast.walk(f))
compare("available_languages is an empty set", returns_empty, True)

for name, text in pages.items():
    for found in re.findall(r'"detection_module":\s*"([^"]+)"', text):
        compare(f"{name} detection_module", found, plugin)
    for found in re.findall(rf"from {MODULE} import (\w+)", text):
        compare(f"{name} import", found, cls.name)
    for found in re.findall(r"at most (\w+)", text):
        compare(f"{name} number of results", WORDS.get(found, found), top_k)
    for found in re.findall(r"`(opm\.[\w.]+)`", text):
        compare(f"{name} entry point group", found, group)
    for found in re.findall(r"`(facebook/[\w.-]+)`", text):
        compare(f"{name} model repository", found, download["repo_id"])

sample = re.findall(r'detect\("([^"]+)"\)', source)[0]
for name, text in pages.items():
    for found in re.findall(r'\.detect(?:_probs)?\("([^"]+)"\)', text):
        compare(f"{name} example text", found, sample)

print(f"compared {compared} values in {len(PAGES)} pages, {len(errors)} differences")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
