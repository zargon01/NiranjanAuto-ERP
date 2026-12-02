# MOD-FND-03 — Platform Configuration, Files and Attachments

| Field | Value |
|---|---|
| Module ID | `MOD-FND-03` |
| Layer | Foundation |
| Status | **APPROVED (boundaries) — NOT_STARTED** |
| Classification | Module boundaries owner-approved (ADR-0003); implementation not started |
| Basis | PRD §22, §24; CLAR-008 |

## 1. Purpose and business responsibility

Provide organisation/system configuration and secure file storage for drawings, images
and production attachments. This is an **optional platform capability**: its presence must
never be a mandatory prerequisite for unrelated core business operations. Media attachment
is required only where the PRD explicitly specifies it (product drawings/images, defect
photographs, configured file/reporting fields), and must degrade gracefully when absent.

## 2. Functional scope

- System/organisation settings needed by business modules.
- Secure file upload, storage, retrieval and metadata.
- File type/size validation and access control per CLAR-008.
- Attachment linkage by reference to owning entities.

## 3. Out-of-scope responsibilities

- Business rules for drawings, quality photos or product images.
- Notification/email infrastructure (not approved for v1).
- External integrations.
- Acting as a gate for product creation, execution or inspection when no file is required.

## 4. Data ownership

Owns configuration values, stored-file records and attachment metadata. Business modules
own the relationship semantics of their attachments.

## 5. Dependencies

**Mandatory module dependencies** (required for core operations):

| Depends on | Reason |
|---|---|
| `MOD-FND-01` | Upload/read authorisation |

**Optional integrations:** none.

**Data references:** none.

## 6. Interfaces and interactions

- Storage contract (`store`, `retrieve`, `delete-with-policy`) consumed by other modules.
- Configuration read contract for application settings.

## 7. Relevant PRD sections

§22 (platform/deployment), §3.1 (drawings/images), §13.1 (defect photographs),
§16.2 (file/photo fields), §24.

## 8. Relevant approved clarification IDs

CLAR-008 (L1–L9), CLAR-004 (archive retention).

## 9. Known unresolved requirement dependencies

Retention/erasure periods (F-R1) remain `OPEN` and will govern file deletion policy.

## 10. Proposed implementation sequence

Phase 1 (foundation), parallel with `MOD-FND-02`.

## 11. Current status

`APPROVED (boundaries) — NOT_STARTED`.
