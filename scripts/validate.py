#!/usr/bin/env python3
"""Validate the better-call-agent repository before publishing.

Standard library only. No network access. Run from anywhere:

    python3 scripts/validate.py            # validate this repository
    python3 scripts/validate.py /path/to/repo

Checks: required files, internal Markdown links, backtick file references,
coverage counts vs. the READMEs, seven-language README structure parity,
playbook/jurisdiction required sections, jurisdiction tags, no-default-
jurisdiction and known-gaps statements, banned leftover terms, and generic
privacy/secret patterns. Exits 1 and lists every failure if anything is off.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path


def unquote(text: str) -> str:
    """Percent-decode a link target (pure string handling)."""
    return re.sub(r"%([0-9a-fA-F]{2})",
                  lambda m: chr(int(m.group(1), 16)), text)

READMES = [
    "README.md", "README.zh-CN.md", "README.ja.md", "README.fr.md",
    "README.ru.md", "README.es.md", "README.ar.md",
]
FAMILY_FILES = {"common-law.md", "civil-law.md", "islamic-law.md", "mixed-law.md"}
REQUIRED = ["SKILL.md", "CONTRIBUTING.md", "LICENSE", "install.py",
            "scripts/validate.py", "assets/banner.webp", "evals/README.md"] + READMES

# Terms that must not reappear anywhere in the published text. This file is
# excluded from its own scan because it has to name them.
BANNED = [
    r"\bIndia\b", r"\bIndian\b", "印度",
    r"\bGoodman\b", r"\bSaul\b", "索尔", "索爾",
    r"\bAlbuquerque\b", "ألبوكيركي", r"strip[-\s]mall",
    r"better call saul", r"\bwin the case\b", r"guarantee[ds]?\s+(to\s+)?win",
    "保证打赢", "保證打贏",
]
# Generic privacy / secret shapes only — no personal data is listed here.
PRIVACY = [
    (r"[\w.+-]+@[\w-]+\.[\w.-]+", "email address"),
    (r"(?<!\d)1[3-9]\d{9}(?!\d)", "CN mobile number"),
    (r"(?<!\d)\d{17}[\dXx](?!\d)", "CN ID-card number"),
    (r"0x[0-9a-fA-F]{40}\b", "EVM wallet address"),
    (r"\b(sk-[A-Za-z0-9_-]{20,}|ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AKIA[0-9A-Z]{16})\b",
     "API token shape"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"[?&](token|access_token|api[_-]?key|secret)=[^\s)&]+", "credential in URL"),
]

LINK_RE = re.compile(r"\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
BACKTICK_PATH_RE = re.compile(
    r"`((?:jurisdictions|playbooks|examples|evals|assets|scripts)/[\w./-]+|"
    r"(?:SKILL|CONTRIBUTING|LICENSE|README(?:\.[\w-]+)?\.md|install\.py))`"
)


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.checks = 0

    def check(self, ok: bool, message: str) -> None:
        self.checks += 1
        if not ok:
            self.failures.append(message)


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


def main(argv: list[str]) -> int:
    root = Path(argv[1]).resolve() if len(argv) > 1 else Path(__file__).resolve().parent.parent
    rep = Report()
    if not (root / "SKILL.md").is_file():
        print(f"FAIL: {root} does not look like the better-call-agent repo (no SKILL.md)")
        return 1

    md_files = sorted(p for p in root.rglob("*.md") if ".git" not in p.parts)
    texts = {p: read(p) for p in md_files}

    # 1. Required files.
    for name in REQUIRED:
        rep.check((root / name).is_file(), f"missing required file: {name}")

    # 2. SKILL.md frontmatter.
    skill = texts.get(root / "SKILL.md", "")
    rep.check(skill.startswith("---\nname: better-call-agent"),
              "SKILL.md frontmatter name is not better-call-agent")
    rep.check("\ndescription:" in skill.split("---", 2)[1] if skill.count("---") >= 2 else False,
              "SKILL.md frontmatter has no description")

    # 3. Internal Markdown links resolve.
    for path, text in texts.items():
        for target in LINK_RE.findall(text):
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            rel = unquote(target.split("#", 1)[0])
            if rel:
                rep.check((path.parent / rel).exists(),
                          f"broken link in {path.relative_to(root)}: {target}")

    # 4. Backtick file references in SKILL.md and the READMEs resolve.
    #    (<country-code> style placeholders are documentation, not paths.)
    for name in ["SKILL.md"] + READMES:
        path = root / name
        for ref in BACKTICK_PATH_RE.findall(texts.get(path, "")):
            if "<" in ref or ref.endswith("/"):
                continue
            rep.check((root / ref).exists(), f"{name} references missing file: {ref}")

    # 5. Coverage counts: files on disk vs. claims in the English README.
    jurisdictions = sorted((root / "jurisdictions").glob("*.md"))
    dedicated = [p for p in jurisdictions
                 if p.name not in FAMILY_FILES | {"_template.md", "eu.md"}]
    playbooks = sorted((root / "playbooks").glob("*.md"))
    cases = sorted((root / "evals").glob("case-*.md"))
    readme = texts.get(root / "README.md", "")
    claims = [
        (len(dedicated), r"(\d+) dedicated country files"),
        (len(dedicated) + 1, r"\((\d+) jurisdiction files"),
        (len(playbooks), r"(\d+) playbooks"),
        (len(cases), r"(\d+) fictional regression cases"),
    ]
    for actual, pattern in claims:
        match = re.search(pattern, readme)
        rep.check(match is not None and int(match.group(1)) == actual,
                  f"README.md coverage claim /{pattern}/ != actual {actual}")
    # Every playbook and jurisdiction file is listed in the coverage table.
    for path in jurisdictions + playbooks:
        if path.name == "_template.md":
            continue
        rel = str(path.relative_to(root))
        rep.check(f"`{rel}`" in readme, f"README.md coverage table missing {rel}")

    # 6. Seven-language README parity: same H2/H3 counts, same table rows,
    #    language switcher links to every other README.
    shapes = {}
    for name in READMES:
        text = texts.get(root / name, "")
        shapes[name] = (
            len(re.findall(r"^## ", text, re.M)),
            len(re.findall(r"^### ", text, re.M)),
            len(re.findall(r"^\| `", text, re.M)),
        )
        for other in READMES:
            if other != name:
                rep.check(f"]({other})" in text,
                          f"{name} language switcher missing link to {other}")
    rep.check(len(set(shapes.values())) == 1,
              f"README structure differs across languages: {shapes}")

    # 7. Required sections: every playbook has a checklist and (except the
    #    gate itself) wires in the citation gate; every jurisdiction file
    #    has the appendix and street-rights sections.
    for path in playbooks:
        text = texts[path]
        rep.check(re.search(r"^## Checklist", text, re.M) is not None,
                  f"{path.relative_to(root)} has no ## Checklist section")
        if path.name != "citation-verification.md":
            rep.check("citation-verification" in text,
                      f"{path.relative_to(root)} does not reference the citation gate")
    for path in jurisdictions:
        text = texts[path]
        rep.check("## Country Playbook Appendix" in text,
                  f"{path.relative_to(root)} has no Country Playbook Appendix")
        rep.check(re.search(r"^## Street rights", text, re.M) is not None,
                  f"{path.relative_to(root)} has no Street rights section")

    # 7b. Jurisdiction tags, no default jurisdiction, known gaps.
    for path in jurisdictions:
        rep.check("Jurisdiction tag:" in texts[path],
                  f"{path.relative_to(root)} has no Jurisdiction tag line")
    rep.check("no default jurisdiction" in skill.lower(),
              "SKILL.md does not state there is no default jurisdiction")
    rep.check("Jurisdiction tags" in skill and "AGNOSTIC" in skill,
              "SKILL.md does not define jurisdiction tags / AGNOSTIC")
    rep.check("Status & known gaps" in readme,
              "README.md has no Status & known gaps section")
    # 7c. Dedicated country + EU files carry a dated, scoped Last verified
    # line (family skeletons/template stay blank: no single country to verify).
    for path in jurisdictions:
        if path.name in FAMILY_FILES or path.name == "_template.md":
            continue
        rep.check(re.search(r"^> Last verified: \d{4}-\d{2}-\d{2} \(",
                            texts[path], re.M) is not None,
                  f"{path.relative_to(root)} has no dated scoped Last verified line")
    rep.check((root / "evals" / "results-2027-01-01.md").is_file(),
              "evals/results-2027-01-01.md missing (recorded eval run)")
    # 7d. V2: eight engines in SKILL.md; six engine playbooks with the
    # required scope/inputs/workflow/outputs/failure sections.
    for engine in ["Legal research", "Evidence analysis", "Offensive strategy",
                   "Defensive strategy", "Adversarial simulation",
                   "Negotiation & game theory", "Verification / anti-hallucination",
                   "Strategy output"]:
        rep.check(engine in skill, f"SKILL.md eight-engines table missing: {engine}")
    for slug in ["legal-research", "offensive-strategy", "burden-of-proof",
                 "conflict-of-laws", "document-security", "deadline-engine"]:
        path = root / "playbooks" / f"{slug}.md"
        rep.check(path.is_file(), f"missing engine playbook: playbooks/{slug}.md")
        text = texts.get(path, "")
        for section in ["## Scope", "## Inputs", "## Workflow",
                        "## Outputs", "## Failure handling"]:
            rep.check(section in text,
                      f"playbooks/{slug}.md missing section: {section}")

    # 7e. Round-2 review fixes must not regress.
    for needle, label in [
        ("Review tiers", "three-tier review"),
        ("Jurisdiction priority", "jurisdiction priority"),
        ("Reverse analysis", "reverse analysis"),
        ("MAXIMIZE", "MAXIMIZE audit"),
        ("Impossible Case Challenge", "impossible-case challenge"),
        ("layered output", "layered output"),
        ("Fact-source table", "document fact-source table"),
    ]:
        rep.check(needle in skill, f"SKILL.md missing {label}: {needle}")
    jp = texts.get(root / "jurisdictions" / "jp.md", "")
    rep.check("Counsel access vs counsel presence" in jp,
              "jp.md does not distinguish counsel access from presence")
    cn = texts.get(root / "jurisdictions" / "cn.md", "")
    for needle in ["Repeat confessions", "Witness testimony / victim statements",
                   "Physical / documentary evidence"]:
        rep.check(needle in cn, f"cn.md exclusion classification missing: {needle}")
    neg = texts.get(root / "playbooks" / "negotiation.md", "")
    rep.check("Legality review" in neg,
              "negotiation.md has no leverage legality review")

    # 7f. GPT round-3 fixes: unified Cursor paths, no stale 20 count,
    # dedicated-vs-skeleton wording, nine-hunt/six-pass locations.
    for name in READMES:
        text = texts.get(root / name, "")
        for needle in [".better-call-agent/SKILL.md",
                       ".better-call-agent/jurisdictions/",
                       ".better-call-agent/playbooks/loophole-audit.md",
                       ".better-call-agent/playbooks/citation-verification.md"]:
            rep.check(needle in text, f"{name} Cursor path missing: {needle}")
        rep.check("one of the 20" not in text and "des 20 est" not in text
                  and "из 20 является" not in text and "de los 20 es" not in text,
                  f"{name} still says one of the 20 playbooks")
    rep.check("Supported out of the box" not in readme,
              "README.md still claims family skeletons as supported out of the box")
    rep.check("Reference only" in readme and "not dedicated support" in readme,
              "README.md does not mark family skeletons reference-only")
    rep.check("Location map" in skill and "six precision passes" in skill
              and "nine hunts" in skill,
              "SKILL.md does not state where nine hunts / six passes live")

    # 8. Banned leftovers and privacy/secret shapes in published text.
    scan = dict(texts)
    for py in [root / "install.py"]:
        if py.is_file():
            scan[py] = read(py)
    for path, text in scan.items():
        rel = path.relative_to(root)
        for pattern in BANNED:
            rep.check(re.search(pattern, text, re.I) is None,
                      f"banned term /{pattern}/ found in {rel}")
        for pattern, label in PRIVACY:
            rep.check(re.search(pattern, text) is None,
                      f"possible {label} in {rel}")

    if rep.failures:
        print(f"FAIL: {len(rep.failures)} problem(s) in {rep.checks} checks")
        for failure in rep.failures:
            print(f"  - {failure}")
        return 1
    print(f"OK: {rep.checks} checks passed "
          f"({len(dedicated)} dedicated countries + EU, {len(playbooks)} playbooks, "
          f"{len(cases)} eval cases, {len(READMES)} READMEs)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
