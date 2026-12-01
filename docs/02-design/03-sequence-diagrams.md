# Sequence Diagrams

A **sequence diagram** shows how objects **collaborate** in one scenario: which object sends which **message** to which other object, in which **time order**.
Time runs **top to bottom**; each participant has a vertical **lifeline**.

Our sequence diagrams connect three earlier models:
- The **use case** gives the scenario and its alternatives.
- The **activity diagram** swimlanes give the participants on each side of a message.
- The **class diagram** gives the objects and operations (`fromExact()`, `approve()`, `moveLinkedCraft()`).

Participants follow the **boundary – control – entity** (BCE / Jacobson) stereotypes:

| Stereotype | Icon | In our system |
| --- | --- | --- |
| **Boundary** | circle with a vertical line | React pages and forms: the user interface |
| **Control** | circle with an arrow | Django views/viewsets and serializers: they coordinate the scenario |
| **Entity** | circle with an underline | Domain objects from the class diagram (`Craft`, `Tag`, `CategorySuggestion`) |
| Database | cylinder | PostgreSQL |

---

## 1. UC-05 Log in / log out

![Sequence diagram: log in / log out](diagrams/sequence-login.svg)

*Source: [diagrams/sequence-login.puml](diagrams/sequence-login.puml)*

| What to notice | Where |
| --- | --- |
| **`alt` fragment** with two guards: credentials valid / invalid | Messages 8–16 |
| **Self-message** `check_password()`: the password is compared to the **hash** (NFR-12) | Message 6 |
| The same error for an unknown username and for a wrong password (security) | Note at message 15 |
| **Destruction** of the token object (✕ at the end of its lifeline) | Message 22 |
| **Sections** `== Log in ==` / `== Log out ==` | Separators |

## 2. UC-06 Create craft

![Sequence diagram: create craft](diagrams/sequence-create-craft.svg)

*Source: [diagrams/sequence-create-craft.puml](diagrams/sequence-create-craft.puml)*

| What to notice | Requirement |
| --- | --- |
| **Asynchronous message** (open arrowhead) from the form to the API: `fetch()` does not block the UI | NFR-03 (usability) |
| Outer **`alt`**: no valid token → **401** (authentication) | NFR-13 |
| Inner **`alt`**: invalid data → **400** with errors per field. Validation happens on the **server**. | NFR-05, NFR-04 |
| **`group transaction.atomic`**: the craft, photo, tags and suggestion are saved **all or nothing** | UC-06 minimal guarantee |
| `ApproximateLocation.fromExact()` is called **before** the craft is created | FR-12 (CF-1) |
| **Object creation** `<<create>>`: the `craft : Craft` lifeline starts at the message that creates it | FR-09, FR-17 |
| **`loop`** over the tags: `getOrCreate()` reuses existing tags | FR-25 |
| **`opt`**: a suggestion is created only if the user suggested a category, and it is **linked to the craft** | FR-22 (CR-01) |

## 3. UC-13 Approve category suggestion

![Sequence diagram: approve category suggestion](diagrams/sequence-approve-suggestion.svg)

*Source: [diagrams/sequence-approve-suggestion.puml](diagrams/sequence-approve-suggestion.puml)*

| What to notice | Requirement |
| --- | --- |
| **`alt`**: not a moderator → **403** (authorisation is checked on the server) | NFR-13 |
| The business logic lives in the **entity** (`s.approve()`), not in the view. The view only coordinates. | Design principle: *information expert* |
| **`alt`**: duplicate name → **409 Conflict**; the UI offers *Map to existing* | FR-23 |
| **Nested activation**: `moveLinkedCraft()` is a self-call inside `approve()` | FR-32 (CR-01) |
| **`opt`**: the linked craft is moved **only if it is still in Other** | FR-32, CR-02 |

---

## How the diagrams changed the design
- Drawing *Create craft* showed that the suggestion must be stored **in the same transaction** as the craft. Otherwise, a failed photo upload could leave behind a suggestion linked to a craft that doesn't exist. This led to the `transaction.atomic` group.
- Drawing *Approve* showed that a duplicate name needs its own HTTP status (**409**), so the UI can offer *Map to existing* instead of a generic error.
- Putting `approve()` on the `CategorySuggestion` entity (instead of in the view) keeps the rule from FR-32 in **one place**. It can be tested without HTTP in M3.

---

## Exam Notes

| Element | Notation | Meaning |
| --- | --- | --- |
| **Lifeline** | Participant box + dashed vertical line | An object/role existing over time |
| **Activation bar** (execution specification) | Thin rectangle on a lifeline | The object is busy executing an operation |
| **Synchronous message** | Solid line, **filled** arrowhead → | The sender **waits** for the reply (method call) |
| **Asynchronous message** | Solid line, **open** arrowhead ⇀ | The sender **does not wait** (event, message queue, `fetch()`) |
| **Reply / return** | **Dashed** line, open arrowhead | Return value of a synchronous call |
| **Self-message** | Arrow back to the same lifeline | An object calls its own operation |
| **Create message** | Arrow to the participant box, `<<create>>` | The lifeline **starts** where the object is created |
| **Destruction** | ✕ at the end of a lifeline | The object is destroyed |
| **Found / lost message** | Message from / to a filled circle | Sender / receiver unknown or outside the diagram |

**Combined fragments** (the boxes with an operator in the corner):

| Operator | Meaning | Similar to | Our example |
| --- | --- | --- | --- |
| **`alt`** | Alternatives: exactly **one** operand runs, chosen by **guards** `[…]` | `if / else if / else` | valid / invalid login |
| **`opt`** | Optional: runs **only if** the guard is true | `if` without `else` | create a suggestion if one was given |
| **`loop`** | Repeats while the guard holds / for each element | `for` / `while` | for each tag |
| **`par`** | Operands run **in parallel** | threads | — |
| **`break`** | Runs the operand and then **leaves** the enclosing fragment | `break` / early exit | — |
| **`critical`** | Atomic region, cannot be interleaved | lock | (similar to our transaction group) |
| **`ref`** | Refers to **another** sequence diagram | function call | — |
| **`neg`** / **`assert`** | Invalid / required interaction | — | — |

- **`alt` vs `opt`:** `opt` is an `alt` with only one operand.
- **Sequence vs communication diagram:** same information. A sequence diagram emphasises **time order**; a communication diagram emphasises **links** and uses numbered messages (1, 1.1, 1.2).
- **Sequence vs activity diagram:** a sequence diagram shows **who sends which message to whom**; an activity diagram shows the **flow of actions and decisions**.
- A sequence diagram shows **one scenario** (or a few, with `alt`/`opt`). Don't try to show every path in one diagram.
- Messages should correspond to **operations** in the class diagram. This consistency check (*model validation*) is a common exam question.
