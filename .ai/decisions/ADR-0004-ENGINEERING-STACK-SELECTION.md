# ADR-0004: Engineering Stack Selection and Database Approval

**Project:** Niranjan Auto ERP
**Status:** ACCEPTED
**Decision type:** Engineering technology selection
**Decision Authority:** Project Owner
**Date:** 2026-12-03
**Related:** ADR-0001 (core technology stack), ADR-0002 (engineering phase), ADR-0003 (module catalogue), ADR-0005 (acceptance criteria)

## 1. Context

ADR-0001 fixed only Python + FastAPI, React and Tailwind CSS. It delegated database
technology, ORM and access patterns, migration tooling, authentication implementation,
API libraries, testing frameworks, logging, CI/CD and deployment infrastructure to
engineering, subject to documented selection.

On 2026-12-03 the project owner reviewed one consolidated technology-stack proposal and
approved items A1–A9. Production hosting and deployment (A10) were deliberately deferred.
This ADR records the approved selections so that no skill, plan or implementation treats
them as unapproved, and so that PostgreSQL is no longer incorrectly attributed to
ADR-0001.

## 2. Decision

The following are approved for the Niranjan Auto ERP v1 engineering baseline.

| ID | Selection | Scope |
|---|---|---|
| **A1** | PostgreSQL 17 (16+ minimum) | Primary relational database |
| **A2** | SQLAlchemy 2.x, Alembic, psycopg 3, synchronous service pattern | Data access, migrations, driver and transaction style |
| **A3** | REST/JSON `/api/v1`, OpenAPI 3.1, Pydantic v2 | API style, contract generation and validation |
| **A4** | Database-backed server sessions, Argon2id (`argon2-cffi`), CSRF protection | Authentication and session implementation |
| **A5** | TypeScript, Vite, React Router, TanStack Query, React Hook Form, Zod, Recharts, selective Radix UI primitives | Frontend implementation |
| **A6** | Custom read-only SVG/CSS Gantt for v1 | Scheduling and monitoring visualisation; interactive scheduling deferred |
| **A7** | pytest, httpx, PostgreSQL integration tests, Vitest, React Testing Library, Playwright, migration tests | Testing stack |
| **A8** | uv, npm, Ruff, mypy, ESLint, Prettier, GitHub Actions | Developer tooling and CI |
| **A9** | Private local filesystem storage behind a storage adapter | File and attachment storage |

Python 3.13 and the current stable major versions of the frontend libraries are the
approved runtime versions at the time of this decision. Patch and minor upgrades within
the approved major versions are routine engineering maintenance. A major-version change
requires review.

## 3. Reasons

- **PostgreSQL** provides the integrity features the manufacturing domain needs:
  `NUMERIC` precision, `timestamptz`, foreign keys, check constraints, row-level locking
  and reliable transactional behaviour. It is open source and operationally familiar.
- **SQLAlchemy 2.x with Alembic and psycopg 3** gives typed models, explicit transaction
  boundaries and version-controlled, reviewable migrations without introducing a second
  data-access paradigm.
- **Synchronous service-layer transactions** keep correctness and failure behaviour
  understandable for a modular monolith. Async data access was rejected as unnecessary
  complexity for the expected load.
- **REST/JSON with OpenAPI and Pydantic v2** produces an explicit, testable contract that
  matches the module boundaries and the separation between backend and frontend.
- **Database-backed sessions** allow immediate revocation on deactivation, password reset
  and role change without adding Redis or another infrastructure dependency.
- **The frontend stack** is small and conventional: one build tool, one router, one
  server-state library, one form/validation pair, one chart library and unstyled
  accessible primitives.
- **The testing stack** exercises real PostgreSQL behaviour, including constraints,
  `NUMERIC` rounding and reservation locking, instead of relying on SQLite differences.
- **Private local filesystem storage behind an adapter** satisfies the approved private,
  app-served storage rule (CLAR-008) without introducing object storage or signed URLs.
- **GitHub Actions** is native to the repository and sufficient for the required checks.

## 4. Alternatives Considered

| Area | Alternative | Why not selected |
|---|---|---|
| Database | MySQL / MariaDB | Weaker fit for the required precision, locking and JSON needs; no compensating benefit |
| Database | SQL Server | Licensing cost and operational weight without a requirement |
| ORM | Django ORM | Would pull in a framework outside the approved FastAPI stack |
| Data access | Raw SQL only | Higher maintenance and weaker type safety at this scale |
| Migrations | Hand-written SQL | Less reviewable and harder to keep consistent with models |
| Async data access | async SQLAlchemy | Added complexity without a demonstrated concurrency need |
| Sessions | JWT-only | Immediate revocation is a requirement; stateless tokens complicate it |
| Sessions | Redis-backed sessions | Extra infrastructure for no v1 benefit |
| Frontend | Next.js / SSR | Not required for an internal ERP; adds deployment complexity |
| State | Redux | Unnecessary for the approved server-state-heavy design |
| Gantt | Commercial dhtmlx / licensed library | Licence cost; v1 Gantt is read-only |
| Gantt | frappe-gantt | Less control over the manufacturing-specific read-only view |
| Testing | SQLite for integration tests | Would not test PostgreSQL constraints, types or locking |
| CI | GitLab CI / Jenkins | Repository is hosted on GitHub; no benefit |
| Storage | S3 / MinIO | Operational overhead; CLAR-008 permits private app-served filesystem storage |

## 5. Security Implications

- Argon2id parameters must be tuned to deployment hardware and recorded before production
  use, as required by the approved session policy (CLAR-006).
- Session cookies must be `HttpOnly`, `Secure` in non-local environments and
  `SameSite`-protected; state-changing requests require CSRF protection.
- Database credentials and application secrets come from environment variables and are
  never committed. `.env.example` contains placeholders only.
- The application database role must not own the schema in production and must not be
  able to `UPDATE` or `DELETE` immutable audit or ledger rows.
- Uploaded files remain private and are served only through authenticated application
  endpoints. Path traversal and content-type spoofing are engineering controls, not
  business rules.
- Dependency vulnerability checks (`pip-audit`, `npm audit`) run in CI.

## 6. Operational Implications

- Local development uses Docker Compose for PostgreSQL, with native backend and frontend
  dev servers. Development data is disposable and never production data.
- Schema changes are forward-only by default and reviewed for data-loss risk.
  Reversibility is not assumed: recovery is a reviewed corrective migration or a verified
  backup restore. Destructive migrations require explicit approval.
- Backups for v1 use `pg_dump` plus a documented restore drill. Point-in-time recovery is
  reconsidered when hosting is decided.
- CI runs linting, type checks, unit, integration, API, frontend and migration tests.
- Production hosting, TLS termination, backup schedule, RPO/RTO and deployment topology
  remain **UNRESOLVED** under A10 and CLAR-078.

## 7. Explicit Non-Decisions

Approval of this stack does **not**:

1. Approve production hosting or deployment (A10 remains deferred; CLAR-078 `OPEN`).
2. Resolve any of the six ADR-0003 engineering questions D-036–D-041.
3. Settle FND-03 module ownership or whether configuration and file storage remain one
   module (D-041). Approving filesystem storage technology does not assign the module.
4. Approve background task processing, a message broker, Redis, caching or
   microservices. Each requires a separate decision if a concrete need arises.
5. Resolve any open clarification, including CLAR-086. The acceptance-criteria process is
   approved separately by ADR-0005; the register status of CLAR-086 is unchanged.
6. Approve any module design, schema, API contract, milestone or implementation slice.
7. Upgrade SQLite, JWT-only sessions or any rejected alternative into the baseline.

## 8. Consequences

- PostgreSQL and the selections above are `FIXED` for v1 and are cited as such in
  `.ai/engineering/EES_v0.2.md` §2.1 and §3.5.
- Skills that previously described PostgreSQL as approved by ADR-0001 are corrected to
  reference this ADR.
- Future changes to these selections require an owner decision and a superseding or new
  ADR.
- The approved stack is sufficient for module design and milestone planning, but not for
  implementation until the EES gates, module criteria and milestone criteria are approved.

## 9. Approval Record

Approved by the Project Owner on 2026-12-03 as part of the consolidated technology-stack
approval (A1–A9). A10 was deferred. This ADR records the decision; it does not extend it.
