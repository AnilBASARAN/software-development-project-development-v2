# Use Cases

A **use case** describes how an **actor** uses the system to reach a **goal**, as a sequence of interactions, including what happens when things go wrong.
User stories (#5) say *what* the user wants and *why*. Use cases add the **step-by-step behaviour** and the **alternative paths**.
These flows are the direct input for the activity and sequence diagrams in M2.

## 1. Use case diagram

![Use case diagram](diagrams/use-case-diagram.svg)

*Source: [diagrams/use-case-diagram.puml](diagrams/use-case-diagram.puml) (PlantUML). Render with `scripts/render-diagrams.sh`.*

### How to read it

| Element | Notation | In our diagram |
| --- | --- | --- |
| **Actor** | Stick figure, outside the system | Visitor, Registered User, Moderator, OpenStreetMap |
| **System boundary** | Rectangle with the system name | "Local Craft Discovery Guide" |
| **Use case** | Ellipse, named *verb + object* | "Add craft", "Review craft" |
| **Association** | Solid line between an actor and a use case | Visitor — Browse & search crafts |
| **Actor generalization** | Solid line with a hollow triangle pointing at the parent | Moderator ▷ Registered User ▷ Visitor. A Moderator inherits all use cases of a Registered User, which inherits all of a Visitor. |
| **«include»** | Dashed arrow **from the base to the included** use case | Add craft ⇢ Select approximate location. The base **always** performs it. |
| **«extend»** | Dashed arrow **from the extension to the base** use case | Suggest category ⇢ Add craft. Only **sometimes**, at an *extension point*, under a *condition*. |

## 2. Actors

| Actor | Type | Description | Inherits from |
| --- | --- | --- | --- |
| Visitor | Primary, human | Anyone using the site without logging in | – |
| Registered User | Primary, human | Logged-in user who contributes content | Visitor |
| Moderator | Primary, human | Registered user with moderation rights | Registered User |
| OpenStreetMap | Secondary (supporting), system | Provides the map tiles | – |

## 3. Use case catalogue

| ID | Use case | Primary actor | FR | User stories | Rel. | Spec format |
| --- | --- | --- | --- | --- | --- | --- |
| UC-01 | Browse & search crafts | Visitor | FR-01, FR-03, FR-04 | US-01, US-03, US-04 | R1 | Casual |
| UC-02 | View craft details | Visitor | FR-02, FR-17, FR-28 | US-02, US-24 | R1 | Brief |
| UC-03 | Explore crafts on map | Visitor | FR-05 | US-05 | R1 | **Fully dressed** |
| UC-03a | Centre map on my position | Visitor | FR-06 | US-06 | R2 | Extension of UC-03 |
| UC-04 | Register | Visitor | FR-07 | US-07 | R1 | Brief |
| UC-05 | Log in / log out | Registered User | FR-08 | US-08 | R1 | Casual |
| UC-06 | Add craft | Registered User | FR-09, FR-10, FR-11, FR-12, FR-13, FR-14, FR-15, FR-21, FR-25 | US-09, US-10, US-11, US-12, US-13, US-14, US-22 | R1 | **Fully dressed** |
| UC-07 | Select approximate location | (included) | FR-11, FR-12 | US-11 | R1 | Included use case |
| UC-08 | Upload photo | (included) | FR-10, FR-16 | US-10, US-15 | R1 | Included use case |
| UC-09 | Edit craft | Registered User (owner) | FR-17, FR-18, FR-25 | US-16 | R1 | Casual |
| UC-10 | Delete craft | Registered User (owner) | FR-19 | US-17 | R1 | Brief |
| UC-11 | View my crafts | Registered User | FR-20 | US-18 | R1 | Brief |
| UC-12 | Suggest category | Registered User | FR-22 | US-19 | R1 | Extension of UC-06 and UC-09 |
| UC-13 | Moderate category suggestions | Moderator | FR-23, FR-32 | US-20 | R1 | **Fully dressed** |
| UC-14 | Re-categorise craft | Moderator | FR-24 | US-21 | R1 | Extension of UC-13 |
| UC-15 | Review craft | Registered User | FR-26, FR-27, FR-31 | US-23 | R2 | **Fully dressed** |
| UC-16 | Report craft | Registered User | FR-29 | US-25 | R2 | Brief |
| UC-17 | Handle reports | Moderator | FR-30 | US-26 | R2 | Casual |

---

## 4. Fully dressed use cases

### UC-06 Add craft

| Field | Value |
| --- | --- |
| **Primary actor** | Registered User (e.g. Selin for Mehmet Usta, Ayşe the shop owner) |
| **Stakeholders & interests** | *Contributor:* publish quickly from a phone (N-09). *Traveler:* complete, truthful information (N-04, N-05). *Artisan:* home address not revealed (N-08). *Moderator:* clean categories (N-13). |
| **Level** | User goal |
| **Preconditions** | The user is logged in. At least the category *Other* exists. |
| **Trigger** | The user selects "Add craft". |
| **Postconditions (success guarantee)** | A new craft entry is stored and publicly visible. The user is its owner. Only rounded coordinates are stored. |
| **Minimal guarantee** | If the use case fails, nothing is stored. |

**Main success scenario**
1. The user selects "Add craft".
2. The system shows the craft form with the list of **approved** categories.
3. The user enters the name, description, materials, production process and, optionally, the cultural background.
4. The user selects a category.
5. The user sets the location. **Include UC-07 *Select approximate location*.**
6. The user adds a photo. **Include UC-08 *Upload photo*.**
7. The user optionally enters measurements, tags and practical information.
8. The user submits the form.
9. The system validates all input (NFR-05).
10. The system rounds the coordinates, stores the craft with the user as owner, and sets the "last updated" date.
11. The system shows the new craft's details page.

**Extensions (alternative and exception flows)**
- **4a.** *No suitable category* (extension point **"no suitable category"**):
  1. **Extend: UC-12 *Suggest category*.** The user chooses "Suggest a new category" and enters a name (e.g. "Throwable").
  2. The system automatically sets the category to *Other* and shows the notice: *"Your craft will be listed under Other until a moderator approves your category. It will then be moved automatically."* *(v1.2, CR-01)*
  3. The system stores the suggestion as *Pending*, **linked to this craft** (when the craft is saved in step 10). *(v1.2, CR-01)*
  4. Continue at step 5.
- **9a.** *A required field is missing or a value is invalid* (e.g. negative weight):
  1. The system shows an error next to each invalid field (NFR-04) and keeps the entered data.
  2. The user corrects the data. Return to step 8.
- **9b.** *The photo is too large or has the wrong format*: the system rejects the photo with a message. Return to step 6.
- **\*a.** *At any time, the user cancels*: the system discards the form and nothing is stored.
- **\*b.** *At any time, the session expires*: the system asks the user to log in again. The entered data is lost.

**Special requirements:** NFR-03 (≤ 5 min on a phone), NFR-05, NFR-17 (photo rights confirmation), NFR-18 (≥ 360 px).
**Frequency:** a few times per day overall.
**Open issues:** Should a draft be saved automatically when the session expires? Deferred.

---

### UC-13 Moderate category suggestions

| Field | Value |
| --- | --- |
| **Primary actor** | Moderator (Can) |
| **Stakeholders & interests** | *Moderator:* fast decisions, a clean list. *Contributor:* their suggestion is handled. *Traveler:* meaningful category filter. |
| **Level** | User goal |
| **Preconditions** | The moderator is logged in with moderator rights. |
| **Trigger** | The moderator opens the list of pending suggestions. |
| **Postconditions** | Each handled suggestion is *Approved* (now a selectable category) or *Rejected* (never shown). |

**Main success scenario**
1. The moderator opens "Category suggestions".
2. The system lists all *Pending* suggestions with name, description, the suggesting user, the date and the **linked craft**.
3. The moderator selects a suggestion and chooses **Approve**.
4. The system creates the category, marks the suggestion *Approved*, and makes it selectable for all users.
5. If the linked craft is still in *Other*, the system moves it to the new category (FR-32). *(v1.2, CR-01)*
6. Steps 3–5 are repeated until the moderator is finished.

**Extensions**
- **3a.** *The suggestion is unsuitable* (spam, too vague): the moderator chooses **Reject**. The system marks it *Rejected*; the linked craft stays in *Other*. Continue at step 6.
- **3b.** *The name needs correcting* (e.g. "basketry " → "Basketry"): the moderator edits the name before approving.
- **4a.** *A category with the same name already exists* (case-insensitive), or the suggestion means an existing category ("Ceramic" vs "Ceramics"): the moderator chooses **Map to existing** and selects the category. The system marks the suggestion *Approved* without creating a category. Continue at step 5. *(v1.2, CR-01)*
- **5a.** *The owner has meanwhile moved the craft to another category*: the system does not change it (FR-32).
- **5b.** *Suggestion approved* (extension point **"suggestion approved"**): **extend UC-14 *Re-categorise craft***. The moderator moves **other** crafts in *Other* (submitted without a suggestion) into the new category.
- **2a.** *There are no pending suggestions*: the system shows "Nothing to review".

**Special requirements:** NFR-13. A non-moderator gets 403.

---

### UC-03 Explore crafts on map

| Field | Value |
| --- | --- |
| **Primary actor** | Visitor (Elif) |
| **Supporting actor** | OpenStreetMap (tile server) |
| **Level** | User goal |
| **Preconditions** | None. No account is needed. |
| **Postconditions** | None. Read-only. |

**Main success scenario**
1. The visitor opens the map page.
2. The system requests map tiles from OpenStreetMap and displays the map.
3. The system displays a marker for each visible craft at its approximate location.
4. The visitor pans or zooms to an area (e.g. Avanos).
5. The visitor selects a marker.
6. The system shows a popup with the craft name and a link.
7. The visitor follows the link. The system shows the craft details (UC-02).

**Extensions**
- **2a.** *OpenStreetMap is unavailable*: the system shows the message "Map temporarily unavailable" and a link to the list view (UC-01).
- **3a.** *There are no crafts in the area*: the system shows "No crafts here yet".
- **4a.** *The visitor wants to see crafts near their position* (extension point **"locate user"**, R2): **extend UC-03a**. The browser asks for permission. If it is granted, the map centres on the user's position. If it is denied, the map stays where it is and a message is shown.
- **4b.** *The visitor filters by category or keyword*: the markers are reduced to the crafts that match.

---

### UC-15 Review craft *(R2)*

| Field | Value |
| --- | --- |
| **Primary actor** | Registered User (Zeynep after a tour) |
| **Level** | User goal |
| **Preconditions** | The user is logged in, is **not** the owner of the craft, and has **not** reviewed it yet. |
| **Postconditions** | The review is stored. The craft's average rating and review count are updated. |

**Main success scenario**
1. The user opens a craft's details page (UC-02) and selects "Write a review".
2. The system shows a form with a 1–5 star rating and an optional comment.
3. The user selects a rating, writes a comment and submits.
4. The system validates the input and stores the review.
5. The system shows the review on the details page, together with the updated average.

**Extensions**
- **1a.** *The user already reviewed this craft*: the system opens the existing review for editing instead.
- **1b.** *The user is the owner*: the "Write a review" button is not shown. A direct API request is rejected.
- **4a.** *There is no rating, or the comment is longer than 1000 characters*: the system shows an error. Return to step 3.

---

## 5. Shorter formats

### UC-05 Log in / log out *(casual)*
The registered user enters their username and password. The system checks the credentials, starts a session (token) and shows the username in the header. If the credentials are wrong, the system shows "Invalid username or password" and does not say which one was wrong. When the user logs out, the system invalidates the token; later write requests with it are rejected (401).

### UC-01 Browse & search crafts *(casual)*
The visitor opens the craft list. The system shows the first 20 crafts that are not hidden. The visitor can enter a keyword and/or choose a category; the system shows only the crafts that match both. If nothing matches, the system shows "No crafts found". The visitor can go to the next page.

### UC-09 Edit craft *(casual)*
The owner opens one of their crafts and selects "Edit". The system shows the filled-in form. The owner changes fields, possibly the location (include UC-07) and the photo (include UC-08), and saves. If no suitable category exists, the owner can suggest one (extend UC-12). The system validates the input, stores the changes and updates "last updated". If the user is not the owner, no edit option is shown and the API returns 403.

### UC-17 Handle reports *(casual, R2)*
The moderator opens the open reports. For each one, the moderator views the craft and the reason, then either **hides** the craft (visitors no longer see it; the owner and moderators still do) or **dismisses** the report. Either way, the report is closed.

### Brief use cases
- **UC-02 View craft details:** the visitor selects a craft. The system shows all its information except private data, plus the average rating (R2).
- **UC-04 Register:** the visitor enters a unique username, an email and a password. The system creates the account and logs the user in.
- **UC-10 Delete craft:** the owner selects "Delete" and confirms. The system removes the craft.
- **UC-11 View my crafts:** the user selects "My crafts". The system lists only the crafts the user owns.
- **UC-16 Report craft:** the user selects "Report", chooses a reason and submits. The system stores an open report.

---

## Exam Notes

**Include vs extend.** This is the most frequent exam question.

| | «include» | «extend» |
| --- | --- | --- |
| When | **Always** executed as part of the base | **Optionally**, at an **extension point**, under a **condition** |
| Arrow direction | Base ⇢ included | Extension ⇢ base |
| Does the base work without it? | **No**. The base is incomplete without it. | **Yes**. The base is complete on its own. |
| Purpose | Reuse common steps (UC-07 is used by both *Add* and *Edit*) | Add optional or exceptional behaviour without changing the base |
| Our example | Add craft ⇢ Select approximate location | Suggest category ⇢ Add craft [no suitable category] |

**Generalization**
- **Actor generalization:** the child actor inherits all associations of the parent. Moderator ▷ Registered User ▷ Visitor.
- **Use case generalization** also exists (e.g. "Pay" with children "Pay by card" and "Pay by cash"). We didn't need it.

**Specification formats (Alistair Cockburn)**
- **Brief:** one paragraph, main success only.
- **Casual:** several paragraphs, including the main alternatives.
- **Fully dressed:** all fields: actors, stakeholders, preconditions, postconditions, main success scenario, extensions, special requirements.
- Use fully dressed only for the important or risky use cases.

**Goal levels:** summary (cloud/kite) → **user goal** (sea level: one person, one sitting, e.g. "Add craft") → subfunction (fish, e.g. "Select location"). Most use cases should be at the user-goal level.

**Common mistakes**
1. **Functional decomposition:** splitting into tiny steps ("Enter name", "Click save") instead of goals.
2. **Modelling login as «include»** of every use case. Login is a **precondition**.
3. **Wrong arrow direction for «extend»:** it points to the **base**.
4. **Using a use case diagram to show order or flow.** It shows **what**, not **when**. Order belongs in activity and sequence diagrams.
5. **Putting UI details in use cases** ("click the blue button"). Keep them technology-independent.

**Extension numbering:** "9a" means an alternative at step 9 of the main scenario; "\*a" means it can happen at any step.

**Preconditions vs trigger:**
- A **precondition** must be true before the use case starts. The system does not check it inside the use case.
- A **trigger** is the event that starts the use case.
- A **postcondition** (success guarantee) is what is true after success. The **minimal guarantee** is what is true even on failure.
