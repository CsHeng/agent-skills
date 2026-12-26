# Session Sources

Read this reference when [Reconcile Session](../SKILL.md) audits an external conversation referenced by session ID, host name, or file path.

## Read-Only And Privacy Boundaries

- Inspect only the referenced session transcript and any user-facing artifacts attached to that session; leave credentials, auth tokens, settings, databases, unrelated sessions, and subagent private state unread.
- Keep all session-store operations read-only, and reference secret names or config paths in place of secret values.
- Resolve a partial ID or UUID prefix before reading full logs; when zero or multiple sessions match, list the matching paths and timestamps and ask the user to confirm.

## Extracting Intent From Raw Transcripts

- Strip injected system reminders, available-skill catalogs, `<skill ...>...</skill>` payloads, and tool-result wrappers wrapped in user-role messages so only actual user statements establish intent and approval.
- Track chronological overrides: a later explicit user correction supersedes earlier agreement or agent proposals from the same conversation.
- Treat compaction summaries, handoff notes, and assistant status tables inside the transcript as recall claims to verify against surviving raw turns, repository code, and read-only live checks.

## Common Local Host Layouts

| Host hint | Typical local transcript path | Extraction rule |
| --- | --- | --- |
| Antigravity (`agy`) | `~/.gemini/antigravity-cli/brain/<id>/.system_generated/logs/transcript.jsonl` (or `~/.gemini/antigravity/brain/<id>/...`) and session artifacts in `brain/<id>/` | Scan `transcript.jsonl` first (`USER_INPUT` and final `MODEL` responses) to map the turn timeline; read only the matching `step_index` line in `transcript_full.jsonl` when `truncated_fields` hides decision-relevant text. |
| Pi (`pi`) | `~/.pi/agent/sessions/**/*.jsonl` (or a user-named Pi home) | Pi v3 files record a tree of `id` and `parentId` entries; trace the active leaf branch (disclosing if divergent branches exist), follow `parentSession` only when needed for context, and strip injected `<skill>` blocks from user turns. |
| Codex (`codex`) | `~/.codex/sessions/**/*.jsonl` | Match the UUID suffix in the dated session filename and read user prompts and assistant final replies in order, skipping environment-context blocks. |
| Claude Code (`claude`) | `~/.claude/projects/<project-slug>/<id>.jsonl` | Filter `type == "user"` entries to real human text (excluding `tool_result` content arrays) paired with assistant text responses. |
| Grok (`grok`) | `~/.grok/sessions/<urlencoded-workspace>/events.jsonl` and `prompt_history.jsonl` | Match the URL-encoded target repository path or session identifier and reconstruct user turns with final assistant replies. |

When the user supplies an explicit file path or exported Markdown/JSONL transcript, read that path directly under the same intent-extraction and verification rules.
