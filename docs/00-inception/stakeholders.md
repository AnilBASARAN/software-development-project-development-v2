# Stakeholder Analysis

A **stakeholder** is anyone who affects or is affected by the system. A **user** is a stakeholder who interacts with it directly.

## Stakeholder register

| ID | Stakeholder | Type | Interest / goal | Influence | Interest | Elicitation technique |
| --- | --- | --- | --- | --- | --- | --- |
| SH-1 | **Traveler** (visitor & registered) | Primary user | Find authentic crafts near a destination, trust the information | Medium | High | Interviews, questionnaire |
| SH-2 | **Artisan / maker** | Primary user | Be discovered, tell the story of the craft, protect home address | Medium | High | Interview, observation (workshop visit) |
| SH-3 | **Local tour guide** | Secondary user | Recommend crafts to groups, find workshops for tours | Low | Medium | Interview |
| SH-4 | **Moderator / admin** | Primary user | Keep categories clean, remove spam | High | High | Workshop / brainstorming |
| SH-5 | **Souvenir shop owner** | Secondary user | List handmade products sold in the shop | Low | Medium | Interview |
| SH-6 | **Course instructor** | Sponsor / customer | Good process, documentation, working deployment | High | High | Course requirements document |
| SH-7 | **Cultural heritage organisations** | Indirect | Preserve and promote traditional crafts | Low | Low | Document analysis |

## Power / interest grid

```mermaid
quadrantChart
    title Stakeholder power / interest grid
    x-axis Low interest --> High interest
    y-axis Low influence --> High influence
    quadrant-1 Manage closely
    quadrant-2 Keep satisfied
    quadrant-3 Monitor
    quadrant-4 Keep informed
    Traveler: [0.85, 0.55]
    Artisan: [0.8, 0.5]
    Moderator: [0.75, 0.8]
    Instructor: [0.9, 0.92]
    Tour guide: [0.55, 0.25]
    Shop owner: [0.5, 0.2]
    Heritage orgs: [0.25, 0.15]
```

## User roles (derived)

| Role | Description |
| --- | --- |
| **Visitor** | Not logged in. Can browse, search, view the map. |
| **Registered user** | Can additionally contribute crafts, suggest categories, rate and review. |
| **Moderator** | Can approve/reject category suggestions and remove inappropriate content. |

> Artisans, tour guides and shop owners are all *registered users* in the system; their different needs become
> different requirements, not different roles.

---

## Exam Notes

- **Stakeholder ≠ user.** The instructor (sponsor) never uses the app but has high influence.
- **Types:** primary (direct users), secondary (occasional/indirect users), key/sponsor (funds or approves), indirect (affected only).
- **Power/interest grid (Mendelow):** high power + high interest → *manage closely*; high power + low interest → *keep satisfied*;
  low power + high interest → *keep informed*; low/low → *monitor*.
- A missing stakeholder = missing requirements. Stakeholder identification is the **first step of elicitation**.
- **Role vs persona:** a role is a set of permissions in the system; a persona is a fictional, concrete representative user used in elicitation and design.
