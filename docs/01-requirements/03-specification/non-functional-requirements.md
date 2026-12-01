# Non-Functional Requirements

Non-functional requirements (NFRs) describe **how well** the system works and **under which constraints**.
They are classified with **FURPS+**. The "F" (functionality) is covered by the FRs. Security is listed separately because of its importance.

Each NFR has a **fit criterion**: a measurable condition that tells us whether the requirement is met.

## Usability (U)

| ID | Requirement | Fit criterion | Source | Pri. | V |
| --- | --- | --- | --- | --- | --- |
| NFR-01 | A first-time *visitor* shall be able to find a craft in a chosen town without help. | At least 4 of 5 test users who have never seen the system succeed within **1 minute**. | N-22 | Must | T (usability test) |
| NFR-02 | The craft list and the map shall be reachable from the home page. | **≤ 1 click** from the home page. | N-22 | Must | I |
| NFR-03 | A *registered user* shall be able to publish a craft entry on a phone quickly. | At least 4 of 5 test users publish an entry with the required fields and a photo within **5 minutes** on a phone. | N-09, N-16 | Must | T (usability test) |
| NFR-04 | Validation errors shall be shown next to the related field in plain language. | Every form error message names the field and the problem (e.g. "Weight must be a positive number"). | N-22 | Must | I |

## Reliability (R)

| ID | Requirement | Fit criterion | Source | Pri. | V |
| --- | --- | --- | --- | --- | --- |
| NFR-05 | All input shall be validated on the **server**, independent of client-side checks. | API tests that send invalid data directly (missing required fields, negative measurements, coordinates outside ±90/±180, files > 5 MB or of the wrong type) receive HTTP 400 and nothing is stored. | N-10, N-20 | Must | T |
| NFR-06 | No data shall be lost when the application restarts or is redeployed. | After a redeploy, all crafts, users and photos created before it are still available. *(v1.1, D-4: Render's free tier has an ephemeral file system, so photos must be stored outside the web service, e.g. in object storage. To be decided in the deployment design, M2.)* | — | Should | D |

## Performance (P)

| ID | Requirement | Fit criterion | Source | Pri. | V |
| --- | --- | --- | --- | --- | --- |
| NFR-07 | The list and search API shall respond quickly with many entries. | 95th percentile response time **≤ 1 s** with 1,000 craft entries; results paginated (20 per page). | N-02, N-03 | Should | A / T |
| NFR-08 | The map page shall load quickly on a mobile connection. | Markers visible **≤ 3 s** on a simulated "Fast 4G" connection (Chrome DevTools). | N-02, N-16 | Should | T |

## Supportability (S)

| ID | Requirement | Fit criterion | Source | Pri. | V |
| --- | --- | --- | --- | --- | --- |
| NFR-09 | Every *Must* functional requirement shall be covered by automated tests that run on every push. | The traceability matrix links each Must-FR to at least one test; CI passes on `main`. | C-1, SH-6 | Must | I |
| NFR-10 | The REST API shall be documented. | An OpenAPI (Swagger) page lists all endpoints with request/response schemas. | SH-6 | Should | I |
| NFR-11 | A developer shall be able to run the whole system locally with one command. | `docker compose up` starts the frontend, backend and database on a clean machine. | SH-6 | Should | D |

## Security and privacy (+)

| ID | Requirement | Fit criterion | Source | Pri. | V |
| --- | --- | --- | --- | --- | --- |
| NFR-12 | Passwords shall never be stored in plain text. | Passwords are stored only as salted hashes (e.g. PBKDF2). This is verified by inspecting the database. | N-23 | Must | I |
| NFR-13 | Authorisation shall be enforced on the server. | API tests: a non-owner editing or deleting a craft gets **403**. A non-moderator approving a category or handling a report gets **403**. Unauthenticated write requests get **401**. | N-11, N-13, N-15 | Must | T |
| NFR-14 | Users' email addresses shall never be publicly visible. | No public page or public API response contains an email address. | N-23 (KVKK) | Must | T |
| NFR-15 | All traffic in deployment shall be encrypted. | The deployed site is served over **HTTPS** only. | N-23 | Must | D |
| NFR-16 | Only the minimum personal data shall be collected. | User accounts store only username, email and password hash (data minimisation). | N-08, N-23 (KVKK) | Must | I |
| NFR-17 | Contributors shall confirm their right to publish an uploaded photo. | The upload form contains a mandatory confirmation that the photo is the user's own or licensed. | DA (copyright) | Should | I |

## Portability (+)

| ID | Requirement | Fit criterion | Source | Pri. | V |
| --- | --- | --- | --- | --- | --- |
| NFR-18 | The user interface shall work on mobile and desktop browsers. | All pages are usable without horizontal scrolling at widths **≥ 360 px** in the versions of Chrome, Safari and Firefox released in the 12 months before the release date. *(v1.1, D-5)* | N-16 | Must | T |

## Implementation and deployment constraints (+)

| ID | Requirement | Source | Pri. | V |
| --- | --- | --- | --- | --- |
| NFR-19 | The system shall be a web application with a REST API backend (Django + Django REST Framework), a React + TypeScript frontend and a PostgreSQL database in deployment. | C-2, technology evaluation | Must | I |
| NFR-20 | Map tiles shall come from OpenStreetMap; no paid map API shall be used. | C-3 | Must | I |
| NFR-21 | The system shall be deployable to Render's free tier from the repository. | C-2 | Must | D |

---

## FURPS+ overview

```mermaid
mindmap
  root((NFRs))
    Usability
      NFR-01 find craft ≤ 1 min
      NFR-02 ≤ 1 click
      NFR-03 publish ≤ 5 min
      NFR-04 clear errors
    Reliability
      NFR-05 server validation
      NFR-06 no data loss
    Performance
      NFR-07 API ≤ 1 s
      NFR-08 map ≤ 3 s
    Supportability
      NFR-09 automated tests
      NFR-10 API docs
      NFR-11 one-command setup
    Plus
      Security & privacy
        NFR-12 … NFR-17
      Portability
        NFR-18 ≥ 360 px
      Constraints
        NFR-19 … NFR-21
```

---

## Exam Notes

- **FR vs NFR:**
  - An FR says *what* the system does: "users can log in".
  - An NFR says *how well* it does it, or under which *constraints*: "passwords are hashed", "the response takes ≤ 1 s".
  - Test question: *"Can I remove it and still have the same functions?"* If yes, it is an NFR.
- **FURPS+ (Grady, HP):**
  - **F**unctionality, **U**sability, **R**eliability, **P**erformance, **S**upportability.
  - The **+** covers design and implementation constraints, interfaces, physical requirements and legal requirements.
- **ISO/IEC 25010** is the other quality model that often comes up in exams. Its 8 characteristics: functional suitability, performance efficiency, compatibility, usability, reliability, security, maintainability, portability.
- **An NFR without a fit criterion is not verifiable.** Always ask "how would we measure it?" (Volere template: *description + rationale + fit criterion*).
- NFRs often **conflict** with each other. Examples: security vs usability (strong passwords vs easy sign-up), performance vs maintainability.
- NFRs have a strong **architectural impact**. For example, NFR-13 (server-side authorisation) and NFR-12 shape the design in M2.
- **Constraint vs quality requirement:** a constraint limits the solution space (e.g. "must use PostgreSQL"); a quality requirement measures a property (e.g. "≤ 1 s").
