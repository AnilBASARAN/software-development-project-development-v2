# Glossary

A shared vocabulary prevents ambiguity: the same word must mean the same thing to stakeholders, the SRS, the UML models and the code.
These terms become the candidate **classes** and **attributes** of the domain model in M2.

| Term | Definition | Not to be confused with |
| --- | --- | --- |
| **Craft** | A type of handmade, traditional or culturally significant product made in a specific place (e.g. hand-hammered tinned copper tray from Gaziantep). | A single physical item for sale — the system does not sell items. |
| **Craft entry** | The record describing a craft in the system: name, description, materials, process, location, photo(s), etc. Often shortened to "craft". | — |
| **Visitor** | Any person using the system without logging in. | — |
| **Registered user** | A person with an account who is logged in. | *Maker* — a registered user is not necessarily the maker. |
| **Moderator** | A registered user with permission to manage categories and handle reports. | Django superuser / system administrator (technical role). |
| **Owner** | The registered user who created a craft entry. Only the owner may edit or delete it. | *Maker* |
| **Contributor** | A registered user who creates content (craft entries, reviews, category suggestions). | — |
| **Maker** | The artisan who produces the craft. Stored as optional free text on the craft entry. | *Owner* — e.g. a shop owner may create an entry for a maker (CF-3). |
| **Category** | A moderator-controlled classification of crafts (e.g. Ceramics, Textile & Weaving, Metalwork). Each craft entry has exactly one. Includes the special category *Other*. | *Tag* |
| **Category suggestion** | A proposal by a registered user for a new category, made while creating or editing a craft entry and **linked to that entry**. Has a status: *Pending*, *Approved* or *Rejected*. When approved (or mapped to an existing category), the linked entry moves to that category if it is still in *Other* (FR-32). | — |
| **Tag** | A free-text keyword added by a contributor (e.g. "ottoman", "gift"). Not moderated. Stored in lowercase. | *Category* |
| **Approximate location** | Latitude and longitude rounded to 2 decimal places (≈ 1.1 km) plus a human-readable *location name* (e.g. "Avanos, Nevşehir"). The exact position is never stored. | Address |
| **Production process** | Description of how the craft is made (steps, tools, time). | — |
| **Materials** | What the craft is made of (e.g. "copper, tin"). | — |
| **Measurements** | Optional weight (grams) and volume (litres) of a typical item. | — |
| **Review** | A rating of 1–5 stars with an optional comment, written by a registered user about a craft entry. | *Report* |
| **Report** | A notice by a registered user that a craft entry is inappropriate (spam, not handmade, wrong information, offensive, other). | *Review* |
| **Hidden** | State of a craft entry removed from public view by a moderator after a report. Still visible to its owner and moderators. | Deleted |

---

## Exam Notes

- A **glossary** (also called a *data dictionary* when it covers data elements) is part of the SRS and reduces **ambiguity** and **synonym/homonym** problems.
  - **Synonym:** two words with the same meaning, e.g. "owner" and "creator". Pick one.
  - **Homonym:** one word with two meanings, e.g. "user" meaning a visitor or a registered user. Split it into two terms.
- **Nouns** in the glossary become candidate **classes and attributes**, **verbs** become candidate **operations or use cases** (noun/verb analysis, used in M2).
