# Prioritisation

The project has 24 needs but one developer and one semester (constraint C-1, conflict CF-5).
We prioritise with three complementary tools:

1. **Value vs effort**: where is the best return?
2. **Kano model**: how does each feature affect satisfaction?
3. **MoSCoW**: the final decision, mapped to releases.

## 1. Value vs effort

- **Value (1–5)** comes from the evidence: number of sources, survey score and workshop votes ([raw-needs.md](../01-elicitation/raw-needs.md)).
- **Effort (1–5)** is a rough developer estimate. 1 means a model field, 5 means a new subsystem.

| Need | Short name | Value | Effort |
| --- | --- | :-: | :-: |
| N-01 | Browse without account | 5 | 1 |
| N-02 | Map / location discovery | 5 | 3 |
| N-03 | Search & filter | 5 | 2 |
| N-04 | Story & cultural background | 4 | 1 |
| N-05 | Process & materials | 5 | 1 |
| N-06 | Photo (one) | 5 | 2 |
| N-06b | Multiple photos | 3 | 2 |
| N-08 | Approximate location | 5 | 1 |
| N-09 | Quick contribution (mobile form) | 4 | 3 |
| N-10 | Edit / delete own entries | 4 | 2 |
| N-11 | Only owner edits | 4 | 2 |
| N-12 | Ratings & reviews | 5 | 3 |
| N-13 | Moderated categories | 4 | 3 |
| N-14 | Free tags | 3 | 2 |
| N-15 | Report & remove | 3 | 3 |
| N-16 | Mobile-friendly | 5 | 2 |
| N-17 | Multilingual content | 3 | 4 |
| N-18 | Contact & opening hours | 3 | 1 |
| N-19 | Route planning | 1 | 5 |
| N-20 | Weight & size | 3 | 1 |
| N-21 | Maker & where to buy | 3 | 1 |
| N-22 | Simple first-time use | 4 | 2 |
| N-23 | Account & data security | 5 | 2 |
| N-24 | "Visitors can watch" flag | 2 | 1 |

```mermaid
quadrantChart
    title Value vs effort
    x-axis Low effort --> High effort
    y-axis Low value --> High value
    quadrant-1 Big bets
    quadrant-2 Quick wins
    quadrant-3 Fill-ins
    quadrant-4 Money pit
    N-01: [0.08, 0.92]
    N-05: [0.14, 0.86]
    N-08: [0.2, 0.95]
    N-04: [0.12, 0.7]
    N-18: [0.08, 0.5]
    N-20: [0.15, 0.45]
    N-21: [0.22, 0.52]
    N-24: [0.12, 0.3]
    N-03: [0.3, 0.9]
    N-23: [0.36, 0.96]
    N-16: [0.42, 0.9]
    N-06: [0.34, 0.84]
    N-22: [0.27, 0.66]
    N-10: [0.33, 0.72]
    N-11: [0.39, 0.7]
    N-14: [0.4, 0.5]
    N-12: [0.55, 0.88]
    N-02: [0.62, 0.92]
    N-09: [0.55, 0.7]
    N-13: [0.64, 0.72]
    N-15: [0.6, 0.48]
    N-17: [0.75, 0.5]
    N-19: [0.92, 0.1]
```

**Reading:** the top-left quadrant (*quick wins*) is almost all content fields and privacy. Map, contribution form, categories and reviews are *big bets*: valuable but costly, so they need their own issues. Route planning is the clear *money pit*.

## 2. Kano model

| Category | Meaning | Features |
| --- | --- | --- |
| **Must-be (basic)** | Expected. Users don't ask for it, but they are very dissatisfied if it is missing. | Browse & search (N-01, N-03), photos (N-06), edit own entries (N-10/11), security (N-23), mobile (N-16) |
| **Performance (one-dimensional)** | The more, the better. | Map discovery (N-02), reviews (N-12), quick contribution (N-09), information completeness (N-18, N-20, N-21) |
| **Attractive (delighters)** | Not expected; creates enthusiasm. | Production process & story (N-04, N-05), "visitors can watch" (N-24), luggage-friendly size info (N-20) |
| **Indifferent** | Users don't care much. | Route planning (N-19, survey 13%) |
| **Reverse** | Some users are *dissatisfied* if present. | Exact home address (N-08 inverted, survey 7%) |

> Over time, delighters become must-be features. The map was a delighter in 2010; today a location app without a map is unacceptable.

## 3. MoSCoW decision

| Priority | Definition (DSDM) | Needs | Release |
| --- | --- | --- | --- |
| **Must have** | Without it the release is not viable, illegal or unsafe | N-01, N-02, N-03, N-04, N-05, N-06, N-08, N-09, N-10, N-11, N-13, N-16, N-22, N-23 (+ N-07 through its parts) | **R1 – MVP (M3)** |
| **Should have** | Important but not vital; there is a workaround | N-14 tags, N-20 weight & size | R1 – MVP (M3) |
| | | **N-12 reviews**, N-15 report & remove, N-18 contact & hours, N-21 maker & where to buy, N-06b multiple photos | **R2 – Final (M4)** |
| **Could have** | Nice to have; first to drop if time is short | N-24 "visitors can watch" flag, "near me" via browser location | R2 if time allows |
| **Won't have (this time)** | Agreed **not** to deliver in this project | N-19 route planning, N-17 multilingual content (UI is English; contributors may write in any language), exact location for businesses, online payment | Future |

**Effort check** (DSDM guideline: Musts ≈ 60% of effort):
- Must = 27 effort points out of 45 for Must + Should + Could, which is **60%**. ✔
- If R2 runs late, the Shoulds and Coulds are the buffer; the Musts are safe.

### Why are reviews (N-12) not a *Must*, even though 93% rated them important?
- The MVP is still **viable without reviews**: users can discover and contribute crafts.
- Reviews are only useful once there is **content to review**, so they deliver value after the MVP.
- They are the **first Should** of release R2.

This is the typical exam point: **importance ≠ priority**. Priority also depends on dependencies, effort and timing.

## 4. Release plan

```mermaid
gantt
    title Release plan
    dateFormat YYYY-MM-DD
    axisFormat %d %b
    section M1-M2
    Requirements & design          :done,    m1, 2026-10-01, 2026-12-07
    section R1 MVP (M3)
    Accounts & security (N-23)     :         r1a, 2026-12-07, 4d
    Craft CRUD + ownership (N-04,05,06,09,10,11) :r1b, after r1a, 7d
    Location & map (N-02, N-08)    :         r1c, after r1b, 5d
    Categories, tags, search (N-03,13,14) :  r1d, after r1c, 6d
    section R2 Final (M4)
    Reviews (N-12)                 :         r2a, after r1d, 5d
    Report & moderation (N-15)     :         r2b, after r2a, 3d
    Contact, maker, photos (N-18,21,06b) :   r2c, after r2b, 4d
    Deployment & presentation      :         r2d, after r2c, 4d
```

---

## Exam Notes

- **MoSCoW:** **M**ust, **S**hould, **C**ould, **W**on't (this time). From DSDM.
  - "Won't" is an explicit **agreement**, not a rejection. It manages expectations and prevents scope creep.
  - Guideline: Musts ≤ 60% of effort, so the Shoulds and Coulds act as **contingency**.
- **Kano model:** must-be, performance (one-dimensional), attractive, indifferent, reverse. Features **move over time** from attractive to must-be.
- **Value vs effort (2×2):**
  - Quick wins first.
  - Big bets are planned carefully.
  - Fill-ins are done when there is time.
  - The money pit is avoided.
- Other techniques to know by name:
  - **100-dollar test** (cumulative voting).
  - **Numerical assignment** (high, medium, low).
  - **AHP** (pairwise comparison).
  - **Wiegers' value/cost/risk** method.
- **Importance ≠ priority.** Dependencies, risk, cost and release timing also decide the order.
