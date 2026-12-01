# Local Craft Discovery Guide — v2

SWE573 – Software Development Practice (Boğaziçi University, MS in Software Engineering).

This is a **step-by-step rebuild** of the Local Craft Discovery Guide. This time the full software engineering
process is documented: requirements engineering → UML design → implementation, with traceability
from every requirement to the code and tests that satisfy it.

> **What is it?** A location-based web application for travelers to discover authentic, handmade, local crafts,
> learn their cultural background, see where they are made, and rate/review them —
> a "Michelin Guide" for local crafts.

## Process roadmap

| Milestone | Goal | Main outputs |
| --- | --- | --- |
| **M0 – Inception** | Agree on the problem and the scope | Vision & scope, stakeholder analysis, repo conventions |
| **M1 – Requirements Engineering** | Find out *what* to build | Elicitation records, analysis, SRS (FR/NFR), user stories, use cases, validation & traceability |
| **M2 – Design & Modeling** | Decide *how* to build it | UML: use case, activity, sequence, state machine, class, component, deployment; ER model |
| **M3 – Implementation (MVP)** | Build the core features | Django REST API, React frontend, tests |
| **M4 – Final Release** | Complete, deploy, present | Ratings/reviews, multiple photos, deployment, presentation |

## Documentation

| Folder | Content |
| --- | --- |
| [`docs/00-inception`](docs/00-inception) | Vision, scope, stakeholders |
| [`docs/01-requirements`](docs/01-requirements) | Elicitation → analysis → specification → validation |
| [`docs/01-requirements/04-validation/traceability-matrix.md`](docs/01-requirements/04-validation/traceability-matrix.md) | Generated traceability matrix (`python3 scripts/trace.py --write`) |
| [`docs/02-design`](docs/02-design) | UML diagrams (Mermaid, rendered by GitHub) |

Every document ends with an **Exam Notes** section summarising the theory behind it.

## Traceability convention

```
Stakeholder need (N-xx) → Requirement (FR-xx / NFR-xx) → User story (US-xx) / Use case (UC-xx)
→ Design element (diagram) → GitHub issue (#n) → Commit / PR → Test
```

## Technology (planned)

Django + Django REST Framework · React + TypeScript (Vite) · PostgreSQL (SQLite locally) · Leaflet/OpenStreetMap · Docker · Render

## Working conventions

- One issue per user story / task; each issue references its requirement IDs.
- Branches: `feat/<issue>-short-name`, `docs/<issue>-short-name`, `fix/<issue>-short-name`.
- Commits: [Conventional Commits](https://www.conventionalcommits.org/) — `feat: …`, `docs: …`, `test: …` with `(#issue)`.
- Small, frequent pushes.
