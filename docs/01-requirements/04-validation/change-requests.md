# Change Requests

After the requirements were baselined (v1.1), every change goes through **change control**:
change request → impact analysis → decision → update → traceability check → changelog.

| ID | Title | Issue | Status | Version |
| --- | --- | --- | --- | --- |
| CR-01 | Approved category suggestion moves its craft automatically | #50 | Implemented | v1.2 |
| CR-02 | Crafts placed in *Other* without a suggestion are left to their owners | #52 | Implemented | v1.3 |

---

## CR-01 — Approved category suggestion moves its craft automatically

| | |
| --- | --- |
| **Raised** | 2026-12-01, during the design review of the UC-13 activity diagram (#42) |
| **Raised by** | Product owner |
| **Type** | Defect in the requirements (missing rule) |
| **Priority** | Must, release R1 |

### Problem (example)
1. A user adds the craft **Axe**. No category fits, so they select **Other** and suggest **"Throwable"** (UC-06, extension 4a).
2. The craft is published immediately under *Other*, and the suggestion is *Pending* (CF-2: contribution is never blocked by moderation).
3. A moderator approves "Throwable". The category is created, but **Axe stays in *Other***.
4. In v1.1, the moderator had to find Axe and move it by hand (UC-14). The activity diagram asked the moderator: *"Crafts in Other belong to the new category?"*

**Root cause:** `CategorySuggestion` had **no association** to the craft it was submitted with. The system had the information at submission time, but it did not keep it.

**Who decides?** In v1.1, nobody reliably did: it depended on the moderator remembering. In v1.2, the **user** decides when submitting (they choose *Other* + suggestion for *this* craft), the **moderator** decides only about the suggestion, and the **system** applies the consequence.

### Impact analysis
Found with the [traceability matrix](traceability-matrix.md), starting from FR-22/FR-23:

| Artefact | Change |
| --- | --- |
| FR-22 | Suggestion is made while creating/editing a craft and is **linked** to it |
| FR-23 | Moderator can also **map** a suggestion to an existing category |
| **FR-32 (new)** | On approval/mapping, move the linked craft if it is **still in Other** |
| FR-24 | Clarified: manual re-categorisation is for crafts without a suggestion |
| Glossary | *Category suggestion* definition |
| US-19 (#30) | AC1 changed; new AC3 (auto move), AC4 (owner changed category → not moved) |
| US-20 (#31) | New AC4 (map to existing) |
| US-21 (#32) | "so that" clarified |
| UC-06 | Extension 4a: suggestion linked to the craft |
| UC-13 | New step 5 (auto move); 3a, 4a, 5a, 5b revised |
| Domain model, class diagram | New association `CategorySuggestion → Craft [0..1]`; `resultingCategory`; operation `mapTo()` |
| Activity diagram UC-13 | Automatic move by the system; "map to existing" branch |
| Activity diagram UC-06 | "Suggest a new category" sets *Other* automatically and shows the notice |
| Code / tests | Not written yet (M3), so there is **no rework cost**. This is why finding it during design is cheap. |

### User interface rule (added during the CR review)
The user cannot be expected to know this process. Therefore:
- The form offers **"Suggest a new category"** instead of asking the user to pick *Other* themselves. Choosing it **sets the category to *Other* automatically**.
- A notice explains: *"Your craft will be listed under Other until a moderator approves your category. It will then be moved automatically."*

This is part of FR-22 (v1.2) and US-19 AC1. It supports NFR-03 (quick contribution) and NFR-04 (clear messages).

### Edge cases decided

| Case | Behaviour |
| --- | --- |
| Approved | New category created; linked craft moved if still in *Other* |
| Approved with corrected name ("Throwable" → "Throwing tools") | Same, with the corrected name |
| Same name already exists / means an existing category | Moderator **maps** it; no new category; craft moved to the existing one |
| Owner changed the category in the meantime | Craft **not** changed: the owner's latest decision wins |
| Rejected | Craft stays in *Other* |
| Linked craft was deleted | Suggestion stays valid (association `0..1`); approving just creates the category |

### Decision
**Accepted** (low effort: one association and one rule; high value: crafts no longer get "lost" in *Other*).

---

## CR-02 — Crafts placed in *Other* without a suggestion are left to their owners

| | |
| --- | --- |
| **Raised** | 2026-12-01, review of CR-01 |
| **Raised by** | Product owner |
| **Type** | Wrong assumption in a requirement and a design decision |
| **Priority** | Must (simplification, no new effort) |

### Problem (example)
- **Ahmet** adds *Throwing knife*. No category fits, so he simply chooses **Other**. He does **not** suggest a category.
- **Mehmet** adds *Axe* and suggests **Throwable**. A moderator approves it, and the Axe moves automatically (CR-01).
- In v1.2, the moderator was still asked after every approval: *"Do other crafts in Other belong to the new category?"* (UC-13 ext. 5b → «extend» UC-14).

### Why this was wrong
1. **The system does not know the answer.** CR-01 only works because Mehmet *expressed* his intent by suggesting the category. Ahmet expressed nothing except "Other".
2. **It is not the moderator's decision.** Ahmet chose *Other* himself and may prefer to keep it.
3. **It does not scale.** Checking every craft in *Other* after every approval costs moderator time that grows with the size of *Other* × the number of approvals.

CR-01's text also claimed that "the system already knew the answer". That was true only for case 1, the linked craft. The decision node mixed two different cases.

### Change
| Artefact | Change |
| --- | --- |
| FR-24 | Moderator re-categorisation only to **correct wrong classifications** (e.g. after a report). It is not a sweep of *Other*. |
| Won't have | *Notify owners of crafts in Other when a new category is approved* (needs a notification subsystem) |
| US-21 (#32) | "so that" and AC1 changed; new AC2 (crafts in *Other* are not changed by an approval) |
| UC-13 | Extension 5b removed |
| UC-14 | No longer an «extend» of UC-13; a brief, standalone moderator use case |
| Use case diagram | Extension point *suggestion approved* and the «extend» arrow removed |
| Activity diagram UC-13 | Moderator decision "Other crafts belong here?" removed; note added |
| Design doc (activity diagrams) | Review finding rewritten: two cases, "who has the information?" |

### Who decides now?

| Craft | Decides | How |
| --- | --- | --- |
| Submitted **with** a suggestion (Mehmet's Axe) | The owner, at submission | System moves it on approval (FR-32) |
| Put in *Other* **without** a suggestion (Ahmet's knife) | The owner, at any time | Edits the craft and picks the new category (FR-18) |
| Wrongly classified (e.g. reported) | The moderator | UC-14 / FR-24 |

### Decision
**Accepted.** It removes work instead of adding it. A future notification feature is recorded as *Won't have (this time)*.
