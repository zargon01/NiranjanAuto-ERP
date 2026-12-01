---
name: git-release-management
description: Manage safe Git workflows, milestone checkpoints, commits, releases, rollback readiness and repository integrity for Niranjan Auto ERP.
---

# Git and Release Management Skill

## Purpose
Maintain a safe, traceable Git workflow for the Niranjan Auto ERP, with reliable checkpoints at milestone boundaries.

## 1. Before Git Operations
- Inspect the current branch, working tree, recent commits, and configured remotes.
- Review `git status` and the complete diff before staging changes.
- Understand existing repository conventions before changing them.
- Never overwrite, discard, reset, or clean user changes without explicit approval.
- Never force-push or rewrite shared history without explicit approval.

## 2. Branch Management
- Use the repository's established branch conventions.
- Create a dedicated working branch for each milestone when appropriate.
- Keep unrelated changes out of milestone branches.
- Avoid unnecessary branches for trivial documentation-only corrections unless project conventions require them.
- Record the active branch in task and session handover records.

## 3. Commit Management
- Make logical, focused commits.
- Use clear commit messages describing the change.
- Do not commit generated clutter, local databases, build artefacts, caches, or temporary files unless explicitly required.
- Inspect staged changes before committing.
- Never include `.env`, credentials, API tokens, private keys, or other secrets.
- Do not use broad staging commands blindly when unrelated files may be present.

## 4. Milestone Checkpoints
For each milestone:
1. Confirm its scope and acceptance criteria.
2. Create or use the appropriate milestone branch.
3. Commit coherent implementation steps during development.
4. Run relevant tests and inspect the final diff.
5. Update project state, task records, technical documentation, and release notes.
6. Obtain the required milestone approval before treating it as complete.
7. Push the approved milestone branch to the configured GitHub remote.
8. Create a versioned milestone tag according to the project's naming convention.
9. Record the branch, commit, tag, and verification evidence.

A milestone is not complete merely because code has been committed.

## 5. Push Safety
- Verify the remote and target branch before pushing.
- Check whether local and remote histories have diverged.
- Never force-push as a routine fix.
- Report authentication, permission, or network failures accurately.
- Do not claim a push succeeded unless Git confirms it.

## 6. Rollback and Recovery
- Identify the last verified commit or milestone tag before recovery.
- Prefer safe revert commits for changes already shared with others.
- Use reset or history rewriting only with explicit approval and a clear recovery plan.
- Inspect uncommitted work before any rollback.
- Verify the application and relevant tests after recovery.
- Record the incident and recovery action in the task history.
- Do not treat Git rollback as database rollback.

## 7. Database and Migration Safety
Git protects source history, not live database records.
- Back up relevant database data before risky migration or release operations.
- Test migrations against a dedicated or disposable database first.
- Understand migration effects on existing records.
- Plan recovery for destructive or irreversible data transformations.
- Never assume reverting application code reverses a database migration.
- Document required migration and backup steps in the milestone or release record.

## 8. Release Management
Before a release:
- Confirm milestone acceptance criteria.
- Verify relevant automated tests and report any skipped tests.
- Review configuration and environment requirements.
- Confirm secrets are not included.
- Review database migration and backup requirements.
- Update release notes and known limitations.
- Record the exact source commit and tag.

Do not label an unverified build as production-ready.

## 9. Repository Hygiene
- Keep `.gitignore` appropriate for the stack and local environment.
- Do not commit virtual environments, dependency caches, local secrets, or personal editor state unless explicitly required.
- Review unexpected untracked files before staging.
- Preserve useful project documentation and test fixtures.

## 10. Reporting
After significant Git operations, report:
- Branch.
- Commit hash and message.
- Files or scope included.
- Test status where relevant.
- Push status.
- Tag, if created.
- Any remaining risks or blockers.

Distinguish local commits from commits successfully pushed to GitHub.

## 11. Boundaries
This skill governs version control and release operations. It does not authorise deletion of user work, force-pushing, production deployment, or changes to approved business requirements. Obtain explicit approval for destructive or externally consequential actions.
