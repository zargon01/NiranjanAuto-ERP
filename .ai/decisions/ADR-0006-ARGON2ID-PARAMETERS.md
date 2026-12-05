# ADR-0006: Argon2id Password-Hashing Parameters

**Project:** Niranjan Auto ERP
**Status:** ACCEPTED FOR DEVELOPMENT — PRODUCTION PARAMETERS STILL REQUIRE OWNER RECORD
**Decision type:** Engineering security configuration
**Decision Authority:** Engineering (development baseline); Project Owner (production record)
**Date:** 2026-12-05
**Related:** ADR-0001 (core technology stack), ADR-0004 (A4, Argon2id), CLAR-006 J5, `AGENTS.md` §5

## 1. Context

ADR-0004 selects Argon2id (`argon2-cffi`) for password hashing. CLAR-006 J5 fixes the
algorithm but does not fix the work factors. ADR-0004 requires the parameters to be tuned to
deployment hardware and recorded before production. The FND-01 design proposal records the
same parameter record as an unresolved prerequisite for production.

Slice 1 needs a concrete, testable parameter set now. This ADR records the development
baseline and the benchmark that was actually measured. It does not claim that these values
are the final production values for the owner's server.

## 2. Decision

The development baseline is:

| Parameter | Value | Notes |
|---|---|---|
| Algorithm | Argon2id | `argon2-cffi` / Argon2 v1.3 |
| `time_cost` | 3 | Iterations |
| `memory_cost` | 65536 KiB / 64 MiB | Per-hash memory |
| `parallelism` | 4 | Lanes |
| `hash_len` | 32 bytes | 256-bit derived hash |
| `salt_len` | 16 bytes | 128-bit random salt, generated per hash |

The values are configuration-driven (`NIRANJAN_ARGON2_*`) and are read once at process
start. A hash that does not match the current parameters is reported by `needs_rehash()` so
it can be upgraded on the next successful authentication.

These values are approved as the **development and test baseline**. Before production
deployment, the same benchmark must be repeated on the target host and the final values
recorded in this ADR with owner acknowledgement. Production tuning may raise `time_cost`
or `memory_cost`; it must not lower them below the baseline without a recorded rationale.

## 3. Measured Benchmark

Environment: project development workstation, CPython 3.12, `argon2-cffi` from the project
virtual environment, Argon2id parameters above. Sample: 8 independent hashes of the same
password, then 8 verifications of those hashes.

| Operation | Mean | Median | Min | Max |
|---|---|---|---|---|
| Hash | 43.4 ms | 43.2 ms | 41.9 ms | 45.6 ms |
| Verify | 44.9 ms | 44.1 ms | 41.2 ms | 48.9 ms |

The hash output begins with `$argon2id$v=19$m=65536,t=3,p=4$`, which confirms the
parameters are stored in each hash and can therefore be verified independently of a later
configuration change.

## 4. Consequences

- A single successful login costs roughly 45 ms of CPU on this workstation. This is
  acceptable for an internal ERP and is high enough to make offline guessing expensive.
- Login endpoints are rate-limited and account lockout applies, so the hashing cost is not
  the only control against online guessing.
- Unknown usernames run a dummy hash so the unknown-user path is not observably faster than
  a wrong-password path.
- Raising the parameters later does not invalidate existing hashes; `needs_rehash()` drives
  transparent upgrade.
- The development values are **not** a production security claim. The measured host and
  the production host differ; production values must be re-benchmarked and recorded.

## 5. Verification

The benchmark was executed against the same hashing module used by the application:

```
cd backend
.venv/bin/python - <<'PY'
import statistics, time
from app.modules.identity.domain.password import hash_password, verify_password

password = "Benchmark-Password-2026!"
hashes, hash_times = [], []
for _ in range(8):
    start = time.perf_counter()
    h = hash_password(password)
    hash_times.append((time.perf_counter() - start) * 1000)
    hashes.append(h)

verify_times = []
for h in hashes:
    start = time.perf_counter()
    assert verify_password(h, password)
    verify_times.append((time.perf_counter() - start) * 1000)

print(f"hash mean={statistics.mean(hash_times):.1f} ms")
print(f"verify mean={statistics.mean(verify_times):.1f} ms")
PY
```

Unit tests also assert that stored hashes begin with `$argon2id$` and never equal the plain
password. See `backend/tests/test_bootstrap.py` and `backend/tests/test_security.py`.
