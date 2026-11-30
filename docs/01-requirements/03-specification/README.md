# Software Requirements Specification (SRS)

**Product:** Local Craft Discovery Guide · **Version:** 1.0 (baseline for M2/M3) · **Structure:** based on ISO/IEC/IEEE 29148 (successor of IEEE 830)

## 1. Introduction

### 1.1 Purpose
This SRS specifies the functional and non-functional requirements of the Local Craft Discovery Guide.
It is the **contract** between stakeholders and developer, the input for design (M2), and the basis for tests (M3).

### 1.2 Scope
See [vision and scope](../../00-inception/vision-and-scope.md). Requirements are derived from stakeholder needs N-01…N-24 ([raw needs](../01-elicitation/raw-needs.md)) through [analysis](../02-analysis/README.md).

### 1.3 Definitions
See the [glossary](glossary.md). Every domain term written in *italics* in the requirements is defined there.

## 2. Overall description

### 2.1 Product perspective
A new, standalone web application: a React single-page application (SPA) communicating with a REST API.
External systems are OpenStreetMap (map tiles) and the user's browser (optional geolocation).

```mermaid
flowchart LR
    V([Visitor]) --- S
    U([Registered user]) --- S
    M([Moderator]) --- S
    S[["Local Craft<br/>Discovery Guide"]] --- OSM[(OpenStreetMap<br/>tile server)]
```
*Context diagram: the system as a black box with its external actors and systems.*

### 2.2 User classes

| User class | Description | Personas |
| --- | --- | --- |
| *Visitor* | Not logged in; reads content | Elif (before signing up) |
| *Registered user* | Contributes crafts, suggests categories, reviews, reports | Elif, Mehmet/Selin, Zeynep, Ayşe |
| *Moderator* | Registered user with moderation rights | Can |

### 2.3 Constraints and assumptions
Constraints C-1…C-3 and assumptions A-1, A-2 from the vision document apply; implementation constraints are listed as NFR-19…NFR-21.

## 3. Specific requirements

| Document | Content |
| --- | --- |
| [functional-requirements.md](functional-requirements.md) | FR-01…FR-30, grouped by feature area |
| [non-functional-requirements.md](non-functional-requirements.md) | NFR-01…NFR-21, classified with FURPS+ and with fit criteria |
| [glossary.md](glossary.md) | Domain terms |
| [user-stories.md](user-stories.md) | US-01…US-26 with acceptance criteria (GitHub issues #12–#37) |

### Conventions used in every requirement
- **"shall"** = mandatory for the stated release · **"should"** = desired · **"may"** = optional.
- **Priority** = MoSCoW from [prioritisation](../02-analysis/prioritisation.md) · **Release** R1 = MVP (M3), R2 = Final (M4).
- **Source** = need(s) the requirement satisfies (backward traceability).
- **Verification method:** **T** = test · **D** = demonstration · **I** = inspection · **A** = analysis.

---

## Exam Notes

**What is an SRS?** A document that states *what* the system must do and *how well*, without saying *how* to build it. The design comes later.

**Characteristics of a good individual requirement** (ISO/IEC/IEEE 29148):

| Characteristic | Meaning | Bad example | Good example |
| --- | --- | --- | --- |
| **Necessary** | Traces to a real need | "The system shall have a dark mode." (no source) | — |
| **Unambiguous** | Only one interpretation | "The map shall load fast." | "The map shall display markers within 3 s on a 4G connection." |
| **Complete** | Nothing missing to implement it | "Users can upload photos." | "…one JPEG/PNG/WebP photo of at most 5 MB." |
| **Singular** | States one thing | "Users can register and review crafts." | Two separate requirements |
| **Feasible** | Can be built within constraints | "The system shall verify that a craft is handmade." | Decomposed (FR-09, FR-26, FR-29) |
| **Verifiable** | A test can prove it | "The UI shall be user-friendly." | NFR-01 (≤ 1 min task, 4 of 5 test users) |
| **Implementation-free** | Says *what*, not *how* | "Store coordinates in a FLOAT column rounded with `round()`" | FR-12 |

**Characteristics of a requirement set:** complete, consistent (no conflicts), feasible, comprehensible, and able to be validated.

**SMART:** Specific, Measurable, Achievable, Relevant, Time-bound. This is another popular checklist, mainly used for NFRs and goals.
