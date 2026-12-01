# Functional Requirements

**Columns:** **Source** is the need(s) satisfied. **Pri.** is the MoSCoW priority. **Rel.** is the release (R1 MVP, R2 Final). **V** is the verification method (T test, D demonstration, I inspection, A analysis).

## 3.1 Browsing and search (F1)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-01 | The system shall allow a *visitor* to view a paginated list of all *craft entries* that are not *hidden*, without logging in. | N-01 | Must | R1 | T |
| FR-02 | The system shall display a details page for each *craft entry* showing all of its stored information, except data restricted by NFR-14. | N-01, N-04, N-05 | Must | R1 | T |
| FR-03 | The system shall allow a *visitor* to search *craft entries* by a keyword that is matched, case-insensitively, against name, description, *materials*, location name, *category* name and *tags*. | N-03 | Must | R1 | T |
| FR-04 | The system shall allow a *visitor* to filter the list of *craft entries* by *category*. | N-03 | Must | R1 | T |
| FR-05 | The system shall display *craft entries* as markers on an interactive map at their *approximate location*. Selecting a marker shall show the craft's name and a link to its details page. | N-02 | Must | R1 | D |
| FR-06 | The system should allow a *visitor* to centre the map on their current position, after the browser asks for and receives permission. | N-02 | Could | R2 | D |

## 3.2 Accounts (F6)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-07 | The system shall allow a *visitor* to register with a unique username, an email address and a password. | N-23 | Must | R1 | T |
| FR-08 | The system shall allow a *registered user* to log in with username and password, and to log out. Logging out shall invalidate the user's session token. | N-23 | Must | R1 | T |

## 3.3 Craft contribution (F2, F3)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-09 | The system shall allow a *registered user* to create a *craft entry*. **Required:** name, *category*, description, *materials*, *production process*, *approximate location* and one photo (FR-10). **Optional:** cultural background. *(v1.1: photo made required, D-1)* | N-04, N-05, N-07, N-09 | Must | R1 | T |
| FR-10 | The system shall require the *owner* to attach **one** photo (JPEG, PNG or WebP, at most 5 MB) to a *craft entry* and allow it to be replaced. | N-06, N-07 | Must | R1 | T |
| FR-11 | The system shall allow the user to set the location of a *craft entry* by selecting a point on a map, and to enter a location name (e.g. "Avanos, Nevşehir"). | N-02, N-09 | Must | R1 | D |
| FR-12 | The system shall round latitude and longitude to two decimal places **before storing** them. | N-08 | Must | R1 | T |
| FR-13 | The system shall allow the *owner* to enter optional *measurements*: weight in grams and volume in litres, as positive numbers. | N-20 | Should | R1 | T |
| FR-14 | The system shall allow the *owner* to enter optional practical information: *maker* name, where to buy, contact details and opening hours. | N-18, N-21 | Should | R2 | T |
| FR-15 | The system shall allow the *owner* to mark whether visitors can watch the craft being made. | N-24 | Could | R2 | T |
| FR-16 | The system shall allow the *owner* to attach up to **five** photos to a *craft entry* and choose the main photo. *(Extends FR-10.)* | N-06 | Should | R2 | T |

## 3.4 Ownership and maintenance (F3)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-17 | The system shall record the creating *registered user* as the *owner* of a *craft entry* and display the date it was last updated. | N-10, N-11 | Must | R1 | T |
| FR-18 | The system shall allow the *owner* of a *craft entry* to edit all of its fields. | N-10, N-11 | Must | R1 | T |
| FR-19 | The system shall allow the *owner* to delete a *craft entry* after confirming the deletion. | N-10, N-11 | Must | R1 | T |
| FR-20 | The system shall allow a *registered user* to list only the *craft entries* they own ("My crafts"). | N-10 | Should | R1 | T |

## 3.5 Categories and tags (F5)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-21 | The system shall require each *craft entry* to have exactly one *category*, chosen from the **approved** categories. The approved categories shall always include *Other*. | N-13 | Must | R1 | T |
| FR-22 | The system shall allow a *registered user* to submit a *category suggestion* with a name and an optional description, while creating or editing a *craft entry*. The suggestion shall be linked to that entry. When the user chooses to suggest a category, the system shall **automatically set the entry's category to *Other*** and show a notice that the entry will be moved once the suggestion is approved. A new suggestion has the status *Pending*. *(v1.2, CR-01)* | N-13 | Must | R1 | T |
| FR-23 | The system shall allow a *moderator* to list *Pending* suggestions, each with its linked *craft entry*, and to **approve**, **reject** or **map** each one to an existing *category*. Approving creates a new selectable category; mapping uses the existing one; rejected names shall never become categories. *(v1.2, CR-01)* | N-13 | Must | R1 | T |
| FR-32 | When a *category suggestion* is approved or mapped, the system shall automatically move the linked *craft entry* to the resulting *category* **if the entry is still in *Other***. If the owner has meanwhile chosen another category, the entry shall not be changed. *(v1.2, new, CR-01)* | N-13, N-09 | Must | R1 | T |
| FR-24 | The system shall allow a *moderator* to change the *category* of any *craft entry* in order to **correct a wrong classification** (e.g. after a report). Entries that their owner placed in *Other* are not re-categorised by moderators: only the owner decides (FR-18). *(v1.3, CR-02)* | N-13 (CF-2) | Should | R1 | T |
| FR-25 | The system shall allow the *owner* to add up to 10 *tags* to a *craft entry*. Tags shall be stored in lowercase and reused if they already exist. | N-14 | Should | R1 | T |

## 3.6 Reviews (F4)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-26 | The system shall allow a *registered user* to write a *review* of a *craft entry*: a rating of 1 to 5 stars and an optional comment of at most 1000 characters. | N-12, N-07 | Should | R2 | T |
| FR-27 | The system shall allow at most one *review* per user per *craft entry* and shall not allow the *owner* to review their own entry. *(v1.1: split, D-3)* | N-12, N-23 | Should | R2 | T |
| FR-31 | The system shall allow the author of a *review* to edit or delete it. *(v1.1: split from FR-27, D-3)* | N-12, N-10 | Should | R2 | T |
| FR-28 | The system shall display the average rating and the number of *reviews* on the list and on the details page of a *craft entry*. | N-12 | Should | R2 | T |

## 3.7 Reporting and moderation (F4)

| ID | Requirement | Source | Pri. | Rel. | V |
| --- | --- | --- | --- | --- | --- |
| FR-29 | The system shall allow a *registered user* to *report* a *craft entry* with a reason (spam, not handmade, wrong information, offensive, other) and an optional comment. | N-15, N-07 | Should | R2 | T |
| FR-30 | The system shall allow a *moderator* to list open *reports* and, for each, either **hide** the reported *craft entry* or **dismiss** the report. *Hidden* entries shall not be shown to *visitors* in lists, on the map or on their details page (which returns "not found"); they remain visible to the *owner* and *moderators*. *(v1.1, D-2)* | N-15 | Should | R2 | T |

## Won't have (this time)

These are recorded so that their absence is a **decision**, not an oversight.

| Need | Reason |
| --- | --- |
| N-19 Route planning | Low value (survey 13%), high effort |
| N-17 Multilingual content | UI is in English; contributors may write in any language |
| Exact location for businesses | Deferred option D of workshop session 1 |
| Notify owners of crafts in *Other* when a new category is approved | Needs a notification subsystem (email/in-app), not in scope. Owners can re-categorise any time by editing (FR-18). *(CR-02)* |
| Online sales / payment | Out of scope (vision) |

## Summary

| Priority | Count | R1 | R2 |
| --- | :-: | :-: | :-: |
| Must | 18 | 18 | – |
| Should | 12 | 4 | 8 |
| Could | 2 | – | 2 |
| **Total** | **32** | **22** | **10** |

---

## Exam Notes

- **Functional requirement (FR):** a behaviour or function the system must provide. It describes **what the system does**: inputs, outputs, data, and the reactions to them.
- **"The system shall …"** keeps the system as the subject, which makes the requirement testable. A **user story** ("As a…, I want…") expresses the same need from the user's side. We write those in #5.
- Notice how vague needs became precise. For example, N-06 "I need photos" became FR-10: *one* photo, specific formats, *≤ 5 MB*.
- **Verification methods:**
  - **Test:** execute and compare with the expected result.
  - **Demonstration:** show it working, without measuring.
  - **Inspection:** read or check the code or documents.
  - **Analysis:** calculation or modelling.
- **Unique IDs** are essential for traceability and change management. Never reuse a deleted ID.
