"""Read-only checks for this template's literal LaTeX commands. Run after latexmk."""
import re
from collections import Counter
from pathlib import Path

errors = []
inputs = Counter()
labels = Counter()
refs = set()
citations = set()
sources = set()


def read(path):
    if not path.is_file():
        errors.append(f"Missing {path}")
        return ""
    return path.read_text(encoding="utf8", errors="replace")


def expand(path, parents=()):
    if path in parents:
        errors.append(f"Circular input at {path}")
        return ""
    sources.add(path)
    text = re.sub(r"(?<!\\)%.*", "", read(path))
    labels.update(re.findall(r"\\label\{([^}]+)\}", text))
    refs.update(re.findall(r"\\(?:eq|page)?ref\{([^}]+)\}", text))
    for keys in re.findall(r"\\cite(?:t|p|s|author|year)?(?:appendix)?(?:\[[^]]*\])*\{([^}]+)\}", text):
        if "#" in keys or "{" in keys:
            continue  # Ignore macro definitions and dynamic keys.
        citations.update(key.strip() for key in keys.split(","))
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if re.search(r"\\(?:sub){0,2}section(?:\[.*?\])?\{", line):
            prefix = "app" if "appendix" in path.parts else "sec"
            following = lines[i+1:i+4]
            if (len(following) < 3 or not re.fullmatch(
                    rf"\s*\\label\{{{prefix}:[^}}]+\}}\s*", following[0])
                    or following[1] or not following[2].strip()
                    or r"\label{" in line or following[2].lstrip().startswith(r"\label{")):
                errors.append(f"{path}:{i+1} expected heading, {prefix}: label, blank line, content")

    def include(match):
        name = match[1]
        child = Path(name if name.endswith(".tex") else name + ".tex")
        inputs[child] += 1
        body = expand(child, parents + (path,))
        if child.parts[0] in ("figures", "tables"):
            return match[0]
        return body

    return re.sub(r"\\(?:input|include)\{([^}]+)\}", include, text)


body = expand(Path("main.tex"))
aux = read(Path("main.aux"))
cited = set(re.findall(r"\\bibcite\{([^}]+)\}", aux + read(Path("appendix.aux"))))
for key in sorted(citations - cited):
    errors.append(f"Missing compiled citation {key}")
numbers = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux))
for label, count in labels.items():
    if count != 1:
        errors.append(f"Duplicate label {label}")
for label in sorted(refs - labels.keys()):
    errors.append(f"Undefined reference {label}")

for env, prefix in (("figure", "fig"), ("table", "tab")):
    directory = Path(env + "s")
    if env == "figure":
        for graphic in directory.glob("*.pdf"):
            if not graphic.with_suffix(".tex").is_file():
                errors.append(f"{graphic} missing matching wrapper")
    for path in sorted(directory.glob("*.tex")):
        name = path.stem
        label = f"{prefix}:{name}"
        raw = read(path)
        text = re.sub(r"(?<!\\)%.*", "", raw)
        if inputs[path] != 1:
            errors.append(f"{path} included {inputs[path]} times")
        if not raw.startswith(r"\begin{" + env + "}") or not raw.endswith(r"\end{" + env + "}%"):
            errors.append(f"{path} check environment boundaries and final % byte")
        if not re.fullmatch(env + r"(?:[A-Z]\.)?[1-9]\d*", name) or numbers.get(label) != name[len(env):]:
            errors.append(f"{path} filename differs from compiled number for {label}")
        marker = re.escape(r"\label{" + label + "}")
        if not re.search(r"\\caption\{.*?\}\n[ \t]*" + marker + r"\n[ \t]*\S", text, re.S):
            errors.append(f"{path} check numbered caption, label and following line")
        if env == "figure":
            pdf = path.with_suffix(".pdf")
            sources.add(pdf)
            if not pdf.is_file() or not re.search(r"\\includegraphics(?:\[.*?\])?\{" + re.escape(str(pdf)) + r"\}", text):
                errors.append(f"{path} expected matching graphic {pdf}")
        ref = r"\ref{" + label + "}"
        first = body.find(ref)
        command = r"\input{" + str(path) + "}"
        if command not in body:
            command = command.replace(".tex}", "}")
        if "." not in name:
            if first < len(env) + 1 or not body.startswith(env.title() + "~" + ref + command,
                                                first - len(env) - 1):
                errors.append(f"{path} check first reference and adjacent input before punctuation")
        elif r"\begin{" + env + "}[H]" in text:
            if not re.search(r"\\label\{app:[^}]+\}\n\n" + re.escape(command) + r"\n\n\\noindent\n", body):
                errors.append(f"{path} check heading-first appendix order")

log = read(Path("main.log"))
for line in log.splitlines():
    if re.search(r"^!|Overfull \\[hv]box|undefined|multiply defined|multiply-defined", line, re.I):
        errors.append(line)
for stem in ("main", "appendix"):
    for line in read(Path(stem + ".blg")).splitlines():
        if line.startswith("Warning--") or "error message" in line:
            errors.append(line)
pdf = Path("main.pdf")
if not pdf.exists() or any(p.exists() and p.stat().st_mtime > pdf.stat().st_mtime for p in sources):
    errors.append("Missing or stale main.pdf. Rebuild before checking.")
if errors:
    raise SystemExit("\n".join(errors))
print(f"Passed template checks for {len(labels)} labels. Inspect the PDF separately.")
