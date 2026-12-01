# State Machine Diagrams

A **state machine diagram** describes the **life cycle of one object**:
- the **states** it can be in;
- the **events** that make it change state;
- the **conditions** (guards) under which a change is allowed;
- the **actions** executed on the way.

We model a state machine for every class whose `status` attribute is an enumeration in the class diagram.

| Class | Enumeration in the class diagram | Diagram |
| --- | --- | --- |
| `CategorySuggestion` | `SuggestionStatus { PENDING, APPROVED, REJECTED }` | §1 |
| `Craft` | `CraftStatus { PUBLISHED, HIDDEN }` + category *Other* or not | §2 |
| `Report` | `ReportStatus { OPEN, CLOSED }` + `ReportResolution { HIDDEN, DISMISSED }` | §3 |

**Transition syntax:** `event [guard] / action`. For example, `approve(by, name) [name not taken] / create Category` means: *when* `approve` happens, *if* the name is not taken, *then* create the category and change state.

---

## 1. CategorySuggestion

![State machine: CategorySuggestion](diagrams/state-category-suggestion.svg)

*Source: [diagrams/state-category-suggestion.puml](diagrams/state-category-suggestion.puml)*

| Element | Example | Meaning |
| --- | --- | --- |
| **Two transitions to the same state** | `approve(...)` and `mapTo(...)` both lead to *Approved* | Different events, same result state (FR-23, CR-01) |
| **Guard** | `[name not taken]` | The transition fires only if the condition is true |
| **Internal transition** | In *Pending*: `approve(name) [category name exists] / reply 409` | The event is handled, but the object **stays** in *Pending*, without exit/entry actions |
| **Entry action** | *Approved*: `entry / moveLinkedCraft()` | Runs **every time** the state is entered, whichever transition leads there. That's why `moveLinkedCraft()` is an entry action: it must run after both `approve` and `mapTo`. |
| **Terminal states** | *Approved*, *Rejected* | No outgoing transitions. The object still exists as history; it is **not** destroyed, so there is no final state (●) |

This diagram is the **contract** for the implementation. Any call that is not in the diagram must be refused. For example, `approve()` on a *Rejected* suggestion is illegal, so the API must reject it. In M3 we will write a test for each transition and each illegal call.

## 2. Craft: orthogonal regions

![State machine: Craft](diagrams/state-craft.svg)

*Source: [diagrams/state-craft.puml](diagrams/state-craft.puml)*

A craft has two properties that change **independently**:
- **Visibility:** *Published* ⇄ *Hidden* (moderation, FR-30)
- **Classification:** *InOther* ⇄ *Classified* (category, FR-21, FR-24, FR-32)

Drawing them as one flat machine would need **2 × 2 = 4 combined states** (Published+InOther, Published+Classified, Hidden+InOther, Hidden+Classified), and every transition would have to be drawn twice. With **orthogonal (concurrent) regions** inside the composite state *Existing*, each region is drawn once. The object is always in **one state of each region at the same time**.

| Element | Example | Meaning |
| --- | --- | --- |
| **Composite state** | *Existing* | Contains sub-states. `delete()` leaves it from **any** sub-state, so it is drawn only once. |
| **Orthogonal regions** | separated by the dashed line | Concurrent, independent sub-machines |
| **Choice pseudo-state** | ◇ after the initial state of *Classification* | Dynamic branch: the guard decides the first state (`[category = Other]` / `[else]`) |
| **Self-transition** | *Classified* → *Classified* `changeCategory(c) [by moderator]` | Leaves and re-enters the state (exit and entry actions run) |
| **Final state** | ◉ after `delete()` | The object is **destroyed**. Its composed photos, reviews and reports go with it. |
| **CR-01 / CR-02 in the model** | *InOther* → *Classified* on `suggestionApproved(c) [this craft is linked]` | Only the linked craft moves. There is no transition for unlinked crafts; they move only when the owner edits them. |

### Open question found while modelling: Q-1
*Hidden* has **no outgoing transition** except deletion. Once a moderator hides a craft, nothing can bring it back, even if the report was wrong or the owner fixed the content.
The requirements (FR-30) only say "hide or dismiss". They don't say whether hiding can be undone. A state machine makes such **missing transitions** visible immediately.
→ Decision needed: add *Hidden* → *Published* (`restore()` by moderator) as a change request, or record it as *Won't have*.

## 3. Report

![State machine: Report](diagrams/state-report.svg)

*Source: [diagrams/state-report.puml](diagrams/state-report.puml)*

| Element | Example | Meaning |
| --- | --- | --- |
| **Do activity** | *Open*: `do / listed for moderators` | An ongoing activity **while** in the state (in contrast to entry/exit, which are instantaneous) |
| **Composite state with sub-states** | *Closed* = { *Craft hidden*, *Dismissed* } | Shared behaviour (`entry / handledBy = moderator`) is written once on the composite |
| **Send action** | `hideCraft(by) / send craft.hide()` | Sends an **event to another object's** state machine: it triggers *Published* → *Hidden* in the *Craft* machine |
| **Final state from any state** | `craftDeleted` | Because of **composition** (Craft ◆ Report), a report cannot outlive its craft |

---

## Consistency with the other models
- States = **enumeration literals** in the class diagram. Transitions = **operations** (`approve`, `mapTo`, `reject`, `hide`, `hideCraft`, `dismiss`).
- The transitions of `CategorySuggestion` = the status changes in the **System** swimlane of the UC-13 activity diagram, and the messages `approve()` / `moveLinkedCraft()` in the sequence diagram.
- The final states follow the **composition** decisions in the class diagram.

---

## Exam Notes

| Element | Notation | Meaning |
| --- | --- | --- |
| **State** | Rounded rectangle | A condition during the object's life in which it satisfies some condition, performs an activity or waits for an event |
| **Initial pseudo-state** | ● | Where the machine starts |
| **Final state** | ◉ | The machine (object) ends |
| **Transition** | Arrow labelled `event [guard] / action` | All three parts are optional |
| **entry / exit / do** | Inside the state | Run on entering / on leaving / continuously while in the state |
| **Internal transition** | `event [guard] / action` inside the state | Handles an event **without** leaving the state (no exit/entry) |
| **Self-transition** | Arrow from a state to itself | **Leaves and re-enters** the state (exit and entry run) |
| **Composite state** | State with nested states | Hierarchy: a transition from the composite applies to all sub-states |
| **Orthogonal regions** | Composite divided by dashed lines | Concurrent sub-states (the object is in one state per region) |
| **Choice** ◇ | Diamond | Dynamic decision based on guards |
| **History** (H) / deep history (H*) | Circle with H | Return to the **last active** sub-state when re-entering a composite |

**Event types:**
- **Call event:** an operation is called, e.g. `approve()`.
- **Signal event:** an asynchronous message arrives, e.g. `craftDeleted`.
- **Change event:** `when(condition)`, fires when a condition becomes true.
- **Time event:** `after(30 days)` (relative) or `at(date)` (absolute).

**Internal vs self-transition** is a classic exam question. A self-transition runs the **exit and entry actions**; an internal transition does **not**.

**State machine vs activity diagram:**
- A state machine models **one object** and waits for **events**: "what can happen to it?"
- An activity diagram models a **process**, possibly across many objects, and shows a flow of **actions**: "what is done, in which order?"

**Why model states?** To find **missing transitions** (Q-1), **illegal calls** (approve a rejected suggestion), and to derive **test cases**: one test per transition, plus tests that illegal events are refused (*state-based testing*).
