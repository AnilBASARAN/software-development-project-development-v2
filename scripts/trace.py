#!/usr/bin/env python3
"""Requirements traceability: parse the requirement documents, check coverage and
generate the traceability matrix.

Usage:
    python3 scripts/trace.py          # print coverage report, exit 1 on gaps
    python3 scripts/trace.py --write  # also (re)write docs/01-requirements/04-validation/traceability-matrix.md
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQ = ROOT / "docs" / "01-requirements"
SPEC = REQ / "03-specification"
OUT = REQ / "04-validation" / "traceability-matrix.md"

ID = re.compile(r"\b(N-\d{2}|NFR-\d{2}|FR-\d{2}|US-\d{2}|UC-\d{2}a?)\b")


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def ids(text, prefix):
    return sorted(set(i for i in ID.findall(text) if i.startswith(prefix + "-")))


def table_rows(path, prefix):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith(f"| {prefix}-"):
            yield cells(line)


# --- Parse -------------------------------------------------------------------
needs = {}
for c in table_rows(REQ / "01-elicitation" / "raw-needs.md", "N"):
    # raw-needs.md also contains a coverage matrix with the same IDs; keep the first (descriptive) table
    if re.fullmatch(r"N-\d{2}", c[0]) and c[0] not in needs:
        needs[c[0]] = c[1].strip('"')

frs = {}  # FR -> dict
for c in table_rows(SPEC / "functional-requirements.md", "FR"):
    frs[c[0]] = {"text": c[1], "needs": ids(c[2], "N"), "pri": c[3], "rel": c[4]}

wont = set()
fr_doc = (SPEC / "functional-requirements.md").read_text(encoding="utf-8")
wont_part = fr_doc.split("## Won't have", 1)[1].split("##", 1)[0]
wont |= set(ids(wont_part, "N"))

nfrs = {}
for c in table_rows(SPEC / "non-functional-requirements.md", "NFR"):
    nfrs[c[0]] = {"needs": ids(" ".join(c[2:]), "N"), "pri": c[-2]}

stories = {}  # US -> {reqs, issue}
cur = None
for line in (SPEC / "user-stories.md").read_text(encoding="utf-8").splitlines():
    m = re.match(r"### (US-\d{2})", line)
    if m:
        cur = m.group(1)
        stories[cur] = {"reqs": [], "issue": None}
    elif cur and line.startswith("**Requirements:**"):
        stories[cur]["reqs"] = ids(line, "FR") + ids(line, "NFR")
        im = re.search(r"\*\*Issue:\*\* #(\d+)", line)
        stories[cur]["issue"] = int(im.group(1)) if im else None

usecases = {}
for c in table_rows(SPEC / "use-cases.md", "UC"):
    if len(c) >= 6 and re.fullmatch(r"UC-\d{2}a?", c[0]):
        usecases[c[0]] = {"name": c[1], "frs": ids(c[3], "FR"), "us": ids(c[4], "US")}

# --- Derive links ------------------------------------------------------------
fr_us, fr_uc, req_needs = defaultdict(set), defaultdict(set), defaultdict(set)
for us, s in stories.items():
    for r in s["reqs"]:
        fr_us[r].add(us)
for uc, u in usecases.items():
    for f in u["frs"]:
        fr_uc[f].add(uc)
for f, d in frs.items():
    for n in d["needs"]:
        req_needs[n].add(f)
for f, d in nfrs.items():
    for n in d["needs"]:
        req_needs[n].add(f)

# --- Checks ------------------------------------------------------------------
problems = []
for n in needs:
    if n not in req_needs and n not in wont:
        problems.append(f"{n} is not satisfied by any requirement and not listed as Won't have")
for f, d in frs.items():
    if not d["needs"]:
        problems.append(f"{f} has no source need (possible gold-plating)")
    if f not in fr_us:
        problems.append(f"{f} is not implemented by any user story")
    if f not in fr_uc:
        problems.append(f"{f} is not covered by any use case")
for us, s in stories.items():
    if not s["issue"]:
        problems.append(f"{us} has no GitHub issue")
    for r in s["reqs"]:
        if r not in frs and r not in nfrs:
            problems.append(f"{us} references unknown requirement {r}")
for uc, u in usecases.items():
    for f in u["frs"]:
        if f not in frs:
            problems.append(f"{uc} references unknown requirement {f}")


def fmt(xs):
    return ", ".join(sorted(xs)) if xs else "—"


def issue_links(us_ids):
    nums = sorted(stories[u]["issue"] for u in us_ids if stories.get(u, {}).get("issue"))
    return ", ".join(f"#{n}" for n in nums) if nums else "—"


# --- Report ------------------------------------------------------------------
print(f"needs={len(needs)} FR={len(frs)} NFR={len(nfrs)} US={len(stories)} UC={len(usecases)} won't={len(wont)}")
if problems:
    print("TRACEABILITY GAPS:")
    for p in problems:
        print("  -", p)
else:
    print("OK: no traceability gaps")

if "--write" in sys.argv:
    L = ["# Traceability Matrix",
         "",
         "> **Generated** by `scripts/trace.py --write` from the requirement documents. Do not edit by hand.",
         "> Columns *Design*, *Code* and *Test* are filled in during M2 and M3.",
         "",
         "## 1. Forward traceability: need → requirements",
         "",
         "| Need | Description | Requirements |",
         "| --- | --- | --- |"]
    for n, desc in needs.items():
        reqs = fmt(req_needs[n]) if n in req_needs else ""
        if n in wont:
            reqs = (reqs + " · " if reqs else "") + "**Won't have (this time)**"
        L.append(f"| {n} | {desc} | {reqs} |")
    L += ["",
          "## 2. Functional requirements → stories → use cases → issues",
          "",
          "| FR | Pri. | Rel. | Needs (backward) | User stories | Use cases | Issues | Design | Code | Test |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for f, d in frs.items():
        L.append(f"| {f} | {d['pri']} | {d['rel']} | {fmt(d['needs'])} | {fmt(fr_us[f])} | {fmt(fr_uc[f])} "
                 f"| {issue_links(fr_us[f])} | — | — | — |")
    L += ["",
          "## 3. Non-functional requirements → stories",
          "",
          "| NFR | Pri. | Needs | User stories | Test |",
          "| --- | --- | --- | --- | --- |"]
    for f, d in nfrs.items():
        L.append(f"| {f} | {d['pri']} | {fmt(d['needs'])} | {fmt(fr_us[f])} | — |")
    L += ["", "## 4. Coverage check", ""]
    L += (["Result of the last run: **no gaps**. Every need is satisfied by a requirement or explicitly "
           "deferred, every FR has a source, a user story and a use case, and every story has an issue."]
          if not problems else ["**Gaps found:**", ""] + [f"- {p}" for p in problems])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)}")

sys.exit(1 if problems else 0)
