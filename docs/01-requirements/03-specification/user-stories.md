# User Stories

User stories express the requirements from the **user's point of view**. Each story traces to the functional requirements (FR) it implements. It also has **acceptance criteria** in Given/When/Then form; these become the automated tests in M3. Every story is also a **GitHub issue** in milestone *M3* (R1) or *M4* (R2).

## Story map

A story map arranges stories along the **user journey**: the *backbone* runs left to right, and releases are stacked top to bottom. The top row is the minimum that lets a user complete the journey end to end. That row is our MVP.

| | Discover | Learn | Join | Share | Maintain | Organise | Trust |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **R1 – MVP** | US-01 browse<br>US-03 search<br>US-04 filter<br>US-05 map | US-02 details | US-07 register<br>US-08 log in/out | US-09 add craft<br>US-10 photo<br>US-11 location<br>US-12 measurements | US-16 edit<br>US-17 delete<br>US-18 my crafts | US-19 suggest category<br>US-20 approve<br>US-21 re-categorise<br>US-22 tags | |
| **R2 – Final** | US-06 near me | | | US-13 practical info<br>US-14 watch the maker<br>US-15 more photos | | | US-23 review<br>US-24 avg. rating<br>US-25 report<br>US-26 moderate |

## Epics

| Epic | Name | Stories | Points |
| --- | --- | --- | :-: |
| E1 | Discover crafts | US-01, US-02, US-03, US-04, US-05, US-06 | 16 |
| E2 | Accounts | US-07, US-08 | 4 |
| E3 | Share a craft | US-09, US-10, US-11, US-12, US-13, US-14, US-15 | 18 |
| E4 | Manage my crafts | US-16, US-17, US-18 | 5 |
| E5 | Categories & tags | US-19, US-20, US-21, US-22 | 8 |
| E6 | Reviews | US-23, US-24 | 4 |
| E7 | Reporting & moderation | US-25, US-26 | 5 |
| | **Total** | **26 stories** | **60** |

**Story points** are relative effort on the Fibonacci scale (1, 2, 3, 5): a 5 is roughly twice as much work as a 2–3. The R1 total is **43 points** and the R2 total is **17 points**.

---

## E1 — Discover crafts

### US-01 — Browse crafts without creating an account

> **As a** traveler, **I want** to browse crafts without creating an account, **so that** I can explore before deciding to sign up.

**Requirements:** FR-01, NFR-02, NFR-07 · **Priority:** Must · **Release:** R1 · **Story points:** 3 · **Issue:** #12

- **AC1** — **Given** I am not logged in, **when** I open the crafts page, **then** I see a list of crafts with name, photo, category and location name.
- **AC2** — **Given** there are more than 20 crafts, **when** I go to the next page, **then** the next 20 crafts are shown.
- **AC3** — **Given** a craft entry is hidden by a moderator, **when** I browse the list, **then** that craft is not shown.

### US-02 — Read the full details of a craft (story, materials, production process, photo)

> **As a** traveler, **I want** to read the full details of a craft (story, materials, production process, photo), **so that** I can understand why it is authentic and valuable.

**Requirements:** FR-02, FR-17, NFR-14 · **Priority:** Must · **Release:** R1 · **Story points:** 2 · **Issue:** #13

- **AC1** — **Given** a craft exists, **when** I open its details page, **then** I see all its information and the date it was last updated.
- **AC2** — **Given** any craft, **when** I open its details page, **then** no email address of the owner is shown.

### US-03 — Search crafts with a keyword

> **As a** traveler, **I want** to search crafts with a keyword, **so that** I can quickly find e.g. "copper" or "Avanos".

**Requirements:** FR-03, NFR-07 · **Priority:** Must · **Release:** R1 · **Story points:** 3 · **Issue:** #14

- **AC1** — **Given** a craft with materials "Copper, tin", **when** I search for "copper", **then** the craft is in the results (case-insensitive).
- **AC2** — **Given** a craft tagged "ottoman", **when** I search for "ottoman", **then** the craft is in the results.
- **AC3** — **Given** no craft matches, **when** I search for "xyz", **then** I see the message "No crafts found".
- **AC4** — **Given** a craft with location name "Avanos, Nevşehir", **when** I search for "avanos", **then** the craft is in the results. *(v1.1, D-7)*

### US-04 — Filter crafts by category

> **As a** tour guide, **I want** to filter crafts by category, **so that** I only see e.g. weaving workshops when planning a tour.

**Requirements:** FR-04 · **Priority:** Must · **Release:** R1 · **Story points:** 1 · **Issue:** #15

- **AC1** — **Given** crafts in Ceramics and Textile, **when** I select the category Textile, **then** only Textile crafts are listed.
- **AC2** — **Given** a category filter and a keyword, **when** I apply both, **then** only crafts matching both are listed.

### US-05 — See crafts on a map

> **As a** traveler, **I want** to see crafts on a map, **so that** I can discover what is near the place I am visiting.

**Requirements:** FR-05, NFR-08, NFR-20 · **Priority:** Must · **Release:** R1 · **Story points:** 5 · **Issue:** #16

- **AC1** — **Given** crafts with locations, **when** I open the map, **then** each craft is shown as a marker at its approximate location.
- **AC2** — **Given** the map is open, **when** I select a marker, **then** I see the craft name and a link to its details page.

### US-06 — Centre the map on my current position

> **As a** traveler, **I want** to centre the map on my current position, **so that** I see the crafts around me without searching.

**Requirements:** FR-06 · **Priority:** Could · **Release:** R2 · **Story points:** 2 · **Issue:** #17

- **AC1** — **Given** I am on the map page, **when** I press "Near me" and allow location access, **then** the map centres on my position.
- **AC2** — **Given** I deny location access, **when** I press "Near me", **then** the map stays where it was and I see an explanation.

---

## E2 — Accounts

### US-07 — Create an account

> **As a** visitor, **I want** to create an account, **so that** I can contribute crafts and reviews.

**Requirements:** FR-07, NFR-12, NFR-16 · **Priority:** Must · **Release:** R1 · **Story points:** 2 · **Issue:** #18

- **AC1** — **Given** the username is free, **when** I register with username, email and password, **then** my account is created and I am logged in.
- **AC2** — **Given** the username is taken, **when** I register with it, **then** I see "This username is already taken" next to the field.

### US-08 — Log in and log out

> **As a** registered user, **I want** to log in and log out, **so that** my contributions are linked to me and nobody else can use my session.

**Requirements:** FR-08, NFR-13 · **Priority:** Must · **Release:** R1 · **Story points:** 2 · **Issue:** #19

- **AC1** — **Given** valid credentials, **when** I log in, **then** I am logged in and see my username.
- **AC2** — **Given** wrong password, **when** I log in, **then** I see an error and am not logged in.
- **AC3** — **Given** I am logged in, **when** I log out, **then** my token no longer works for write requests (401).

---

## E3 — Share a craft

### US-09 — Add my craft with its description, materials, production process and cultural background

> **As an** artisan, **I want** to add my craft with its description, materials, production process and cultural background, **so that** travelers understand its value.

**Requirements:** FR-09, FR-21, NFR-03, NFR-04, NFR-05 · **Priority:** Must · **Release:** R1 · **Story points:** 5 · **Issue:** #20

- **AC1** — **Given** I am logged in, **when** I submit the form with all required fields, **then** the craft is published and I am its owner.
- **AC4** — **Given** I fill in everything except the photo, **when** I submit, **then** I see "A photo is required" and nothing is saved. *(v1.1, D-1)*
- **AC2** — **Given** I leave "materials" empty, **when** I submit, **then** I see an error next to "Materials" and nothing is saved.
- **AC3** — **Given** I am not logged in, **when** I try to open "Add craft", **then** I am asked to log in.

### US-10 — Add a photo of the craft

> **As a** contributor, **I want** to add a photo of the craft, **so that** travelers can see what it looks like.

**Requirements:** FR-10, NFR-05, NFR-17 · **Priority:** Must · **Release:** R1 · **Story points:** 3 · **Issue:** #21

- **AC1** — **Given** a 2 MB JPEG, **when** I upload it and confirm it is my own photo, **then** the photo is shown on the craft page.
- **AC2** — **Given** a 7 MB file or a PDF, **when** I upload it, **then** I see an error and the file is rejected.

### US-11 — Choose the location on a map and have only an approximate location saved

> **As an** artisan, **I want** to choose the location on a map and have only an approximate location saved, **so that** travelers find the area but not my home address.

**Requirements:** FR-11, FR-12, NFR-16 · **Priority:** Must · **Release:** R1 · **Story points:** 3 · **Issue:** #22

- **AC1** — **Given** the location picker, **when** I click on a point and enter "Gaziantep, old bazaar", **then** the location name and point are set.
- **AC2** — **Given** I picked 37.06612, 37.38327, **when** I save the craft, **then** the stored coordinates are 37.07, 37.38.

### US-12 — Add the weight and volume of the craft

> **As a** contributor, **I want** to add the weight and volume of the craft, **so that** travelers know if it fits in their luggage.

**Requirements:** FR-13, NFR-05 · **Priority:** Should · **Release:** R1 · **Story points:** 1 · **Issue:** #23

- **AC1** — **Given** the craft form, **when** I enter weight 2400 g, **then** the details page shows 2400 g.
- **AC2** — **Given** the craft form, **when** I enter weight -5, **then** I see "Weight must be a positive number".

### US-13 — Add the maker's name, where to buy, contact and opening hours

> **As a** shop owner, **I want** to add the maker's name, where to buy, contact and opening hours, **so that** travelers know who made it and when they can visit.

**Requirements:** FR-14 · **Priority:** Should · **Release:** R2 · **Story points:** 2 · **Issue:** #24

- **AC1** — **Given** my craft entry, **when** I add maker "Mehmet Usta" and opening hours, **then** both are shown on the details page.
- **AC2** — **Given** no practical information, **when** I view the details page, **then** these fields are simply not shown.

### US-14 — State that visitors can watch me work

> **As an** artisan, **I want** to state that visitors can watch me work, **so that** interested travelers come to the workshop.

**Requirements:** FR-15 · **Priority:** Could · **Release:** R2 · **Story points:** 1 · **Issue:** #25

- **AC1** — **Given** my craft entry, **when** I tick "Visitors can watch the craft being made", **then** the details page shows a "Watch the maker" label.

### US-15 — Add up to five photos and choose the main one

> **As a** contributor, **I want** to add up to five photos and choose the main one, **so that** travelers see the process and the result.

**Requirements:** FR-16, NFR-05 · **Priority:** Should · **Release:** R2 · **Story points:** 3 · **Issue:** #26

- **AC1** — **Given** a craft with 4 photos, **when** I add a 5th, **then** it is saved.
- **AC2** — **Given** a craft with 5 photos, **when** I add a 6th, **then** I see "Maximum 5 photos".
- **AC3** — **Given** several photos, **when** I mark one as main, **then** it is used in the list and on the map.

---

## E4 — Manage my crafts

### US-16 — Edit my craft entry

> **As an** owner, **I want** to edit my craft entry, **so that** the information stays up to date.

**Requirements:** FR-17, FR-18, NFR-13 · **Priority:** Must · **Release:** R1 · **Story points:** 3 · **Issue:** #27

- **AC1** — **Given** I own a craft, **when** I change its description and save, **then** the change is shown and "last updated" changes.
- **AC2** — **Given** I do not own a craft, **when** I view it, **then** I see no edit button.
- **AC3** — **Given** I do not own a craft, **when** I send an edit request to the API, **then** I get 403 Forbidden.

### US-17 — Delete my craft entry

> **As an** owner, **I want** to delete my craft entry, **so that** outdated entries disappear.

**Requirements:** FR-19, NFR-13 · **Priority:** Must · **Release:** R1 · **Story points:** 1 · **Issue:** #28

- **AC1** — **Given** I own a craft, **when** I press Delete and confirm, **then** it no longer appears anywhere.
- **AC2** — **Given** I press Delete, **when** I cancel the confirmation, **then** nothing is deleted.

### US-18 — See a list of only my crafts

> **As a** contributor, **I want** to see a list of only my crafts, **so that** I can maintain them quickly.

**Requirements:** FR-20 · **Priority:** Should · **Release:** R1 · **Story points:** 1 · **Issue:** #29

- **AC1** — **Given** I own 3 of 12 crafts, **when** I select "My crafts", **then** exactly my 3 crafts are listed.

---

## E5 — Categories & tags

### US-19 — Suggest a new category when none fits

> **As a** contributor, **I want** to suggest a new category when none fits, **so that** my craft is classified correctly in the future.

**Requirements:** FR-21, FR-22, FR-32 · **Priority:** Must · **Release:** R1 · **Story points:** 2 · **Issue:** #30

- **AC1** — **Given** no category fits, **when** I choose "Suggest a new category" and enter "Basketry", **then** the category is set to Other automatically, I see a notice that my craft will be moved after approval, and after saving my craft is published under Other with the suggestion Pending and linked to it.
- **AC2** — **Given** my suggestion is Pending, **when** I open the category list, **then** "Basketry" is not selectable yet.
- **AC3** — **Given** my craft "Axe" is in Other with the Pending suggestion "Throwable", **when** a moderator approves it, **then** my craft is listed under "Throwable" without any action by me. *(v1.2, CR-01)*
- **AC4** — **Given** my suggestion is Pending and I have meanwhile changed my craft to "Metalwork", **when** the suggestion is approved, **then** my craft stays in "Metalwork". *(v1.2, CR-01)*

### US-20 — Approve or reject category suggestions

> **As a** moderator, **I want** to approve or reject category suggestions, **so that** the category list stays clean.

**Requirements:** FR-23, FR-32, NFR-13 · **Priority:** Must · **Release:** R1 · **Story points:** 3 · **Issue:** #31

- **AC1** — **Given** a Pending suggestion "Basketry", **when** I approve it, **then** "Basketry" becomes selectable for everyone.
- **AC2** — **Given** a Pending suggestion "pottery stuff", **when** I reject it, **then** it never appears in the category list.
- **AC3** — **Given** I am not a moderator, **when** I try to approve a suggestion, **then** I get 403 Forbidden.
- **AC4** — **Given** a Pending suggestion "Ceramic" and the existing category "Ceramics", **when** I map it to "Ceramics", **then** no new category is created and the linked craft moves to "Ceramics". *(v1.2, CR-01)*

### US-21 — Change the category of any craft

> **As a** moderator, **I want** to change the category of any craft, **so that** wrongly classified crafts (e.g. reported ones) end up in the right category. *(v1.3, CR-02)*

**Requirements:** FR-24, NFR-13 · **Priority:** Should · **Release:** R1 · **Story points:** 1 · **Issue:** #32

- **AC1** — **Given** a reported craft "Copper tray" filed under "Textile", **when** I change its category to "Metalwork", **then** it is listed under "Metalwork".
- **AC2** — **Given** a new category "Throwable" is approved, **when** the approval completes, **then** crafts that their owners placed in "Other" without a suggestion are **not** changed. *(v1.3, CR-02)*

### US-22 — Add free tags to my craft

> **As a** contributor, **I want** to add free tags to my craft, **so that** it can be found with words that are not categories.

**Requirements:** FR-25, NFR-05 · **Priority:** Should · **Release:** R1 · **Story points:** 2 · **Issue:** #33

- **AC1** — **Given** the craft form, **when** I add the tags "Ottoman" and "gift", **then** they are stored as "ottoman" and "gift".
- **AC2** — **Given** the tag "gift" already exists, **when** I add "Gift", **then** the existing tag is reused.
- **AC3** — **Given** 10 tags, **when** I add an 11th, **then** I see "Maximum 10 tags".

---

## E6 — Reviews

### US-23 — Rate and review a craft I visited

> **As a** traveler, **I want** to rate and review a craft I visited, **so that** other travelers can trust the place.

**Requirements:** FR-26, FR-27, FR-31, NFR-13 · **Priority:** Should · **Release:** R2 · **Story points:** 3 · **Issue:** #34

- **AC1** — **Given** I am logged in and have not reviewed this craft, **when** I give 4 stars and a comment, **then** my review is shown.
- **AC2** — **Given** I already reviewed this craft, **when** I try to review it again, **then** I am offered to edit my existing review.
- **AC3** — **Given** I own the craft, **when** I try to review it, **then** I get an error "You cannot review your own craft".
- **AC4** — **Given** my review exists, **when** I delete it, **then** it disappears and the average rating is recalculated. *(v1.1, FR-31)*

### US-24 — See the average rating of a craft

> **As a** traveler, **I want** to see the average rating of a craft, **so that** I can compare crafts quickly.

**Requirements:** FR-28 · **Priority:** Should · **Release:** R2 · **Story points:** 1 · **Issue:** #35

- **AC1** — **Given** reviews of 4 and 5 stars, **when** I view the list or details page, **then** I see 4.5 ★ (2 reviews).

---

## E7 — Reporting & moderation

### US-25 — Report a fake or inappropriate entry

> **As a** registered user, **I want** to report a fake or inappropriate entry, **so that** moderators can remove it.

**Requirements:** FR-29 · **Priority:** Should · **Release:** R2 · **Story points:** 2 · **Issue:** #36

- **AC1** — **Given** a craft I think is mass-produced, **when** I report it with reason "not handmade", **then** the report is stored as open.

### US-26 — Hide reported entries or dismiss reports

> **As a** moderator, **I want** to hide reported entries or dismiss reports, **so that** the content stays trustworthy.

**Requirements:** FR-30, NFR-13 · **Priority:** Should · **Release:** R2 · **Story points:** 3 · **Issue:** #37

- **AC1** — **Given** an open report, **when** I hide the craft, **then** visitors no longer see it but its owner still does.
- **AC2** — **Given** an open report, **when** I dismiss it, **then** the craft stays visible and the report is closed.

---

## INVEST check

| Criterion | Question | How our stories satisfy it |
| --- | --- | --- |
| **I**ndependent | Can it be built in any order? | Mostly. Unavoidable dependencies are made explicit: US-09 needs US-08 (login); US-20 needs US-19. |
| **N**egotiable | Is it a conversation starter, not a contract? | The stories state goals; UI details are decided in design. |
| **V**aluable | Does it deliver value to a user? | Every story names a user and a benefit ("so that…"). There are no purely technical stories such as "create the database". |
| **E**stimable | Can we estimate it? | All stories have story points. |
| **S**mall | Fits in one iteration? | The largest stories are 5 points. US-15 (multiple photos) was split off from US-10. |
| **T**estable | Can we prove it is done? | Each story has Given/When/Then acceptance criteria. |

**Example of splitting:** the original need "add a craft with photos and location" was too big. It was split into US-09 (form), US-10 (one photo), US-11 (location) and US-15 (more photos, R2). This is a *split by workflow step / by data variation*.

---

## Exam Notes

- **Template (Connextra):** *As a <role>, I want <goal>, so that <benefit>.* The "so that" part captures the **value**, so don't drop it.
- **3 Cs (Ron Jeffries):** **Card** (the short text), **Conversation** (the details are discussed), **Confirmation** (the acceptance criteria).
- **Acceptance criteria in Gherkin:**
  - **Given** = precondition / context.
  - **When** = action.
  - **Then** = expected outcome.
  - They are directly executable as tests (BDD).
- **INVEST** (Bill Wake): Independent, Negotiable, Valuable, Estimable, Small, Testable.
- **Epic** = a big story, split into smaller stories. **Theme** = a group of related stories.
- **User story vs requirement vs use case:**

| | Requirement (FR) | User story | Use case |
| --- | --- | --- | --- |
| Viewpoint | System ("the system shall") | User ("as a … I want") | Interaction between actor and system |
| Detail | One precise capability | Small; details come from conversation | Full flow with alternatives |
| Typical use | Plan-driven, contracts | Agile backlog | Detailed behaviour, basis for UML |

- **Definition of Done** (the same for all stories) vs **acceptance criteria** (specific to each story). Don't confuse the two.
- **Story points** measure relative **effort / complexity**, not hours. **Velocity** is the number of points completed per iteration.
