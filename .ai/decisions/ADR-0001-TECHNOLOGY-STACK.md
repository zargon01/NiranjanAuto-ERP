# ADR-0001: Core Technology Stack

**Project:** Niranjan Auto ERP
**Status:** ACCEPTED
**Decision Authority:** Project Owner
**Date:** 2026-12-01

## 1. Context

The project requires a maintainable, modular, secure manufacturing
management and CRM application.

The core application technologies have been explicitly selected
by the project owner.

## 2. Approved Technologies

| Layer | Technology | Status |
|---|---|---|
| Backend | Python + FastAPI | FIXED |
| Frontend | React | FIXED |
| CSS Framework | Tailwind CSS | FIXED |

These decisions are confirmed and must not be replaced without
explicit approval from the project owner.

## 3. Agent Decision Authority

Agents have engineering autonomy to select the remaining technologies.

This includes:

- Database technology
- Database architecture
- ORM and database access patterns
- Migration tooling
- Authentication and authorization implementation
- Frontend state management
- API communication libraries
- Testing frameworks
- Logging and monitoring
- Caching
- Background task processing
- Deployment infrastructure
- CI/CD tooling
- Supporting libraries and utilities

## 4. Technology Selection Requirements

Before selecting significant technologies, agents must:

1. Understand the functional and non-functional requirements.
2. Evaluate project complexity and expected usage.
3. Consider security and data integrity.
4. Consider maintainability and future extensibility.
5. Evaluate operational and infrastructure costs.
6. Consider compatibility with the approved technology stack.
7. Avoid unnecessary dependencies and overengineering.

## 5. Decision Documentation

Significant technology selections must be recorded as Architecture
Decision Records (ADRs) under:

.ai/decisions/

Each ADR should include:

- Problem being solved
- Selected technology
- Alternatives considered
- Reason for selection
- Advantages and disadvantages
- Security implications
- Operational implications
- Consequences of the decision

## 6. Approval Boundaries

Agents may independently make routine technical decisions.

User approval is required before:

- Replacing FastAPI, React or Tailwind CSS.
- Making major architectural changes.
- Introducing technologies with significant financial implications.
- Making irreversible infrastructure decisions.
- Introducing significant security or data ownership risks.

Agents must not confuse technical autonomy with authority to
change business requirements.

## 7. Final Decision

The approved core stack is:

- Backend: FastAPI
- Frontend: React
- Styling: Tailwind CSS

All other technology selections are delegated to the engineering agents,
subject to the governance rules defined in AGENTS.md.
