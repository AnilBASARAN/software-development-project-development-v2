# Change Requests

After the requirements were baselined (v1.1), every change goes through **change control**:
change request → impact analysis → decision → update → traceability check → changelog.

| ID | Title | Issue | Status | Version |
| --- | --- | --- | --- | --- |
| CR-01 | Approved category suggestion moves its craft automatically | #50 | Implemented | v1.2 |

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
