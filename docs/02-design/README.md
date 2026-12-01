# M2 — Design & Modeling

Requirements (M1) say **what** the system must do. Design decides **how**: the structure of the software (classes, components, database, deployment) and its behaviour (flows, interactions, states).
We model with **UML 2.5**. Diagrams are written in PlantUML (`diagrams/*.puml`) and rendered to SVG with `scripts/render-diagrams.sh`.

## UML diagram types

UML 2.5 defines **14 diagram types** in two families. Bold = used in this project.

```mermaid
flowchart TB
    UML[UML 2.5 diagrams]
    UML --> S[Structural<br/><i>what the system IS</i>]
    UML --> B[Behavioral<br/><i>what the system DOES</i>]
    S --> S1[<b>Class</b>]
    S --> S2[Object]
    S --> S3[<b>Component</b>]
    S --> S4[<b>Deployment</b>]
    S --> S5[Package]
    S --> S6[Composite structure]
    S --> S7[Profile]
    B --> B1[<b>Use case</b>]
    B --> B2[<b>Activity</b>]
    B --> B3[<b>State machine</b>]
    B --> I[Interaction]
    I --> I1[<b>Sequence</b>]
    I --> I2[Communication]
    I --> I3[Timing]
    I --> I4[Interaction overview]
```

| Diagram | Family | Question it answers | Our document | Issue |
| --- | --- | --- | --- | --- |
| Use case | Behavioral | Who uses the system for what? | [use cases](../01-requirements/03-specification/use-cases.md) (M1) | #6 |
| **Class** | Structural | Which concepts/classes exist and how are they related? | [01-class-diagram.md](01-class-diagram.md) | #41 |
| **Activity** | Behavioral | What is the flow of steps and decisions in a process? | [02-activity-diagrams.md](02-activity-diagrams.md) | #42 |
| **Sequence** | Behavioral (interaction) | Which objects exchange which messages, in which order? | [03-sequence-diagrams.md](03-sequence-diagrams.md) | #43 |
| **State machine** | Behavioral | Which states does one object go through, triggered by which events? | [04-state-machine-diagrams.md](04-state-machine-diagrams.md) | #44 |
| **Component / Deployment** | Structural | How is the software split into parts, and where does it run? | 05-architecture.md | #45 |
| ER (not UML) | Data | How is the data stored in tables? | 06-database.md | #46 |
| Wireframes (not UML) | UI | What does the user see? | 07-wireframes.md | #47 |

## How the models connect

```mermaid
flowchart LR
    G[Glossary] -->|nouns| CD[Class diagram]
    UC[Use cases] -->|flows| AD[Activity diagrams]
    UC -->|steps × classes| SD[Sequence diagrams]
    CD -->|objects in| SD
    CD -->|status attributes| SM[State machines]
    CD -->|persistent classes| ER[ER diagram]
    NFR[NFRs] --> ARCH[Component & deployment]
```

Every model element is traced back to the requirements, and later forward to the code (traceability matrix, *Design* column).

---

## Exam Notes

- **Structural** diagrams show the **static** structure (things and relationships); **behavioral** diagrams show **dynamic** behaviour over time.
- **Interaction diagrams** are a subgroup of behavioral diagrams: sequence, communication, timing, interaction overview.
- **Sequence vs communication:** same information (objects + messages), different emphasis. Sequence diagrams emphasise **time order**; communication diagrams emphasise **links** between objects.
- **Activity vs state machine:** an activity diagram shows the flow of **a process** (possibly across many objects). A state machine shows the life cycle of **one object** reacting to events.
- **Class vs object diagram:** a class diagram shows **types**; an object diagram is a **snapshot of instances** at one moment.
- The ER diagram is **not UML**. It is a data-modelling notation (Chen / crow's foot).
