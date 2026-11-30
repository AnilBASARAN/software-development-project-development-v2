# Requirements Workshop / Brainstorming

| | |
| --- | --- |
| **Date** | 2026-10-27, 90 min, online whiteboard |
| **Facilitator** | Analyst (project developer) |
| **Participants** | Can (moderator), Zeynep (tour guide), Selin (artisan's daughter, for Mehmet Usta), Elif (traveler) |
| **Goal** | (1) Resolve the location-privacy conflict, (2) agree on category moderation, (3) vote on the most important features |

## Session 1 — Location privacy (conflict resolution)

**Conflict:** travelers want to find places on a map (N-02); artisans and the moderator do not want private addresses published (N-08).

| Option | Proposed by | Pros | Cons |
| --- | --- | --- | --- |
| A. Exact address and pin | – | Easy to find | Privacy violation (KVKK), Mehmet refuses |
| B. City name only, no map | Selin | Full privacy | No map discovery (L2 = 100% important) |
| **C. Approximate pin (~1 km), contact info optional** | Elif | Map works, home not revealed | Pin is not exact |
| D. Exact pin only for public businesses (shops) | Zeynep | Shops get exact location | More complex, needs "is a business" flag |

**Decision:** **Option C** for all entries in the MVP — coordinates are stored and displayed **rounded to ~1 km**. Contact info is optional and entered by the contributor. Option D is noted as a future improvement.
→ Refines N-08. Everyone agreed (*consensus*).

## Session 2 — Categories and tags

- Agreed: **categories** come from a moderated list; users can **suggest** a new category; it is usable only after a moderator **approves** it. Rejected suggestions are not shown.
- Agreed: **tags** are free text, created by users, no moderation.
- Can: "I need to see who suggested what, and approve or reject with one click."
→ Refines N-13, N-14. Input for the **state machine diagram** of a category suggestion (Pending → Approved / Rejected).

## Session 3 — Brainstorming + dot voting

Each participant wrote ideas on sticky notes (no criticism during idea generation), then grouped them and voted with 5 dots each.

| Idea | Dots | Need |
| --- | --- | --- |
| Map of crafts around me | ●●●●● | N-02 |
| "How it is made" section with materials | ●●●● | N-05 |
| Reviews & stars | ●●● | N-12 |
| Report a fake entry | ●●● | N-15 |
| Very simple "add craft" form on phone | ●●● | N-09, N-16 |
| Opening hours / contact | ●● | N-18 |
| "Can I watch them work?" flag | ● | N-24 |
| English/Turkish content | ● | N-17 |
| Weight & size | ● | N-20 |
| Route planner | – | N-19 |
| Badges & gamification | – | (dropped) |
| Online payment | – | out of scope |

**New idea from the session:** "a craft can be **added by a shop on behalf of a maker**" (Selin + Ayşe's interview) → confirms N-21.

---

## Exam Notes

- A **requirements workshop** (e.g. JAD — Joint Application Development) brings stakeholders together to **resolve conflicts** and build **consensus** quickly. A facilitator is essential.
- **Brainstorming rules:** generate first, judge later; quantity over quality; build on others' ideas; then group (affinity diagram) and prioritise (dot voting).
- **Conflict resolution** options: negotiation, finding an option that satisfies both sides (here: approximate location), prioritising one stakeholder, or escalation to the sponsor.
- Workshops directly feed **analysis/negotiation** — elicitation and analysis overlap in practice.
