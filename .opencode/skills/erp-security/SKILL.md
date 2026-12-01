---
name: erp-security
description: Apply secure engineering practices across Niranjan Auto ERP, following approved security decisions and protecting application data.
---

# ERP Security Skill

## Purpose
Apply secure engineering practices across the Niranjan Auto ERP while preserving approved business security decisions.

## 1. Source of Truth
- Read approved security-related clarifications and decisions before implementing security behaviour.
- Follow the authoritative PRD and existing architecture documentation.
- Never replace an approved business security rule with a generic industry recommendation.
- If a security requirement is unresolved and blocks implementation, stop that part and request targeted clarification.
- Do not silently weaken an approved security control.

## 2. Authentication
Follow the approved authentication requirements:
- Username and password authentication.
- No MFA, SSO, OTP, or social login unless formally approved later.
- Passwords must be hashed using Argon2id. Never store plaintext passwords.
- Enforce the approved minimum password length.
- Apply the approved failed-login lockout policy.
- Enforce session idle and absolute timeouts.
- Require password change on first login and after Admin password reset.
- Admin-managed account creation and password reset.
- Deactivated accounts must lose access while historical records remain intact.

Never log passwords, password hashes, session tokens, or authentication secrets.

## 3. Authorization and Roles
- Enforce permissions on the backend for every protected operation.
- UI visibility is not an authorization boundary.
- Follow the approved Admin, Manager, and Operator role model and custom-role rules.
- Apply module/action permissions and separation-of-duties rules.
- Prevent users from approving their own changes where prohibited.
- Enforce sensitive-field visibility rules, including wage information.
- Deny access by default when permission is missing.
- Test direct API access as well as UI behaviour.

## 4. Sessions and Tokens
- Follow approved session lifetime and lockout settings.
- Protect session identifiers and authentication cookies using appropriate secure settings for the deployment environment.
- Invalidate sessions when required by account deactivation or security-sensitive changes.
- Do not expose tokens in URLs, browser logs, frontend source, or error messages.
- Never commit secrets or credentials to Git.

## 5. Audit and Record Integrity
- Preserve append-only audit history.
- Do not provide normal-operation paths to edit or delete immutable operational records.
- Use approved correction mechanisms such as reversals or compensating transactions.
- Record actor, action, time, target, and relevant reason/context as required.
- Enforce approved audit read and export permissions.
- Do not expose audit data to roles that are not authorised to access it.

## 6. File Uploads
Follow approved upload constraints:
- Allow only JPEG, PNG, WebP, and PDF.
- Enforce the approved size limits: images up to 10 MB and PDFs up to 25 MB.
- Validate file type using content inspection as well as supplied metadata.
- Use generated storage names rather than trusting user-supplied paths.
- Prevent path traversal and unsafe file serving.
- Store uploads privately and require authenticated, authorised access.
- Record attachment activity in the audit trail.
- Do not introduce virus scanning, EXIF stripping, or complex signed-URL infrastructure as if already approved; raise these only through the appropriate decision process if needed.

## 7. Application and Data Security
- Validate all untrusted input on the server.
- Use parameterised database operations and safe ORM patterns.
- Prevent SQL injection, cross-site scripting, cross-site request forgery where applicable, and insecure direct object references.
- Apply safe CORS and browser security settings for the actual deployment.
- Avoid leaking internal stack traces, database details, or sensitive data in API errors.
- Keep secrets in environment configuration or an approved secret store.
- Use least-privilege database and application credentials.
- Do not place secrets in source code, test fixtures, logs, screenshots, or documentation.

## 8. Dependencies and Configuration
- Use maintained dependencies and review security-relevant updates.
- Do not add security packages without understanding their purpose and compatibility.
- Keep development and production configuration separate.
- Ensure debug settings are not enabled in production.
- Document security-sensitive configuration without recording secret values.

## 9. Security Testing
Test relevant controls for:
- Authentication success and failure.
- Lockout and session expiry.
- Role and action permission enforcement.
- Self-approval prevention and separation of duties.
- Restricted data and wage visibility.
- Upload type, size, and access restrictions.
- Audit access and append-only behaviour.
- Injection and input-validation boundaries.
- Deactivated account access.

Record commands, outcomes, and unresolved risks in the existing task or milestone documentation.

## 10. Security Incident or Vulnerability
- Do not conceal or work around a security defect.
- Stop affected release activity if the defect creates material risk.
- Record impact, affected components, reproduction details, and mitigation.
- Avoid exposing sensitive exploit details in broadly accessible project documents.
- Verify the fix with targeted tests and relevant regression tests.

## 11. Completion Checklist
Before marking security-related work complete:
- Approved security rules are preserved.
- Backend authorization is enforced.
- Sensitive data and secrets are protected.
- Relevant security tests pass.
- Security-sensitive changes are documented.
- Remaining risks and limitations are explicitly reported.

## 12. Boundaries
This skill governs secure implementation. It does not authorise changes to approved security policy, business permissions, or data-retention decisions. Follow the project's source-of-truth hierarchy.
