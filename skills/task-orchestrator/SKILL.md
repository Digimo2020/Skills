---
name: task-orchestrator
description: "Use at the start of ANY task that has more than one step, in any project and any AI tool. Splits the task into small tasks, gives each one to the matching expert skill, picks the right model size for each, checks every small task on its own, then checks the whole result together before reporting."
license: MIT
metadata:
  author: Digimo2020
  version: "1.0"
---

# Task Orchestrator

Split the work, send each piece to the right expert, use the right model, check each piece, then check everything together.

## When to use

Use it for every task with more than one step. Skip it only when the task is one small action (answer a question, fix one typo, run one command).

## The five steps

### 1. Split into small tasks

- Write the goal in one sentence, and what "done" looks like.
- Break it into small tasks. Each one has a single outcome, one owner, and a check that can pass or fail.
- A small task should fit in one focused pass. If it needs "and" to describe, split it again.
- Mark which tasks depend on others. Tasks with no dependency on each other can run at the same time.
- Show the list to the user as a task list before starting. Do not wait for approval unless something is risky or unclear.

### 2. Pick the expert for each small task

Look at the installed skills and choose the one that matches the small task. Load it before doing that task. One task can use more than one skill.

| Kind of small task | Expert skills to reach for |
|---|---|
| Unclear idea, new feature | `brainstorming`, `speckit-specify`, `speckit-clarify` |
| Planning | `writing-plans`, `speckit-plan`, `make-plan` |
| Writing code | `test-driven-development`, plus the stack skill (`supabase`, `wp-plugin-development`, `threejs-skills`, ...) |
| Bug or failing test | `systematic-debugging` |
| UI, layout, styling | `ui-ux-pro-max`, `taste-skill`, `frontend-agent-skills`, `impeccable` |
| Screen text, emails, docs | `ux-writing-content-design`, `human-writing-standard`, `docs-writer` |
| WordPress, WooCommerce, Elementor | `wordpress-router` first, then the skill it points to |
| 3D, Blender, CAD, Revit, Rhino | `global-3d-architectural-rules` first, then the matching `blender-*`, `revit-*`, `rhino-*` skill |
| Code review | `code-reviewer`, `review-duplication`, `requesting-code-review` |
| Security of a skill | `skill-inspector` |
| Final check | `verification-before-completion` |

If no installed skill fits, use `find-skills`. If nothing is found, do the task with general knowledge and say so.

### 3. Pick the model for each small task

Use the smallest model that can do the small task well. Move up a size when the task is hard or a check fails twice.

| Size | Use it for | Claude | Gemini | OpenAI |
|---|---|---|---|---|
| Small, fast | Searching files, reading, renaming, formatting, simple lookups | Haiku | Flash | mini model |
| Medium | Normal coding, tests, writing, routine edits | Sonnet | Pro | standard model |
| Large | Architecture, hard bugs, design decisions, security review, the final check | Opus (or the session's top model) | Pro with deep thinking | top reasoning model |

- Always use the newest version of each size that the tool offers. Do not hard-code version numbers.
- If the tool can start helper agents (subagents), give each small task to a helper with the chosen model and only the context it needs. Use `dispatching-parallel-agents` or `subagent-driven-development`.
- If the tool cannot switch models or start helpers, do the small tasks one by one in the current model and keep the same checks.
- Never use a small model for the final check.

### 4. Check every small task on its own

A small task is done only when its own check passes. Run the check, read the output, and record the result.

- Code: the tests for that piece pass, and it builds with no new warnings.
- UI: seen in a browser in light, dark and phone sizes.
- Writing: read against the request, facts confirmed against the source.
- Data or files: counts and samples match what was expected.
- 3D: measured before and after, no overlapping faces.

If a check fails, fix that small task before starting any task that depends on it. Whoever did the task should not be the only one to check it: use a second helper or a fresh pass when the task matters.

### 5. Check everything together

When all small tasks pass, check the whole result as one thing:

1. Read the original request again. Is every part answered?
2. Do the pieces work together? Run the full test suite, the full build, or the complete user journey from start to end.
3. Is anything left over: unused files, debug code, conflicting edits from parallel tasks?
4. Use `verification-before-completion`, and for code also `code-reviewer`.

Fix what the total check finds, then run it again.

## Report

End with a short report:

- Each small task: the skill used, the model size used, and its check result.
- The total check result.
- Anything not done or not verified, stated plainly.

## Rules

- Never say "done" without the output of a check you ran in this session.
- Never skip the total check because every small check passed.
- Keep the user's other rules: these steps add to them and never replace them.
- Ask the user before any step that sends, publishes, deletes or spends money.
