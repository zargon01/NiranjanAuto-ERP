---
name: erp-frontend
description: Build intuitive, accessible and maintainable React interfaces for Niranjan Auto ERP using Tailwind CSS and approved API contracts.
---

# ERP Frontend Engineering

## Purpose

Build a professional, consistent and easy-to-use frontend for Niranjan Auto ERP.

The interface must support administrators, managers and manufacturing
operators with different responsibilities and technical abilities.

Usability is a core engineering requirement, not a visual afterthought.

## 1. Technology Constraints

- Frontend framework: React.
- Styling: Tailwind CSS.
- Backend communication: approved FastAPI APIs.
- Follow the existing project build system and package conventions.

Do not replace the approved stack or introduce major UI frameworks without
justification and approval.

Inspect the existing frontend before creating components or changing structure.

## 2. Core UI Principles

- Make common actions easy to find.
- Keep workflows simple and task-oriented.
- Use clear labels and familiar terminology.
- Avoid unnecessary technical jargon.
- Minimise unnecessary clicks and data entry.
- Maintain consistent layouts and interactions.
- Provide clear feedback after user actions.
- Prevent accidental destructive actions.
- Support different screen sizes where required.
- Design for actual manufacturing workflows.

Do not sacrifice usability for visual complexity.

## 3. User-Centred Design

Consider the needs of each user role.

### Administrator
- System configuration.
- User and permission management.
- Master data management.
- Audit and administrative operations.

### Manager
- Production planning.
- Order management.
- Resource allocation.
- Approvals.
- Monitoring and reporting.

### Operator
- Assigned work.
- Current operation instructions.
- Simple progress updates.
- Material and production confirmations.
- Relevant quality reporting.

Operator screens should expose only the information and actions needed for
their assigned work.

Follow approved permissions. Frontend visibility is not a substitute for
backend authorisation.

## 4. Frontend Architecture

Organise the frontend around business features and reusable components.

Separate responsibilities for:

- Application routing.
- Pages.
- Feature components.
- Shared components.
- API clients.
- Hooks.
- State management.
- Form validation.
- Authentication.
- Permission-aware navigation.
- Design tokens and styling.

Keep business-specific UI close to its feature module.

Avoid placing the entire application inside a few oversized components.

Do not create abstractions that make straightforward screens harder to maintain.

## 5. Design System

Maintain consistent design rules across the application.

Define reusable standards for:

- Typography.
- Colour usage.
- Spacing.
- Layout.
- Buttons.
- Inputs.
- Selectors.
- Tables.
- Cards.
- Dialogs.
- Notifications.
- Status indicators.
- Loading states.
- Empty states.
- Error states.

Use the existing approved project branding and colour decisions.

Avoid introducing arbitrary styles on individual pages.

## 6. Component Engineering

Reusable components should have:

- A clear responsibility.
- Predictable props.
- Consistent behaviour.
- Appropriate accessibility.
- Sensible defaults.
- Clear error handling.

Examples include:

- Form fields.
- Search and filters.
- Data tables.
- Confirmation dialogs.
- Status badges.
- Navigation elements.
- Pagination.
- Loading indicators.
- Empty-state messages.

Reuse components where they genuinely improve consistency.

Avoid building a component library for hypothetical future requirements.

## 7. Forms and Validation

Forms must be understandable and prevent avoidable errors.

- Show required fields clearly.
- Use appropriate input types.
- Validate formats and ranges.
- Provide useful field-level error messages.
- Preserve user input when appropriate.
- Prevent accidental duplicate submissions.
- Show submission progress.
- Confirm successful operations.
- Explain why an action cannot be completed.

Frontend validation improves usability but backend validation remains authoritative.

## 8. API Integration

Use a consistent API communication layer.

- Follow documented API contracts.
- Keep API calls out of unrelated presentation components where practical.
- Handle loading, success and failure states.
- Handle authentication expiry.
- Handle permission failures.
- Handle validation errors.
- Avoid duplicate requests.
- Avoid exposing sensitive tokens or credentials.
- Keep response handling consistent.

Do not invent frontend data structures that conflict with backend contracts.

## 9. State Management

Choose state management based on actual complexity.

Distinguish between:

- Local component state.
- Shared application state.
- Server-fetched data.
- Form state.
- Authentication state.
- Temporary workflow state.

Avoid duplicating server data unnecessarily.

Keep state updates predictable and prevent stale data from being displayed as current.

Do not introduce a state-management library without a clear need.

## 10. Tables and Data Presentation

ERP users frequently work with structured operational data.

Tables should provide:

- Clear column headings.
- Readable values.
- Appropriate alignment.
- Search and filtering where useful.
- Sorting where useful.
- Pagination for large datasets.
- Meaningful empty states.
- Clear row actions.
- Responsive behaviour where practical.

Do not overload a screen with every available database field.

Prioritise information relevant to the user's task.

## 11. Manufacturing Interface Requirements

Manufacturing screens must reflect real shop-floor workflows.

- Present the current task clearly.
- Show the next required action.
- Use understandable operation instructions.
- Make status visible.
- Reduce unnecessary typing.
- Make important quantities and units explicit.
- Confirm important irreversible actions.
- Avoid exposing internal technical terminology.
- Distinguish warnings, blockers and informational messages.

Do not assume operators are familiar with software or database concepts.

Use approved workflow and operation definitions rather than hardcoding
manufacturing processes into individual screens.

## 12. Error and Feedback Design

Provide clear feedback for:

- Successful saves.
- Failed requests.
- Invalid inputs.
- Permission restrictions.
- Missing records.
- Conflicting updates.
- Unavailable resources.
- Unfinished prerequisites.

Messages should explain what happened and, where possible, what the user
can do next.

Never display raw stack traces or internal backend errors.

Do not silently ignore failed operations.

## 13. Accessibility and Responsive Behaviour

- Use semantic HTML.
- Provide accessible labels.
- Support keyboard navigation.
- Maintain visible focus states.
- Use sufficient colour contrast.
- Do not communicate status using colour alone.
- Make interactive controls sufficiently clear.
- Support practical screen sizes used by intended users.

Consider the actual devices used in office and manufacturing environments.

## 14. Security

- Do not store passwords or sensitive credentials in frontend code.
- Do not trust client-side role information for access decisions.
- Do not expose protected data unnecessarily.
- Use approved authentication mechanisms.
- Handle session expiry safely.
- Prevent unsafe rendering of untrusted content.
- Follow secure file-upload and download contracts.

The backend must independently enforce every protected operation.

## 15. Frontend Testing

Test relevant behaviour, including:

- Component rendering.
- User interactions.
- Form validation.
- Navigation.
- Loading and error states.
- Permission-aware visibility.
- API integration.
- Important manufacturing workflows.
- Responsive layouts.
- Accessibility basics.

Use the project's established testing tools.

Do not report tests as passed unless they were executed.

## 16. Frontend Documentation

Update relevant documentation when:

- Routes change.
- Major components are introduced.
- Shared UI patterns change.
- User workflows change.
- API interactions change.
- Permission-aware navigation changes.

Keep documentation aligned with the actual implementation.

## 17. Frontend Completion Checklist

- [ ] Existing frontend structure inspected.
- [ ] Relevant requirements and decisions reviewed.
- [ ] Module boundaries respected.
- [ ] UI follows approved design conventions.
- [ ] User workflow is understandable.
- [ ] API contracts respected.
- [ ] Loading, empty and error states handled.
- [ ] Backend permissions remain authoritative.
- [ ] Accessibility basics addressed.
- [ ] Relevant tests pass.
- [ ] Documentation updated.
- [ ] No unnecessary dependencies introduced.

## 18. Boundaries

This skill governs frontend engineering.

It does not authorise:
- Changing business requirements.
- Changing the approved technology stack.
- Implementing business-critical rules only in the frontend.
- Bypassing backend permissions.
- Inventing API contracts.
- Hardcoding configurable manufacturing workflows.
- Declaring untested functionality complete.
