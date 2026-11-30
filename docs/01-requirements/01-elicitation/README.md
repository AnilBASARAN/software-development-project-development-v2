# Requirements Elicitation

**Elicitation** is the activity of discovering requirements from stakeholders and other sources.
We do not "collect" requirements as if they were lying around: stakeholders often do not know exactly what they want,
describe solutions instead of problems, use their own jargon, and leave out things they consider obvious (*tacit knowledge*).

## Requirements engineering process

```mermaid
flowchart LR
    E[Elicitation] --> A[Analysis &<br/>negotiation]
    A --> S[Specification]
    S --> V[Validation]
    V -- "missing / wrong<br/>requirements" --> E
    M[(Requirements<br/>management)] -.- E & A & S & V
```

The process is **iterative**: validation usually reveals gaps that send us back to elicitation.
Requirements management (IDs, versions, change log, traceability) runs throughout.

## Techniques used in this project

| Technique | What it is | Strengths | Weaknesses | Used here |
| --- | --- | --- | --- | --- |
| **Interview** (structured / semi-structured / unstructured) | One-to-one conversation with prepared questions | Deep, rich information; follow-up questions possible | Time-consuming; depends on interviewer skill; one person's view | 5 semi-structured interviews → [interviews/](interviews) |
| **Questionnaire / survey** | Same written questions to many people | Many people, cheap, quantitative, anonymous | No follow-up; badly worded questions give useless answers; low response rate | 15 responses → [questionnaire.md](questionnaire.md) |
| **Observation / ethnography** | Watch users doing their real work | Reveals tacit knowledge, what people *do* vs. what they *say* | Slow; observer effect (people behave differently when watched) | Workshop visit notes inside the artisan interview |
| **Workshop / brainstorming** | Group session with several stakeholders | Fast agreement; conflicts surface early; creative ideas | Dominant participants; needs a facilitator | Moderator & guide session → [brainstorming.md](brainstorming.md) |
| **Document analysis** | Study existing documents, competitor products, laws | No stakeholder time needed; finds domain & legal constraints | May be outdated; does not show real needs | Competitor review, course requirements, GDPR/KVKK |
| **Prototyping** | Show a mock-up and collect feedback | Users react better to something concrete; finds UI requirements | Users may think the product is nearly done; can fix design too early | Wireframes in M2 |

## Artifacts

| File | Content |
| --- | --- |
| [personas.md](personas.md) | Five personas representing the stakeholder groups |
| [interviews/](interviews) | Interview guide and transcripts |
| [questionnaire.md](questionnaire.md) | Survey questions, responses and summary |
| [brainstorming.md](brainstorming.md) | Workshop notes |
| [document-analysis.md](document-analysis.md) | Course rules, KVKK/GDPR, competitor review |
| [raw-needs.md](raw-needs.md) | Consolidated list of stakeholder needs (N-xx), input to analysis |

> **Note:** The stakeholders and their answers are simulated for this course project, but are written to
> reflect realistic conversations with potential users.

---

## Exam Notes

- **Four core RE activities:** elicitation → analysis (& negotiation) → specification → validation; plus **requirements management**. Iterative, not a waterfall.
- **Why elicitation is hard:** problems of *scope* (unclear boundaries), *understanding* (users unsure of needs, tacit knowledge, different vocabulary), *volatility* (needs change).
- **Interview types:**
  - **Closed/structured:** fixed questions, easy to compare.
  - **Open/unstructured:** exploratory.
  - **Semi-structured:** a prepared guide plus follow-ups. This is the most common.
- **Questionnaire** gives *breadth*; **interview** gives *depth*. They are often combined: interviews first to find the topics, then a questionnaire to measure how common each need is.
- **Observation** is the best technique for **tacit knowledge** (things users do automatically and never mention).
- **Triangulation:** use several techniques/sources for the same need to increase confidence.
- Typical exam question: *"Which technique would you use when…"*
  - many geographically spread users → questionnaire
  - conflicting stakeholder groups → workshop
  - unclear UI needs → prototyping
  - users cannot explain their work → observation
  - legal or domain rules → document analysis
