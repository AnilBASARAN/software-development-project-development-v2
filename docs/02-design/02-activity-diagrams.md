# Activity Diagrams

An **activity diagram** shows the **flow of control** in a process: which actions happen, in which order, with which decisions, loops and parallel paths.
**Swimlanes** (partitions) show **who** performs each action.
We derive the diagrams directly from the main success scenario and the extensions of the fully dressed use cases (M1).

## 1. UC-06 Add craft

![Activity diagram: Add craft](diagrams/activity-add-craft.svg)

*Source: [diagrams/activity-add-craft.puml](diagrams/activity-add-craft.puml)*

### From use case to activity diagram

| Use case UC-06 | Activity diagram element |
| --- | --- |
| Steps 1–2 (select "Add craft", show form) | Actions in the *Registered User* and *Web App* lanes |
| Steps 3, 5, 6 (enter data, set location, add photo) | **Fork / join**: the three tasks are independent and can be done **in any order** |
| Extension 4a (no suitable category → *Other* + suggestion) | **Decision** `Suitable category exists?` and **merge** |
| Steps 8–9 + extensions 9a/9b (submit, validate, correct errors) | **Loop** (`repeat … while`): back to *Submit form* while the input is invalid |
| Step 10 (round, store, owner) | Actions in the *API* lane; rounding happens **before** saving (FR-12) |
| Extension \*a (cancel at any time) | Note. In full UML this would be an **interruptible activity region** |
| Step 11 (show details) | Last action, then the **activity final** node |

### Why fork/join here?
Entering text, picking a location and choosing a photo are **independent**. A fork does *not* mean that the three happen at the same moment. It means that their **order does not matter** and that all three must be finished (**join**) before the user continues. On a phone, a user can take the photo first and type later.

### Why three swimlanes?
The lanes make the **responsibility** of each part visible, and they prepare the next steps:
- The lane borders are exactly the points where **messages** are sent. These become the sequence diagram (#43).
- Validation sits in the *API* lane. This shows NFR-05: client-side checks are a convenience; the **server** decides.

## 2. UC-13 Moderate category suggestions

![Activity diagram: Moderate category suggestions](diagrams/activity-moderate-categories.svg)

*Source: [diagrams/activity-moderate-categories.puml](diagrams/activity-moderate-categories.puml)*

| Use case UC-13 | Activity diagram element |
| --- | --- |
| Step 5 (repeat until finished) + extension 2a (no pending suggestions) | **Loop** (`while`) with the guard `Pending suggestion left and moderator continues?`. If none are pending, the loop is skipped. |
| Step 3 / extension 3a (approve or reject) | **Decision** `Decision?` with guards *approve* / *reject* |
| Extension 3b (correct name) | Optional action before approving |
| Extension 4a (name already exists) | Nested decision. The suggestion **stays PENDING**, so the moderator sees it again and can reject it. |
| Extension 4b (re-categorise crafts, UC-14 «extend») | Optional decision after approval |

The status changes (`PENDING → APPROVED / REJECTED`) in the *System* lane are exactly the **transitions** of the state machine for `CategorySuggestion` (#44).

---

## Exam Notes

| Element | Notation | Meaning |
| --- | --- | --- |
| **Initial node** | ● filled circle | Where the flow starts (one token) |
| **Action** | Rounded rectangle | One step of work |
| **Control flow** | Arrow | Order of actions |
| **Decision** | ◇ one incoming, several outgoing flows | Exactly **one** branch is taken, chosen by **guards** `[condition]` |
| **Merge** | ◇ several incoming, one outgoing flow | Brings alternative branches together. It does **not** wait. |
| **Fork** | Thick bar, one in → many out | Starts **concurrent** flows (all branches run) |
| **Join** | Thick bar, many in → one out | **Waits** until **all** incoming flows have arrived (synchronisation) |
| **Activity final** | ◉ bullseye | Ends the **whole** activity (all flows) |
| **Flow final** | ⊗ circle with X | Ends only **that** flow; other flows continue |
| **Swimlane / partition** | Vertical or horizontal lane | Who is responsible for the action |
| **Object node** | Rectangle `[state]` | Data/object passed between actions (e.g. `Craft [created]`) |
| **Interruptible region** | Dashed rounded box + lightning arrow | An event (e.g. *cancel*) aborts everything inside |

- **Decision vs fork:** a decision takes **one** path; a fork takes **all** paths.
- **Merge vs join:** a merge continues as soon as **any** flow arrives; a join waits for **all** flows.
- **Guards** on the branches of a decision must be **mutually exclusive** and **complete** (cover all cases), e.g. `[yes]` / `[no]`.
- The semantics are based on **tokens** (Petri nets): a fork copies the token, and a join consumes one token from each incoming flow.
- **Activity vs sequence diagram:**
  - An activity diagram shows **what** happens and in which **order**, with decisions and parallelism.
  - A sequence diagram shows **which objects** send **which messages**.
- **Activity vs state machine:** an activity diagram models a **process**; a state machine models the **life cycle of one object**.
- Activity diagrams are also used to model **business processes** (like BPMN) and **algorithms** (like a flowchart, but with concurrency).
