# Requirements Validation

**Requirements validation** checks that the requirements describe the system the stakeholders actually need,
*before* design and coding. A requirements error found now costs a few minutes to fix; the same error found after
release can cost 10–100× more (Boehm).

## 1. Techniques used

| Technique | What we did | Found |
| --- | --- | --- |
| **Requirements review / inspection** | Checked every FR, NFR, user story and use case against the checklist in §2 | D-1, D-3, D-5, D-6, D-7 |
| **Stakeholder walkthrough** | Presented the SRS and use cases to Can (moderator) and Selin (artisan) on 2026-11-28 | D-2 |
| **Feasibility check** | Compared NFRs with the hosting constraint C-2 | D-4 |
| **Traceability analysis (automated)** | `scripts/trace.py` checks that every need, FR, story and use case is linked | D-8 |
| **Test-case generation** | Wrote Given/When/Then acceptance criteria. A requirement that cannot be turned into a test is not verifiable. | Confirmed all FRs are testable |
| **Prototyping** | Wireframes are planned in M2 and will be validated with the personas | (planned) |

## 2. Review checklist

| # | Check (ISO/IEC/IEEE 29148) | Question | Result |
| --- | --- | --- | --- |
| 1 | **Correct / necessary** | Does each requirement trace to a real stakeholder need? | ✔ Every FR has a source need (trace.py) |
| 2 | **Unambiguous** | Does it have only one interpretation? Are vague words ("fast", "latest", "simple") avoided? | ✘ D-5 → fixed |
| 3 | **Complete** | Are all situations covered, including errors and edge cases? | ✘ D-2 → fixed |
| 4 | **Consistent** | Do documents contradict each other? | ✘ D-1, D-6 → fixed |
| 5 | **Singular** | Does each requirement state exactly one thing? | ✘ D-3 → fixed |
| 6 | **Feasible** | Can it be built within the constraints? | ✘ D-4 → resolved in design |
| 7 | **Verifiable** | Is there an acceptance criterion or fit criterion? | ✘ D-7 → fixed |
| 8 | **Traceable** | Are all links between needs, requirements, stories and use cases explicit? | ✘ D-8 → fixed |
| 9 | **Prioritised** | Does every requirement have a MoSCoW priority and a release? | ✔ |
| 10 | **Implementation-free** | Does it say *what* rather than *how*? | ✔ The term "session token" in FR-08 was accepted as part of the security requirement. |

## 3. Defect log

| ID | Location | Type | Description | Found by | Fix | Status |
| --- | --- | --- | --- | --- | --- | --- |
| **D-1** | FR-09, FR-10, UC-06 | **Inconsistency** | Analysis (§2, N-09) lists *one photo* as required, and UC-06 always *includes* "Upload photo". But FR-09 did not list the photo as required, and FR-10 only *allowed* one. | Review | Photo made **required** in FR-09/FR-10 (supports N-07 evidence). New acceptance criterion US-09 AC4. | Fixed |
| **D-2** | FR-30 | **Incomplete** | A hidden craft was removed from lists, but nothing said what happens when someone opens its URL directly. | Walkthrough (Can: *"People share links on WhatsApp — the link must stop working too."*) | The details page returns "not found" for visitors. The entry stays visible to the owner and moderators. | Fixed |
| **D-3** | FR-27 | **Not singular** | One requirement contained three rules (one review per user, no self-review, edit/delete). | Review | Split. Edit/delete became the **new FR-31**. Old IDs are not reused or renumbered. | Fixed |
| **D-4** | NFR-06 | **Not feasible as specified** | Render's free tier has an ephemeral file system: uploaded photos are lost on every redeploy. | Feasibility check | Requirement kept. A design decision is needed: store photos in external storage (M2 deployment design). | Open → M2 |
| **D-5** | NFR-18 | **Ambiguous** | "Latest Chrome, Safari and Firefox" changes every month and cannot be tested reliably. | Review | Changed to "versions released in the 12 months before the release date". | Fixed |
| **D-6** | UC-12, use case diagram | **Inconsistency** | FR-22 allows suggesting a category in general, but the use case model only allowed it while *adding* a craft. | Review | UC-12 now also extends UC-09 *Edit craft*. Diagram updated. | Fixed |
| **D-7** | US-03 | **Not verifiable (missing test)** | FR-03 includes search by location name, but no acceptance criterion tested it. | Test-case generation | Added US-03 AC4 ("avanos"). | Fixed |
| **D-8** | Use case catalogue | **Not traceable** | ID ranges ("FR-09–FR-15") hid the links to FR-13 and FR-14. trace.py reported them as uncovered. | Traceability analysis | IDs are listed explicitly. Rule: **never use ID ranges** in trace links. | Fixed |

```mermaid
pie showData
    title Defects by type
    "Inconsistency" : 2
    "Incomplete" : 1
    "Not singular" : 1
    "Not feasible" : 1
    "Ambiguous" : 1
    "Not verifiable" : 1
    "Not traceable" : 1
```

**Lesson:** half of the defects were **between** documents (D-1, D-6, D-8), not inside one. Consistency checks across the analysis, SRS, stories and use cases are as important as checking each requirement on its own.

## 4. Traceability

The full matrix is in [traceability-matrix.md](traceability-matrix.md), generated by:

```bash
python3 scripts/trace.py --write
```

The script fails (exit code 1) if any need, requirement, story or use case is unlinked. It can therefore run in CI later, so traceability can't silently break when requirements change.

```mermaid
flowchart LR
    N[Need<br/>N-xx] --> R[Requirement<br/>FR / NFR]
    R --> US[User story<br/>US-xx]
    R --> UC[Use case<br/>UC-xx]
    US --> I[GitHub issue<br/>#n]
    UC --> D[Design<br/>UML · M2]
    I --> C[Code<br/>commit / PR · M3]
    C --> T[Test · M3]
    T -. "validates" .-> R
```

- **Backward traceability** (requirement → source): *why does this requirement exist?* It prevents **gold-plating** (features nobody asked for).
- **Forward traceability** (requirement → design → code → test): *is it implemented and tested?* It also makes **impact analysis** possible: if N-08 changes, the matrix shows exactly which FRs, stories, issues and, later, which code and tests are affected.

## 5. Baseline and change control

With validation complete, the requirements are **baselined as v1.1** (2026-11-30). From now on, changes follow a controlled process (log: [change-requests.md](change-requests.md)):

```mermaid
flowchart LR
    CR[Change request<br/>GitHub issue<br/>label: requirements] --> IA[Impact analysis<br/>via traceability matrix]
    IA --> DEC{Decision<br/>priority / effort}
    DEC -- accepted --> UPD[Update SRS, stories,<br/>use cases · new version]
    DEC -- rejected / deferred --> WONT[Won't have /<br/>backlog]
    UPD --> TR[Run trace.py] --> CL[Changelog entry]
```

### Changelog

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2026-11-30 | First complete SRS: FR-01…FR-30, NFR-01…NFR-21, US-01…US-26, UC-01…UC-17 |
| 1.1 | 2026-11-30 | Validation fixes D-1…D-8. New FR-31. Photo required. Hidden entries 404 for visitors. UC-12 also extends UC-09. |
| 1.2 | 2026-12-01 | [CR-01](change-requests.md): category suggestion linked to its craft; approved/mapped suggestion moves the craft (new FR-32); FR-22, FR-23, FR-24, US-19, US-20, US-21, UC-06, UC-13 updated |
| 1.3 | 2026-12-01 | [CR-02](change-requests.md): crafts placed in *Other* without a suggestion are left to their owners; UC-14 no longer extends UC-13; notification recorded as Won't have; FR-24, US-21 updated |

---

## Exam Notes

- **Verification vs validation (Boehm):**
  - **Validation:** *"Are we building the **right** product?"* Does it meet the stakeholders' real needs?
  - **Verification:** *"Are we building the product **right**?"* Does it conform to its specification?
  - Requirements validation is about the first question. Testing code against the SRS is verification.
- **Requirements validation techniques:**
  - Reviews and inspections (formal, with a checklist and roles: author, moderator, reviewers, scribe).
  - Walkthroughs (the author presents to stakeholders).
  - Prototyping.
  - Test-case generation.
  - Model validation (checking UML models for consistency).
  - Traceability analysis.
- **Inspection vs walkthrough:**
  - An **inspection** is formal: prepared reviewers use a checklist, defects are logged, and there is a moderator.
  - A **walkthrough** is informal and led by the author, mainly to share understanding and get feedback.
- **Cost of change:** defects found in requirements are the cheapest to fix. The later a defect is found, the more expensive the fix (Boehm's cost curve).
- **Baseline:** an agreed, versioned set of requirements. After baselining, changes go through **change control**: a change request, then **impact analysis** (using traceability), then a decision.
- **Requirements volatility** is normal. The goal is not to prevent change, but to **manage** it.
- **Never reuse or renumber requirement IDs.** Tests, commits and documents refer to them (see D-3: FR-31 instead of renumbering).
