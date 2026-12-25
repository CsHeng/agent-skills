# Amend And Unpushed Context

Read this when the user mentions amend or squash, or the branch is ahead of its upstream.

## Unpushed Context And Push Behavior

Overlap between recent unpushed commits and the current working-tree changes is informational context, and new focused commits proceed either way. Report the overlap when it is relevant:

```bash
if git -C "$TARGET_REPO" rev-parse @{u} >/dev/null 2>&1; then
  git -C "$TARGET_REPO" log @{u}..HEAD --oneline -5
  git -C "$TARGET_REPO" log @{u}..HEAD --name-only --format="" -3 | sort -u
else
  git -C "$TARGET_REPO" log --oneline -5
fi
```

When the user requests a push alongside `smart-commit`, existing normal unpushed commits on the target branch (`@{u}..HEAD`) push together with any new commits—and push directly even when the working tree has no new diffs to commit. Do not stop to ask whether to include earlier unpushed commits, and do not construct merge-around commits to withhold them.

Withhold or isolate earlier unpushed commits only when the user explicitly narrows the push in the current request (for example, asking to push only the current edits) or an active, still-binding exclusion in the current task requires it. Historical commit or merge messages describing earlier isolation (such as `without publishing ...` or `keeping ... local`) are past branch topology context, not an active prohibition against pushing.

## Amend

An explicit user request to amend is the rewrite authority this skill needs for that one commit. Stage the intended files and scope the amend to those paths too, so pre-existing staging for other work stays out:

```bash
git -C "$TARGET_REPO" add -- <files>
git -C "$TARGET_REPO" commit --amend --no-edit -- <files>
```

Squashing or reorganizing existing history needs its own explicit rewrite authority and is a separate task from this commit workflow.
