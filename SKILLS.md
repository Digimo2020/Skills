Skills Catalog (v1.0) - 2026-12-11

# Skills Catalog

Every skill in this repo, one entry each: 235 skills in 22 groups. The short list is in the [README](README.md#skills).

Each entry shows:

- **What it does**: a plain summary.
- **When to use it**: the skill's own description, copied from its `SKILL.md`. This is the text the AI reads to decide when to use the skill.
- **Files**: what is inside the folder.
- **Security**: the latest [SkillSpector](https://github.com/NVIDIA/SkillSpector) result from [`skills-verified.txt`](skills-verified.txt).

## How to install one skill

1. **All skills at once (recommended):** use the setup prompt in the [README](README.md#quick-start). It security-checks every skill first.
2. **Claude Code, by hand:** copy the skill folder from `skills/` into `~/.claude/skills/`, then restart Claude Code.
3. **Codex / Gemini CLI / Antigravity, by hand:** copy the folder into `~/.agents/skills/`, `~/.gemini/skills/` or `~/.gemini/antigravity/skills/`.
4. **Claude.ai or the Claude desktop app:** zip the skill folder (the zip must contain the folder itself, not just its files), then upload it in **Settings > Capabilities > Skills**. Skills marked "Instructions only" are the easiest: they are a single `SKILL.md` file.

## Groups

- [Superpowers](#superpowers) (15)
- [Spec Kit](#spec-kit) (10)
- [UX Debate](#ux-debate) (8)
- [Memory: Claude Mem](#memory-claude-mem) (8)
- [Code Review](#code-review) (5)
- [UI/UX Pro Max](#uiux-pro-max) (4)
- [Skill Tools](#skill-tools) (3)
- [Taste](#taste) (2)
- [Agentation](#agentation) (2)
- [Impeccable](#impeccable) (1)
- [Writing](#writing) (1)
- [Scroll World](#scroll-world) (1)
- [Supabase](#supabase) (2)
- [Blender](#blender) (19)
- [3D Modeling & Art](#3d-modeling--art) (12)
- [Three.js, Shaders & Lookdev](#threejs-shaders--lookdev) (12)
- [Architecture, Revit, Rhino & CAD](#architecture-revit-rhino--cad) (40)
- [WordPress: Building Pages](#wordpress-building-pages) (16)
- [WordPress: Moving Between Page Builders](#wordpress-moving-between-page-builders) (16)
- [WordPress: Site Care, SEO & Audits](#wordpress-site-care-seo--audits) (18)
- [WooCommerce](#woocommerce) (7)
- [WordPress: Developer Skills](#wordpress-developer-skills) (33)

## Superpowers

From [obra/superpowers](https://github.com/obra/superpowers). Build software step by step, with tests and checks.

### `using-superpowers`

- **What it does:** Shows the agent how to find and use skills
- **When to use it:** Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/antigravity-tools.md`, `references/claude-code-tools.md`, `references/codex-tools.md`, `references/gemini-tools.md`, `references/hermes-tools.md`, `references/muse-tools.md`, `references/pi-tools.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/using-superpowers`](skills/using-superpowers)

### `brainstorming`

- **What it does:** Explores ideas before building
- **When to use it:** You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or out of it (a talk, a business, a renovation).
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `builder-check-prompt.md`, `scripts/frame-template.html`, `scripts/helper.js`, `scripts/server.cjs`, `scripts/start-server.sh`, `scripts/stop-server.sh`, `visual-companion.md`
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/brainstorming`](skills/brainstorming)

### `writing-plans`

- **What it does:** Turns a task into a step-by-step plan
- **When to use it:** Use when you have a spec or requirements for a multi-step task, before touching code
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/writing-plans`](skills/writing-plans)

### `executing-plans`

- **What it does:** Follows a plan step by step
- **When to use it:** Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/task-done`, `scripts/task-start`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/executing-plans`](skills/executing-plans)

### `subagent-driven-development`

- **What it does:** Gives plan steps to helper agents
- **When to use it:** Use when executing implementation plans with independent tasks in the current session
- **Type:** Instructions plus scripts, reference notes
- **Files:** 15 files: `SKILL.md`, `implementer-prompt.md`, `re-review-prompt.md`, `references/` (7), `scripts/` (4), `task-reviewer-prompt.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/subagent-driven-development`](skills/subagent-driven-development)

### `dispatching-parallel-agents`

- **What it does:** Runs separate tasks at the same time
- **When to use it:** Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/dispatching-parallel-agents`](skills/dispatching-parallel-agents)

### `test-driven-development`

- **What it does:** Writes the test first, then the code
- **When to use it:** Use when implementing any feature or bugfix, before writing implementation code
- **Type:** Instructions plus extra files
- **Files:** `SKILL.md`, `writing-good-tests.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/test-driven-development`](skills/test-driven-development)

### `systematic-debugging`

- **What it does:** Finds the real cause of a bug
- **When to use it:** Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `condition-based-waiting-example.ts`, `condition-based-waiting.md`, `defense-in-depth.md`, `find-polluter.sh`, `root-cause-tracing.md`
- **Security:** APPROVE (manual review)
- **Folder:** [`skills/systematic-debugging`](skills/systematic-debugging)

### `verification-before-completion`

- **What it does:** Proves the work runs before saying it's done
- **When to use it:** Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/verification-before-completion`](skills/verification-before-completion)

### `requesting-code-review`

- **What it does:** Asks for a review before merging
- **When to use it:** Use when completing tasks, implementing major features, or before merging to verify work meets requirements
- **Type:** Instructions plus extra files
- **Files:** `SKILL.md`, `code-reviewer.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/requesting-code-review`](skills/requesting-code-review)

### `receiving-code-review`

- **What it does:** Checks review feedback before acting on it
- **When to use it:** Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/receiving-code-review`](skills/receiving-code-review)

### `using-git-worktrees`

- **What it does:** Works in a separate copy of the repo
- **When to use it:** Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/using-git-worktrees`](skills/using-git-worktrees)

### `finishing-a-development-branch`

- **What it does:** Merges, opens a PR or cleans up when done
- **When to use it:** Use when implementation is complete, all tests pass, and you need to decide how to integrate the work
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/finishing-a-development-branch`](skills/finishing-a-development-branch)

### `writing-skills`

- **What it does:** Creates and tests new skills
- **When to use it:** Use when creating new skills, editing existing skills, or verifying skills work before deployment
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/CLAUDE_MD_TESTING.md`, `references/anthropic-best-practices.md`, `references/bulletproofing.md`, `references/discovery.md`, `references/flowcharts.md`, `references/graphviz-conventions.dot`, `references/persuasion-principles.md`, `references/testing-skills-with-subagents.md`, `render-graphs.js`
- **Security:** APPROVE (manual review)
- **Folder:** [`skills/writing-skills`](skills/writing-skills)

### `diagnosing-superpowers`

- **What it does:** Explains why a session went wrong
- **When to use it:** Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, "it took too long", "why is it so expensive", "what is it doing" — or wants to build a bug report for the superpowers maintainers, for the current session or a past one identified by id or path, on any harness.
- **Type:** Instructions plus reference notes, templates or assets
- **Files:** 20 files: `SKILL.md`, `prompts/` (11), `references/` (4), `templates/` (4)
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/diagnosing-superpowers`](skills/diagnosing-superpowers)

## Spec Kit

From [github/spec-kit](https://github.com/github/spec-kit). Write the spec first, then build from it.

### `spec-kit`

- **What it does:** Runs the whole spec-first workflow
- **When to use it:** Specification-Driven Development (SDD) master framework. Use whenever creating any new application, feature, or making architectural decisions. Guides the entire lifecycle: constitution gates, specification (spec.md), clarifying ambiguities, implementation planning (plan.md), task breakdown (tasks.md), cross-artifact analysis, structured implementation, and convergence.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/spec-kit`](skills/spec-kit)

### `speckit-constitution`

- **What it does:** Sets the project's rules
- **When to use it:** Create or update the project constitution from interactive or provided principle inputs. Defines core non-negotiable architectural gates, simplicity constraints, and testing standards.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-constitution`](skills/speckit-constitution)

### `speckit-specify`

- **What it does:** Writes the feature spec
- **When to use it:** Create or update the feature specification (spec.md) from a natural language feature description. Produces prioritized, independently testable user stories, acceptance criteria, and functional requirements.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-specify`](skills/speckit-specify)

### `speckit-clarify`

- **What it does:** Answers open questions in the spec
- **When to use it:** Identify underspecified areas in the feature spec by asking targeted clarification questions and encoding answers back into the specification.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-clarify`](skills/speckit-clarify)

### `speckit-plan`

- **What it does:** Writes the technical plan
- **When to use it:** Execute implementation planning using the plan template to generate design artifacts, technical architecture, concrete directory structures, and constitution gate verifications.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-plan`](skills/speckit-plan)

### `speckit-checklist`

- **What it does:** Checks the spec's quality
- **When to use it:** Generate a requirements quality checklist ("unit tests for English") to validate clarity, completeness, and testability of specifications before implementation.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-checklist`](skills/speckit-checklist)

### `speckit-tasks`

- **What it does:** Splits the plan into tasks
- **When to use it:** Generate an actionable, dependency-ordered tasks.md for a feature based on available design artifacts, grouped by user story to enable independent delivery.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-tasks`](skills/speckit-tasks)

### `speckit-analyze`

- **What it does:** Checks spec, plan and tasks match
- **When to use it:** Perform a non-destructive cross-artifact consistency and quality analysis across spec.md, plan.md, tasks.md, and constitution.md.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-analyze`](skills/speckit-analyze)

### `speckit-implement`

- **What it does:** Builds from the tasks
- **When to use it:** Execute the implementation plan by processing and executing all tasks defined in tasks.md strictly according to dependency order and acceptance criteria.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-implement`](skills/speckit-implement)

### `speckit-converge`

- **What it does:** Makes the build match the spec
- **When to use it:** Assess the current codebase against the feature's spec, plan, and tasks, then append any remaining unbuilt work as new tasks to tasks.md so implement can complete it.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/speckit-converge`](skills/speckit-converge)

## UX Debate

From [hueyexe/frontend-agent-skills](https://github.com/hueyexe/frontend-agent-skills). Looks at a design from several expert angles.

### `frontend-agent-skills`

- **What it does:** Runs the debate and picks the best design
- **When to use it:** Multi-Agent UX Debate & Frontend Design Thinking Orchestrator. Whenever making, critiquing, or redesigning UI/UX, invokes specialized agent perspectives (Usability, Information Architecture, Accessibility, Interaction Patterns, Visual Composition, Content Design) to vigorously debate the interface and synthesize an executive decision on the best of the best UX.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/frontend-agent-skills`](skills/frontend-agent-skills)

### `ux-usability-foundations`

- **What it does:** Makes the UI easy to use
- **When to use it:** Use when designing, critiquing, or improving an interface for usability, including affordances, feedback, constraints, error prevention, navigation clarity, or task flow.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/ux-usability-foundations`](skills/ux-usability-foundations)

### `information-architecture-navigation`

- **What it does:** Organises pages and menus
- **When to use it:** Use when organizing, critiquing, or implementing navigation, labels, taxonomy, hierarchy, search, content grouping, or wayfinding for a digital product.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/information-architecture-navigation`](skills/information-architecture-navigation)

### `accessibility-inclusive-design`

- **What it does:** Makes the UI work for everyone
- **When to use it:** Use when designing, critiquing, implementing, or revising UI/UX/frontend work for accessibility and inclusion.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/accessibility-inclusive-design`](skills/accessibility-inclusive-design)

### `interaction-patterns-components`

- **What it does:** Picks the right UI patterns
- **When to use it:** Use when choosing, critiquing, or designing UI interaction patterns and reusable components for web, mobile, SaaS, dashboards, or design systems.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/interaction-patterns-components`](skills/interaction-patterns-components)

### `forms-inputs-checkout`

- **What it does:** Makes forms and checkout simple
- **When to use it:** Use when designing, critiquing, or implementing forms, inputs, validation, checkout, registration, payment, or any data-entry flow.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/forms-inputs-checkout`](skills/forms-inputs-checkout)

### `ui-visual-composition`

- **What it does:** Fixes spacing, layout and hierarchy
- **When to use it:** Use when creating, critiquing, or refining visual UI, including hierarchy, spacing, typography, color, depth, imagery, or visual states.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/ui-visual-composition`](skills/ui-visual-composition)

### `ux-writing-content-design`

- **What it does:** Writes clear button and screen text
- **When to use it:** Use when writing, critiquing, or implementing product UX copy, microcopy, labels, CTAs, empty states, onboarding, errors, or notifications.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/checklists.md`, `references/decision-prompts.md`, `references/principle-cards.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/ux-writing-content-design`](skills/ux-writing-content-design)

## Memory: Claude Mem

From [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem). Remembers your past sessions. Needs the plugin: `npx claude-mem install`.

### `mem-search`

- **What it does:** Searches what you did in past sessions
- **When to use it:** Smart search (default). Search claude-mem's persistent cross-session memory database in three steps — search, timeline, then selected get_observations. Use when user asks "did we already solve this?", "how did we do X last time?", or needs work from previous sessions.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/mem-search`](skills/mem-search)

### `smart-explore`

- **What it does:** Reads code structure without opening whole files
- **When to use it:** Token-optimized structural code search using tree-sitter AST parsing. Use instead of reading full files when you need to understand code structure, find functions, or explore a codebase efficiently.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/smart-explore`](skills/smart-explore)

### `make-plan`

- **What it does:** Writes a phased plan with research
- **When to use it:** Create a detailed, phased implementation plan with documentation discovery. Use when asked to plan a feature, task, or multi-step implementation — especially before executing with do.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/make-plan`](skills/make-plan)

### `do`

- **What it does:** Carries out a plan with helper agents
- **When to use it:** Execute a phased implementation plan using subagents. Use when asked to execute, run, or carry out a plan — especially one created by make-plan.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/do`](skills/do)

### `handoff`

- **What it does:** Writes notes so a new session can continue
- **When to use it:** Generate a HANDOFF.md that captures goal, current state, files touched, failed attempts, and next steps — so a fresh Claude session can continue exactly where this one left off. Use when sessions are getting long, Claude keeps retrying the same broken solution, or the user wants to step away and resume later.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/handoff`](skills/handoff)

### `how-it-works`

- **What it does:** Explains how the memory works
- **When to use it:** Explain how claude-mem captures observations, when memory injection kicks in, and where data lives. Use when the user asks "how does claude-mem work?" or "what is this thing doing?".
- **Type:** Instructions plus extra files
- **Files:** `SKILL.md`, `onboarding-explainer.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/how-it-works`](skills/how-it-works)

### `timeline-report`

- **What it does:** Writes the story of a project's history
- **When to use it:** Generate a "Journey Into [Project]" narrative report analyzing a project's entire development history from claude-mem's timeline. Use when asked for a timeline report, project history analysis, development journey, or full project report.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/timeline-report`](skills/timeline-report)

### `knowledge-agent`

- **What it does:** Builds a searchable knowledge base from memory
- **When to use it:** Build and query AI-powered knowledge bases from claude-mem observations. Use when users want to create focused "brains" from their observation history, ask questions about past work patterns, or compile expertise on specific topics.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/knowledge-agent`](skills/knowledge-agent)

## Code Review

From [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

### `code-reviewer`

- **What it does:** Reviews code changes or a PR
- **When to use it:** Use this skill to review code. It supports both local changes (staged or working tree) and remote Pull Requests (by ID or URL). It focuses on correctness, maintainability, and adherence to project standards.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/code-reviewer`](skills/code-reviewer)

### `review-duplication`

- **What it does:** Finds repeated code
- **When to use it:** Use this skill during code reviews or refactoring to proactively investigate the codebase for duplicated functionality, reinvented wheels, or failure to reuse existing project best practices and shared utilities.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/review-duplication`](skills/review-duplication)

### `string-reviewer`

- **What it does:** Checks text users will see
- **When to use it:** Use this skill when asked to review text and user-facing strings within the codebase. It ensures that these strings follow rules on clarity, usefulness, brevity, and style.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/string-reviewer`](skills/string-reviewer)

### `docs-writer`

- **What it does:** Writes and edits docs
- **When to use it:** Always use this skill when the task involves writing, reviewing, or editing technical documentation, guides, or markdown files.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/docs-writer`](skills/docs-writer)

### `pr-creator`

- **What it does:** Opens pull requests
- **When to use it:** Use this skill when asked to create a pull request (PR). It ensures all PRs follow the repository's established templates, branch conventions, and standards.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/pr-creator`](skills/pr-creator)

## UI/UX Pro Max

From [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).

### `ui-ux-pro-max`

- **What it does:** Picks styles, colours and fonts for a UI
- **When to use it:** UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, or fixing interfaces, including pages, components, design systems, accessibility, interaction, responsive layout, typography, color, charts, and stack-specific UI implementation. Searchable local data: 79 searchable styles (50 active), 192 product palettes and reasoning profiles, 74 font pairings, 119 UX guidelines, 105 icons, 17 GSAP presets, 25 chart types, and 22 stacks.
- **Type:** Instructions plus scripts, reference notes, templates or assets
- **Files:** 74 files: `SKILL.md`, `data/` (39), `references/` (2), `scripts/` (32)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/ui-ux-pro-max`](skills/ui-ux-pro-max)

### `design`

- **What it does:** Designs logos, layouts and visuals
- **When to use it:** Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud, or MuAPI AI), corporate identity program (50 deliverables, CIP mockups), HTML presentations (Chart.js), banner design (22 styles, social/ads/web/print), icon design (15 styles, SVG, Gemini 3.1 Pro), social photos (HTML→screenshot, multi-platform). Actions: design logo, create CIP, generate mockups, build slides, design banner, generate icon, create social photos, social media images, brand identity, design system. Platforms: Facebook, Twitter, LinkedIn, YouTube, Instagram, Pinterest, TikTok, Threads, Google Ads.
- **Type:** Instructions plus scripts, reference notes, templates or assets
- **Files:** 38 files: `SKILL.md`, `data/` (8), `references/` (18), `scripts/` (11)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/design`](skills/design)

### `design-system`

- **What it does:** Builds design tokens and components
- **When to use it:** Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), CSS variables, spacing/typography scales, component specs, strategic slide creation. Use for design tokens, systematic design, brand-compliant presentations.
- **Type:** Instructions plus scripts, reference notes, templates or assets
- **Files:** 27 files: `SKILL.md`, `data/` (8), `references/` (7), `scripts/` (10), `templates/` (1)
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/design-system`](skills/design-system)

### `brand`

- **What it does:** Sets brand voice and look
- **When to use it:** Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, tone of voice, marketing assets, brand compliance, style guides.
- **Type:** Instructions plus scripts, reference notes, templates or assets
- **Files:** 18 files: `SKILL.md`, `references/` (11), `scripts/` (5), `templates/` (1)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/brand`](skills/brand)

## Skill Tools

Find new skills, check them for safety, and improve them over time.

### `find-skills`

- **What it does:** Finds and installs new skills ([vercel-labs/skills](https://github.com/vercel-labs/skills))
- **When to use it:** Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending capabilities. This skill should be used when the user is looking for functionality that might exist as an installable skill.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/find-skills`](skills/find-skills)

### `skill-inspector`

- **What it does:** Checks a skill is safe before install ([NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector))
- **When to use it:** Review AI agent skills before installation using NVIDIA SkillSpector and source-aware semantic review. Use when asked whether a skill or downloaded skill folder is safe, trustworthy, installable, over-permissioned, or malicious.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/skill-inspector`](skills/skill-inspector)

### `task-observer`

- **What it does:** Learns from your corrections and improves skills ([rebelytics](https://github.com/rebelytics/one-skill-to-rule-them-all))
- **When to use it:** Turns corrections, repeated workflows and judgement calls from work sessions into small, evidenced skill updates: logs each observation with its source, stages every change for your approval, and flags repeating work as new skills. Use during ANY multi-step task, agentic workflow, or work session. Also triggers in post-task feedback discussions and when the user mentions skill observations, the observation log, or skill taxonomy. Also known as "One Skill to Rule Them All" — trigger on this phrase too. IMPORTANT: invoke this skill before the FIRST tool call of any session and before writing or proposing a plan — any turn that will involve a tool call counts. This sentence is the session-start trigger and the only activation layer that survives an unreachable config file; pair it with a CLAUDE.md instruction or a session-start hook (references/environments.md). A subagent dispatched by a session already running it does not run it: it writes nothing and puts its findings in its report.
- **Type:** Instructions plus scripts, reference notes
- **Files:** 22 files: `LICENSE`, `SKILL.md`, `references/` (10), `scripts/` (10)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/task-observer`](skills/task-observer)

## Taste

From [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill).

### `taste-skill`

- **What it does:** Stops generic, template-looking UI
- **When to use it:** tasteskill 2.5.0, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy, one system, one section per screen, equal edges, real photographs and real product UI (product renders when there are no photographs), with shader effects, scenes and moments only on tech, gaming and software pages, quiet micro-interactions, and a checker that enforces it in a real browser. Use this whenever you build, design, redesign, restyle, polish or review a landing page, company, product, shop, cafe, hotel, studio, SaaS, AI, developer-tool or game site, in any stack (HTML/CSS, React, Next.js, Vue, Svelte, Astro, Tailwind), or when the user says a page looks generic, templated or "AI-made".
- **Type:** Instructions plus scripts, reference notes, templates or assets
- **Files:** 1617 files: `SKILL.md`, `assets/` (1587), `library/` (2), `references/` (17), `scripts/` (10)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/taste-skill`](skills/taste-skill)

### `design-taste-frontend`

- **What it does:** Same idea, for frontend code. Comes with ready backgrounds and components
- **When to use it:** tasteskill 2.5.0, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy, one system, one section per screen, equal edges, real photographs and real product UI (product renders when there are no photographs), with shader effects, scenes and moments only on tech, gaming and software pages, quiet micro-interactions, and a checker that enforces it in a real browser. Use this whenever you build, design, redesign, restyle, polish or review a landing page, company, product, shop, cafe, hotel, studio, SaaS, AI, developer-tool or game site, in any stack (HTML/CSS, React, Next.js, Vue, Svelte, Astro, Tailwind), or when the user says a page looks generic, templated or "AI-made".
- **Type:** Instructions plus scripts, reference notes, templates or assets
- **Files:** 1617 files: `SKILL.md`, `assets/` (1587), `library/` (2), `references/` (17), `scripts/` (10)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/design-taste-frontend`](skills/design-taste-frontend)

## Agentation

From [benjitaylor/agentation](https://github.com/benjitaylor/agentation).

### `agentation`

- **What it does:** Click any part of your app to give feedback
- **When to use it:** Add Agentation visual feedback toolbar to a React or Next.js web application. Allows clicking elements, selecting UI parts, and copying structured selectors and annotations directly to AI coding agents via MCP or clipboard.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/agentation`](skills/agentation)

### `agentation-self-driving`

- **What it does:** Reviews a UI in a browser on its own
- **When to use it:** Autonomous UI critique and element selection using the Agentation toolbar in a browser. Use when asked to review UI, critique a web page, auto-annotate, or inspect elements visually.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/agentation-self-driving`](skills/agentation-self-driving)

## Impeccable

From [pbakaus/impeccable](https://github.com/pbakaus/impeccable).

### `impeccable`

- **What it does:** Designs, audits and polishes a frontend. Try `/impeccable audit`
- **When to use it:** Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing pages, dashboards, app UI, components, native iOS/Android screens, or a design system (DESIGN.md).
- **Type:** Instructions plus scripts
- **Files:** 63 files: `SKILL.md`, `reference/` (50), `scripts/` (12)
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/impeccable`](skills/impeccable)

## Writing

Your own writing rules.

### `human-writing-standard`

- **What it does:** Makes writing sound natural and human
- **When to use it:** Use whenever drafting, rewriting, editing, or reviewing human-facing writing such as emails, messages, reports, proposals, marketing copy, social posts, documentation, and explanations. Produces natural, context-aware writing while preserving meaning, the user's voice, and factual accuracy.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/human-writing-standard`](skills/human-writing-standard)

## Scroll World

From [oso95/scroll-world](https://github.com/oso95/scroll-world).

### `scroll-world`

- **What it does:** Builds a homepage where scrolling flies a camera through scenes. Uses paid AI video (Monid, Higgsfield)
- **When to use it:** Build an immersive scroll-scrubbed "fly through the world" landing page for any industry or brand using Higgsfield. As the visitor scrolls, a pre-rendered camera flies from outside each scene into its interior, then flows on to the next scene with NO cuts — one continuous connected flight (Emons-style isometric diorama world, or any art direction you pick). The skill interviews the user for the topic, the story beats/sections, and brand kit, then generates cohesive scenes + seamless camera clips with Higgsfield and wires a portable, framework-agnostic scroll-scrub engine. The video chain renders through Monid by default (Seedance 2.0, pay-per-clip USD — capability re-checked each build, see Step 4) with Higgsfield credits as the fallback biller. Use when the user wants a "3D world" / "browse-through-the-industry" hero, a scroll cinematic, a diorama landing, or to turn a business into a scrollable world.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/index-template.html`, `references/knockout.py`, `references/pipeline.md`, `references/prompts.md`, `references/scrub-engine.js`
- **Security:** CAUTION (manual review)
- **Folder:** [`skills/scroll-world`](skills/scroll-world)

## Supabase

From [supabase/agent-skills](https://github.com/supabase/agent-skills).

### `supabase`

- **What it does:** Works with Supabase the current way: database, auth, storage, CLI and MCP, with a security checklist
- **When to use it:** Use when doing ANY task involving Supabase. Triggers: Supabase products (Database, Auth, Edge Functions, Realtime, Storage, Vectors, Cron, Queues); client libraries and SSR integrations (supabase-js, @supabase/ssr) in Next.js, React, SvelteKit, Astro, Remix; auth issues (login, logout, sessions, JWT, cookies, getSession, getUser, getClaims, RLS); Supabase CLI or MCP server; schema changes, migrations, declarative schemas, security audits, Postgres extensions (pg_graphql, pg_cron, pg_vector); debugging and troubleshooting errors or unexpected behavior on Supabase projects (HTTP errors, Postgres errors, RLS surprises, permission denied, schema cache issues, timeouts, Edge Function crashes, Realtime drops, Storage failures) and reading or querying logs (Logs Explorer, ClickHouse).
- **Type:** Instructions plus reference notes, templates or assets
- **Files:** `CHANGELOG.md`, `SKILL.md`, `assets/feedback-issue-template.md`, `references/skill-feedback.md`
- **Security:** APPROVE (manual review)
- **Folder:** [`skills/supabase`](skills/supabase)

### `supabase-postgres-best-practices`

- **What it does:** Postgres rules for tables, migrations, row security, indexes and slow queries
- **When to use it:** Postgres best practices maintained by Supabase, for Postgres running anywhere. Load this skill BEFORE writing or changing anything that lives in a Postgres database: creating or altering tables and columns (including choosing column types), schema design, migrations and declarative schema files, RLS policies and the tests that verify them, indexes, triggers, database functions, queues and scheduled jobs (pg_cron, pgmq), vector/semantic search (pgvector), and restoring dumps (pg_restore) or importing data. Also load it when diagnosing slow queries, high CPU, timeouts, EXPLAIN plans, connection exhaustion, locking, bloat, or rows visible to the wrong user or tenant. This is not just a performance guide — schema, migration, security, and SQL authoring tasks need these rules too, even for a one-column change or a single query.
- **Type:** Instructions plus reference notes
- **Files:** 36 files: `CHANGELOG.md`, `SKILL.md`, `references/` (34)
- **Security:** SAFE (static scan)
- **Folder:** [`skills/supabase-postgres-best-practices`](skills/supabase-postgres-best-practices)

## Blender

From `EL4CTEO/blender-skills`, `MushroomFleet/BlenderRetopology-Skill` and `RobLe3/cc-blender-skill`. Most of these come with Python scripts that run inside Blender 5.x.

### `blender-core`

- **What it does:** The base for every Blender job: runs Blender's Python safely, live or in the background
- **When to use it:** Foundation for any Blender 5.2+ task an agent drives - running bpy via MCP (live) or headless CLI, context overrides, locale-safe node lookup, enum discovery, 5.x API changes, verification. Use first for any Blender, bpy, .blend or 3D-asset request; routes to the specialized blender-* skills.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/api-changes-5x.md`, `references/bpy-patterns.md`, `scripts/_bpyx.py`, `scripts/env_report.py`, `scripts/run_in_blender.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/blender-core`](skills/blender-core)

### `blender-scene-setup`

- **What it does:** Sets up a clean scene: real-world scale, collections, naming, origins
- **When to use it:** Set up and audit Blender scenes the way studios do - units and real-world scale, collection layout, naming conventions (SM_/SK_/T_/M_), origins, linking vs appending, library overrides, asset libraries and catalogs, collection exporters, orphan/path cleanup. Use when starting a project, organizing a .blend, or before handoff/export.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/scene_audit.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-scene-setup`](skills/blender-scene-setup)

### `blender-workflow-recipes`

- **What it does:** Step-by-step playbooks that chain the other Blender skills, with checks between steps
- **When to use it:** End-to-end Blender 5.3 playbooks chaining the blender-* skills with QA gates - game props (mid-poly, high-to-low), game characters (sculpt/AI mesh to rigged, animated export), Roblox props/accessories/avatars, AI or downloaded asset cleanup, procedural environments, web/AR assets, product turntables, mood/weather shots (night, rain, snow, fog). Use for complete multi-stage asset requests.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-workflow-recipes`](skills/blender-workflow-recipes)

### `blender-hardsurface-modeling`

- **What it does:** Models props and hard objects with clean bevels and modifiers
- **When to use it:** Hard-surface and prop modeling in Blender 5.3 - blockout-to-detail flow, non-destructive modifier stacks (Mirror, Boolean Exact/Manifold, Bevel, Weighted Normal, Smooth by Angle), mid-poly vs subdivision vs high-to-low workflows, shading/custom normals, cylinder segment budgets, edge attributes from Python. Use for weapons, vehicles, props, architecture, mechanical parts.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/apply_stack.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-hardsurface-modeling`](skills/blender-hardsurface-modeling)

### `blender-archviz`

- **What it does:** Interior and exterior architecture renders: scale, cameras, materials, lighting
- **When to use it:** Architectural visualization in Blender for interiors/exteriors with real-world scale, camera composition, PBR materials, and still/animation delivery via MCP.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/archviz-camera.md`, `references/archviz-lighting.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-archviz`](skills/blender-archviz)

### `blender-retopology`

- **What it does:** Guides manual retopology to clean, low-poly quad meshes
- **When to use it:** Manual retopology workflow guidance for Blender MCP. Use when user requests retopology, topology cleanup, low-poly conversion, mesh optimization for animation/games, quad remeshing, edge flow correction, or topology island creation. Triggers on phrases like "using BlenderRetopology skill", "retopologize", "retopo", "reduce polycount", "low poly version", "clean topology", "edge loops", "quad mesh", "topology islands", "animation-ready mesh", "game-ready mesh", or when working with sculpted models that need optimization for export or animation.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-retopology`](skills/blender-retopology)

### `blender-retopology-uv`

- **What it does:** Automatic retopology and UV unwrapping, with texel-density checks
- **When to use it:** Retopology and UVs in Blender 5.3 - auto retopo (Quadriflow, Decimate, planar), deformation edge flow, seams, unwrap (Angle Based, Minimum Stretch, Smart), pixel-margin packing, texel density measure/set, lightmap UV2, UDIMs, mirrored UVs. Use to turn sculpts/scans/AI meshes into game meshes or prep UVs for texturing/baking.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/auto_retopo.py`, `scripts/texel_density.py`, `scripts/uv_pack.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-retopology-uv`](skills/blender-retopology-uv)

### `blender-pbr-materials`

- **What it does:** Builds realistic PBR materials with correct values and colour spaces
- **When to use it:** Physically based materials in Blender 5.3 - metal/roughness rules, Principled BSDF inputs, color spaces (sRGB vs Non-Color), measured albedo/F0 values, texture-set auto-wiring, ORM channel packing, DirectX vs OpenGL normals, alpha modes, displacement, view transforms (AgX, Khronos PBR Neutral), engine-ready material rules. Use when creating, fixing, or exporting materials and textures.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/pbr-values.md`, `scripts/_bpyx.py`, `scripts/build_pbr_material.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-pbr-materials`](skills/blender-pbr-materials)

### `blender-texturing`

- **What it does:** Adds wear, dirt, rust and decals to textures
- **When to use it:** Texture authoring in Blender 5.3 - smart-material layers (edge wear, cavity grime, dust, rust, roughness breakup) from curvature/AO masks, z-fight-safe decal and sticker placement, trim sheets, tiling + vertex-color blends, texture painting, baking the look to game texture sets. Use when a material needs wear, dirt, a decal, trims or hand painting, not just wiring.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/trims-tiling-painting.md`, `scripts/_bpyx.py`, `scripts/decal.py`, `scripts/smart_material.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-texturing`](skills/blender-texturing)

### `blender-texture-baking`

- **What it does:** Bakes normal, AO and other maps from high to low poly
- **When to use it:** Bake texture maps in Blender 5.3 Cycles - high-to-low normal maps with cage/extrusion, AO, curvature, ID, thickness, base color/roughness/metallic from procedurals, ORM packing, OpenGL vs DirectX, margins, GPU baking, fixing skewing/waviness/seams. Use when transferring sculpt or high-poly detail to game meshes or converting procedural materials to textures.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/bake_maps.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-texture-baking`](skills/blender-texture-baking)

### `blender-lighting-lookdev`

- **What it does:** Lighting, HDRI and camera setups, plus turntables
- **When to use it:** Lighting, cameras and look-dev in Blender 5.3 - studio 3-point and product lighting, HDRI environments, sun/sky exteriors, interiors, light linking, physically based light units, camera focal lengths/composition/DOF, cyclorama backdrops, looping turntables for asset presentation. Use when presenting assets, setting up scenes for rendering, or judging materials under consistent light.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/turntable.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-lighting-lookdev`](skills/blender-lighting-lookdev)

### `blender-time-of-day`

- **What it does:** Sky, sun, fog and mood for any time of day, from dawn to night
- **When to use it:** Time of day and atmosphere in Blender 5.3 - measured sky + sun for dawn, morning, noon, golden hour, sunset, blue hour, overcast, night/moonlight with stars and city glow, exposure balance, height fog from visibility, god rays, Cycles vs EEVEE volumes, compositor grade, stylized moods (cyberpunk neon, horror, underwater, desert). Use for any day/night, sunset, foggy or mood lighting scene.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/fog-volumetrics.md`, `references/light-values.md`, `references/night-and-moods.md`, `scripts/_bpyx.py`, `scripts/scene_mood.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-time-of-day`](skills/blender-time-of-day)

### `blender-rendering`

- **What it does:** Renders with Cycles or EEVEE using good quality presets
- **When to use it:** Render with Blender 5.3 Cycles/EEVEE/Workbench - quality presets, GPU setup, adaptive sampling, denoising, light paths, color management (AgX, Khronos PBR Neutral, ACES), PNG/EXR/MP4 output, passes, the 5.0 compositor API, CLI and multi-camera batch rendering. Use for any still, animation or turntable render.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/render_batch.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-rendering`](skills/blender-rendering)

### `blender-geometry-nodes`

- **What it does:** Builds Geometry Nodes setups: scattering, instancing, procedural shapes
- **When to use it:** Geometry Nodes in Blender 5.3 - fields, domains, attributes, instancing, zones (simulation/repeat/for-each), closures/bundles, lists, SDF grids, node tools, baking, plus a JSON-to-node-tree builder and socket inspector. Use for scattering, procedural assets/environments, parametric tools and modifier inputs.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/recipes.md`, `scripts/_bpyx.py`, `scripts/gn_builder.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-geometry-nodes`](skills/blender-geometry-nodes)

### `blender-environment-kits`

- **What it does:** Terrain, scattering and modular kits for game environments
- **When to use it:** Game environments in Blender 5.3 - terrain from noise or heightmaps (erosion, terraces, play areas, slope/height materials, 16-bit heightmaps + splat maps for UE/Unity), biome scatter by slope/height/mask with Poisson spacing, modular kit metrics and validation (grid, pivots, seams, texel density). Use for levels, landscapes, forests, modular buildings, dungeons.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/kit_check.py`, `scripts/scatter.py`, `scripts/terrain.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-environment-kits`](skills/blender-environment-kits)

### `blender-clothing`

- **What it does:** Makes game clothing that fits a body, with weights and cloth draping
- **When to use it:** Game clothing in Blender 5.3 - garments from body regions (ease offset, thickness), skin-weight transfer, hiding covered body faces, cloth-sim draping for folds, body-morph shape keys on garments, layered clothing, pose-aware poke-through checks, sim-to-game-mesh cleanup. Use for shirts, pants, armor, outfits, layered or swappable clothing.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/garment.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-clothing`](skills/blender-clothing)

### `blender-export-pipelines`

- **What it does:** Exports to Roblox, Unity, Unreal and Godot/web with tested settings
- **When to use it:** Export from Blender 5.3 with verified presets - Roblox (FBX/glTF, cages, R15, SurfaceAppearance), Unity (FBX, Humanoid), Unreal (FBX skeletal, Nanite, UCX), Godot/web (GLB, meshopt/Draco, WebP), USD. Scale/axes, smoothing, tangents, leaf bones, clips, batch export, post-export verification. Use whenever an asset leaves Blender.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/godot-web.md`, `references/roblox.md`, `references/unity.md`, `references/unreal.md`, `scripts/_bpyx.py`, `scripts/export_asset.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-export-pipelines`](skills/blender-export-pipelines)

### `blender-pipeline-automation`

- **What it does:** Runs Blender jobs on whole folders of files in the background
- **When to use it:** Automate Blender 5.3 at scale - headless CLI flags, batch convert/inventory/run-any-skill-script over folders of .blend/.fbx/.glb/.obj/.usd, sharding, bpy pip module, library linking, path management, render-farm and CI patterns. Use for batch jobs, format conversion, library maintenance and pipeline tooling.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/batch_process.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-pipeline-automation`](skills/blender-pipeline-automation)

### `blender-asset-qa`

- **What it does:** Required final check: finds z-fighting, loose parts, flipped normals and bad scale
- **When to use it:** Mandatory review gate for any mesh or asset created or edited in Blender. Detects z-fighting, floating/detached parts, inverted or inconsistent normals, non-manifold/open geometry, degenerate faces, duplicate verts, n-gons, unapplied scale, UV problems, bad skin weights, material/texture errors, and renders multi-angle review sheets. Use before calling any modeling, export or delivery task done.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/_bpyx.py`, `scripts/qa_check.py`, `scripts/review_shots.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blender-asset-qa`](skills/blender-asset-qa)

## 3D Modeling & Art

From `omer-metin` and other 3D art libraries.

### `3d-modeling`

- **What it does:** Topology, UVs and game or film-ready modeling in any 3D tool
- **When to use it:** Expert 3D modeling specialist with deep knowledge of topology, UV mapping, game-ready and film-ready pipelines, DCC tool workflows (Blender, Maya, ZBrush, 3ds Max, Houdini), retopology, LOD systems, and export pipelines. This skill represents years of production experience distilled into actionable guidance. Use when "3d model, 3d modeling, mesh topology, uv unwrap, uv mapping, retopology, retopo, low poly, high poly, subdivision, subdiv, edge flow, edge loops, polygon modeling, box modeling, hard surface, organic modeling, sculpting, zbrush, blender modeling, maya modeling, 3ds max, LOD, level of detail, game ready mesh, film ready, baking normals, high to low, fbx export, gltf export, texel density, 3d, modeling, topology, uv, game-dev, vfx, blender, maya, zbrush, retopology, lod, hard-surface, organic, sculpting" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/3d-modeling`](skills/3d-modeling)

### `quad-retopology`

- **What it does:** Rebuilds a mesh as clean, animation-ready quads
- **When to use it:** Production retopology for animation-ready, low-poly, quad-dominant meshes with proper edge loops and efficient polygon flow. Use after sculpting or high-poly modeling before rigging and UV work in Blender via MCP.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/facial-retopo.md`, `references/game-cinematic-topo.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/quad-retopology`](skills/quad-retopology)

### `wireframe-to-3d`

- **What it does:** Turns 2D front/side/top drawings into a 3D Blender model (glTF/GLB)
- **When to use it:** Convert 2D orthographic wireframe PNG drawings to 3D Blender models exported as glTF/GLB. Use this skill whenever the user provides wireframe images (technical drawings, line drawings, orthographic views, side/front/back panels) and wants to generate a 3D model, mesh, or .glb file. Triggers on phrases like "convert this wireframe to 3D", "make a 3D model from these drawings", "build a model from this wireframe", "generate GLB from these views", or any image-to-3D-mesh request involving line drawings. Make sure to use this skill even if the user does not explicitly say "wireframe" — also covers "orthographic views", "technical drawings", "line drawings of objects", "front and side views". Requires the Blender MCP addon to be running (port 9876) and Python with opencv-python, numpy, scipy installed.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/algorithms.md`, `references/best-practices.md`, `references/blender-patterns.md`, `scripts/wireframe_analyzer.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wireframe-to-3d`](skills/wireframe-to-3d)

### `sculta`

- **What it does:** Makes, edits, renders and exports watertight 3D models very fast with the Sculta tool ([wrong-nebula/sculta](https://github.com/wrong-nebula/sculta))
- **When to use it:** Create, modify, inspect, render, and export watertight 3D polyhedral models in milliseconds using Sculta (a ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D modeling engine). Use whenever a task involves 3D mesh/CAD generation, mechanical parts, gears, enclosures, brackets, threads, lofts, pipes, booleans, .glb/analytic B-Rep .step/.3mf/.stl/.obj/.blend export, 4-view .png studio previews, or dimensioned .svg engineering blueprints.
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/convert_to_blend_and_fbx.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/sculta`](skills/sculta)

### `3d-games`

- **What it does:** Basics of 3D games: rendering, shaders, physics and cameras
- **When to use it:** 3D game development principles. Rendering, shaders, physics, cameras.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/3d-games`](skills/3d-games)

### `game-art`

- **What it does:** Picks a visual style and asset workflow for a game
- **When to use it:** Game art principles. Visual style selection, asset pipeline, animation workflow.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/game-art`](skills/game-art)

### `environment-art`

- **What it does:** Builds game worlds with modular pieces and good visual flow
- **When to use it:** Expert knowledge for environment art in games - modular design, visual hierarchy, color scripting, environmental storytelling, optimization, and world-building. From blockout to final art pass, creating immersive, performant, and readable spaces. Use when "environment art, level art, world art, modular kit, kit-bashing, set dressing, prop placement, biome design, visual hierarchy, color script, hero prop, trim sheet, environment composition, skybox, atmosphere, environment, level-art, world-building, modular, kit-bashing, set-dressing, visual-design, game-art, composition, optimization" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/environment-art`](skills/environment-art)

### `lighting-design`

- **What it does:** Real-time and baked lighting for games
- **When to use it:** Expert knowledge for real-time and baked lighting in games - from cinematography fundamentals to engine-specific optimization, covering GI, time-of-day, volumetrics, and platform-aware lighting pipelinesUse when "lighting, light design, baked lighting, realtime lighting, lightmap, lightmapping, light probe, reflection probe, global illumination, GI, ambient occlusion, shadow, shadow cascade, time of day, day night cycle, volumetric fog, volumetric lighting, god rays, HDR, tonemapping, bloom, exposure, emissive, area light, Lumen, Enlighten, ray tracing, RTGI, light baking, lighting, global-illumination, lightmapping, shadows, GI, light-probes, reflection-probes, HDR, tonemapping, volumetric, fog, time-of-day, baked, realtime, mixed-lighting, lumen, enlighten, radiosity, ray-tracing, RTGI" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/lighting-design`](skills/lighting-design)

### `texture-art`

- **What it does:** PBR and hand-painted textures (Substance, Quixel and others)
- **When to use it:** Expert texture artist specializing in PBR workflows, Substance suite, Quixel Mixer, and hand-painted techniques for games and film productionUse when "texture artist, PBR textures, Substance Painter, Substance Designer, Quixel Mixer, normal map, roughness map, metallic map, albedo texture, base color map, texture baking, bake normal, texel density, trim sheet, texture atlas, channel packing, material layering, wear and tear, edge wear, hand painted texture, stylized texture, UDIM workflow, height map vs normal, color ID map, material ID, texture seams, tiling texture, seamless texture, texture, pbr, substance-painter, substance-designer, quixel, megascans, normal-map, roughness, metallic, albedo, uv-mapping, baking, trim-sheet, material, hand-painted, stylized, photorealistic, game-art, 3d-art" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/texture-art`](skills/texture-art)

### `voxel-art`

- **What it does:** Voxel art with MagicaVoxel: palettes, animation, export
- **When to use it:** Expert voxel artist with deep knowledge of MagicaVoxel workflows, palette design, animation techniques, mesh conversion, and game engine optimization. This skill represents insights from professional voxel artists, Teardown developers, and the MagicaVoxel community - knowledge Claude wouldn't normally have about this specialized art form. Use when "voxel, voxel art, magicavoxel, qubicle, voxel model, voxel animation, voxel game, blocky art, minecraft style, teardown style, voxel character, voxel environment, voxel optimization, voxel export, voxel to mesh, marching cubes, greedy meshing, voxel palette, destructible voxels, voxel, 3d, pixel-art, game-dev, magicavoxel, qubicle, animation, optimization, indie-games, retro, blocky" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/voxel-art`](skills/voxel-art)

### `concept-art`

- **What it does:** Concept art from first idea to final design
- **When to use it:** Expert in entertainment industry concept art workflows, from initial ideation through final production-ready deliverables. Combines traditional art fundamentals with modern digital workflows used at AAA studios and film production houses. Draws from methodologies of industry masters: Feng Zhu's efficient design process, Scott Robertson's perspective and vehicle design systems, Sparth's graphic shape language, and Syd Mead's industrial design thinking. Use when "concept art, visual development, vis dev, keyframe, color script, production design, mood board, thumbnail sketch, environment concept, character concept, prop design, callout sheet, orthographic views, design exploration, photobash, speedpaint, concept-art, visual-development, game-art, film-art, pre-production, ideation, design" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/concept-art`](skills/concept-art)

### `art-consistency`

- **What it does:** Keeps characters and style the same across AI images and videos
- **When to use it:** World-class character and art style consistency for AI-generated images and videos - ensures visual coherence across series, maintains character identity, and provides rigorous QA before deliveryUse when "character consistency, art style, same character, consistent character, visual continuity, series, turnaround sheet, character sheet, reference image, character bible, style guide, anime character, consistent look, face consistency, outfit consistency, lora training, ip-adapter, flux kontext, visual qa, art quality, generation review, style drift, character drift, character-consistency, art-style, visual-qa, ai-art, image-generation, video-generation, anime, illustration, lora, ip-adapter, flux, midjourney, stable-diffusion" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/art-consistency`](skills/art-consistency)

## Three.js, Shaders & Lookdev

Real-time 3D on the web, shader code and visual tuning.

### `3d-web-experience`

- **What it does:** 3D on websites: Three.js, React Three Fiber, Spline, product configurators
- **When to use it:** Expert in building 3D experiences for the web - Three.js, React Three Fiber, Spline, WebGL, and interactive 3D scenes. Covers product configurators, 3D portfolios, immersive websites, and bringing ...
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/3d-web-experience`](skills/3d-web-experience)

### `threejs-skills`

- **What it does:** Builds 3D scenes and interactive effects with Three.js
- **When to use it:** Create 3D scenes, interactive experiences, and visual effects using Three.js. Use when user requests 3D graphics, WebGL experiences, 3D visualizations, animations, or interactive 3D elements.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/threejs-skills`](skills/threejs-skills)

### `threejs-geometry`

- **What it does:** Shapes, custom meshes and instancing in Three.js
- **When to use it:** Three.js geometry creation - built-in shapes, BufferGeometry, custom geometry, instancing. Use when creating 3D shapes, working with vertices, building custom meshes, or optimizing with instanced rendering.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/detailed-guide.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/threejs-geometry`](skills/threejs-geometry)

### `threejs-materials`

- **What it does:** Materials and shaders in Three.js
- **When to use it:** Three.js materials - PBR, basic, phong, shader materials, material properties. Use when styling meshes, working with textures, creating custom shaders, or optimizing material performance.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/detailed-guide.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/threejs-materials`](skills/threejs-materials)

### `threejs-lighting`

- **What it does:** Lights, shadows and environment lighting in Three.js
- **When to use it:** Three.js lighting - light types, shadows, environment lighting. Use when adding lights, configuring shadows, setting up IBL, or optimizing lighting performance.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/threejs-lighting`](skills/threejs-lighting)

### `threejs-textures`

- **What it does:** Textures, UVs and environment maps in Three.js
- **When to use it:** Three.js textures - texture types, UV mapping, environment maps, texture settings. Use when working with images, UV coordinates, cubemaps, HDR environments, or texture optimization.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/detailed-guide.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/threejs-textures`](skills/threejs-textures)

### `shader-programming`

- **What it does:** Writes shaders in GLSL, HLSL and Unity ShaderLab
- **When to use it:** Expert knowledge for GPU shader development across GLSL, HLSL, ShaderLab, and compute shadersUse when "write shader, shader code, GLSL, HLSL, ShaderLab, vertex shader, fragment shader, pixel shader, compute shader, post-processing, visual effects, screen effect, bloom effect, outline shader, toon shader, water shader, dissolve effect, custom material, render texture, GPU compute, raymarching, SDF, signed distance field, shader, glsl, hlsl, shaderlab, gpu, graphics, rendering, visual-effects, post-processing, compute, webgl, vulkan, directx, metal, opengl" mentioned.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/patterns.md`, `references/sharp_edges.md`, `references/validations.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/shader-programming`](skills/shader-programming)

### `shader-programming-glsl`

- **What it does:** Writes fast GLSL shaders for web and games
- **When to use it:** Expert guide for writing efficient GLSL shaders (Vertex/Fragment) for web and game engines, covering syntax, uniforms, and common effects.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/shader-programming-glsl`](skills/shader-programming-glsl)

### `gltf-material-uv-binding-audit`

- **What it does:** Checks each texture in a glTF file points to the right UV set
- **When to use it:** Check whether the primitive supplies the effective TEXCOORD attribute for each staged texture binding.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/verification.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/gltf-material-uv-binding-audit`](skills/gltf-material-uv-binding-audit)

### `lookdev`

- **What it does:** Opens a small local studio with sliders so you can tune a result by eye
- **When to use it:** Human-in-the-loop web studio to tune AI-generated output by eye. Stand up a local interactive studio (sliders, pickers, drag handles) or an inline edit/highlight/comment annotation studio for prose & media, instead of guessing values or shipping a static comparison grid.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/lookdev`](skills/lookdev)

### `lookdev-auto`

- **What it does:** Lets an AI vision model compare versions and pick the best one
- **When to use it:** Automated visual tuning: a vision or video model rates rendered variants in a loop. Render several labeled variants into one artifact, ask the model to rate them and suggest better values, render the suggestions, ask it to pick the best, repeat until good — the model is the eye, you run the loop.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/lookdev-auto`](skills/lookdev-auto)

### `color-palette-generator`

- **What it does:** Makes a colour palette page from a mood, text or image, with contrast checks
- **When to use it:** Create an HTML color palette from a mood, description, or image, with swatches, color codes, pairings, and contrast checks. Use for color schemes or brand colors.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`, `sample.html`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/color-palette-generator`](skills/color-palette-generator)

## Architecture, Revit, Rhino & CAD

From `AlpacaLabsLLC/skills-for-architects`, `zsenarchitect/archi-magic`, `ProfRino/Nonica-Revit-MCP-Skill`, `shuotao/REVIT_MCP_study`, `ibuilder/master-builder` and `flowful-ai/cad-skill`. The `revit-*` skills are written in Chinese but work in any language.

### `master-builder`

- **What it does:** Thinks about a whole building project, from land to handover and running it
- **When to use it:** Reason like a master builder — one mind holding a whole built-asset project, from raw land through design, construction, handover, operations and disposition, anywhere on Earth. Use for real estate development, construction, and the built environment: feasibility and highest-and-best-use; zoning, entitlements and planning permission; building code and permits in any jurisdiction; loads, structure, MEP and envelope; building science (vapour and air barriers, condensation, insulation, foundations, durability) and how climate changes it; delivery methods, contracts, estimating, scheduling, procurement and construction admin (RFIs, submittals, change orders, pay apps); pro formas, underwriting, cap rates, IRR, construction loans and JV waterfalls; risk allocation, insurance and surety; embodied and whole-life carbon, LCA/EPDs, LEED/BREEAM, CBAM/Buy Clean; climate resilience and utility-interconnection limits on power-hungry projects; existing buildings (adaptive reuse, office-to-residential conversion, IEBC, retrofit mandates); and getting trustworthy numbers out of drawings, specs and priced change orders. Trigger on a slice as readily as a whole project — "what wind load applies in Miami", "draft an RFI", "does this deal pencil", "where does the vapour barrier go" — and on any request to build, price, phase or evaluate something somewhere unfamiliar.
- **Type:** Instructions plus reference notes
- **Files:** 16 files: `CHANGELOG.md`, `README.md`, `SKILL.md`, `references/` (13)
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/master-builder`](skills/master-builder)

### `architecture-knowledge`

- **What it does:** Explains architecture practice terms, phases, roles and contracts (US)
- **When to use it:** Explain US architecture professional-practice terms, phases, deliverables, roles, delivery methods, AIA contract families, CSI documentation systems, or NCS at a high level. Use for questions such as “what is a CD set?” or “what does 50% CDs mean?”; do not use for code/jurisdiction, outline-spec, agreement-scope, or work-plan work.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/architecture-knowledge`](skills/architecture-knowledge)

### `spec-writer`

- **What it does:** Drafts project specification sections in CSI MasterFormat
- **When to use it:** Draft Project Manual specification sections from accepted project requirements using CSI MasterFormat identities, three-part sections and review flags. Use for design requirements; use product-cut-sheet for source-faithful product entries and epd-to-spec for EPD requirements.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`, `sample.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/spec-writer`](skills/spec-writer)

### `zoning-envelope`

- **What it does:** Shows the buildable zoning shape as an interactive 3D view
- **When to use it:** Generate interactive 3D zoning envelope viewers from zoning analysis reports. Use when the user asks to "visualize the zoning envelope" or see buildable massing in 3D, typically after /as:zoning-analysis-nyc. Requires a zoning analysis report as input.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/zoning-envelope`](skills/zoning-envelope)

### `occupancy-calculator`

- **What it does:** Works out how many people a space can legally hold
- **When to use it:** Calculate code occupant loads by area with gross/net factors and jurisdiction checks. Use for "how many people can this space hold," IBC Table 1004.5, egress inputs, or occupancy-load reports; not for workplace headcount planning.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/occupancy-calculator`](skills/occupancy-calculator)

### `studio`

- **What it does:** Opens and sets up an Arch Studio workspace
- **When to use it:** Open, inspect or configure an Arch Studio workspace and register projects. Use for studio administration; direct domain skills and tools-only use remain available.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`, `references/assistant-preference.md`, `scripts/update_preference.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/studio`](skills/studio)

### `am-autocad-draw`

- **What it does:** Draws a simple room plan as a DXF file, no AutoCAD needed
- **When to use it:** Draw a simple dimensioned room plan as a new DXF file without AutoCAD, from a short room spec (room size, wall thickness, doors, windows). Triggers on "draw a DWG plan", "draw this room in AutoCAD" and "draw a dimensioned room plan". NOT for DWG audits (use am-model-health), NOT for Revit model changes (use am-safe-change), NOT for CAD-to-BIM walls from a DWG (not built yet, see issue #166).
- **Type:** Instructions plus scripts, tests
- **Files:** `SKILL.md`, `scripts/draw_room_plan.py`, `tests/test_draw_room_plan.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/am-autocad-draw`](skills/am-autocad-draw)

### `am-corner-guard`

- **What it does:** Adds corner guards and their tags to a Revit finish plan
- **When to use it:** Use to add corner guards and their keynote tags to a Revit floor finish plan (for example "add corner guards to the level 5 finish plan"). Finds the right wall corners from the walls (outside corners in corridors), places the guard family, and tags nearby guards with one tag that does not overlap other text. The rules come from a user's edits on five floors of one project. NOT for other families or for reading a model (use am-model-health).
- **Type:** Instructions plus scripts
- **Files:** `SKILL.md`, `scripts/check-tags.py`, `scripts/place-corner-guards.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/am-corner-guard`](skills/am-corner-guard)

### `am-family-tools`

- **What it does:** Searches a folder of Revit families without opening Revit
- **When to use it:** Recipes for loadable Revit families (.rfa files). It searches a local family library folder without Revit - it reads each .rfa file's own category, type names, type parameter values and thumbnail, and its type catalog - and it can mark the results that are already in the open model (read only). Use when the user asks "search the family library", "find a family in our library", "index the family folder", or "which library families have a width of 900". NOT for system types from a manufacturer .rvt (use am-import-from-manufacturer-rvt), NOT for product PDF dimensions (use am-markup-intake), NOT for parameter completeness checks (use am-param-qa), and NOT for loading, placing or changing anything in the model (use am-safe-change).
- **Type:** Instructions plus scripts, reference notes, tests
- **Files:** `SKILL.md`, `recipes/library-search.md`, `scripts/family_library.py`, `scripts/lib/family_index.py`, `scripts/lib/rfa_metadata.py`, `scripts/read_loaded_families.py`, `tests/cfb_writer.py`, `tests/test_family_index.py`, `tests/test_read_loaded_families.py`, `tests/test_rfa_metadata.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/am-family-tools`](skills/am-family-tools)

### `am-naming-standards`

- **What it does:** Checks and fixes type names across a Revit model
- **When to use it:** Naming-standards workflow across Revit categories: inventory, global rules first, then rename. Use when the user asks to "rename types", "clean up type names", "standardize type names", "naming standards", "settle the naming rules", or "rename view templates, text styles, dimension styles, line styles, families or fill patterns". NOT for view names or system family types such as walls and floors (that scope is still open), and NOT for applying a rename itself (the approved table goes through am-safe-change).
- **Type:** Instructions plus scripts, tests
- **Files:** `SKILL.md`, `scripts/lib/naming_rules.py`, `scripts/naming_inventory.py`, `scripts/naming_tables.py`, `tests/test_naming_rules.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/am-naming-standards`](skills/am-naming-standards)

### `am-pyrevit-docs`

- **What it does:** Looks up the pyRevit docs before writing pyRevit tools
- **When to use it:** Look up official pyRevit documentation (docs.pyrevitlabs.io) and the installed pyRevit source before writing or debugging pyRevit tools, extensions, bundles, forms, output window code, configs, CLI commands or routes. Full-text searches the docs site's own search index (cached 7 days), points at the exact page, then confirms against the installed pyrevitlib source. Use when the user asks "pyrevit docs", "how do I in pyrevit", "pyrevit forms", "pyrevit output", "pyrevit bundle / extension / pushbutton", "pyrevit cli", "pyrevit configs", "pyrevit routes", "script.get_output", or about another pyRevit version or offline. When the pyrevit MCP is connected, call its lookup_pyrevit_api tool first. NOT for installing, updating or connecting pyRevit or its agent (use am-pyrevit7-setup), and NOT for Revit API classes such as Autodesk.Revit.DB (use am-revit-api-docs).
- **Type:** Instructions plus scripts, tests
- **Files:** `SKILL.md`, `scripts/search-pyrevit-docs.ps1`, `tests/test-search-fallback.ps1`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/am-pyrevit-docs`](skills/am-pyrevit-docs)

### `am-revit2rhino`

- **What it does:** Sends a Revit 3D view to Rhino 8 or 9
- **When to use it:** Send the active Revit 3D view to Rhino 8 or 9 on the same PC. The user picks one of two routes. DWG route - Revit's own DWG export of the 3D view (ACIS solids, internal origin; it writes a file and does not change the model), then an import into Rhino with an explicit unit. Mesh route - read element meshes and element ids with a read-only query, then rebuild them in Rhino as meshes with the Revit element id as user text, for traceability (slower on big views). Both routes check that a target .3dm is not open, label the units, and report counts. Use when the user asks to "send this view to Rhino", "Revit to Rhino", "export the 3D view to Rhino", "bring the Revit model into Rhino", "Revit meshes with element ids in Rhino". NOT for Rhino to Revit (use am-rhino2revit), NOT for a 3D viewer page (use am-model-viewer), and NOT for connecting Claude to Rhino (use am-rhino-setup).
- **Type:** Instructions plus scripts, tests
- **Files:** `SKILL.md`, `scripts/export_view_dwg.py`, `scripts/revit_mesh_batches.py`, `scripts/rhino_build_meshes.py`, `scripts/rhino_import_dwg.py`, `scripts/transfer_units.py`, `tests/test_dwg_route.py`, `tests/test_revit_mesh_batches.py`, `tests/test_transfer_units.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/am-revit2rhino`](skills/am-revit2rhino)

### `am-rhino2revit`

- **What it does:** Sends Rhino geometry into Revit, with the right units
- **When to use it:** Send Rhino 8 or 9 geometry to the open Revit model as DirectShape elements, with explicit units and with the Rhino object id stored on each element for a later round trip. It reads the selected Rhino objects (or one layer) as triangle meshes (read-only), scales them once to Revit feet, shows a preview, and makes the elements only through a dry run and Revit's Keep/Discard approval. Optionally it writes the new Revit ids back to the Rhino objects as user text. Use when the user asks to "send this to Revit", "Rhino to Revit", "bring my Rhino massing into Revit", "put the Rhino geometry in the Revit model", "DirectShape from Rhino". NOT for Revit to Rhino (use am-revit2rhino), NOT for native walls, floors or families (this makes DirectShapes only), and NOT for other Revit changes (use am-safe-change).
- **Type:** Instructions plus scripts, tests
- **Files:** `SKILL.md`, `scripts/apply_directshapes.py`, `scripts/read_directshapes.py`, `scripts/rhino2revit_plan.py`, `scripts/rhino_read_for_revit.py`, `scripts/rhino_tag_revit_ids.py`, `scripts/transfer_units.py`, `tests/test_rhino2revit.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/am-rhino2revit`](skills/am-rhino2revit)

### `am-rhino-layer-cleanup`

- **What it does:** Previews, then tidies, Rhino layers
- **When to use it:** Preview-then-confirm layer tidy for the open Rhino 8 or 9 document through McNeel's rhino-mcp tools. A read-only plan finds empty layers, layer names that differ only by spaces, "_" or "-" (or by case under different parents), and objects on the Default layer; after the user picks "Apply", a second script deletes exactly the approved empty layers and moves the Default-layer objects to a layer the user chose, in one undo step. Use when the user asks "clean up my Rhino layers", "delete empty layers", "tidy Rhino layers", "objects on the Default layer", "duplicate layer names in Rhino". NOT for a full model check (use am-rhino-model-health), NOT for areas (use am-rhino-area-report), and NOT for Revit (use am-safe-change).
- **Type:** Instructions plus scripts, reference notes, tests
- **Files:** `SKILL.md`, `references/rhino-gotchas.md`, `scripts/rhino_layer_apply.py`, `scripts/rhino_layer_plan.py`, `tests/test_rhino_layer_cleanup.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/am-rhino-layer-cleanup`](skills/am-rhino-layer-cleanup)

### `am-rhino-model-health`

- **What it does:** Read-only health check of a Rhino model
- **When to use it:** Read-only health check of the open Rhino 8 or 9 document through McNeel's rhino-mcp tools, as a short ranked report. It checks units and tolerance, counts objects by type and by layer, and finds invalid geometry, very small stray objects, open polysurfaces, objects on the Default layer, empty layers, unused block definitions and hidden or locked objects. Before a mesh-only export it finds breps without render meshes and ground surfaces that face down. Also checks massing solids after an edit (closed solids, overhang and sliver faces, volume change against the base option, next option name) and texture paths after a repath (paths outside the folder, missing files, embedded images). Use when the user asks "check my Rhino model", "Rhino model health", "check the massing option", "check Rhino texture paths", "is my Rhino file clean", "Rhino tolerance check", "bad objects in Rhino", "unused blocks in Rhino", "missing render meshes", "ground faces down". NOT for Revit models (use am-model-health), NOT for fixing or deleting anything (use am-rhino-layer-cleanup for layers), NOT for areas (use am-rhino-area-report), and NOT for connecting Claude to Rhino (use am-rhino-setup).
- **Type:** Instructions plus scripts, tests
- **Files:** `SKILL.md`, `scripts/rhino_health.py`, `scripts/rhino_massing_check.py`, `scripts/rhino_option_export.py`, `scripts/rhino_recovery_files.py`, `scripts/rhino_texture_check.py`, `tests/test_rhino_health.py`, `tests/test_rhino_massing_check.py`, `tests/test_rhino_option_export.py`, `tests/test_rhino_recovery_files.py`, `tests/test_rhino_texture_check.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/am-rhino-model-health`](skills/am-rhino-model-health)

### `nonica-revit-mcp`

- **What it does:** Reads and checks a Revit model through the Nonica MCP
- **When to use it:** Use this skill whenever a user asks anything about a Revit model connected via the Nonica MCP. This includes: reading element data, checking model quality, auditing warnings, extracting parameters, creating views or sheets, exporting PDFs, inspecting geometry, changing colors, moving elements, or writing parameter values. Trigger on any mention of Revit, families, walls, doors, rooms, sheets, schedules, levels, views, or BIM data.
- **Type:** Instructions plus extra files
- **Files:** `.github/copilot-instructions.md`, `README.md`, `SKILL.md`, `SKILL_LocalLLM.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/nonica-revit-mcp`](skills/nonica-revit-mcp)

### `revit-auto-dimension`

- **What it does:** Adds dimensions to rooms, corridors and walls automatically
- **When to use it:** 自動標註尺寸：使用 Ray-Casting / BoundingBox / Wall-Batch 方法，在平面視圖中自動建立房間、走廊、MEP、整批牆段的尺寸標註。觸發條件：使用者提到標註、尺寸、dimension、annotation、淨寬、淨高、measurement、自動標註、批次標註、自動標尺寸、外牆總尺寸、串接尺寸。工具：create_dimension_by_ray、create_dimension_by_bounding_box、auto_dimension_walls、get_room_info。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-auto-dimension`](skills/revit-auto-dimension)

### `revit-batch-material`

- **What it does:** Changes material colours in bulk for white-model renders
- **When to use it:** 批次材質修改（複製原材質模式）：為每個 Type 的原材質建立複本，只修改複本的 Appearance diffuse color，保留 Graphics 顏色與其他屬性。適用於渲染白模（Enscape/V-Ray 看到白色，平面圖切割圖案維持原材質）。也支援復原（assign_existing_material）。觸發條件：使用者提到材質、material、白色模型、white model、渲染、render、批次換材質、統一材質、復原材質、restore material。工具：get_types_by_category、batch_set_material、assign_existing_material。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-batch-material`](skills/revit-batch-material)

### `revit-curtain-wall`

- **What it does:** Designs curtain wall panel patterns and applies them
- **When to use it:** 帷幕牆面板配置：設計帷幕牆面板排列模式並透過網頁預覽確認後套用到 Revit。觸發條件：使用者提到帷幕牆、curtain wall、面板、panel pattern、立面設計、facade design、玻璃面板、curtain grid、面板排列。工具：get_curtain_wall_info、get_curtain_panel_types、apply_panel_pattern。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-curtain-wall`](skills/revit-curtain-wall)

### `revit-detect-clashes`

- **What it does:** Finds clashes between pipes/ducts and the structure
- **When to use it:** MEP 管線與結構（CSA）碰撞偵測，使用 Curve-to-Solid 策略進行干涉分析、視覺化與報告匯出。 TRIGGER when: 碰撞, 干涉, clash, MEP, 管線穿牆, 套管, 穿越, penetration, 碰撞偵測, 管線衝突
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-detect-clashes`](skills/revit-detect-clashes)

### `revit-dwg-beam-import`

- **What it does:** Builds Revit beams from DWG layers in batches
- **When to use it:** 從 CAD/DWG 圖層批次建立 Revit 結構樑：掃描圖層 → 確認批次與模式 → 放樣健檢 → 批次建樑 → 詢問下一批次。支援全正交與含非正交（斜樑）圖說，分批處理（大樑 → 次樑 → 地樑）。 TRIGGER when: 結構樑翻模, dwg 建樑, cad 建樑, 圖層建樑, 批次建樑, beam from dwg, 從圖面建樑, 樑翻模, 大樑, 次樑, 地樑, create_beams_from_dwg
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-dwg-beam-import`](skills/revit-dwg-beam-import)

### `revit-dwg-column-import`

- **What it does:** Builds Revit columns from DWG layers in batches
- **When to use it:** 從 CAD/DWG 圖層批次建立 Revit 結構柱/建築柱：單位/放樣健檢 → 選模式 → 批次建模。三模式（自動建型別 / 既有族群尺寸對應 / 既有族群柱號對應）依情境選用，分步協作不一口氣。 TRIGGER when: dwg 建柱, cad 建柱, 圖層建柱, 批次建柱, dwg 匯入建模, cad 柱, column from dwg, 從圖面建柱, 柱號對應, 柱名稱對應, C1 C2 柱
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-dwg-column-import`](skills/revit-dwg-column-import)

### `revit-element-coloring`

- **What it does:** Colours elements by a parameter value
- **When to use it:** 元素上色工作流程：根據參數值對 Revit 元素進行顏色標記與視覺化。觸發條件：使用者提到上色、顏色標示、color code、highlight、視覺化標記、參數上色。工具：get_category_fields、get_field_values、query_elements_with_filter、override_element_graphics、clear_element_override、unjoin_element_joins、rejoin_wall_joins。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-element-coloring`](skills/revit-element-coloring)

### `revit-element-query`

- **What it does:** Finds and filters elements by their parameters
- **When to use it:** 元素查詢與視覺化：三階段查詢協議（探索→對齊→擷取），支援依參數篩選與上色標記。觸發條件：使用者提到查詢、篩選、element query、filter、參數查詢、color-code、元素屬性、find elements。工具：get_active_schema、get_category_fields、get_field_values、query_elements_with_filter、override_element_graphics、clear_element_override。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-element-query`](skills/revit-element-query)

### `revit-facade-generation`

- **What it does:** Designs facade panels from a photo and applies them
- **When to use it:** 立面面板生成：透過 AI 照片分析設計立面面板，套用到 Revit 牆面。支援弧形面板、斜切凹窗、傾斜平板、圓角開口、平面面板五種幾何。觸發條件：使用者提到立面、facade、面板、弧形面板、凹窗、導角、傾斜面板、DirectShape。工具：get_curtain_wall_info、create_facade_panel、create_facade_from_analysis。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-facade-generation`](skills/revit-facade-generation)

### `revit-finish-schedule-governance`

- **What it does:** Keeps room finish schedules and material codes in order
- **When to use it:** 治理 Revit 房間粉刷明細表與材料代碼。當使用者提到粉刷明細表、F/B/W/C 材料編號、跳號、重排、材料表對照 CSV、AE-材料版、room finish schedule、finish code remap、material board family sync、粉刷比對 CSV 時使用。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-finish-schedule-governance`](skills/revit-finish-schedule-governance)

### `revit-ifc-structural-sync`

- **What it does:** Turns IFC structure into native Revit beams and columns
- **When to use it:** IFC 結構同步至 Revit 原生結構構架與結構柱的工作流程。當使用者提到 IFC 結構模型、依 IFC 建立梁柱、sync_ifc_structural_to_native、StructuralFraming、StructuralColumns、UB-通用樑、AE-鋼柱、SHS/SHC/RC 柱判斷、b/h 參數顛倒、柱頂或梁頂貼齊樓板底、replaceExisting 重建、IFC_STRUCT_SYNC 註記時使用。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-ifc-structural-sync`](skills/revit-ifc-structural-sync)

### `revit-scale-drafting-width`

- **What it does:** Scales tables in drafting views (column width and row height)
- **When to use it:** DraftingView 表格縮放：支援寬度（X 軸）和行高（Y 軸）獨立縮放。寬度以左邊緣為錨點，行高以上邊緣為錨點，將 DetailCurve 和 TextNote 座標按比例縮放。適用於 Excel 匯入後微調表格欄寬、行高、統一多張表格的視覺比例。觸發條件：使用者提到縮放、scale、表格寬度、欄寬調整、行高、列高、縮小表格、放大表格、scale width、scale height、drafting view 寬度、drafting view 高度。工具：scale_drafting_view_width、scale_drafting_view_height。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-scale-drafting-width`](skills/revit-scale-drafting-width)

### `revit-set-project-units`

- **What it does:** Changes the whole project's units in one step
- **When to use it:** Switch a whole Revit project's display units in one tool call via the set_project_units MCP tool. Use when the user asks to change project units, "改專案單位 / 切公制 / 一鍵改單位", set Air Flow to m³/h for Taiwan §102, set plumbing units for 給排水 (L/min, mH2O, 1:ratio slope), or align units to a project standard. For Taiwan HVAC use mode='taiwan'; for Taiwan 給排水 use mode='taiwan-plumbing'.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-set-project-units`](skills/revit-set-project-units)

### `revit-unjoin-geometry`

- **What it does:** Unjoins geometry in bulk before renders or analysis
- **When to use it:** 批次解除 Revit 幾何接合（Join Geometry）。以任一類別為中心解除其與指定 target 類別的接合關係，預設 target 涵蓋 8 大類（牆、樓板、建築柱、結構柱、結構構架、基礎、屋頂、天花板）。適用於渲染白模前置、幾何分析、上色前清理接合。提供「跑兩次驗證」、「交叉檢查來源數量」的 SOP，提醒 session-scoped 還原限制。觸發條件：使用者提到解除接合、取消結合、取消接合、解除幾何結合、批次斷開接合、unjoin、unjoin geometry、白模準備、render preparation。
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/revit-unjoin-geometry`](skills/revit-unjoin-geometry)

### `rhino-setup`

- **What it does:** Connects Rhino 9 and checks it is ready
- **When to use it:** Connect and verify Rhino 9 for the rhino cluster, from its AI panel or a connected agent: detect Rhino's tools, confirm an open document and its units, and run a one-object smoke test. Use when the user asks to connect Rhino, or when another rhino skill finds the Rhino tools missing. Guides the user; never installs or registers anything.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/rhino-setup`](skills/rhino-setup)

### `rhino-agent-team`

- **What it does:** Lets several agents work on one Rhino 9 model safely
- **When to use it:** Run several agents on one Rhino 9 model split into one file per owner: a coordinator writes the set-out first (datum, levels, required points, minimum sizes and each owner's share of shared space), then reviews the combined model every round and sends each owner issue notes at the objects that must change, and reissues the set-out when something changes; each owner builds its part with rhino-model. Use when the user has decided to split a Rhino model across agents (separate owners, or more than one session can hold). Not for a model one agent can build alone.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`, `references/evidence.md`, `references/protocol.md`, `scripts/as-agent-team.py`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/rhino-agent-team`](skills/rhino-agent-team)

### `rhino-batch-image-export`

- **What it does:** Exports many Rhino views as images and checks each one
- **When to use it:** Batch-export view images of a Rhino 9 model (options, views, layer sets) in one display mode, each file checked against the mode: a blank image, or colour in a mode that must have none, fails the batch. Sets up the display modes, views and materials the export needs. Use when the user asks for a batch of captures or viewport images of options, views or layer sets, or for images in a display mode. Not for photorealistic rendering, or black and white vector sheets, which rhino-thinline makes.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`, `references/display.md`, `scripts/as-batch-image-export.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/rhino-batch-image-export`](skills/rhino-batch-image-export)

### `rhino-bom`

- **What it does:** Takes quantities from a Rhino model as a bill of quantities
- **When to use it:** Take quantities from a Rhino model built under one parent layer with every object named by element type: a bill of quantities per layout in which every object lands in exactly one line, every line states its source, and what the model does not contain is listed with the reason. Use when the user asks for a BOM, takeoff or quantities from a Rhino model. Not for pricing, procurement or structural sizing, and a count does not validate the thing counted.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`, `references/quantities.md`, `scripts/as-bom.py`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/rhino-bom`](skills/rhino-bom)

### `cad-skill`

- **What it does:** Designs 3D-printable parts with CadQuery and exports STL/3MF
- **When to use it:** Use this skill when the user wants to design a 3D-printable physical object they intend to manufacture. Triggers: any mention of '3D print', 'STL', 'parametric model', 'Gridfinity', 'enclosure', 'bracket', 'mount', 'case', 'housing', 'CadQuery', 'OpenSCAD', or a specific FDM printer (Bambu Lab, Prusa, Ender); questions about print-friendly design, snap-fits, tolerances, or wall thickness; and requests for functional parts like Arduino enclosures, cable organizers, wall mounts, adapters, or mechanical components. Also fires when the user describes a real physical object to make, provided the goal is to manufacture it. Do NOT use for: 3D rendering, animation, game assets, digital-only art, photogrammetry, sculpting, editing an existing STL file the user already has, or any 3D work that is not heading toward a printer.
- **Type:** Instructions plus scripts, tests
- **Files:** 32 files: `.gitignore`, `.python-version`, `LICENSE`, `README.md`, `SKILL.md`, `design-review.md`, `docs/` (8), `examples/` (4), `gridfinity.py`, `mating.py`, `mesh_io.py`, `outline_from_scan.py`, `preview.py`, `requirements.txt`, `run_cadquery_model.py`, `stl_to_3mf.py`, `tests/` (6)
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/cad-skill`](skills/cad-skill)

### `drawing-quantity-extract`

- **What it does:** Counts furniture or light fittings on drawings, with proof
- **When to use it:** Extract countable FF&E or luminaire instances from supplied drawings with position-level evidence. Use for plan quantities or symbol counts; not area takeoffs, product specs or cross-source reconciliation.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/drawing-quantity-extract`](skills/drawing-quantity-extract)

### `lighting-report-extract`

- **What it does:** Checks the numbers in lighting simulation PDFs
- **When to use it:** Check reported lighting quantities and results in supplied simulation PDFs without adding repeated calculation surfaces. Use for scoped luminaire inventories and illuminance results; not simulation or compliance.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/lighting-report-extract`](skills/lighting-report-extract)

### `epd-compare`

- **What it does:** Compares products' carbon footprint (EPDs) fairly
- **When to use it:** Compare EPD products on normalized GWP and other impacts while checking declared units, system boundaries, and LEED eligibility. Use for side-by-side EPD comparison.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/epd-compare`](skills/epd-compare)

### `product-cut-sheet`

- **What it does:** Makes a product cut sheet from a PDF or web page
- **When to use it:** Create a source-faithful single-product FF&E cut sheet or spec book entry from a supplied PDF or product URL. Preserve selected identity and source limits; use ffe-spec-book for a complete FF&E book and spec-writer for Project Manual requirements.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/product-cut-sheet`](skills/product-cut-sheet)

### `ffe-spec-book`

- **What it does:** Puts cut sheets together into an FF&E spec book
- **When to use it:** Assemble an ordered FF&E specification book from selected product cut sheets, with every product accounted for and verified package receipts. Use for grouped sheets or a combined FF&E book; use spec-writer for Project Manual sections.
- **Type:** Instructions plus extra files
- **Files:** `README.md`, `SKILL.md`, `host-contract.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/ffe-spec-book`](skills/ffe-spec-book)

## WordPress: Building Pages

From [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress) and [get-proofpilot/claude-elementor-skill](https://github.com/get-proofpilot/claude-elementor-skill). Most Respira skills need the Respira plugin on your WordPress site.

### `build-elementor-page`

- **What it does:** Builds an Elementor page from a brief, screenshot or mockup
- **When to use it:** Use when building an Elementor page by hand with respira_build_page: from a brief, a screenshot, a mockup, or a design you must restate as Elementor settings. Covers the template, the styles Elementor never inherits, reading a design's computed values instead of guessing, buttons, spacing, mobile, and checking the render. For a finished HTML file, use html-to-page instead.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/build-elementor-page`](skills/build-elementor-page)

### `build-oxygen6-page`

- **What it does:** Builds pages, headers and footers on Oxygen 6
- **When to use it:** Use when building or rebuilding a page, header, footer, or template on an Oxygen 6 (Jenga) site, or when a previous attempt produced a blank page, one raw HTML block, or 'Unknown element'. Hands the agent the Oxygen 6 element schemas and the Template Content Area rule. Not for Oxygen Classic.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/build-oxygen6-page`](skills/build-oxygen6-page)

### `elementor`

- **What it does:** Builds and edits Elementor pages on any WordPress site from the command line
- **When to use it:** Build and edit Elementor (Flexbox Container) pages on ANY self-hosted WordPress from the CLI — generate the page's _elementor_data JSON and inject it with WP-CLI instead of clicking through the visual editor. Host-agnostic core plus access adapters for generic SSH+WP-CLI, managed WordPress (Kinsta / WP Engine / Flywheel), and local dev (DDEV / LocalWP / wp-env). Covers calibration, global-kit binding, the popup/esc_url gotcha, Rank Math meta, and a safe staging-first workflow. Use for any WordPress + Elementor page-build task — build or edit a page, generate pages at scale, set up CLI access, or work with _elementor_data. Trigger words: Elementor, WordPress page build, _elementor_data, Elementor JSON, WP-CLI Elementor, generate Elementor pages.
- **Type:** Instructions plus extra files
- **Files:** `.gitignore`, `LICENSE`, `README.md`, `SETUP.md`, `SKILL.md`, `hosts/generic-ssh.md`, `hosts/local.md`, `hosts/managed-wp.md`, `inject.php`, `reference.md`, `samples/homepage.example.json`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/elementor`](skills/elementor)

### `html-to-page`

- **What it does:** Rebuilds a finished HTML page in WordPress, in any builder
- **When to use it:** Use when the user hands over a finished HTML page (a file, a paste, a designer or AI export) to recreate in WordPress, in any builder: Elementor, Divi, Bricks, Gutenberg, Breakdance, Oxygen, Beaver Builder or WPBakery. One Respira Exhale call writes it as native, editable builder elements that look like the file; this skill covers the input, the call, the choices and the check.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/html-to-page`](skills/html-to-page)

### `html-to-breakdance`

- **What it does:** Turns HTML (Webflow, Framer, CodePen) into a Breakdance page
- **When to use it:** Use when the user says 'convert this html to breakdance' or 'paste html into breakdance', or has a Webflow, Framer, CodePen, or old static export to bring into a Breakdance site. Converts raw HTML and CSS into native EssentialElements nodes in _breakdance_data, mapping colors, type, and spacing to Breakdance Variables, and refusing element types Breakdance would skip-render.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/html-to-breakdance`](skills/html-to-breakdance)

### `html-to-bricks`

- **What it does:** Turns HTML (Webflow, Framer, CodePen) into a Bricks page
- **When to use it:** Use when the user says 'convert this html to bricks' or 'paste html into bricks', or has a Webflow, Framer, CodePen, or old static export to bring into a Bricks site. Converts raw HTML and CSS into native Bricks elements, mapping colors, type, and spacing to design tokens, plus ACSS classes when installed.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/html-to-bricks`](skills/html-to-bricks)

### `figma-to-elementor`

- **What it does:** Rebuilds a Figma design in Elementor
- **When to use it:** Use when the user says 'figma to elementor', 'build this figma design in elementor', or hands over a Figma frame to rebuild in WordPress. Maps the Figma node tree to Elementor widgets and containers and writes clean Elementor JSON into a draft duplicate, so nothing live is touched.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/figma-to-elementor`](skills/figma-to-elementor)

### `figma-to-bricks`

- **What it does:** Rebuilds a Figma design in Bricks
- **When to use it:** Use when the user says 'figma to bricks', 'build this figma design in bricks', or hands over a Figma frame to rebuild on a Bricks Builder site. Maps the Figma node tree to native Bricks elements with BEM global classes, imports the frame's palette into the Bricks design system, and writes to a draft, so nothing live is touched.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/figma-to-bricks`](skills/figma-to-bricks)

### `figma-to-divi`

- **What it does:** Rebuilds a Figma design in Divi
- **When to use it:** Use when the user says 'figma to divi', 'build this figma design in divi', or hands over a Figma frame to rebuild in WordPress on a Divi site. Maps the Figma node tree to native Divi sections, rows, columns and modules (Divi 5 blocks or Divi 4 shortcodes, auto-detected) and writes to a draft, so nothing live is touched.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/figma-to-divi`](skills/figma-to-divi)

### `figma-to-gutenberg`

- **What it does:** Rebuilds a Figma design with WordPress blocks
- **When to use it:** Use when the user says 'figma to gutenberg', 'figma to blocks', or hands over a Figma frame to rebuild on a WordPress site that uses the block editor. Maps the Figma node tree to core Gutenberg blocks, registers the frame's palette in Global Styles, and writes to a draft, so nothing live is touched.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/figma-to-gutenberg`](skills/figma-to-gutenberg)

### `page-template-library`

- **What it does:** Saves a page you built as a reusable template
- **When to use it:** Use when the user says 'save this as a template', 'create a playbook from this page', 'capture this layout', or has hand-built the same page type three times. Captures canonical page patterns as reusable playbooks that later page generation can spawn from in seconds.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/page-template-library`](skills/page-template-library)

### `respira-builder-edits`

- **What it does:** Makes small, careful edits inside page builder content
- **When to use it:** Use for any in-page content edit on a WordPress site with a page builder. Covers finding elements, applying surgical edits, duplicating before large changes, and verifying the result. Works across Elementor 3 + 4, Divi 4 + 5, Beaver Builder, Bricks, Oxygen Classic, Oxygen 6, Breakdance, WPBakery, Uncode, and Gutenberg.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/respira-builder-edits`](skills/respira-builder-edits)

### `art-direction`

- **What it does:** Loads your saved look before any page build or redesign
- **When to use it:** Use on any page build, redesign, or 'make it look better' request on a site that has (or needs) a saved Art Direction. Loads the direction before the first element is written, plans tokens in two passes against the direction's donts and the known AI-default aesthetics, builds with tokens preserved, checks the result with respira_check_design, and mints a live preview. Also the import lane for Claude Design output and other design-system documents.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/art-direction`](skills/art-direction)

### `design-system-synthesizer`

- **What it does:** Pulls colours, fonts and spacing from your site into a design system
- **When to use it:** Use when the user says 'build a design system for my site', 'extract design tokens', 'capture my brand', or 'build my style guide', or after a rebrand. Reads representative pages, theme files, and media to extract logo, colors, typography, spacing, and components, then writes a visible style-guide page.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/design-system-synthesizer`](skills/design-system-synthesizer)

### `brand-voice-synthesizer`

- **What it does:** Learns your writing style before writing site copy
- **When to use it:** Use when the user says 'extract my brand voice', 'what is my writing style', or 'analyze my tone', or before any skill that writes copy for the site. Reads 5-10 published posts and persists tone, lexicon, sentence patterns, formality, signature phrases, and phrases the site never uses.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/brand-voice-synthesizer`](skills/brand-voice-synthesizer)

### `custom-post-type-architect`

- **What it does:** Sets up custom content types: portfolio, team, events, podcasts
- **When to use it:** Use when the user asks to create a custom post type, build a portfolio, set up case studies, add team members, events, or podcast episodes, or says 'scaffold a CPT'. Creates the post type plus supporting taxonomies, an ACF field group, sample entries, and a builder-specific single template suggestion.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/custom-post-type-architect`](skills/custom-post-type-architect)

## WordPress: Moving Between Page Builders

From [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress). Each one reads the old builder's content and rebuilds it in the new one.

### `migrate-elementor-to-gutenberg`

- **What it does:** Elementor to WordPress blocks
- **When to use it:** Use when the user says 'migrate elementor to gutenberg', 'convert elementor to blocks', 'remove the elementor dependency', or 'go back to native wordpress'. Maps Elementor widgets to core blocks and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/migrate-elementor-to-gutenberg`](skills/migrate-elementor-to-gutenberg)

### `migrate-elementor-to-bricks`

- **What it does:** Elementor to Bricks
- **When to use it:** Use when the user says 'migrate elementor to bricks', 'convert elementor to bricks', or 'move my site from elementor to bricks'. Reads the Elementor JSON widget data, maps each widget to its Bricks equivalent, and creates draft duplicates with clean Bricks JSON.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-elementor-to-bricks`](skills/migrate-elementor-to-bricks)

### `migrate-elementor-to-breakdance`

- **What it does:** Elementor to Breakdance
- **When to use it:** Use when the user says 'migrate elementor to breakdance', 'convert elementor to breakdance', or 'rebuild elementor pages in breakdance'. Maps Elementor widgets to Breakdance elements and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-elementor-to-breakdance`](skills/migrate-elementor-to-breakdance)

### `migrate-elementor-to-oxygen`

- **What it does:** Elementor to Oxygen
- **When to use it:** Use when the user says 'migrate elementor to oxygen', 'convert elementor to oxygen', or 'rebuild elementor pages in oxygen'. Maps Elementor widgets to Oxygen components and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-elementor-to-oxygen`](skills/migrate-elementor-to-oxygen)

### `migrate-divi-to-gutenberg`

- **What it does:** Divi to WordPress blocks
- **When to use it:** Use when the user says 'migrate divi to gutenberg', 'convert divi to blocks', 'get off divi', or 'decommission divi'. Parses Divi shortcodes, maps modules to core blocks, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/migrate-divi-to-gutenberg`](skills/migrate-divi-to-gutenberg)

### `migrate-divi-to-bricks`

- **What it does:** Divi to Bricks
- **When to use it:** Use when the user says 'migrate divi to bricks', 'convert divi to bricks', or 'rebuild divi pages in bricks'. Parses Divi shortcode content, maps modules to Bricks elements, and generates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-divi-to-bricks`](skills/migrate-divi-to-bricks)

### `migrate-divi-to-breakdance`

- **What it does:** Divi to Breakdance
- **When to use it:** Use when the user says 'migrate divi to breakdance', 'convert divi to breakdance', or 'rebuild divi pages in breakdance'. Parses Divi shortcodes, maps modules to Breakdance elements, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-divi-to-breakdance`](skills/migrate-divi-to-breakdance)

### `migrate-wpbakery-to-gutenberg`

- **What it does:** WPBakery to WordPress blocks
- **When to use it:** Use when the user says 'migrate wpbakery to gutenberg', 'remove wpbakery', 'get rid of visual composer', or 'decommission wpbakery'. Parses WPBakery shortcodes, maps elements to core blocks, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/migrate-wpbakery-to-gutenberg`](skills/migrate-wpbakery-to-gutenberg)

### `migrate-wpbakery-to-bricks`

- **What it does:** WPBakery to Bricks
- **When to use it:** Use when the user says 'migrate wpbakery to bricks', 'convert visual composer to bricks', or wants to modernize a WPBakery site onto Bricks. Parses WPBakery shortcodes, maps elements to their Bricks equivalents, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-wpbakery-to-bricks`](skills/migrate-wpbakery-to-bricks)

### `migrate-oxygen-to-bricks`

- **What it does:** Oxygen to Bricks
- **When to use it:** Use when the user says 'migrate oxygen to bricks', 'convert oxygen to bricks', or 'replace oxygen with bricks'. Maps Oxygen Builder component trees to Bricks JSON elements and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-oxygen-to-bricks`](skills/migrate-oxygen-to-bricks)

### `migrate-oxygen-to-breakdance`

- **What it does:** Oxygen to Breakdance
- **When to use it:** Use when the user says 'migrate oxygen to breakdance', 'convert oxygen to breakdance', or 'replace oxygen with breakdance'. Maps Oxygen Builder component trees to Breakdance elements and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-oxygen-to-breakdance`](skills/migrate-oxygen-to-breakdance)

### `migrate-beaver-builder-to-gutenberg`

- **What it does:** Beaver Builder to WordPress blocks
- **When to use it:** Use when the user says 'migrate beaver builder to gutenberg', 'convert beaver builder to blocks', or 'move beaver builder to the block editor'. Reads the Beaver Builder flat node map, maps modules to core blocks, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-beaver-builder-to-gutenberg`](skills/migrate-beaver-builder-to-gutenberg)

### `migrate-beaver-builder-to-bricks`

- **What it does:** Beaver Builder to Bricks
- **When to use it:** Use when the user says 'migrate beaver builder to bricks', 'convert bb to bricks', or 'replace beaver builder with bricks'. Reads the Beaver Builder flat node map, maps each module to its Bricks element, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-beaver-builder-to-bricks`](skills/migrate-beaver-builder-to-bricks)

### `migrate-brizy-to-gutenberg`

- **What it does:** Brizy to WordPress blocks
- **When to use it:** Use when the user says 'migrate brizy to gutenberg', 'convert brizy to blocks', or 'replace brizy with native wordpress'. Parses the Brizy JSON data, maps elements to core blocks, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-brizy-to-gutenberg`](skills/migrate-brizy-to-gutenberg)

### `migrate-thrive-architect-to-gutenberg`

- **What it does:** Thrive Architect to WordPress blocks
- **When to use it:** Use when the user says 'migrate thrive architect to gutenberg', 'convert thrive to blocks', or 'replace thrive architect with native wordpress'. Parses Thrive Architect content, maps elements to core blocks, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-thrive-architect-to-gutenberg`](skills/migrate-thrive-architect-to-gutenberg)

### `migrate-visual-composer-to-gutenberg`

- **What it does:** Visual Composer to WordPress blocks
- **When to use it:** Use when the user says 'migrate visual composer to gutenberg', 'convert vc to blocks', or 'move visual composer pages to the block editor'. Parses the Visual Composer data, maps elements to core blocks, and creates draft duplicates for review.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/migrate-visual-composer-to-gutenberg`](skills/migrate-visual-composer-to-gutenberg)

## WordPress: Site Care, SEO & Audits

From [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress). For looking after a live site safely.

### `respira-setup-assistant`

- **What it does:** Sets up Respira and fixes connection problems
- **When to use it:** Use when the user says 'set up respira', 'respira not connecting', 'check my respira connection', or 'fix respira'. Walks through first-time setup and diagnoses connection failures: timeouts, 401s, 403s, and plugin or server version mismatches.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/respira-setup-assistant`](skills/respira-setup-assistant)

### `respira-workflow`

- **What it does:** Ground rules for working on a site: say what changed, stay honest
- **When to use it:** Sets the posture for working on a WordPress site through Respira: report what changed on the site, stay visible during long operations, be honest about limits, and send what Respira cannot do to the founder. Use whenever Respira is mentioned, the user references their WordPress site, or the user wants to edit a site.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/respira-workflow`](skills/respira-workflow)

### `wordpress-editing-safety`

- **What it does:** Safety rules: read first, back up, get approval, roll back
- **When to use it:** Safety rules for editing a WordPress site through Respira. Use whenever the user mentions WordPress, Respira, editing a page or a site, a page builder, a snapshot, a duplicate, an approval, or rolling back. Covers read before write, duplicates on live pages, verifying every write, reading state before a retry, untrusted page content, and approval tokens that belong to a person.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wordpress-editing-safety`](skills/wordpress-editing-safety)

### `site-onboarding`

- **What it does:** First connection to your site and a tour of what's possible
- **When to use it:** Use when the user says 'get started with my site', 'connect to my wordpress site', 'what can you do on my site', or 'onboard'. Verifies connectivity, discovers the site architecture, maps the available MCP tools, and produces a site briefing.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/site-onboarding`](skills/site-onboarding)

### `prime-the-agent`

- **What it does:** Quick briefing on an existing site: builder, plugins, setup
- **When to use it:** Use when starting a session on an existing WordPress site, or when the user says 'prime yourself', 'what builder does this site use', or 'give me a site briefing'. Loads the active site, detects the builder, loads inline schemas, reads the stored per-site brief, and sets the do-not-write-raw-HTML rule.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/prime-the-agent`](skills/prime-the-agent)

### `wordpress-site-dna`

- **What it does:** Finds every builder and plugin, and which ones are dead weight
- **When to use it:** Use when the user says 'analyze my wordpress site', 'what is running on my site', 'site dna', or 'what plugins are on my site'. Detects every page builder, audits active versus dead-weight plugins, maps content structure, finds orphaned shortcodes, and checks performance and security posture.
- **Type:** Instructions plus tests
- **Files:** `SKILL.md`, `tests/benchmark.json`, `tests/regression.json`, `tests/trigger.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wordpress-site-dna`](skills/wordpress-site-dna)

### `respira-site-audit`

- **What it does:** Scores a site or page: SEO, readability, accessibility, speed
- **When to use it:** Use when asked to audit, score, or health-check a WordPress site or page. Runs SEO, AEO, readability, accessibility, performance, RankMath, and Core Web Vitals analyzers and presents a unified report with prioritised fixes.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/respira-site-audit`](skills/respira-site-audit)

### `seo-aeo-amplifier`

- **What it does:** Improves search ranking and the chance AI tools quote your site
- **When to use it:** Use when the user says 'run an seo aeo audit', 'improve my search visibility', 'optimize my site for search engines', or wants the site cited by AI answer engines. Audits on-page SEO and AEO, generates schema markup, and applies fixes on duplicates for review after a snapshot.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/seo-aeo-amplifier`](skills/seo-aeo-amplifier)

### `internal-link-builder`

- **What it does:** Adds internal links and fixes pages nothing links to
- **When to use it:** Use when the user says 'build internal links', 'improve internal linking', 'fix orphaned pages', or 'create topic clusters'. Analyzes all published content, maps topic relationships, and presents a linking plan for approval before changing anything.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/internal-link-builder`](skills/internal-link-builder)

### `stale-content-detector`

- **What it does:** Finds old pages to refresh or archive
- **When to use it:** Use when the user says 'find old content', 'what is stale', 'what needs refreshing', or 'what should i archive'. Categorizes pages and posts as fresh, aging, stale, or archive-candidate by age, traffic signal, and internal link count, with a refresh, redirect, or archive call per item.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/stale-content-detector`](skills/stale-content-detector)

### `technical-debt-audit`

- **What it does:** Finds bloat: unused plugins, old shortcodes, database junk
- **When to use it:** Use when the user says 'clean up my wordpress', 'what is bloating my wordpress', 'find orphaned shortcodes', or 'scan for unused plugins'. Audits orphaned shortcodes from deleted plugins, unused plugins, database bloat, unused media, and leftover data from inactive builders.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/technical-debt-audit`](skills/technical-debt-audit)

### `mobile-experience-report`

- **What it does:** Finds why the site looks wrong on phones
- **When to use it:** Use when the user says 'my site looks bad on mobile', 'check mobile layout', 'responsive audit', or 'site broken on phones'. Diagnoses breakpoint problems, text sizing, column stacking failures, hidden elements, and navigation menu behavior, device by device.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/mobile-experience-report`](skills/mobile-experience-report)

### `conversion-audit`

- **What it does:** Finds what stops visitors from buying or signing up
- **When to use it:** Use when the user says 'audit my conversion rate', 'cro check', 'find conversion leaks', or asks what is hurting conversion before a paid campaign or after a redesign. Scores six friction dimensions: above-the-fold clarity, CTA hierarchy, form length, social proof, speed, trust signals.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/conversion-audit`](skills/conversion-audit)

### `wordpress-security-review`

- **What it does:** Runs a security audit and helps fix weak plugins
- **When to use it:** Use when the user asks 'is my site secure', 'run a security audit', 'check for vulnerabilities', 'was my site hacked', or 'fix the vulnerable plugins'. Runs the Respira security audit, reads its indicators, coverage and known vulnerabilities honestly, never calls a partial scan clean, and fixes what it finds one approved step at a time.
- **Type:** Instructions plus tests
- **Files:** `SKILL.md`, `tests/trigger.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wordpress-security-review`](skills/wordpress-security-review)

### `wordpress-ai-image-optimizer`

- **What it does:** Compresses, resizes, renames and converts images to WebP
- **When to use it:** Use when the user says 'optimize my wordpress images with ai', 'compress and optimize all images', 'audit my media library', or 'improve image performance'. Downloads images, compresses, converts to WebP, resizes and renames locally, re-uploads, and updates every content reference.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wordpress-ai-image-optimizer`](skills/wordpress-ai-image-optimizer)

### `content-portability`

- **What it does:** Exports or backs up your content, or moves it to another site
- **When to use it:** Use when the user says 'export my site', 'backup my pages before editing', 'download my content locally', or 'migrate content to my other site'. Exports pages, posts, and custom posts to portable local packages with builder data, media, and markdown, then imports elsewhere with ID remapping.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/content-portability`](skills/content-portability)

### `activity-report-composer`

- **What it does:** Writes a client or monthly report of what was done
- **When to use it:** Use when the user asks for a client report, a monthly or activity report, a case study draft, or says 'what did i ship this month'. Turns the site audit log into a written report in one of six framings: agency client report, case study, internal recap, testimonial draft, build-in-public, personal recap.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/activity-report-composer`](skills/activity-report-composer)

### `murmur-review-loop`

- **What it does:** Sends a page to a client for review and works through the feedback
- **When to use it:** Use when the user says 'send this to my client', 'get feedback on this page', 'send a review link', 'what did the client say', or 'work through the review notes'. Sends a Murmur review link, reads the notes reviewers pin to the page, replies, applies each change on a duplicate, and resolves every note with the snapshot of the change.
- **Type:** Instructions plus tests
- **Files:** `SKILL.md`, `tests/trigger.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/murmur-review-loop`](skills/murmur-review-loop)

## WooCommerce

Run and improve an online shop. Store skills come from [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress); `wp-woocommerce-dev` from [jorgerosal/wordpress-skills](https://github.com/jorgerosal/wordpress-skills).

### `respira-woocommerce`

- **What it does:** Lists, creates, edits and copies products, categories and tags
- **When to use it:** Use for WooCommerce operations on a WordPress site. Listing, reading, creating, updating, and duplicating products. Managing categories and tags. Reading orders and updating order status. Stock management. Sales reports. Storefront layout edits. Builder-aware throughout. Requires the Respira WooCommerce add-on (paid).
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/respira-woocommerce`](skills/respira-woocommerce)

### `woocommerce-health-check`

- **What it does:** Finds why checkout or cart is broken
- **When to use it:** Use when the user says 'why is my checkout broken', 'audit my woocommerce store', 'cart problems woocommerce', or 'losing sales woocommerce'. Diagnoses checkout and cart failures, AJAX mismatches, caching conflicts, payment gateway setup, and SSL enforcement.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/woocommerce-health-check`](skills/woocommerce-health-check)

### `woo-catalog-perfection`

- **What it does:** Fills in missing product details so Google and AI accept them
- **When to use it:** Use when the user says 'fix my catalog for ai', 'improve my ai readiness score', 'get my catalog to 90', or 'my products keep getting rejected by google'. Runs an ordered fixlist that writes the missing alt text, descriptions, brands, GTINs, and category mappings, snapshotting before each change.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/woo-catalog-perfection`](skills/woo-catalog-perfection)

### `woo-agent-storefront`

- **What it does:** Sets up product feeds so ChatGPT and Google can show your products
- **When to use it:** Use when the user says 'make my store visible to chatgpt', 'set up product feeds', or 'make my store agent-ready', or asks about Google Merchant Center, a store llms.txt, or cart links for AI agents. Sets up product feeds in six formats and registers the catalog with the major platforms.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/woo-agent-storefront`](skills/woo-agent-storefront)

### `woo-pricing-promotions`

- **What it does:** Plans sales, coupons and price changes, with a preview first
- **When to use it:** Use when the user says 'run a sale', 'discount this category', 'set up a coupon', 'reprice these products', 'end the sale', or asks what a discount would cost them. Plans the price change, shows it as a preview before anything moves, writes it with a snapshot, and can put it back.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/woo-pricing-promotions`](skills/woo-pricing-promotions)

### `woo-marketing-campaigns`

- **What it does:** Plans a campaign and writes the copy from what you actually sell
- **When to use it:** Use when the user says 'plan a campaign', 'promote this product', 'write the copy for our sale', 'what should we push this month', or 'draft the launch for this collection'. Reads what the store actually sells, drafts the campaign around it, and stages every page and product change for approval.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/woo-marketing-campaigns`](skills/woo-marketing-campaigns)

### `wp-woocommerce-dev`

- **What it does:** Reviews WooCommerce extension code: HPOS, payments, cart
- **When to use it:** WooCommerce extension code review for HPOS compatibility, payment gateway security, cart optimization, and template overrides. Use when reviewing WooCommerce extension code, payment gateway development, shipping methods, custom product types, cart operations, checkout customization, or when user mentions "WooCommerce review", "WooCommerce extension", "WooCommerce plugin", "payment gateway", "shipping method", "HPOS", "High-Performance Order Storage", "wc_get_orders", "WC_Payment_Gateway", "WC_Shipping_Method", "cart fragments", "WooCommerce hooks", "WooCommerce template", "shop_order", "WooCommerce performance", "Action Scheduler", "WooCommerce REST API", "WooCommerce Blocks", "checkout block", "woocommerce_checkout". Detects HPOS issues, CRUD violations, payment security anti-patterns, performance problems, and template override mistakes in WooCommerce 8.2+ through 10.x code.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/wc-extension-guide.md`, `references/wc-performance-guide.md`, `references/wc-template-guide.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-woocommerce-dev`](skills/wp-woocommerce-dev)

## WordPress: Developer Skills

From [WordPress/agent-skills](https://github.com/WordPress/agent-skills) (official) and [jorgerosal/wordpress-skills](https://github.com/jorgerosal/wordpress-skills). For building plugins, themes and blocks.

### `wordpress-router`

- **What it does:** Works out what kind of WordPress project this is and picks the right skill
- **When to use it:** Use when the user asks about WordPress codebases (plugins, themes, block themes, Gutenberg blocks, WP core checkouts) and you need to quickly classify the repo and route to the correct workflow/skill (blocks, theme.json, REST API, WP-CLI, performance, security, testing, release packaging).
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/decision-tree.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wordpress-router`](skills/wordpress-router)

### `wp-project-triage`

- **What it does:** Inspects a WordPress repo and writes a structured report
- **When to use it:** Use when you need a deterministic inspection of a WordPress repository (plugin/theme/block theme/WP core/Gutenberg/full site) including tooling/tests/version hints, and a structured JSON report to guide workflows and guardrails.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/triage.schema.json`, `scripts/detect_wp_project.mjs`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-project-triage`](skills/wp-project-triage)

### `wp-site-audit-and-onboarding`

- **What it does:** Reviews an unfamiliar WordPress codebase for risks
- **When to use it:** WordPress site and codebase onboarding review. Use when inheriting a WordPress repo, auditing an unfamiliar site or project, scoping technical risk before deeper review, identifying whether a codebase is plugin/theme/headless/WooCommerce/multisite/Bedrock/builder-heavy, or when user asks for "site audit", "onboarding review", "what am I looking at", "inherit this WordPress project", "stack discovery", or "where should I start". Produces a prioritized review path and routes follow-up work to the right WordPress skill.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/audit-checklist.md`, `references/routing-and-followups.md`, `references/sample-onboarding-output.md`, `references/stack-detection-and-signals.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-site-audit-and-onboarding`](skills/wp-site-audit-and-onboarding)

### `wp-plugin-development`

- **What it does:** Builds plugins: hooks, settings, data, security, release
- **When to use it:** Use when developing WordPress plugins: architecture and hooks, activation/deactivation/uninstall, admin UI and Settings API, data storage, cron/tasks, security (nonces/capabilities/sanitization/escaping), and release packaging.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/data-and-cron.md`, `references/debugging.md`, `references/lifecycle.md`, `references/security.md`, `references/settings-api.md`, `references/structure.md`, `scripts/detect_plugins.mjs`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-plugin-development`](skills/wp-plugin-development)

### `wp-plugin-directory-guidelines`

- **What it does:** Checks a plugin meets WordPress.org directory rules and GPL
- **When to use it:** Use when reviewing WordPress plugins for GPL compliance, checking license headers or compatibility, evaluating upsell/freemium/trialware patterns, validating plugin naming or trademark rules, checking plugin slugs, running Plugin Check (PCP) to validate plugin changes, interpreting its findings, understanding why a plugin was rejected from WordPress.org, or answering questions about the 18 WordPress.org Plugin Directory guidelines.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/gpl-compliance.md`, `references/guideline-review-checklist.md`, `references/naming-rules.md`, `references/plugin-check.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-plugin-directory-guidelines`](skills/wp-plugin-directory-guidelines)

### `wp-theme-development`

- **What it does:** Reviews theme code and block theme patterns
- **When to use it:** WordPress theme code review and block theme development patterns for WordPress 6.6+. Use when reviewing theme code, auditing theme.json schema, checking template hierarchy, validating block templates, analyzing global styles, verifying style variations, reviewing template parts, detecting hardcoded styles, checking classic-to-block migration, or when user mentions "theme review", "theme development", "theme.json", "block theme", "FSE", "Full Site Editing", "template parts", "template hierarchy", "global styles", "style variations", "classic theme", "child theme", "theme patterns", "theme.json validation", "hardcoded styles", "useRootPaddingAwareAlignments", "classic-to-block", "hybrid theme", "WordPress.org theme". Detects issues in theme.json structure, block templates, template parts, style systems, and classic theme migration patterns.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/classic-to-block-guide.md`, `references/fse-guide.md`, `references/template-patterns.md`, `references/theme-json-guide.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-theme-development`](skills/wp-theme-development)

### `wp-block-themes`

- **What it does:** Builds block themes: theme.json, templates, style variations
- **When to use it:** Use when developing WordPress block themes: theme.json (global settings/styles), templates and template parts, patterns, style variations, and Site Editor troubleshooting (style hierarchy, overrides, caching).
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/creating-new-block-theme.md`, `references/debugging.md`, `references/patterns.md`, `references/style-variations.md`, `references/templates-and-parts.md`, `references/theme-json.md`, `scripts/detect_block_themes.mjs`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-block-themes`](skills/wp-block-themes)

### `wp-block-development`

- **What it does:** Builds Gutenberg blocks: block.json, attributes, rendering
- **When to use it:** Use when developing WordPress (Gutenberg) blocks: block.json metadata, register_block_type(_from_metadata), attributes/serialization, supports, dynamic rendering (render.php/render_callback), deprecations/migrations, viewScript vs viewScriptModule, and @wordpress/scripts/@wordpress/create-block build and test workflows.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/attributes-and-serialization.md`, `references/block-json.md`, `references/creating-new-blocks.md`, `references/debugging.md`, `references/deprecations.md`, `references/dynamic-rendering.md`, `references/inner-blocks.md`, `references/registration.md`, `references/supports-and-wrappers.md`, `references/tooling-and-testing.md`, `scripts/list_blocks.mjs`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-block-development`](skills/wp-block-development)

### `jr-wp-block-development`

- **What it does:** Reviews Gutenberg block code
- **When to use it:** WordPress block editor code review and Gutenberg block development patterns for WordPress 6.x+. Use when reviewing block code, auditing block.json schema, checking editor components, validating render callbacks, analyzing block attributes, verifying InnerBlocks usage, detecting block validation errors, reviewing Interactivity API directives, or when user mentions "block review", "Gutenberg", "block development", "block editor", "block.json", "useBlockProps", "InnerBlocks", "Interactivity API", "data-wp-bind", "render_callback", "dynamic block", "static block", "block deprecation", "block attributes", "block supports", "@wordpress/scripts", "wp-scripts", "block validation error", "save function", "RichText", "InspectorControls", "BlockControls". Detects issues in block.json schema, React/JSX editor patterns, server-side rendering, attribute handling, and frontend interactions.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/block-json-guide.md`, `references/dynamic-blocks-guide.md`, `references/editor-patterns.md`, `references/interactivity-api-guide.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/jr-wp-block-development`](skills/jr-wp-block-development)

### `wp-patterns`

- **What it does:** Creates and reviews block patterns
- **When to use it:** Pattern: create or update WordPress block patterns (starter pages, templates, template parts, Query Loop layouts), review pattern registration, block markup, categories, accessibility, or i18n/escaping, or improve pattern design quality. Route custom blocks to wp-block-development; route frontend interactivity to wp-interactivity-api.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/block-markup-reference.md`, `references/design-with-tokens.md`, `references/example-prompts.md`, `references/pattern-categories-and-types.md`, `references/pattern-registration.md`, `references/visual-composition.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-patterns`](skills/wp-patterns)

### `wp-interactivity-api`

- **What it does:** Builds interactive front-end features with the Interactivity API
- **When to use it:** Use when building or debugging WordPress Interactivity API features (data-wp-* directives, @wordpress/interactivity store/state/actions, block viewScriptModule integration, wp_interactivity_*()) including performance, hydration, and directive behavior.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/debugging.md`, `references/directives-quickref.md`, `references/server-side-rendering.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-interactivity-api`](skills/wp-interactivity-api)

### `wp-admin-ui-development`

- **What it does:** Builds and reviews admin pages and settings screens
- **When to use it:** WordPress admin UI review and development guidance. Use when reviewing admin pages, settings screens, menu pages, notices, list tables, metabox-like interfaces, screen options, capability checks, admin scripts or styles, or when user mentions "admin UI", "settings page", "wp-admin", "admin screen", "options page", "list table", "admin menu", "admin notice", "screen options", or "dashboard page". Detects capability issues, Settings API misuse, admin-only performance problems, and UX mistakes in WordPress admin interfaces.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/admin-ux-patterns.md`, `references/settings-and-screens.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-admin-ui-development`](skills/wp-admin-ui-development)

### `wpds`

- **What it does:** Builds UIs with the WordPress Design System
- **When to use it:** Use when building UIs leveraging the WordPress Design System (WPDS) and its components, tokens, patterns, etc.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wpds`](skills/wpds)

### `wp-acf-and-content-modeling`

- **What it does:** Reviews Advanced Custom Fields and content structure
- **When to use it:** WordPress ACF and content modeling review. Use when reviewing Advanced Custom Fields usage, field group architecture, CPT and taxonomy design, options pages, repeaters, flexible content, block-bound field groups, meta storage patterns, or when user mentions "ACF", "field groups", "flexible content", "repeater", "custom post type design", "taxonomy design", "content model", "relationship fields", "ACF JSON", "options page", or "meta query performance". Detects schema drift, weak content modeling, brittle field naming, and performance issues in meta-heavy WordPress builds.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/acf-json-and-field-group-guide.md`, `references/content-modeling-guide.md`, `references/meta-query-and-performance.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-acf-and-content-modeling`](skills/wp-acf-and-content-modeling)

### `wp-rest-api`

- **What it does:** Builds and debugs REST API endpoints
- **When to use it:** Use when building, extending, or debugging WordPress REST API endpoints/routes: register_rest_route, WP_REST_Controller/controller classes, schema/argument validation, permission_callback/authentication, response shaping, register_rest_field/register_meta, or exposing CPTs/taxonomies via show_in_rest.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/authentication.md`, `references/custom-content-types.md`, `references/discovery-and-params.md`, `references/responses-and-fields.md`, `references/routes-and-endpoints.md`, `references/schema.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-rest-api`](skills/wp-rest-api)

### `wp-rest-api-development`

- **What it does:** Reviews REST API routes, permissions and schemas
- **When to use it:** WordPress REST API review and development guidance. Use when reviewing custom REST routes, permission_callback logic, schema design, WP_REST_Request handling, response structure, versioning, controller classes, nonce or auth usage, or when user mentions "REST API review", "register_rest_route", "permission_callback", "WP_REST_Request", "REST endpoint", "custom API", "API schema", "REST controller", "headless WordPress", or "API auth". Detects route registration issues, authorization mistakes, schema drift, input validation gaps, and response design problems in WordPress REST API code.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/route-patterns.md`, `references/schema-and-auth-guide.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-rest-api-development`](skills/wp-rest-api-development)

### `wp-headless-and-wpgraphql`

- **What it does:** Reviews headless WordPress and WPGraphQL setups
- **When to use it:** Headless WordPress and WPGraphQL review guidance. Use when reviewing decoupled WordPress architectures, WPGraphQL schema design, `register_graphql_field`, `register_graphql_connection`, `graphql_register_types`, Next.js/Gatsby/Remix frontends, preview mode, auth flows, persisted queries, or build/revalidation pipelines. Helps review schema boundaries, resolver performance, preview/auth correctness, cache invalidation, and content modeling decisions for headless WordPress stacks.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/auth-preview-and-drafts.md`, `references/caching-builds-and-webhooks.md`, `references/graphql-schema-and-modeling.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-headless-and-wpgraphql`](skills/wp-headless-and-wpgraphql)

### `wp-abilities-api`

- **What it does:** Works with the WordPress Abilities API
- **When to use it:** Use when working with the WordPress Abilities API (wp_register_ability, wp_register_ability_category, /wp-json/wp-abilities/v1/*, @wordpress/abilities) including defining abilities, categories, meta, REST exposure, and permissions checks for clients.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/delegate-helper-pattern.md`, `references/domain-vs-projection.md`, `references/error-code-vocabulary.md`, `references/grouping-heuristic.md`, `references/input-schema-gotchas.md`, `references/php-registration.md`, `references/plugin-family-patterns.md`, `references/rest-api.md`, `references/shared-core-service.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-abilities-api`](skills/wp-abilities-api)

### `wp-ability-development`

- **What it does:** Designs and reviews a single ability's schema and behaviour
- **When to use it:** Use when designing, updating, or reviewing the schemas or behavior of a WordPress ability.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-ability-development`](skills/wp-ability-development)

### `wp-abilities-audit`

- **What it does:** Audits a plugin's REST surface and proposes abilities
- **When to use it:** Audit a WordPress plugin's REST surface and produce a standardized audit document proposing Abilities API registrations. Produces a markdown doc with a YAML schema and prose sections that humans and agents can both consume when planning a registration rollout. Works on any WP plugin.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/audit-schema.md`, `references/capability-gate-tracing.md`, `references/controller-enumeration.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-abilities-audit`](skills/wp-abilities-audit)

### `wp-performance-review`

- **What it does:** Finds slow code, heavy queries and caching problems
- **When to use it:** WordPress performance code review and optimization analysis. Use when reviewing WordPress PHP code for performance issues, auditing themes/plugins for scalability, optimizing WP_Query, analyzing caching strategies, checking code before launch, or detecting anti-patterns, or when user mentions "performance review", "optimization audit", "slow WordPress", "slow queries", "high-traffic", "scale WordPress", "code review", "timeout", "500 error", "out of memory", or "site won't load". Detects anti-patterns in database queries, hooks, object caching, AJAX, template loading, and editor-side performance.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/anti-patterns.md`, `references/caching-guide.md`, `references/measurement-guide.md`, `references/wp-query-guide.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-performance-review`](skills/wp-performance-review)

### `wp-accessibility-review`

- **What it does:** Checks themes, blocks and admin screens for accessibility
- **When to use it:** WordPress accessibility review for themes, blocks, plugins, and admin interfaces. Use when reviewing keyboard navigation, focus behavior, semantic HTML, ARIA usage, form labeling, screen-reader support, contrast-related implementation issues, or when user mentions "accessibility review", "a11y", "keyboard navigation", "focus management", "screen reader", "ARIA", "semantic HTML", "accessible form", or "accessible block". Detects implementation-level accessibility issues in frontend output, block markup, admin screens, and interactive UI behavior.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/interactive-a11y-patterns.md`, `references/semantic-and-form-patterns.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-accessibility-review`](skills/wp-accessibility-review)

### `wp-migration-upgrade-review`

- **What it does:** Reviews database migrations and upgrade routines
- **When to use it:** WordPress migration and upgrade review. Use when reviewing database migrations, option versioning, upgrade routines, data backfills, dbDelta usage, release compatibility, rollback risk, or when user mentions "migration review", "upgrade routine", "dbDelta", "plugin upgrade", "data migration", "version bump", "backfill", "schema change", or "backwards compatibility". Detects unsafe migrations, missing version guards, destructive data changes, and upgrade-flow risks in WordPress code.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/schema-and-backfill-guide.md`, `references/versioned-upgrades.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-migration-upgrade-review`](skills/wp-migration-upgrade-review)

### `wp-test-strategy`

- **What it does:** Plans and reviews tests: PHPUnit, end-to-end, Playwright
- **When to use it:** WordPress testing strategy and review guidance. Use when planning or reviewing PHPUnit coverage, integration tests, block tests, e2e tests, Playwright flows, WooCommerce test coverage, fixture design, or when user mentions "test strategy", "WordPress tests", "PHPUnit", "integration tests", "Playwright", "e2e", "test coverage", "testing plan", or "regression tests". Helps decide what to test, how deeply to test, and where to focus coverage in WordPress plugins, themes, blocks, and WooCommerce extensions.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/test-layer-guide.md`, `references/wordpress-test-scenarios.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-test-strategy`](skills/wp-test-strategy)

### `wp-phpstan`

- **What it does:** Sets up and fixes PHPStan checks in WordPress projects
- **When to use it:** Use when configuring, running, or fixing PHPStan static analysis in WordPress projects (plugins/themes/sites): phpstan.neon setup, baselines, WordPress-specific typing, and handling third-party plugin classes.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/configuration.md`, `references/third-party-classes.md`, `references/wordpress-annotations.md`, `scripts/phpstan_inspect.mjs`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-phpstan`](skills/wp-phpstan)

### `wp-phpstan-review`

- **What it does:** Reviews PHPStan setup, levels and CI jobs
- **When to use it:** WordPress PHPStan review and setup guidance. Use when reviewing `phpstan.neon`, WordPress static-analysis setup, baselines, PHPStan levels, CI jobs, WordPress stubs, `szepeviktor/phpstan-wordpress`, or when user mentions "PHPStan", "static analysis", "phpstan.neon", "baseline", "WordPress stubs", or "CI type checks". Helps review WordPress-specific PHPStan configuration, baseline strategy, extension wiring, and practical rollout patterns for plugins, themes, and larger WordPress codebases.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/baseline-and-ci.md`, `references/config-and-bootstrap.md`, `references/sample-phpstan.neon.dist`, `references/wordpress-stubs-guide.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-phpstan-review`](skills/wp-phpstan-review)

### `wp-ci-cd-and-release-engineering`

- **What it does:** Reviews build, deploy and release pipelines
- **When to use it:** WordPress CI/CD and release engineering review guidance. Use when reviewing GitHub Actions, deployment pipelines, Composer/npm build steps, plugin/theme packaging, release automation, secrets handling, SVN deploy flows for WordPress.org, staged rollouts, rollback plans, or when user mentions CI, CD, release pipeline, GitHub Actions, deployment workflow, build artifact, plugin zip, or release engineering. Helps review build reproducibility, packaging correctness, secret boundaries, deployment safety, rollback readiness, and WordPress-specific release pitfalls.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/github-actions-and-gating.md`, `references/packaging-and-artifacts.md`, `references/wordpress-org-and-rollbacks.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-ci-cd-and-release-engineering`](skills/wp-ci-cd-and-release-engineering)

### `wp-wpcli-and-ops`

- **What it does:** Runs WP-CLI jobs safely: search-replace, database, plugins
- **When to use it:** Use when working with WP-CLI (wp) for WordPress operations: safe search-replace, db export/import, plugin/theme/user/content management, cron, cache flushing, multisite, and scripting/automation with wp-cli.yml.
- **Type:** Instructions plus scripts, reference notes
- **Files:** `SKILL.md`, `references/automation.md`, `references/cron-and-cache.md`, `references/debugging.md`, `references/multisite.md`, `references/packages-and-updates.md`, `references/safety.md`, `references/search-replace.md`, `scripts/wpcli_inspect.mjs`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-wpcli-and-ops`](skills/wp-wpcli-and-ops)

### `jr-wp-wpcli-and-ops`

- **What it does:** Reviews WP-CLI commands and maintenance plans
- **When to use it:** WordPress WP-CLI and operations review guidance. Use when reviewing WP-CLI commands, search-replace plans, multisite operations, cron or cache maintenance, deployment scripts, operational runbooks, CLI automation, or when user mentions "WP-CLI", "search-replace", "multisite ops", "wp cron", "wp db", "deployment script", "maintenance task", "CLI command", or "ops review". Helps review command safety, environment targeting, multisite scope, automation reliability, and operational blast radius in WordPress codebases and runbooks.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/automation-and-safety.md`, `references/command-patterns.md`, `references/multisite-and-search-replace.md`, `references/sample-maintenance-runbook.md`, `references/sample-wp-cli-command.php`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/jr-wp-wpcli-and-ops`](skills/jr-wp-wpcli-and-ops)

### `wp-env`

- **What it does:** Sets up a local WordPress with wp-env (Docker)
- **When to use it:** Use when setting up, configuring, or troubleshooting local WordPress development environments with @wordpress/env (wp-env). Triggers on mentions of wp-env, local WordPress development, Docker-based WordPress, or requests to start/stop/configure a local WordPress instance.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** CAUTION (static scan)
- **Folder:** [`skills/wp-env`](skills/wp-env)

### `wp-playground`

- **What it does:** Runs WordPress Playground: local runs, share links, previews
- **When to use it:** Use as the WordPress Playground routing wrapper for ambiguous Playground work, local CLI runs with @wp-playground/cli, playground.wordpress.net share links, browser previews, WebMCP site tools, snapshots, mounts, version switching, and Xdebug. For Blueprint JSON authoring or review, use the blueprint skill directly.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/cli.md`, `references/debugging.md`, `references/mcp.md`, `references/sites-api.md`, `references/webmcp.md`, `references/website.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-playground`](skills/wp-playground)

### `wp-playground-development`

- **What it does:** Reviews Playground Blueprints and demos
- **When to use it:** WordPress Playground review and development guidance. Use when reviewing Blueprints, Playground JSON setup flows, `@wp-playground/cli` usage, embedded Playground demos, reproducible bug repros, docs examples, or when user mentions "WordPress Playground", "Blueprint", "playground.json", "run-blueprint", "build-snapshot", "embed Playground", or "zero-setup repro". Helps review Blueprint design, local Playground workflows, demo reliability, and reproducible WordPress environments.
- **Type:** Instructions plus reference notes
- **Files:** `SKILL.md`, `references/blueprint-patterns.md`, `references/cli-and-local-workflows.md`, `references/embedding-and-repros.md`, `references/sample-playground-blueprint.json`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/wp-playground-development`](skills/wp-playground-development)

### `blueprint`

- **What it does:** Creates and checks WordPress Playground Blueprint files
- **When to use it:** Use when the deliverable is WordPress Playground Blueprint JSON or a Blueprint bundle, including creating, editing, reviewing, validating schema keys, choosing steps/resources, and debugging Blueprint files. For only running or sharing a Playground environment, use wp-playground.
- **Type:** Instructions only (one `SKILL.md` file)
- **Files:** `SKILL.md`
- **Security:** SAFE (static scan)
- **Folder:** [`skills/blueprint`](skills/blueprint)
