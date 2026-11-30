# Vision and Scope

## 1. Problem statement

| | |
| --- | --- |
| **The problem of** | information about authentic local crafts being scattered across blogs, social media and word of mouth |
| **affects** | travelers who want authentic souvenirs and cultural experiences, and the artisans who make them |
| **the impact of which is** | travelers buy mass-produced "souvenirs", miss real craft workshops, and artisans lose visibility and income |
| **a successful solution would** | let travelers find, understand and evaluate local crafts near a place they visit, in one location-based guide |

## 2. Vision statement

> **For** travelers interested in authentic local culture,
> **who** want to find handmade, traditional products where they travel,
> **the** Local Craft Discovery Guide **is a** location-based web application
> **that** shows crafts on a map with their story, materials, production process and community reviews.
> **Unlike** general travel sites and social media,
> **our product** focuses only on crafts, is curated by its community, and protects artisans' privacy.

## 3. Scope

### In scope (product)
- Browse and search crafts (name, category, tag, location, material).
- Map view with approximate craft locations.
- User accounts; contributors add, edit and delete their own craft entries (photos, materials, process, measurements).
- Moderated category catalog (users suggest, moderators approve).
- Ratings and reviews (final release).

### Out of scope
- Online shop / payments, shipping.
- Native mobile apps (responsive web only).
- Real-time chat between users and artisans.
- Automatic translation.

### Assumptions and constraints
- **C-1** Must be delivered within one semester by a single developer.
- **C-2** Must be a web application deployable with free-tier hosting (Render).
- **C-3** Must use open map data (OpenStreetMap) — no paid map API.
- **A-1** Users have a modern browser and internet access.
- **A-2** Content is contributed by the community (no initial data import).

## 4. Success criteria
- A first-time visitor can find a craft near a chosen city in under 1 minute.
- A registered user can publish a craft with a photo and a location in under 5 minutes.
- The application is publicly deployed and backed by PostgreSQL.
- Every MVP requirement is traceable to an issue, code and a passing test.

---

## Exam Notes

- **Inception** answers *why* and *what roughly*: problem, vision, scope, constraints. Requirements engineering then makes "what" precise.
- **Problem statement template** (RUP): *The problem of… affects… the impact of which is… a successful solution would…*
- **Vision statement template** (Geoffrey Moore): *For… who… the… is a… that… Unlike… our product…*
- **Scope** = explicit *in scope* **and** *out of scope*. Writing "out of scope" prevents **scope creep**.
- **Constraint** = a non-negotiable restriction on the solution (time, budget, technology, law).
  **Assumption** = something believed true but not verified; if wrong, it is a project risk.
