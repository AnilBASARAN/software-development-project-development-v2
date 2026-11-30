# Requirements Analysis

**Input:** raw needs N-01…N-24 ([raw-needs.md](../01-elicitation/raw-needs.md)).
**Output:** a grouped, unambiguous, conflict-free and prioritised set of needs, ready to be written as requirements (#4).

| Step | Question it answers | Section |
| --- | --- | --- |
| 1. Classification | Which needs belong together? | [§1](#1-classification-into-feature-areas) |
| 2. Clarification | What exactly does a vague need mean, and how can we test it? | [§2](#2-clarifying-ambiguous-needs) |
| 3. Conflict resolution | Which needs contradict each other, and how do we resolve that? | [§3](#3-conflicts-and-resolutions) |
| 4. Prioritisation | What do we build first, and what not at all? | [prioritisation.md](prioritisation.md) |

---

## 1. Classification into feature areas

Needs are grouped by the **capability** they ask for (affinity grouping). Each group will become a section of the SRS and, later, an epic of issues.

```mermaid
mindmap
  root((Local Craft<br/>Discovery Guide))
    F1 Discovery & search
      N-01 browse without account
      N-02 location / map
      N-03 search by name, category, material
      N-22 simple to use
    F2 Craft information
      N-04 story & cultural background
      N-05 process & materials
      N-06 photos
      N-18 contact & opening hours
      N-20 weight & size
      N-21 maker & where to buy
      N-24 workshop visits
    F3 Contribution & ownership
      N-09 quick to add
      N-10 keep up to date
      N-11 only owner edits
      N-16 mobile
    F4 Trust & quality
      N-07 authenticity
      N-12 ratings & reviews
      N-15 report & remove
    F5 Classification & moderation
      N-13 moderated categories
      N-14 free tags
    F6 Privacy & security
      N-08 approximate location
      N-23 account & data protection
    F7 Later
      N-17 multilingual content
      N-19 route planning
```

**Need type** (first indication of FR vs NFR):

| Type | Needs |
| --- | --- |
| Functional — *what the system does* | N-01, N-02, N-03, N-04, N-05, N-06, N-09, N-10, N-12, N-13, N-14, N-15, N-18, N-19, N-20, N-21, N-24 |
| Non-functional — *how well / under which constraints* | N-16 (portability), N-22 (usability), N-23 (security), N-17 (localisation) |
| Both | N-08 (FR: store/show rounded coordinates; NFR: privacy), N-11 (FR: edit own entry; NFR: authorisation) |
| Goal, not directly implementable | N-07 (authenticity) → decomposed, see §2 |

---

## 2. Clarifying ambiguous needs

Vague words ("simple", "quick", "trustworthy", "up to date") cannot be tested. For each, we ask *"How would we know it is satisfied?"*

| Need | Ambiguity | Clarified meaning (testable) |
| --- | --- | --- |
| **N-07** authenticity | Software cannot *verify* that a product is handmade. | Authenticity is supported **indirectly**: (a) mandatory *materials* and *production process* fields and a photo (N-05, N-06) give **evidence**; (b) community **reviews** (N-12) give **social proof**; (c) users can **report** fake entries and moderators remove them (N-15). No "verified" badge in this project. |
| **N-02** "near me" | Current GPS position? A chosen city? | Visitors can (a) see crafts on a map and pan/zoom to any area, (b) search by location name. Using the browser's current position is an extra (*Could*). |
| **N-09** "quick" | How quick? | A registered user can publish a craft with the required fields (name, category, description, materials, process, location, one photo) in **≤ 5 minutes** on a phone. Required fields **≤ 7**. |
| **N-22** "simple" | Simple for whom? | A first-time visitor can find a craft in a chosen town in **≤ 1 minute** without instructions; craft list and map are reachable from the home page in **≤ 1 click**. |
| **N-10** "up to date" | Who updates, and how do readers know? | The owner can edit/delete their entries at any time; each entry shows its **last updated** date. |
| **N-12** "trustworthy reviews" | What makes a review trustworthy? | Only registered users review; **one** review per user per craft; users cannot review their **own** craft; reviews show the date. |
| **N-08** "roughly where" | How rough? | Coordinates are **rounded to 2 decimal places (≈ 1.1 km)** before they are stored — the exact position is never saved. |
| **N-16** "on my phone" | Which phones? | All pages usable on screens **≥ 360 px** wide in current Chrome, Safari and Firefox; no native app. |

> Note on N-08: we round **before storing**, not only before displaying. If we stored the exact point and hid it in the UI,
> it could still leak through the API or a database breach. This is *privacy by design* (KVKK/GDPR data minimisation).

---

## 3. Conflicts and resolutions

| ID | Conflicting needs | Stakeholders | Resolution | Technique |
| --- | --- | --- | --- | --- |
| **CF-1** | N-02 find on a map **vs** N-08 keep home address private | Traveler, guide **vs** artisan, moderator | Approximate pin (≈1 km) for all entries; contact details optional and chosen by the contributor. Exact location for public businesses deferred. | Workshop consensus (WS Session 1) + survey data (L5 7%) |
| **CF-2** | N-09 quick contribution **vs** N-13 clean, approved categories | Contributors **vs** moderator | Contributor picks from **approved** categories; if none fits, picks *Other* **and** submits a suggestion. The craft is published immediately; the moderator can re-categorise it after approval. Contribution is never blocked by moderation. | Negotiation — both sides keep their core need |
| **CF-3** | N-21 a shop adds items for a maker **vs** N-11 "nobody else may change our entry" | Shop owner **vs** artisan | **Owner = the account that created the entry**, only it can edit/delete. The maker is a separate optional text field ("made by"). A maker who disagrees with an entry can **report** it (N-15). | Clarifying the concept "owner" in the glossary |
| **CF-4** | N-01 no account needed **vs** N-12/N-23 trustworthy, non-fake reviews | Traveler **vs** guide, moderator | **Reading** needs no account; **writing** (crafts, reviews, reports) needs an account. | Separate the conflicting operations (read vs write) |
| **CF-5** | All 24 needs **vs** constraint C-1 (one developer, one semester) | All stakeholders **vs** sponsor/time | Prioritise with **MoSCoW**, deliver in two releases (MVP, Final); defer the rest. | Prioritisation → [prioritisation.md](prioritisation.md) |

```mermaid
flowchart LR
    subgraph CF1[CF-1]
        N02[N-02 map discovery] <-->|conflict| N08[N-08 privacy]
    end
    CF1 --> R1[Rounded ≈1 km location<br/>stored, never exact]
    subgraph CF4[CF-4]
        N01[N-01 no account] <-->|conflict| N12[N-12 trusted reviews]
    end
    CF4 --> R4[Read: anyone<br/>Write: registered users]
```

---

## Exam Notes

- **Requirements analysis** = understanding, classifying, clarifying, resolving conflicts and prioritising. In many textbooks (Sommerville) it is called **"requirements analysis and negotiation"**.
- **Classification:** group related needs (by feature, by stakeholder, by FR/NFR). The groups later become SRS sections and epics.
- **Ambiguity** is the most common requirements defect. Fix it by asking for a **fit criterion** (Volere): *"How would we test that this is satisfied?"*
- A **goal** (e.g. "authentic content") is not directly implementable; **decompose** it into requirements the system can satisfy (goal-oriented RE).
- **Conflict types:** between stakeholders (CF-1), between a need and a constraint (CF-5), between two qualities (usability vs security).
- **Resolution strategies:**
  - **Negotiation / compromise:** find a solution that satisfies both sides (CF-2).
  - **Separate the conflicting cases:** e.g. read vs write (CF-4).
  - **Prioritise one side.**
  - **Escalate** the decision to the sponsor.
- Always **record the rationale** for a decision. *Why* we round coordinates is as important as the rule itself.
