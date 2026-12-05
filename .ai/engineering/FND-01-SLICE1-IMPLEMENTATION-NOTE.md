# FND-01 Slice 1 — Implementation Note

**Status:** Implemented and verified — awaiting owner acceptance
**Date:** 2026-12-05
**Branch:** `feature/m1-fnd-01-identity`
**Scope:** M1/FND-01 Identity and Access Management, Slice 1 (non-audited core and administration)

## 1. Delivered Scope

- Database-backed authentication with server-side sessions.
- CSRF protection on all state-changing requests and session rotation on login.
- Argon2id password hashing.
- Forced password change on first login, after Admin reset and after recovery.
- Login rate limiting (10 attempts/minute/source, configurable) and temporary lockout
  (5 failures / 15 minutes, configurable).
- User administration: create, list/search/filter, view, edit display data, deactivate,
  reactivate, reset password, unlock, assign roles, list sessions, revoke all sessions,
  revoke one session.
- Role administration: list built-in roles, create custom roles, edit custom roles with a
  new immutable version, deactivate custom roles, delete only never-assigned custom roles.
- Permission catalogue read and role-permission assignment.
- Backend RBAC with default deny and permission union across roles.
- Transactional last-active-Admin protection for deactivation and Admin-role removal.
- Bootstrap and recovery CLI, guarded by a configured recovery secret.
- Health and readiness endpoints.
- React administration UI: login, forced password change, dashboard, users, roles,
  permission catalogue, forbidden and not-found pages.

## 2. Deliberately Deferred (not part of Slice 1 acceptance)

- FND-02 audit persistence and audited operations (D-036–D-038, CLAR-071, AC-24).
- System-admin grant flow and G4 single-Admin exception/review.
- Field-visibility UI.
- Full role-version history UI.
- Final accessibility, locale and visual-polish pass (CLAR-076/CLAR-077).
- Production Argon2id parameter approval (development baseline is ADR-0006).

## 3. Recovery CLI Safeguards

The CLI is local-only and is never exposed over HTTP.

- Recovery is **disabled** unless `NIRANJAN_RECOVERY_SECRET` is configured.
- The secret is compared with `hmac.compare_digest`.
- Possession of shell access alone is insufficient.
- `bootstrap-admin` refuses to create another Admin while an active Admin exists.
- `recover-admin` can only target an existing **active** account.
- Recovery resets the password, clears lockout state, grants the Admin role if missing,
  revokes **all** sessions, and forces a password change at next login.
- Passwords are read with `getpass`, never accepted as a command-line argument.
- Recovery emits an audit event through the audit port (currently logging only; FND-02
  persistence is deferred).

Commands:

```bash
cd backend
NIRANJAN_RECOVERY_SECRET='...' .venv/bin/python -m app.cli bootstrap-admin \
  --username admin --display-name "System Administrator"

NIRANJAN_RECOVERY_SECRET='...' .venv/bin/python -m app.cli recover-admin \
  --username admin
```

## 4. Local Run Reference

```bash
# PostgreSQL 17
docker compose -f infra/docker-compose.yml up -d

# Backend
cd backend
.venv/bin/alembic upgrade head
.venv/bin/python -m app.seed
.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port 8000

# Frontend
cd frontend
npm run dev
```

URLs:

- Frontend: `http://127.0.0.1:5173`
- Backend: `http://127.0.0.1:8000`
- OpenAPI docs: `http://127.0.0.1:8000/docs`
- Health: `http://127.0.0.1:8000/health`
- Readiness: `http://127.0.0.1:8000/ready`

## 5. Verification Summary

| Check | Result |
|---|---|
| Backend pytest | 52 passed |
| Ruff | clean |
| mypy | clean (38 files) |
| Frontend Vitest | 3 passed |
| ESLint | clean |
| Prettier check | clean |
| Frontend production build | succeeded |
| Health / readiness | 200 |
| Live proxy login and read endpoints | 200 |

Argon2id development baseline: `t=3`, `m=64 MiB`, `p=4`, 32-byte hash, 16-byte salt.
Measured: hash mean 43.4 ms, verify mean 44.9 ms. See ADR-0006.

## 6. Git State

The project owner accepted Slice 1 on 2026-12-05. The checkpoint was committed and pushed
to `feature/m1-fnd-01-identity` only. Main was not modified.
