# Milestone Review — MVP

**Project:** Local Craft Discovery Guide · SWE573 Software Development Practice, 2026/2027-1 · Anıl Başaran
**Live system:** https://local-craft-guide.onrender.com · API docs: https://local-craft-guide.onrender.com/api/docs/ · demo login `demo` / `CraftDemo2026!`
**Code repository:** https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment
**Requirements & design rework (after feedback):** https://github.com/AnilBASARAN/software-development-project-development-v2

This review was written **after the MVP presentation** and reflects the feedback received there.

---

## 1. Project status

### What works
| Feature | Evidence |
| --- | --- |
| Browse crafts on a world map without logging in, popups with hover previews | [#7](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/7), commit [54207bc](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/commit/54207bc) |
| Search by name, category, location, materials and tags; "my crafts" filter | [#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6) |
| Register, log in, log out (token revoked on logout) | [#8](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/8), test `test_logout_revokes_token` |
| Create a craft in a sectioned form: name, description, category, tags, region, map-click location, materials, production process, parts + materials, weight, volume, photo | [#9](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/9), PRs [#21](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/21), [#22](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/22) |
| Edit / delete own crafts only | [#10](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/10), test `test_owner_permissions` |
| Moderated category catalog: users suggest a category, admin approves | [#11](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/11), test `test_category_suggestion_requires_approval` |
| Craft detail page | PR [#20](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/20) |
| Approximate location only (rounded to 2 decimals ≈ 1 km) | [requirements changelog v0.2](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/requirements.md) |
| Photos survive redeploys | PR [#23](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/23) |

### What does not work yet
- Ratings and comments (deferred, see §3).
- Reporting a craft and moderator moderation in the web UI (only Django admin).
- Category suggestions: after approval the craft is **not** moved to the new category automatically (found after the presentation, see §4).
- Only one photo per craft.

### What changed since Milestone 1
- All Milestone 1 "Questions to decide later" were answered (category approval, location meaning, ratings deferred).
- FR-12 (**parts with their own materials**) added after instructor feedback.
- Moved from a local SQLite prototype to a **dockerized deployment on Render with PostgreSQL**.
- After the MVP presentation the requirements were **re-engineered**: elicitation evidence, SRS with 32 FRs and 21 NFRs, user stories, use cases, UML models and a traceability matrix ([v2 repository](https://github.com/AnilBASARAN/software-development-project-development-v2)).

## 2. Requirements addressed (with evidence)

| Req. (M1 numbering) | Status | Evidence |
| --- | --- | --- |
| FR-01 Browse without login | ✅ | `test_public_listing` |
| FR-02 Search by name, category, tag | ✅ | [#6](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/issues/6) |
| FR-03 Register / log in | ✅ | `test_registration_and_login` |
| FR-04 Add a craft | ✅ | `test_authenticated_creation`, `test_anonymous_creation_denied` |
| FR-05 Upload a photo | ✅ (one photo) | `test_storage.py`, PR [#23](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/23) |
| FR-06 Materials and production process | ✅ | `test_production_and_volume` |
| FR-07 Weight and volume | ✅ | `test_production_and_volume` |
| FR-08 Existing category or suggestion | ✅ (approval by admin) | `test_category_suggestion_requires_approval` |
| FR-09 Tags | ✅ | `test_reusable_tags` |
| FR-10 Approximate location on a map | ✅ | `test_invalid_coordinates` |
| FR-11 Edit / delete own crafts | ✅ | `test_owner_permissions`, `test_legacy_craft_cannot_be_claimed` |
| FR-12 Parts with materials (new) | ✅ | PR [#22](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/pull/22) |
| NFR-02 Hashed passwords | ✅ | Django PBKDF2 |
| NFR-03 Only owner edits | ✅ | `test_owner_permissions` |
| NFR-06 No exact address | ✅ | rounding before storage |

Full test output: [docs/test-results/m2-backend-tests-verbose.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-backend-tests-verbose.txt)

## 3. Requirements deferred or dropped

| Requirement | Decision | Justification |
| --- | --- | --- |
| Ratings and comments | **Deferred** to final milestone | The core contribution loop (add → find on map) had priority; reviews depend on it |
| Multiple photos per craft | **Deferred** | One photo was enough to validate the flow; storage had to be solved first (see §6) |
| Report inappropriate content + moderation UI | **Deferred** | Needs reviews and published content first; admin panel covers it for now |
| Exact location of a business | **Dropped** (Won't have) | Privacy: questionnaire respondents rated exact address 2.20/5 vs. approximate map 4.67/5 |
| Online sales / payments | **Dropped** (Won't have) | Out of scope: the product is a discovery guide, not a marketplace |
| Notify owners of crafts in *Other* when a new category is approved | **Dropped** (Won't have) | The system cannot know whether a craft belongs to the new category; scanning every craft costs more than it is worth ([CR-02](https://github.com/AnilBASARAN/software-development-project-development-v2/blob/main/docs/01-requirements/04-validation/change-requests.md)) |

## 4. Design changes and reasoning

| Change | Reasoning |
| --- | --- |
| **Photos stored in PostgreSQL** (`DatabaseStorage`) instead of the local disk | Render's free tier has no persistent disk: photos disappeared after every deploy. The database is the only persistent store available for free. |
| **Parts** as a separate entity (Craft 1 — * Part) | A single "materials" field could not describe a walnut body with mother-of-pearl inlay (instructor feedback). |
| **Category catalog** as a relational table with a `CategorySuggestion` entity and status | Free-text categories produced duplicates; moderation needs a state (pending / approved / rejected). |
| **CR-01:** a craft with a pending suggestion is placed in *Other*, the form says so, and on approval the **linked** craft moves to the new category | Found while drawing the activity diagram: the user cannot predict what happens to the craft. |
| **CR-02:** unlinked crafts in *Other* are **not** moved; only the owner decides | The system does not know the owner's intent. |
| UML models redrawn: class, activity, sequence, **state machines** | State machines exposed a missing transition: a hidden craft can never be restored (open question Q-1). |

Design documents: [class](https://github.com/AnilBASARAN/software-development-project-development-v2/blob/main/docs/02-design/01-class-diagram.md) · [activity](https://github.com/AnilBASARAN/software-development-project-development-v2/blob/main/docs/02-design/02-activity-diagrams.md) · [sequence](https://github.com/AnilBASARAN/software-development-project-development-v2/blob/main/docs/02-design/03-sequence-diagrams.md) · [change requests](https://github.com/AnilBASARAN/software-development-project-development-v2/blob/main/docs/01-requirements/04-validation/change-requests.md)

## 5. Test coverage

| Tested | How |
| --- | --- |
| Public listing, registration, login, logout/token revocation | Django API tests (`crafts/test_api.py`, 12 tests) |
| Craft creation: authorised vs. anonymous, invalid coordinates, production/volume fields, tags | API tests |
| Ownership: only the owner edits/deletes; legacy crafts cannot be claimed | API tests |
| Category suggestions require approval | API test |
| Photo upload and retrieval through `/media/` | `crafts/test_storage.py` |
| Demo data seeding is idempotent | `crafts/test_seed.py` |
| Frontend type-check, build and lint | [m2-frontend-build-lint.txt](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/docs/test-results/m2-frontend-build-lint.txt) |

| Not tested | Why |
| --- | --- |
| Frontend components and map interaction | No component test setup yet; checked manually (search, filter, mobile layout) |
| End-to-end flows in a browser | Planned with Playwright for the final milestone |
| Performance and load | Free tier; not a requirement for the MVP |
| Category approval moving the craft (CR-01) | Not implemented yet |

**Plan:** every Given/When/Then acceptance criterion in the [user stories](https://github.com/AnilBASARAN/software-development-project-development-v2/blob/main/docs/01-requirements/03-specification/user-stories.md) and every transition in the state machines becomes one automated test.

## 6. Deployment status

- **URL:** https://local-craft-guide.onrender.com
- **Dockerized:** yes: `Dockerfile`, `docker-compose.yml` (local), `render.yaml` (Render blueprint: web service + PostgreSQL)
- **Stack in production:** gunicorn + Django REST Framework, React/TypeScript build served via WhiteNoise, PostgreSQL
- **Known issues:**
  - Free tier **sleeps after inactivity**: the first request takes ~30–50 s.
  - Photos in the database increase DB size; the free PostgreSQL has a size limit and an expiry date → move to object storage later.
  - Moderation only through the Django admin.

## 7. Reflection: what the build taught me that the plan did not anticipate

- **Hosting constraints are requirements.** The plan assumed files stay on disk. The ephemeral filesystem was only discovered after deployment, when photos returned 404. This should have been checked during architecture.
- **Diagrams find bugs.** Drawing the category activity diagram and the state machines revealed that the plan never said what happens to a craft when its suggested category is approved (CR-01), or to other crafts in *Other* (CR-02). My first idea ("move them all") was wrong because the system cannot know the owner's intent.
- **Real data breaks simple models.** A single "materials" field looked fine on paper but could not describe real crafts (→ parts).
- **Ranges hide gaps.** Writing "FR-09–FR-15" hid two missing requirements; explicit IDs and a traceability script fixed it.
- **Elicitation first.** Requirements written close to the code had to be reworked; doing elicitation and analysis first would have been cheaper.

## 8. Plan to the final milestone

| Week | Work |
| --- | --- |
| 1 | Finish design: architecture (component + deployment, ADRs), ER diagram, wireframes; decide Q-1 |
| 2 | CR-01/CR-02 in code (move linked craft on approval, notice in form); multiple photos |
| 3 | Reviews and ratings; report content + moderator UI |
| 4 | Automated tests from acceptance criteria and state transitions; Playwright E2E for the main flows |
| 5 | Move photos to object storage, final deployment, traceability matrix with Design / Code / Test columns, final report |

## 9. AI usage summary for this period

| Tool | Task | Reliance | Validation |
| --- | --- | --- | --- |
| Claude Code | Deployment setup (Docker, Render, PostgreSQL settings), OpenAPI docs, demo seed command | High (generated code) | Ran tests, ran the production config locally, checked endpoints, deployed |
| Claude Code | Photo storage fix, detail page, parts feature | High | Tests added and run; checked in the live system |
| Claude Code | Requirements re-engineering, UML diagrams (PlantUML), traceability script | Medium–high (drafts) | Reviewed every document; I found and corrected a wrong assumption in the AI's proposal (became CR-02) |
| Claude Code | Drafting this review | Medium | Checked each claim against the code, tests and commits |

All AI output was reviewed, run and tested before merging; details in [AI_USAGE.md](https://github.com/AnilBASARAN/SWE573-SoftwareDevelopmentAssignment/blob/main/AI_USAGE.md).
