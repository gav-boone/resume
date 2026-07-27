# Platform Developer — Study Guide
> Mapped to job description qualifications. Your experience is noted where relevant.

---

## 1. Platform Product Development

**What to know:**
- A "platform product" is a shared capability or service other teams build on top of — think APIs, internal tools, data pipelines, integration layers
- Key concepts: versioning, backward compatibility, developer experience (DX), self-service design
- Platform thinking: build once, used by many — reliability and documentation matter more than in one-off apps

**Your experience to reference:**
- HIT Tool — built and handed off to another owner; that's platform thinking
- falsey-finder and snsu-tracker — internal tools serving operational teams, not just yourself
- APM program — built infrastructure (2,000+ models, pipelines) that others depend on

**Study:**
- What makes a good internal platform vs. a one-off tool?
- Platform engineering vs. software engineering — the distinction
- Inner source / developer portal concepts (Backstage, etc.)

---

## 2. Web Development — HTML, JavaScript, CSS

**What to know:**
- Core HTML semantics: forms, tables, semantic tags (article, section, nav, main)
- CSS: box model, flexbox, grid, responsive design basics
- JavaScript: DOM manipulation, fetch/async-await, event handling, ES6+ syntax (arrow functions, destructuring, modules)

**Your experience to reference:**
- React (Vite, MUI, TanStack Query, Recharts) across falsey-finder and snsu-tracker
- REST API consumption from the frontend

**Study:**
- Vanilla JS fundamentals — you work in React, but be ready to explain JS without a framework
- CSS specificity and the cascade
- Accessibility basics (ARIA roles, semantic HTML)

---

## 3. Object Oriented Programming (OOP)

**What to know:**
- Four pillars: Encapsulation, Abstraction, Inheritance, Polymorphism
- Classes, instances, constructors, methods
- When to use OOP vs. functional approaches
- Python OOP: `__init__`, `@property`, `@classmethod`, `@staticmethod`, dunder methods

**Your experience to reference:**
- Python across all your projects — be ready to show a class you've written
- FastAPI models (Pydantic) are a form of OOP in practice

**Study:**
- Write a simple class from scratch (e.g., a `DataPipeline` class with methods)
- Understand composition vs. inheritance
- SOLID principles at a high level

---

## 4. Continuous Integration (CI) / Software Development Process

**What to know:**
- CI: automatically build and test code on every push (GitHub Actions, Jenkins, GitLab CI)
- CD: automatically deploy passing builds to staging or production
- Key practices: automated testing, linting, code review gates, branch strategies (trunk-based, GitFlow)

**Your experience to reference:**
- pre-commit hooks (Ruff, ESLint) in falsey-finder — that's the first gate in a CI pipeline
- pytest + coverage — automated test suite
- Git usage across projects

**Study:**
- How a basic GitHub Actions workflow file is structured (`.github/workflows/`)
- What a CI pipeline does step-by-step: lint → test → build → deploy
- The difference between CI, CD (Continuous Delivery), and CD (Continuous Deployment)

---

## 5. Data Modeling & Management

**What to know:**
- Relational modeling: entities, attributes, relationships, normalization (1NF–3NF)
- ERD diagrams — be able to sketch one
- SQL: SELECT, JOIN (inner/left/right), GROUP BY, WHERE, subqueries
- Schema design decisions: when to normalize vs. denormalize

**Your experience to reference:**
- SQLite (falsey-finder), PostgreSQL, MS SQL on resume
- Data pipelines processing historian exports
- Pandas for data transformation

**Study:**
- Write a few JOIN queries from scratch
- Explain the difference between a fact table and a dimension table
- Know what an index does and when to use one

---

## 6. Change Management

**What to know (two meanings in this context):**

**IT Change Management (ITSM):**
- Formal process for requesting, reviewing, approving, and implementing changes to systems
- Change types: standard (pre-approved), normal (reviewed), emergency
- CAB (Change Advisory Board) — who approves changes
- Minimizing risk and downtime during deployments

**Organizational Change Management:**
- Stakeholder communication, training, adoption
- Relevant when rolling out a new platform to end users

**Your experience to reference:**
- HIT Tool rollout — trained a teammate, handed off ownership
- APM program — moved from trial to 2 production sites (that's a change rollout)
- Capital project coordination — managing scope, schedule, stakeholder expectations

**Study:**
- ITIL change management process flow
- What a change request (CR) typically includes
- How to communicate a breaking change to downstream users

---

## 7. REST & SOAP APIs

**What to know:**

**REST:**
- HTTP methods: GET, POST, PUT, PATCH, DELETE — and when to use each
- Status codes: 200, 201, 400, 401, 403, 404, 422, 500
- Request/response structure: headers, body, query params, path params
- Authentication: API keys, Bearer tokens, OAuth2 basics
- Statelessness — each request is self-contained

**SOAP:**
- XML-based protocol, uses WSDL to define the service contract
- More rigid and verbose than REST; common in enterprise/legacy systems
- You may encounter it integrating with older ERP or ITSM systems (SAP, ServiceNow)

**Your experience to reference:**
- FastAPI REST API in snsu-tracker — documented endpoint suite
- REST API consumption in React frontends via TanStack Query / fetch

**Study:**
- Be able to explain REST constraints (stateless, uniform interface, etc.)
- Know what a WSDL file is and what it describes
- Understand the difference between REST and GraphQL at a high level

---

## 8. Integration Technologies

**What to know:**
- Application integration patterns: point-to-point, hub-and-spoke, ESB (Enterprise Service Bus), event-driven
- Modern tools: MuleSoft, Azure Integration Services, AWS EventBridge, Kafka, webhooks
- iPaaS (Integration Platform as a Service): Boomi, Workato, MuleSoft
- ETL vs. ELT pipelines
- Middleware and message queues (RabbitMQ, Azure Service Bus)

**Your experience to reference:**
- Power Automate (HIT Tool) — low-code integration platform
- Data pipelines from historian exports — ETL in practice
- SSE (Server-Sent Events) in falsey-finder — real-time data streaming pattern

**Study:**
- What is an ESB and why did iPaaS replace it?
- Event-driven architecture basics: producers, consumers, topics
- When to use a message queue vs. a direct API call

---

## 9. Agile Methodologies

**What to know:**
- Scrum: sprints (1–4 weeks), ceremonies (standup, sprint planning, retrospective, review), roles (PO, Scrum Master, Dev Team)
- Kanban: continuous flow, WIP limits, visual board
- Agile values (Agile Manifesto): individuals over processes, working software over documentation, customer collaboration, responding to change
- Backlog grooming, story points, velocity, definition of done

**Your experience to reference:**
- Coordinated 13+ simultaneous capital projects — planning and prioritization under constraints
- Iterative delivery: APM trial → production is an agile-style increment

**Study:**
- Scrum ceremonies and their purpose — be ready to describe each in 1–2 sentences
- The difference between a user story and a task
- How Agile differs from Waterfall

---

## 10. ITSM Processes

**What to know:**
- Based on ITIL framework — IT service lifecycle management
- **Incident Management:** restore service ASAP after an unplanned outage; P1–P4 priority levels
- **Problem Management:** find and eliminate the root cause of recurring incidents (RCA)
- **Change Management:** (covered above in section 6)
- **Project Development:** structured delivery of new capabilities within ITSM governance

**Key distinction:** Incident = fix it now. Problem = prevent it from happening again.

**Your experience to reference:**
- APM anomaly detection — proactive identification of equipment issues before failure (that's problem management thinking)
- Capital project coordination — structured delivery with stakeholders

**Study:**
- ITIL incident vs. problem vs. change — be able to give an example of each
- What an SLA (Service Level Agreement) is and why it matters
- What a post-incident review (PIR) or RCA document looks like

---

## Quick Reference — Concepts to Be Able to Define in 30 Seconds

| Term | One-liner |
|---|---|
| REST API | Stateless HTTP interface using standard methods and status codes |
| CI/CD | Automated pipeline to test and deploy code on every change |
| OOP | Code organized around objects with state and behavior |
| Agile | Iterative delivery in short cycles with continuous feedback |
| ITSM | Framework for managing IT services across their lifecycle |
| Incident | Unplanned disruption — restore service fast |
| Problem | Root cause of incidents — prevent recurrence |
| Change Management | Controlled process for modifying production systems |
| Platform Product | Shared capability built once, consumed by many teams |
| Data Modeling | Designing how data is structured, stored, and related |
