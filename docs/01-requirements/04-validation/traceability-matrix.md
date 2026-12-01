# Traceability Matrix

> **Generated** by `scripts/trace.py --write` from the requirement documents. Do not edit by hand.
> Columns *Design*, *Code* and *Test* are filled in during M2 and M3.

## 1. Forward traceability: need → requirements

| Need | Description | Requirements |
| --- | --- | --- |
| N-01 | I want to look around without signing up. | FR-01, FR-02 |
| N-02 | Show me crafts near where I am / where I'm going, on a map. | FR-05, FR-06, FR-11, NFR-07, NFR-08 |
| N-03 | I search by town, by type (weaving, ceramics) or by material. | FR-03, FR-04, NFR-07 |
| N-04 | Tell me the story — why this craft belongs to this place. | FR-02, FR-09 |
| N-05 | Show how it is made and what it is made of. | FR-02, FR-09 |
| N-06 | I need photos. | FR-10, FR-16 |
| N-07 | I can't tell real handmade from factory products / fake artisans. | FR-09, FR-10, FR-26, FR-29 |
| N-08 | Don't publish my home address; roughly where is enough. | FR-12, NFR-16 |
| N-09 | Adding something must be quick and simple, from my phone. | FR-09, FR-11, FR-32, NFR-03 |
| N-10 | Information must be kept up to date; I must be able to change or remove it. | FR-17, FR-18, FR-19, FR-20, FR-31, NFR-05 |
| N-11 | Nobody else should be able to change our entry. | FR-17, FR-18, FR-19, NFR-13 |
| N-12 | I trust reviews from real visitors. | FR-26, FR-27, FR-28, FR-31 |
| N-13 | Categories must stay clean — suggestions approved by a moderator. | FR-21, FR-22, FR-23, FR-24, FR-32, NFR-13 |
| N-14 | Free tags are fine for extra description. | FR-25 |
| N-15 | Let users report spam/fake entries; moderators remove them. | FR-29, FR-30, NFR-13 |
| N-16 | I use my phone for everything when travelling. | NFR-03, NFR-08, NFR-18 |
| N-17 | Foreign tourists can't read Turkish. | **Won't have (this time)** |
| N-18 | How do I contact them, when are they open? | FR-14 |
| N-19 | Plan a route with several stops. | **Won't have (this time)** |
| N-20 | How big / heavy is it? Will it fit in my luggage? | FR-13, NFR-05 |
| N-21 | Show who made it and where to buy it; a shop may add items for a maker. | FR-14 |
| N-22 | Keep it simple — I just want to look around me. | NFR-01, NFR-02, NFR-04 |
| N-23 | Protect my account and personal data; one review per person. | FR-07, FR-08, FR-27, NFR-12, NFR-14, NFR-15, NFR-16 |
| N-24 | Can visitors watch the maker work? | FR-15 |

## 2. Functional requirements → stories → use cases → issues

| FR | Pri. | Rel. | Needs (backward) | User stories | Use cases | Issues | Design | Code | Test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FR-01 | Must | R1 | N-01 | US-01 | UC-01 | #12 | — | — | — |
| FR-02 | Must | R1 | N-01, N-04, N-05 | US-02 | UC-02 | #13 | — | — | — |
| FR-03 | Must | R1 | N-03 | US-03 | UC-01 | #14 | — | — | — |
| FR-04 | Must | R1 | N-03 | US-04 | UC-01 | #15 | — | — | — |
| FR-05 | Must | R1 | N-02 | US-05 | UC-03 | #16 | — | — | — |
| FR-06 | Could | R2 | N-02 | US-06 | UC-03a | #17 | — | — | — |
| FR-07 | Must | R1 | N-23 | US-07 | UC-04 | #18 | — | — | — |
| FR-08 | Must | R1 | N-23 | US-08 | UC-05 | #19 | — | — | — |
| FR-09 | Must | R1 | N-04, N-05, N-07, N-09 | US-09 | UC-06 | #20 | — | — | — |
| FR-10 | Must | R1 | N-06, N-07 | US-10 | UC-06, UC-08 | #21 | — | — | — |
| FR-11 | Must | R1 | N-02, N-09 | US-11 | UC-06, UC-07 | #22 | — | — | — |
| FR-12 | Must | R1 | N-08 | US-11 | UC-06, UC-07 | #22 | — | — | — |
| FR-13 | Should | R1 | N-20 | US-12 | UC-06 | #23 | — | — | — |
| FR-14 | Should | R2 | N-18, N-21 | US-13 | UC-06 | #24 | — | — | — |
| FR-15 | Could | R2 | N-24 | US-14 | UC-06 | #25 | — | — | — |
| FR-16 | Should | R2 | N-06 | US-15 | UC-08 | #26 | — | — | — |
| FR-17 | Must | R1 | N-10, N-11 | US-02, US-16 | UC-02, UC-09 | #13, #27 | — | — | — |
| FR-18 | Must | R1 | N-10, N-11 | US-16 | UC-09 | #27 | — | — | — |
| FR-19 | Must | R1 | N-10, N-11 | US-17 | UC-10 | #28 | — | — | — |
| FR-20 | Should | R1 | N-10 | US-18 | UC-11 | #29 | — | — | — |
| FR-21 | Must | R1 | N-13 | US-09, US-19 | UC-06 | #20, #30 | — | — | — |
| FR-22 | Must | R1 | N-13 | US-19 | UC-12 | #30 | — | — | — |
| FR-23 | Must | R1 | N-13 | US-20 | UC-13 | #31 | — | — | — |
| FR-32 | Must | R1 | N-09, N-13 | US-19, US-20 | UC-13 | #30, #31 | — | — | — |
| FR-24 | Should | R1 | N-13 | US-21 | UC-14 | #32 | — | — | — |
| FR-25 | Should | R1 | N-14 | US-22 | UC-06, UC-09 | #33 | — | — | — |
| FR-26 | Should | R2 | N-07, N-12 | US-23 | UC-15 | #34 | — | — | — |
| FR-27 | Should | R2 | N-12, N-23 | US-23 | UC-15 | #34 | — | — | — |
| FR-31 | Should | R2 | N-10, N-12 | US-23 | UC-15 | #34 | — | — | — |
| FR-28 | Should | R2 | N-12 | US-24 | UC-02 | #35 | — | — | — |
| FR-29 | Should | R2 | N-07, N-15 | US-25 | UC-16 | #36 | — | — | — |
| FR-30 | Should | R2 | N-15 | US-26 | UC-17 | #37 | — | — | — |

## 3. Non-functional requirements → stories

| NFR | Pri. | Needs | User stories | Test |
| --- | --- | --- | --- | --- |
| NFR-01 | Must | N-22 | — | — |
| NFR-02 | Must | N-22 | US-01 | — |
| NFR-03 | Must | N-09, N-16 | US-09 | — |
| NFR-04 | Must | N-22 | US-09 | — |
| NFR-05 | Must | N-10, N-20 | US-09, US-10, US-12, US-15, US-22 | — |
| NFR-06 | Should | — | — | — |
| NFR-07 | Should | N-02, N-03 | US-01, US-03 | — |
| NFR-08 | Should | N-02, N-16 | US-05 | — |
| NFR-09 | Must | — | — | — |
| NFR-10 | Should | — | — | — |
| NFR-11 | Should | — | — | — |
| NFR-12 | Must | N-23 | US-07 | — |
| NFR-13 | Must | N-11, N-13, N-15 | US-08, US-16, US-17, US-20, US-21, US-23, US-26 | — |
| NFR-14 | Must | N-23 | US-02 | — |
| NFR-15 | Must | N-23 | — | — |
| NFR-16 | Must | N-08, N-23 | US-07, US-11 | — |
| NFR-17 | Should | — | US-10 | — |
| NFR-18 | Must | N-16 | — | — |
| NFR-19 | Must | — | — | — |
| NFR-20 | Must | — | US-05 | — |
| NFR-21 | Must | — | — | — |

## 4. Coverage check

Result of the last run: **no gaps**. Every need is satisfied by a requirement or explicitly deferred, every FR has a source, a user story and a use case, and every story has an issue.
