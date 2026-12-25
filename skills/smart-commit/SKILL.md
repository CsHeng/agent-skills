---
name: smart-commit
description: "Use when the user explicitly asks to group current working-tree diffs by business domain or purpose and create focused local commits, including staged and unstaged splits. Generic commit requests, diff inspection, status reporting, and history cleanup follow their own workflows."
---

# Smart Commit

Group working-tree changes by business purpose into focused local commits, and push the target branch when the user's request also authorizes pushing.

## Scope

This skill covers change analysis through commit creation and any user-requested push. Creating new commits for eligible changes proceeds without a confirmation gate; reorganizing or squashing existing commits is a history rewrite that requires explicit rewrite authority. Run Git with its default safety checks and hooks; never force-push without explicit authority.

### Commit Scope

Choose which working-tree changes enter new commits from the user's request:

- **All diffs (`all diff`, `all changes`, `all repos diff`, or equivalent):** include every eligible staged, unstaged, and untracked change across the target repository or repositories, including edits left by earlier tasks. Separate unrelated business domains into distinct commits rather than pausing to ask whether to include them.
- **Bare request at the end of a task session (for example, `smart-commit` or `smart-commit and push`):** commit only the working-tree changes associated with the current session or task, leaving unrelated pre-existing working-tree edits uncommitted and visible.
- **Standalone session with no task-specific edit set:** all eligible working-tree changes in the target repository are in scope.
- **Explicit subset:** when the user names specific groups or paths, commit only those and leave the rest uncommitted and visible.

### Push Scope

Push authority comes from the user's instruction. When the user requests a push alongside `smart-commit`, push the target branch to its upstream after creating any new commits—this publishes both the newly created commits and existing normal unpushed commits on that branch (`@{u}..HEAD`), including when the working tree itself has no new diffs to commit.

Proceed without stopping to ask whether to include existing unpushed commits, and without creating merge-around commits to withhold them. Withhold or isolate earlier unpushed commits only when the user explicitly narrows the push in the current request (for example, asking to push only the current edits) or an active, still-binding exclusion in the current task requires it. Prior commit or merge messages describing earlier isolation (such as `without publishing ...` or `keeping ... local`) record past branch topology and are not an active prohibition against a current push request.

## Target Repository Binding

Bind each target repository before any Git inspection or write. A target repository is the Git root for the user's invocation working directory, an explicit user-supplied repository path, a named workspace repository set, or a checkout the current task already resolved and verified as its target (such as its own worktree). For an explicit or task-resolved path, resolve `TARGET_REPO` from that path.

```bash
INVOCATION_CWD="$(pwd -P)"
TARGET_REPO="$(git -C "$INVOCATION_CWD" rev-parse --show-toplevel)"
printf 'Target repository: %s\n' "$TARGET_REPO"
```

Rules:
- Run every Git command as `git -C "$TARGET_REPO" ...`.
- The plugin repository is a valid target only when the invocation working directory resolves to it or the user explicitly selects it.
- If a resolved `TARGET_REPO` conflicts with the user's stated path, stop before running `git log`, `git diff`, `git add`, or `git commit`.
- For an explicit multi-repository request, bind and process each target repository independently: create eligible commits, push ahead branches when push is requested, and report clean or behind-only repositories in the summary without blocking the remaining repositories.

## Workflow

### Phase 1: Collect, Scope, And Exclude

```bash
git -C "$TARGET_REPO" rev-parse --git-dir          # validate repository
git -C "$TARGET_REPO" status --short --branch      # changes and upstream ahead/behind
git -C "$TARGET_REPO" diff --cached --name-status  # staged changes
git -C "$TARGET_REPO" diff --name-status           # unstaged changes
git -C "$TARGET_REPO" ls-files --others --exclude-standard  # untracked files
```

When merge conflicts are present, stop and ask the user to resolve them first.

Apply the commit scope rule above to select the candidate paths. When no in-scope working-tree changes exist:
- If push was requested and the branch is ahead of its upstream, skip directly to Phase 4 to push.
- Otherwise, report that there is nothing to commit (or push) and stop for that repository.

Read file contents when needed to decide whether a file belongs in a commit. Exclude files that should not be versioned: unencrypted secrets and plaintext credentials, foreign or unowned generated output and caches, large binaries, temporary files, user-specific IDE config, and lock files with no source change. Include intentionally tracked generated deliverables with the group whose source change produces or requires them. Include repository-managed encrypted secret files (such as SOPS-encrypted `*.sops.yaml` or `*.age` ciphertext whose secret fields remain encrypted) and their public configuration (such as `.sops.yaml` recipient rules) in their owning business group once verified free of plaintext leakage; do not treat already-present, validated security configuration changes as a second approval gate when committing or pushing. Add only files that `.gitignore` does not match. Read `references/exclusion-criteria.md` when an untracked, tracked-generated, encrypted, or ambiguous file is present.

Commit eligible changes directly. Stop and ask the user before committing only when Git is already tracking or staging content that appears unsafe to version: a tracked or staged file containing unencrypted secrets, plaintext credentials, private keys, local machine state, foreign generated output, temporary logs, or personal IDE settings, or when safely excluding it requires removing a tracked file from Git or changing `.gitignore`. Untracked excluded files stay untracked while the run continues.

List each excluded file with its path and reason. When all candidate files are excluded, present the exclusion list and explain why nothing remains.

### Phase 2: Semantic Grouping

Read the diffs, then group in-scope files by business purpose:

1. Changes that serve the same business goal belong together: files modified together for a feature or fix, shared module boundaries, configuration that accompanies code, documentation paired with the code it describes, tests with the code they test.
2. Order groups by dependency; for example, schema changes come before the code that uses them.
3. Keep each commit atomic and independently meaningful, with pure refactoring separate from behavioral changes.
4. A single logical group yields one commit.

Write each message in the repository's own commit-message convention, as seen in recent `git log`. Without one, use an imperative subject of about 50 characters, a blank line, and an optional body wrapped near 72 characters.

### Phase 3: Present Plan And Commit

Show each commit group with its message and files, plus any excluded files and reasons; a single group needs only its message and files. Then execute each eligible group in sequence without waiting for confirmation:

```bash
# For each group: register new untracked files so the pathspec can match them,
# then commit only that group's paths with a trailing pathspec.
git -C "$TARGET_REPO" add -- <file1> <file2> ...
git -C "$TARGET_REPO" commit -m "<message>" -- <file1> <file2> ...
```

The trailing `-- <paths>` scopes the commit: Git records the current working-tree content of exactly those paths and leaves staged changes to every other path staged. The preceding `add` only makes new untracked files known to Git. Commit each group this way; `references/split-and-merge-cases.md` covers the exceptions.

After each commit, confirm its recorded tree holds only that group's paths, and stop and report if a commit fails:

```bash
git -C "$TARGET_REPO" show --stat --oneline HEAD
git -C "$TARGET_REPO" show --name-only --format="" HEAD
```

When some files are already staged, include in-scope staged files in the plan, note the pre-existing staging, and let each path-scoped commit carry only its own group.

### Phase 4: Push (When Requested)

When the user also requested a push:
- Push the target branch (`git -C "$TARGET_REPO" push`) when local `HEAD` is ahead of its upstream, publishing newly created commits together with existing normal unpushed commits unless the current request explicitly narrows the push.
- When a repository is behind its upstream with no local commits to push, report that status without pulling or blocking other target repositories.
- If a push fails (for example, non-fast-forward rejection, hook failure, or branch protection), stop and report the error without force-pushing.

Finish with `git -C "$TARGET_REPO" log --oneline -<N>` (and the remote sync status when pushed) to show the results.

## References

- `references/exclusion-criteria.md`: classifying an untracked, tracked-generated, encrypted, or ambiguous file.
- `references/split-and-merge-cases.md`: two groups sharing one file, a hunk-level split, partial staging, or `MERGE_HEAD` present.
- `references/amend-and-unpushed-context.md`: the user mentions amend or squash, or the branch is ahead of its upstream.
