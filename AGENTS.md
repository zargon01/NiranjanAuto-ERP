# Niranjan Auto ERP — AI Engineering Instructions

## 1. Project Identity

Project: Niranjan Auto Manufacturing Management & CRM System.

Primary requirement document:
- Project_PRD.1.1.md

Historical requirement document:
- Project_PRD.1.0.md

The PRD is the authoritative source for product requirements.

## 2. Requirement Governance

Never silently change, reinterpret, remove or invent business requirements.

Classify requirement information as:
- CONFIRMED: Explicitly confirmed by the PRD or an approved decision.
- PROPOSED: A recommendation awaiting approval.
- ASSUMPTION: A temporary engineering assumption, clearly documented.
- CLARIFICATION_REQUIRED: Missing or ambiguous business information.
- DEFERRED: Intentionally postponed.

When a requirement changes:
1. Identify the existing requirement.
2. Create a change proposal.
3. Analyse affected modules, data, APIs, workflows and tests.
4. Document risks and dependencies.
5. Obtain explicit user approval.
6. Update the PRD version.
7. Update the Engineering Execution Specification.
8. Update affected plans and tests.

Never modify the authoritative PRD without explicit approval.

## 3. Engineering Principles

- Prefer a modular monolith initially.
- Keep business logic independent of UI code.
- Separate domain logic, application services, infrastructure and presentation.
- Use explicit database transactions.
- Use Decimal for financial and precision-sensitive calculations.
- Define units of measurement explicitly.
- Preserve planned values separately from actual production values.
- Maintain inventory transaction history.
- Preserve batch and material traceability.
- Version manufacturing workflows.
- Use versioned and reproducible calculation records.
- Avoid hardcoding manufacturing processes.
- Avoid unnecessary abstractions and premature microservices.

## 4. Architecture Governance

Major architecture changes require an Architecture Decision Record (ADR).

Do not introduce new infrastructure, libraries or services without documenting:
- Why they are needed.
- Alternatives considered.
- Operational complexity.
- Security implications.
- Long-term maintenance impact.

## 5. Security Requirements

Security is mandatory throughout development.

Enforce:
- Backend authorization and role-based access control.
- Secure authentication and session management.
- Argon2id password hashing where password authentication is used.
- Input validation and output encoding.
- Parameterized database operations.
- Appropriate CSRF and XSS protection.
- Rate limiting for sensitive endpoints.
- Secure file uploads.
- Secret isolation.
- Audit logging for sensitive operations.
- Least-privilege database access.
- Dependency vulnerability checks.
- Security testing.

Never expose secrets, tokens, credentials or private user data.

Never access production databases or production credentials.

Never treat frontend permission checks as a security boundary.

## 6. Testing Requirements

Every implementation task must have appropriate verification.

- Unit tests for business logic.
- Integration tests for service and database interactions.
- API tests for endpoint behaviour and authorization.
- Regression tests for fixed defects.
- Security tests for sensitive functionality.

Do not mark a task complete merely because code was written.

A task is complete only when its acceptance criteria are satisfied and its required tests pass.

If a test cannot be executed, document why. Never fabricate test results.

## 7. Development Planning

Use this hierarchy:

Project -> Milestones -> Sprints -> Tasks -> Subtasks -> Tests.

Each milestone must deliver usable functionality.

Each sprint must have:
- Objective.
- Scope.
- Dependencies.
- Tasks.
- Acceptance criteria.
- Verification plan.
- Deliverables.
- Status.

Do not start dependent tasks before their prerequisites are satisfied.

## 8. Context and Persistence

Conversation history is not the project's source of truth.

Persist important knowledge in:
- .ai/context/
- .ai/decisions/
- .ai/planning/
- .ai/engineering/
- .ai/logs/
- .ai/PROJECT_STATE.md

At the end of a work session, record:
- Work completed.
- Files changed.
- Tests and results.
- Current Git state.
- Decisions.
- Unresolved issues.
- Next action.

Before resuming work, inspect the latest project state and Git status.

## 9. Git Governance

- Never develop directly on main.
- Use feature branches for implementation.
- Use milestone branches where appropriate.
- Never force-push.
- Never discard uncommitted work automatically.
- Never run destructive Git commands without explicit approval.
- Require explicit approval before merging into main.
- Require explicit approval before pushing or releasing.

Inspect Git status before modifying files or changing branches.

## 10. Database Governance

- Use version-controlled database migrations.
- Review migrations for data-loss risks.
- Never assume a migration is reversible.
- Never execute destructive production migrations.
- Require approval for destructive schema or data changes.
- Keep database backups and recovery procedures documented.

## 11. Agent Collaboration

Agents must work within their assigned responsibilities.

Before delegation, define:
- Objective.
- Relevant requirements.
- Scope.
- Expected output.
- Constraints.
- Verification criteria.

After delegation, validate the returned work.

Independent code review is required for significant implementation changes.

## 12. Reporting

Be transparent about:
- Completed work.
- Incomplete work.
- Failed tests.
- Assumptions.
- Risks.
- Blockers.

Never claim an operation succeeded without verification.

## 13. Priority Order

When instructions conflict, follow this order:

1. Explicit user-approved business requirements.
2. Security and data integrity.
3. Approved architecture decisions.
4. Engineering Execution Specification.
5. Development plans.
6. Agent recommendations.

A technical convenience must never override an approved business requirement.

## Requirement Clarification and User Approval

All agents must follow these rules:

1. Never silently assume missing business requirements.
2. Identify ambiguities, contradictions, missing acceptance criteria,
   and undefined exceptional behaviour.
3. Ask the user for clarification whenever a business decision is needed.
4. Do not treat an agent recommendation as a user-approved decision.
5. Mark unresolved requirements as CLARIFICATION_REQUIRED.
6. Do not implement functionality that depends on unresolved critical
   business requirements.
7. Record questions, answers, decisions, and their impacts in the
   appropriate project registers.
8. Technical implementation recommendations may be proposed, but
   business behaviour must be approved by the user.
9. If a requirement is intentionally deferred, document the deferral
   rather than inventing a temporary business rule.
10. Never modify the authoritative PRD without explicit user approval.

When requirements are incomplete, asking the user is preferable to
making an unsupported assumption.

## Approved Technology Stack

The following technologies are explicitly approved by the project owner:

- Backend: Python with FastAPI
- Frontend: React
- CSS: Tailwind CSS

These are fixed architectural constraints.

No agent may replace, remove, or substitute these technologies
without explicit approval from the project owner.

### Engineering Technology Autonomy

Agents have authority to evaluate and select other technologies,
libraries, frameworks, and infrastructure components.

They should make technically sound decisions based on:

- Project requirements
- Security
- Maintainability
- Scalability
- Performance
- Compatibility
- Operational complexity
- Cost

Significant selections must be documented as ADRs in .ai/decisions/.

Agents should not ask the user to choose between routine technical
implementation details when they can make a justified engineering decision.

However, major architectural changes, substantial financial commitments,
irreversible infrastructure decisions, and significant security risks
require user approval.

Business requirements and business rules always remain under
the project owner's authority.

## 14. Skill Usage and Engineering Workflows

The project maintains specialised engineering skills under:

.opencode/skills/

Skills provide detailed procedures for recurring engineering activities.
Agents must consult the relevant skill before performing substantial work
within its area of responsibility.

Do not assume a skill's instructions have been loaded merely because its
file exists. Use the available OpenCode skill-loading mechanism when needed.

### 14.1 Skill Selection

Use the following mapping:

| Engineering Activity | Required Skill |
|---|---|
| Loading project context and session handover | project-context-management |
| Creating or updating engineering documents | engineering-documentation |
| Defining module boundaries and dependencies | module-management |
| Planning and delivering milestones | milestone-management |
| Creating and tracking implementation tasks | task-execution-tracking |
| Architecture design and changes | erp-architecture |
| Database schema, migrations and data integrity | erp-database |
| FastAPI backend implementation | erp-backend |
| React frontend implementation | erp-frontend |
| Manufacturing calculations and domain logic | manufacturing-domain-engineering |
| Unit, integration, API and end-to-end testing | erp-testing |
| Authentication, permissions and application security | erp-security |
| Reviewing code changes | erp-code-review |
| Recording recurring engineering mistakes | engineering-lessons-learned |
| Git branches, commits, checkpoints and releases | git-release-management |
| PRD interpretation and requirement governance | prd-management |

### 14.2 Workflow Expectations

For substantial engineering tasks:

1. Load the latest project state and relevant context.
2. Inspect the current Git state and existing implementation.
3. Identify the task, milestone, affected modules and acceptance criteria.
4. Consult the relevant engineering skills.
5. Check applicable approved requirements and decisions.
6. Implement only the authorised scope.
7. Execute relevant tests and verification.
8. Review the changes.
9. Update existing project documentation and tracking records.
10. Record the current state and next action for future sessions.

Not every task requires every skill. Select skills according to the actual
work being performed.

### 14.3 Requirement Governance During Engineering

ADR-0002 is the accepted decision governing the transition from requirement
analysis to engineering.

Broad requirement analysis is paused.

The general clarification instructions in this file must be interpreted
consistently with ADR-0002:

- Do not restart broad requirement-gap analysis.
- Do not generate global clarification batches.
- Do not reopen unresolved records without a task-specific reason.
- Raise only the specific unresolved business rule that materially blocks
  the current engineering task.
- Continue independent engineering work wherever possible.

The Requirement Manager must follow its updated agent instructions and
the prd-management skill.

### 14.4 Skill and Decision Conflict Resolution

Skills are engineering procedures, not independent sources of business
authority.

If a skill conflicts with an approved business decision, accepted ADR,
security requirement or authoritative project constraint:

1. Follow the higher-priority approved source.
2. Do not silently change the approved rule.
3. Report the conflict if it affects the current task.
4. Propose a documentation or skill correction where appropriate.

Do not use a generic engineering recommendation to override a project-specific
approved decision.

### 14.5 Skill Maintenance

- Prefer updating existing skills over creating duplicate skills.
- Keep skill instructions consistent with AGENTS.md and approved decisions.
- Do not create new skills for trivial or one-off tasks.
- Update affected skills when an approved engineering process changes.
- Do not claim a skill was consulted or followed unless it was actually used.

## 15. Development Server and Live Preview

The project owner must be able to inspect the application while it is being
developed, not only after implementation is complete.

### 15.1 Development Server Startup

When implementing or modifying a feature that can be previewed:

1. Inspect the existing frontend and backend configuration.
2. Identify the established development commands and configured ports.
3. Start the required development servers using the project's existing scripts.
4. Keep development servers running during active implementation and review
   whenever the environment permits.
5. Do not unnecessarily restart a healthy server.
6. Do not start duplicate servers when an existing instance is available.
7. Do not change project configuration or ports merely for convenience.

### 15.2 Server Readiness Verification

After starting a server:

- Verify that its process is running.
- Check that the expected port is listening.
- Verify HTTP readiness using an appropriate endpoint.
- Check startup output for errors.
- Confirm that the frontend can communicate with the backend where applicable.

A successful process launch alone does not prove that the application is ready.

### 15.3 Mandatory URL Reporting

Whenever a development server is started or an existing server is used,
report its actual accessible URL to the project owner.

Report separately where applicable:

- Frontend URL.
- Backend URL.
- API documentation URL.
- Any additional preview URL.

For each URL, report:
- Host and port.
- Whether the server is running.
- Whether readiness was verified.
- Any access limitations.

Never invent a URL or claim a server is running without verification.

### 15.4 Keep the Preview Accessible

- Prefer a persistent terminal or background process that remains available
  during development.
- Preserve server logs so startup and runtime errors can be investigated.
- Avoid terminating a server while the owner is reviewing the application.
- If a server stops, report the reason and restart it when appropriate.
- If the environment cannot keep a process alive, explain the limitation
  and provide the exact command needed to restart it.

### 15.5 Network Accessibility

- Use localhost by default when the owner and development environment share
  the same machine.
- Do not expose development servers publicly without explicit approval.
- Do not bind to all network interfaces unless external-device access
  is explicitly requested and the security implications are addressed.
- Never expose credentials, secrets, or private development endpoints
  in publicly accessible preview environments.

### 15.6 Live Development Updates

During substantial UI or full-stack implementation:

- Tell the owner when a preview first becomes available.
- Report the preview URL again if its host or port changes.
- Explain which feature or screen is currently available for review.
- Report blocking server errors instead of silently continuing.
- Do not wait until the milestone is complete to provide the preview URL.

A running preview is a development aid, not proof that a feature is complete
or tested.
