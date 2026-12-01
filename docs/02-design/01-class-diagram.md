# Domain Model and Class Diagram

We model the structure in two steps:

1. **Domain model (conceptual):** the real-world concepts and their relationships. No types, no methods. It is understandable by stakeholders.
2. **Design class diagram:** the same structure as software. It adds types, visibility, operations, enumerations and constraints, and maps 1:1 to the Django models in M3.

---

## 1. Finding the classes: noun/verb analysis

We underline the **nouns** in the glossary, use cases and FRs, and then filter them.

| Noun found | Decision | Reason |
| --- | --- | --- |
| craft, craft entry | **Class `Craft`** | Synonyms (glossary): one class |
| visitor | ✘ not a class | Not stored; a visitor is simply "no logged-in user" |
| registered user, owner, contributor, author, reporter | **Class `User`** | Roles in associations (*owner*, *author*, …), not separate classes |
| moderator | **Attribute `User.isModerator`** | A role that can change at runtime (see §4.1) |
| maker | **Attribute `Craft.makerName`** | Only a name is needed; makers have no accounts (CF-3) |
| category | **Class `Category`** | Has its own identity and life cycle; moderated |
| category suggestion | **Class `CategorySuggestion`** | Has a status and a life cycle (state machine in #44) |
| tag | **Class `Tag`** | Shared between crafts, reused (FR-25) |
| photo | **Class `Photo`** | Up to five per craft, with `isMain` (FR-16) |
| location, latitude, longitude, location name | **Data type `ApproximateLocation`** | A value without identity (see §4.3) |
| materials, production process, weight, volume, opening hours | **Attributes of `Craft`** | Simple values |
| review, rating, comment | **Class `Review`** + attributes | Review has identity and an author |
| report, reason | **Class `Report`** + enum `ReportReason` | Has a status and a resolution |
| map, marker, page, form, button | ✘ not domain classes | User-interface concepts (design of the frontend) |
| OpenStreetMap | ✘ | External system |

**Verbs** become **operations** or **associations**: *owns*, *classifies*, *approve*, *reject*, *hide*, *dismiss*, *suggest*, *writes*.

---

## 2. Domain model

![Domain model](diagrams/domain-model.svg)

*Source: [diagrams/domain-model.puml](diagrams/domain-model.puml)*

How to read the associations (always read **from one class, through the multiplicity at the other end**):

| Association | Read as |
| --- | --- |
| User `1` — `0..*` Craft *owns* | A user owns zero or more crafts. Each craft is owned by exactly one user. |
| Category `1` ◇— `0..*` Craft | Each craft belongs to exactly one category (FR-21). A category groups many crafts. |
| Craft `1` ◆— `1..5` Photo | A craft has 1 to 5 photos (FR-10 requires one; FR-16 allows up to five). A photo belongs to exactly one craft. |
| Craft `0..*` — `0..10` Tag | A craft has up to 10 tags (FR-25). A tag can label many crafts (many-to-many). |
| CategorySuggestion `0..*` — `0..1` Category | An approved suggestion results in one category. A pending or rejected one results in none. |
| CategorySuggestion `0..*` — `0..1` Craft *submitted with* | A suggestion is linked to the craft it was made for (`0..1`: the craft may be deleted later). *(v1.2, CR-01)* |

---

## 3. Design class diagram

![Design class diagram](diagrams/class-diagram.svg)

*Source: [diagrams/class-diagram.puml](diagrams/class-diagram.puml)*

### Notation used

| Notation | Meaning | Example |
| --- | --- | --- |
| `-` / `+` / `#` / `~` | Visibility: private / public / protected / package | `- passwordHash`, `+ approve()` |
| `name : Type [0..1]` | Attribute with type and multiplicity. `[0..1]` = optional. | `weightGrams : Decimal [0..1]` |
| `= value` | Default value | `status : CraftStatus = PUBLISHED` |
| `{…}` | Constraint | `{unique}`, `rating : int {1..5}` |
| `/name` | **Derived attribute**: computed, not stored | `/averageRating` |
| underlined | **Static** (class-level) operation | `ApproximateLocation.fromExact()` |
| `<<enumeration>>` | Fixed set of literal values | `CraftStatus { PUBLISHED, HIDDEN }` |
| `<<dataType>>` | A value type without identity | `ApproximateLocation` |
| Solid arrow → | **Navigability**: the source knows the target | `Craft → User` (a craft knows its owner) |
| Dashed arrow ⇢ | **Dependency**: uses the type | `Report ⇢ ReportReason` |
| Role name at the end | Name of the association end, which becomes the attribute in code | `owner`, `author`, `decidedBy` |

### Operations and the requirements they realise

| Operation | Requirement | Behaviour |
| --- | --- | --- |
| `ApproximateLocation.fromExact(lat, lon, name)` | FR-12, NFR-16 | Rounds to 2 decimals; the only way to create a location |
| `Craft.isOwnedBy(user)` | FR-18, FR-19, NFR-13 | Authorisation check for edit/delete |
| `Craft.isVisibleTo(user)` | FR-01, FR-30 (D-2) | `PUBLISHED` → everyone. `HIDDEN` → only the owner and moderators. |
| `Craft.hide()` | FR-30 | Sets `status = HIDDEN` |
| `Craft.changeCategory(c, by)` | FR-24 | Only if `by.canModerate()` |
| `CategorySuggestion.approve(by, name)` | FR-23, FR-32 | Creates the `Category`, sets `APPROVED`, `resultingCategory` and `decidedAt`, then calls `moveLinkedCraft()` |
| `CategorySuggestion.mapTo(existing, by)` | FR-23, FR-32 | Like `approve()`, but uses an existing category instead of creating one *(CR-01)* |
| `CategorySuggestion.moveLinkedCraft()` (private) | FR-32 | If the linked craft is still in *Other*, moves it to `resultingCategory` *(CR-01)* |
| `CategorySuggestion.reject(by)` | FR-23 | Sets `REJECTED` |
| `Tag.getOrCreate(name)` | FR-25 | Lowercases the name and reuses an existing tag |
| `Report.hideCraft(by)` / `dismiss(by)` | FR-30 | Closes the report with a resolution |
| `/averageRating`, `/reviewCount` | FR-28 | Computed from `reviews` |
| `{unique (author, craft)}`, `{author <> craft.owner}` | FR-27 | One review per user, no self-review |

---

## 4. Design decisions

### 4.1 Moderator: generalization or role attribute?

| Option A — generalization | Option B — role attribute (**chosen**) |
| --- | --- |
| `Moderator` ▷ `User` (subclass) | `User.isModerator : Boolean` |
| Mirrors the actor generalization in the use case diagram | An object **cannot change its class** at runtime, but a user can *become* a moderator or stop being one |
| Would need to replace the object to promote a user | Promotion = changing one attribute |

The actor generalization in the use case diagram is about **behaviour** (what a moderator may do). In the class model, a **role that changes over time** is better modelled as an attribute or an association to a `Role` class.
Rule of thumb: use **generalization** for a permanent "is-a" relationship (a `Dog` is always an `Animal`), and a **role** for "plays-the-role-of".

### 4.2 Aggregation or composition?

| Relationship | Kind | Why |
| --- | --- | --- |
| Craft ◆ Photo | **Composition** | A photo cannot exist without its craft and is never shared. Deleting the craft deletes its photos. |
| Craft ◆ Review, Craft ◆ Report | **Composition** | A review/report is *about* one craft and is meaningless without it. Deleted together. |
| Category ◇ Craft | **Aggregation** | A category groups crafts, but crafts are not "parts" of a category and do not die with it. A category in use **cannot be deleted** (`PROTECT` in the database). |
| User — Craft | **Plain association** | Neither is part of the other. |
| Craft — Tag | **Plain association (many-to-many)** | Tags are shared and exist independently. |

### 4.3 Why `ApproximateLocation` is a data type
- A location has **no identity**: two crafts at (37.07, 37.38) are simply at the same place. It is compared **by value**, so it is a `<<dataType>>` (a *value object*).
- It can only be created through `fromExact()`, which always rounds. This puts the privacy rule (CF-1, FR-12) in **one place** in the design, instead of hoping every caller remembers to round. In M3 it becomes three fields in the `Craft` table plus a helper function.

### 4.4 Status as an enumeration
`Craft`, `CategorySuggestion` and `Report` each have a `status` with a fixed set of values. Enumerations make invalid states impossible (for example, there is no status `"aproved"`), and they are the basis for the **state machine diagrams** (#44).

### 4.5 Navigability
Most associations are navigable **from the dependent class to the user** (`Craft → User`, `Review → User`): a craft must know its owner, but the `User` class does not need a list of crafts in the design. In Django, the reverse direction is available as a query (`user.crafts.all()`) anyway.

---

## 5. Traceability: classes → requirements

| Class | Requirements |
| --- | --- |
| User | FR-07, FR-08, FR-17, NFR-12, NFR-14, NFR-16 |
| Craft | FR-01–FR-05, FR-09, FR-13–FR-15, FR-17–FR-20, FR-24, FR-28, FR-30 |
| ApproximateLocation | FR-05, FR-11, FR-12, NFR-16 |
| Photo | FR-10, FR-16, NFR-17 |
| Category | FR-04, FR-21, FR-23, FR-24 |
| CategorySuggestion | FR-22, FR-23, FR-32 |
| Tag | FR-03, FR-25 |
| Review | FR-26, FR-27, FR-28, FR-31 |
| Report | FR-29, FR-30 |

---

## Exam Notes

**Domain model vs design class diagram**

| | Domain model | Design class diagram |
| --- | --- | --- |
| Perspective | Conceptual: the problem domain | Specification/implementation: the software |
| Contains | Concepts, attributes, associations, multiplicities | Plus types, visibility, operations, navigability, interfaces, enums |
| Audience | Stakeholders and analysts | Developers |

**Relationships, from weakest to strongest**

| Relationship | Notation | Meaning | Example |
| --- | --- | --- | --- |
| Dependency | dashed arrow ⇢ | "uses" temporarily (parameter, local variable) | Report ⇢ ReportReason |
| Association | solid line | Structural link between objects | User — Craft |
| Aggregation | hollow diamond ◇ | "has-a": whole/part, but **parts can exist independently and be shared** | Category ◇ Craft |
| Composition | filled diamond ◆ | Strong whole/part: the part **belongs to exactly one whole** and **dies with it** | Craft ◆ Photo |
| Generalization | hollow triangle ▷ | "is-a", inheritance | (Option A: Moderator ▷ User) |
| Realization | dashed line with hollow triangle | A class implements an interface | — |

**Multiplicity:** `1` exactly one · `0..1` optional · `*` or `0..*` zero or more · `1..*` at least one · `1..5` a range. The diamond is on the **whole's** side; for composition, the whole's multiplicity is always `1` (or `0..1`).

**Typical mistakes**
- Making every noun a class. UI elements, external systems and simple values (like "weight") are not classes.
- Modelling **roles as subclasses** when the role can change.
- **Writing foreign keys as attributes** (`ownerId : int`) in a class diagram. Use an **association** with a role name instead. Foreign keys belong to the ER model.
- Using composition when parts are shared (tags are shared, so plain association).
- Forgetting multiplicities on **both** ends.
