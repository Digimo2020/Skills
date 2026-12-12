<p align="center">
  <img src="docs/banner.svg" alt="Digimo Skills: 255 agent skills in 7 categories, one prompt, security-checked" width="100%">
</p>

# Digimo Skills

255 skills for AI agents, sorted into 7 easy categories: software, design, WordPress, video, 3D, architecture and business. One prompt sets them up, and every skill is security-checked before it is installed.

**Contents:** [Quick Start](#quick-start) · [How to Use](#how-to-use) · [Skills](#skills) · [Commands](#commands) · [Security](#security) · [Rules](#rules)

---

## Quick Start

Copy this prompt into any AI agent that can run terminal commands (Claude Code, Codex, Gemini CLI, Antigravity, Cursor). Use the same prompt to install and to update.

```text
Set up my agent skills from https://github.com/Digimo2020/Skills.

1. Get the repo:
   - If ~/Skills exists, run: git -C ~/Skills pull
   - Otherwise run: git clone https://github.com/Digimo2020/Skills.git ~/Skills
2. Check if setup is needed. If git said "Already up to date" and every folder in
   ~/Skills/skills is already in ~/.claude/skills with the same files, the skills are
   already set up: skip to step 7.
3. Make sure NVIDIA SkillSpector is installed (needs uv):
   - If the skillspector command is missing: uv tool install git+https://github.com/NVIDIA/skillspector.git
   - Otherwise: uv tool upgrade skillspector
4. Run: ~/Skills/scripts/skills.sh update
   This gets the newest version of every skill, security-checks it, and installs
   only the skills that pass into the AI tools on this machine.
5. If any skill is BLOCKED, review it with the skill-inspector skill
   (the new version is in ~/Skills/quarantine/<skill>). Show me your verdict and evidence.
   Only after I agree, run:
   ~/Skills/scripts/skills.sh approve <skill> <APPROVE|CAUTION> "<reason>"
   Never approve a REJECT verdict.
6. If files in ~/Skills changed and I can push to that repo, commit them with the
   message "chore: update upstream skills" and push to origin main. Otherwise skip this.
7. Read ~/Skills/AGENTS.md and follow its rules in this session.
8. Optional extras. Ask me before each one, and let me make the choices:
   - Memory plugin (needed by the 8 memory skills): npx claude-mem install
   - Impeccable design hook: npx impeccable install
9. Give me a short report in plain, simple English:
   - How many skills are set up, and which were added, updated or blocked
   - Anything that failed
   - How to use them: one line per skill group, with one example each
```

**Chat-only apps** (Claude.ai, ChatGPT, Gemini web) can't run commands. Download a skill folder from `skills/` as a zip and upload it as a skill, or paste `AGENTS.md` into your custom instructions.

<p align="center">
  <img src="docs/how-it-works.svg" alt="How it works: get the repo, security check, install, use the skills" width="100%">
</p>

---

## How to Use

You don't need to remember skill names. Ask for what you want in normal words, and the agent picks the right skill. For example: *"Plan this feature"*, *"Fix this bug"*, *"Review my code"*, *"Make this page look better"*.

To call a skill by name, type `/skill-name` in Claude Code (for example `/brainstorming`) or `$skill-name` in Codex.

Restart your AI tool after setup so it loads the new skills.

---

## Skills

<p align="center">
  <img src="docs/skill-groups.svg" alt="7 categories with 255 skills" width="100%">
</p>

**255 skills in 7 categories.** Pick a category, read one line, and just ask for what you want.

| | Category | Skills | What it is for | Try asking |
|---|---|---:|---|---|
| 💻 | [**Software & Coding**](#-software--coding-45) | 45 | Plan, build, test and review apps | *"Plan this feature"* |
| 🎨 | [**Design & UI**](#-design--ui-18) | 18 | Make apps and pages look and feel great | *"Make this page look better"* |
| 🌐 | [**WordPress & WooCommerce**](#-wordpress--woocommerce-90) | 90 | Build, move, fix and grow WordPress sites and shops | *"Move my Elementor site to Bricks"* |
| 🎬 | [**Video & Film**](#-video--film-16) | 16 | Scripts, voice-over, motion graphics and video | *"Write a 60-second video script"* |
| 🧊 | [**3D, Images & Art**](#-3d-images--art-43) | 43 | Blender, 3D models, textures and art | *"Model this chair in Blender"* |
| 🏗️ | [**Architecture & Construction**](#-architecture--construction-40) | 40 | Revit, Rhino, CAD, BIM and building specs | *"Check this Revit model for clashes"* |
| 💼 | [**Business & Writing**](#-business--writing-3) | 3 | Pitches, sales stories and natural writing | *"Help me pitch this to management"* |

---

### 💻 Software & Coding (45)

*Plan, build, test and review apps.*

#### Superpowers (15)

From [obra/superpowers](https://github.com/obra/superpowers). Build software step by step, with tests and checks.

| Skill | What it does |
|---|---|
| `using-superpowers` | Shows the agent how to find and use skills |
| `brainstorming` | Explores ideas before building |
| `writing-plans` | Turns a task into a step-by-step plan |
| `executing-plans` | Follows a plan step by step |
| `subagent-driven-development` | Gives plan steps to helper agents |
| `dispatching-parallel-agents` | Runs separate tasks at the same time |
| `test-driven-development` | Writes the test first, then the code |
| `systematic-debugging` | Finds the real cause of a bug |
| `verification-before-completion` | Proves the work runs before saying it's done |
| `requesting-code-review` | Asks for a review before merging |
| `receiving-code-review` | Checks review feedback before acting on it |
| `using-git-worktrees` | Works in a separate copy of the repo |
| `finishing-a-development-branch` | Merges, opens a PR or cleans up when done |
| `writing-skills` | Creates and tests new skills |
| `diagnosing-superpowers` | Explains why a session went wrong |

#### Spec Kit (10)

From [github/spec-kit](https://github.com/github/spec-kit). Write the spec first, then build from it.

| Skill | What it does |
|---|---|
| `spec-kit` | Runs the whole spec-first workflow |
| `speckit-constitution` | Sets the project's rules |
| `speckit-specify` | Writes the feature spec |
| `speckit-clarify` | Answers open questions in the spec |
| `speckit-plan` | Writes the technical plan |
| `speckit-checklist` | Checks the spec's quality |
| `speckit-tasks` | Splits the plan into tasks |
| `speckit-analyze` | Checks spec, plan and tasks match |
| `speckit-implement` | Builds from the tasks |
| `speckit-converge` | Makes the build match the spec |

#### Code Review (5)

From [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

| Skill | What it does |
|---|---|
| `code-reviewer` | Reviews code changes or a PR |
| `review-duplication` | Finds repeated code |
| `string-reviewer` | Checks text users will see |
| `docs-writer` | Writes and edits docs |
| `pr-creator` | Opens pull requests |

#### Memory (Claude Mem) (8)

From [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem). Remembers your past sessions. Needs the plugin: `npx claude-mem install`.

| Skill | What it does |
|---|---|
| `mem-search` | Searches what you did in past sessions |
| `smart-explore` | Reads code structure without opening whole files |
| `make-plan` | Writes a phased plan with research |
| `do` | Carries out a plan with helper agents |
| `handoff` | Writes notes so a new session can continue |
| `how-it-works` | Explains how the memory works |
| `timeline-report` | Writes the story of a project's history |
| `knowledge-agent` | Builds a searchable knowledge base from memory |

#### Skill Tools (3)

| Skill | What it does |
|---|---|
| `find-skills` | Finds and installs new skills ([vercel-labs/skills](https://github.com/vercel-labs/skills)) |
| `skill-inspector` | Checks a skill is safe before install ([NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)) |
| `task-observer` | Learns from your corrections and improves skills ([rebelytics](https://github.com/rebelytics/one-skill-to-rule-them-all)) |

#### Supabase (2)

From [supabase/agent-skills](https://github.com/supabase/agent-skills).

| Skill | What it does |
|---|---|
| `supabase` | Works with Supabase the current way: database, auth, storage, CLI and MCP, with a security checklist |
| `supabase-postgres-best-practices` | Postgres rules for tables, migrations, row security, indexes and slow queries |

#### Google Maps (2)

From [googlemaps/agent-skills](https://github.com/googlemaps/agent-skills).

| Skill | What it does |
|---|---|
| `google-maps-platform` | Builds with Google Maps: maps, places, routes, 3D and Street View. Explains the free Demo Key |
| `migrating-navsdk-7x-to-8x-android` | Upgrades an Android app from Navigation SDK 7 to 8 |

---

### 🎨 Design & UI (18)

*Make apps and pages look and feel great.*

#### UX Debate (8)

From [hueyexe/frontend-agent-skills](https://github.com/hueyexe/frontend-agent-skills). Looks at a design from several expert angles.

| Skill | What it does |
|---|---|
| `frontend-agent-skills` | Runs the debate and picks the best design |
| `ux-usability-foundations` | Makes the UI easy to use |
| `information-architecture-navigation` | Organises pages and menus |
| `accessibility-inclusive-design` | Makes the UI work for everyone |
| `interaction-patterns-components` | Picks the right UI patterns |
| `forms-inputs-checkout` | Makes forms and checkout simple |
| `ui-visual-composition` | Fixes spacing, layout and hierarchy |
| `ux-writing-content-design` | Writes clear button and screen text |

#### UI/UX Pro Max (4)

From [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).

| Skill | What it does |
|---|---|
| `ui-ux-pro-max` | Picks styles, colours and fonts for a UI |
| `design` | Designs logos, layouts and visuals |
| `design-system` | Builds design tokens and components |
| `brand` | Sets brand voice and look |

#### Taste (2)

From [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill).

| Skill | What it does |
|---|---|
| `taste-skill` | Stops generic, template-looking UI |
| `design-taste-frontend` | Same idea, for frontend code |

#### Agentation (2)

From [benjitaylor/agentation](https://github.com/benjitaylor/agentation).

| Skill | What it does |
|---|---|
| `agentation` | Click any part of your app to give feedback |
| `agentation-self-driving` | Reviews a UI in a browser on its own |

#### Impeccable (1)

From [pbakaus/impeccable](https://github.com/pbakaus/impeccable).

| Skill | What it does |
|---|---|
| `impeccable` | Designs, audits and polishes a frontend. Try `/impeccable audit` |

#### Scroll World (1)

From [oso95/scroll-world](https://github.com/oso95/scroll-world).

| Skill | What it does |
|---|---|
| `scroll-world` | Builds a homepage where scrolling flies a camera through scenes. Uses paid AI video (Monid, Higgsfield) |

---

### 🌐 WordPress & WooCommerce (90)

*Build, move, fix and grow WordPress sites and shops.*

From [WordPress/agent-skills](https://github.com/WordPress/agent-skills), `jorgerosal` and [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress).

| Group | Skills | What they do |
|---|---|---|
| **WordPress development** | 34 | Official WordPress skills: blocks, themes, plugins, REST API, WP-CLI, tests and performance |
| **Page builders & migration** | 29 | Build pages and move sites between Elementor, Divi, Bricks, Breakdance, Oxygen, Gutenberg and more |
| **Site care, SEO & content** | 20 | Audits, security, speed, SEO, brand voice, client reports and safe editing |
| **WooCommerce** | 7 | Shop health, products, pricing, promotions and marketing |

<details><summary><b>WordPress development</b>: all 34 skills</summary>

`blueprint`, `custom-post-type-architect`, `jr-wp-block-development`, `jr-wp-wpcli-and-ops`, `wordpress-router`, `wp-abilities-api`, `wp-abilities-audit`, `wp-ability-development`, `wp-accessibility-review`, `wp-acf-and-content-modeling`, `wp-admin-ui-development`, `wp-block-development`, `wp-block-themes`, `wp-ci-cd-and-release-engineering`, `wp-env`, `wp-headless-and-wpgraphql`, `wp-interactivity-api`, `wp-migration-upgrade-review`, `wp-patterns`, `wp-performance-review`, `wp-phpstan`, `wp-phpstan-review`, `wp-playground`, `wp-playground-development`, `wp-plugin-development`, `wp-plugin-directory-guidelines`, `wp-project-triage`, `wp-rest-api`, `wp-rest-api-development`, `wp-site-audit-and-onboarding`, `wp-test-strategy`, `wp-theme-development`, `wp-wpcli-and-ops`, `wpds`

</details>

<details><summary><b>Page builders & migration</b>: all 29 skills</summary>

`build-elementor-page`, `build-oxygen6-page`, `content-portability`, `elementor`, `figma-to-bricks`, `figma-to-divi`, `figma-to-elementor`, `figma-to-gutenberg`, `html-to-breakdance`, `html-to-bricks`, `html-to-page`, `migrate-beaver-builder-to-bricks`, `migrate-beaver-builder-to-gutenberg`, `migrate-brizy-to-gutenberg`, `migrate-divi-to-breakdance`, `migrate-divi-to-bricks`, `migrate-divi-to-gutenberg`, `migrate-elementor-to-breakdance`, `migrate-elementor-to-bricks`, `migrate-elementor-to-gutenberg`, `migrate-elementor-to-oxygen`, `migrate-oxygen-to-breakdance`, `migrate-oxygen-to-bricks`, `migrate-thrive-architect-to-gutenberg`, `migrate-visual-composer-to-gutenberg`, `migrate-wpbakery-to-bricks`, `migrate-wpbakery-to-gutenberg`, `page-template-library`, `respira-builder-edits`

</details>

<details><summary><b>Site care, SEO & content</b>: all 20 skills</summary>

`activity-report-composer`, `art-direction`, `brand-voice-synthesizer`, `conversion-audit`, `design-system-synthesizer`, `internal-link-builder`, `mobile-experience-report`, `murmur-review-loop`, `prime-the-agent`, `respira-setup-assistant`, `respira-site-audit`, `respira-workflow`, `seo-aeo-amplifier`, `site-onboarding`, `stale-content-detector`, `technical-debt-audit`, `wordpress-ai-image-optimizer`, `wordpress-editing-safety`, `wordpress-security-review`, `wordpress-site-dna`

</details>

<details><summary><b>WooCommerce</b>: all 7 skills</summary>

`respira-woocommerce`, `woo-agent-storefront`, `woo-catalog-perfection`, `woo-marketing-campaigns`, `woo-pricing-promotions`, `woocommerce-health-check`, `wp-woocommerce-dev`

</details>

---

### 🎬 Video & Film (16)

*Scripts, voice-over, motion graphics and video.*

#### Video & Motion Graphics: Remotion (11)

From [remotion-dev/skills](https://github.com/remotion-dev/skills). Remotion is free for individuals and companies of up to 3 people; larger companies need a Remotion Company License.

| Skill | What it does |
|---|---|
| `remotion-create`, `remotion-studio`, `remotion-render`, `remotion-upgrade` | Start a Remotion video project, preview it, render it, and keep it up to date |
| `remotion-captions`, `remotion-elements`, `remotion-multimedia`, `remotion-interactivity` | Captions, ready-made animated elements, audio and video, and interactive videos |
| `remotion-saas`, `remotion-docs`, `remotion-license` | Product and SaaS videos, Remotion docs lookup, and licence answers |

`remotion-best-practices`, `remotion-maps` and `remotion-markup` are tracked in `skills-sources.txt` but were blocked by the security scan. They wait in `quarantine/` until they are reviewed with `skill-inspector`.

#### Film, Script & Voice-over (5)

| Skill | What it does |
|---|---|
| `director` | Thinks like a film director: locks the idea and script first, then plans shots, camera, light and sound ([hoodini/ai-agents-skills](https://github.com/hoodini/ai-agents-skills)) |
| `scriptwriting` | Writes video scripts and storyboards: hook, problem, solution, proof, one clear ask ([gtmagents/gtm-agents](https://github.com/gtmagents/gtm-agents)) |
| `explainer-video-guide` | Plans explainer videos: script formulas, pacing, scenes, voice-over and music ([inference-sh/skills](https://github.com/inference-sh/skills)) |
| `voiceover-direction` | Directs a voice-over: tone, pace, emotion and emphasis ([guia-matthieu/clawfu-skills](https://github.com/guia-matthieu/clawfu-skills)) |
| `media-svd` | Makes AI video clips with free, open-source models. Needs a strong graphics card ([damionrashford/media-os](https://github.com/damionrashford/media-os)) |

---

### 🧊 3D, Images & Art (43)

*Blender, 3D models, textures and art.*

<details><summary><b>3D Modeling, Blender & Quad Topology</b>: see all 43 skills</summary>

From `EL4CTEO/blender-skills`, `MushroomFleet/BlenderRetopology-Skill`, `RobLe3/cc-blender-skill`, `omer-metin`, and Three.js/WebGL libraries.

| Skill | What it does |
|---|---|
| `blender-core`, `blender-archviz`, `blender-hardsurface-modeling` | Core Blender 5.x API, archviz scenes, and subdiv/bevel modeling rules |
| `blender-retopology`, `blender-retopology-uv`, `quad-retopology`, `wireframe-to-3d` | Clean 100% quad edge-flow retopology and UV unwrapping |
| `blender-pbr-materials`, `blender-texturing`, `blender-texture-baking`, `texture-art` | Organic PBR shaders, EEVEE/Cycles textures, and normal/AO baking |
| `blender-lighting-lookdev`, `blender-rendering`, `blender-time-of-day`, `blender-asset-qa` | Physical studio/sun lighting, lookdev, rendering, and mesh QA |
| `blender-clothing`, `blender-environment-kits`, `blender-export-pipelines`, `blender-geometry-nodes`, `blender-pipeline-automation`, `blender-scene-setup`, `blender-workflow-recipes` | Specialized Blender modeling, instancing, export, and automation recipes |
| `3d-modeling`, `3d-games`, `3d-web-experience`, `game-art`, `environment-art`, `lighting-design`, `voxel-art`, `concept-art`, `art-consistency` | Production 3D modeling, environment art, lighting, and visual consistency |
| `threejs-skills`, `threejs-geometry`, `threejs-materials`, `threejs-lighting`, `threejs-textures`, `shader-programming`, `shader-programming-glsl`, `gltf-material-uv-binding-audit`, `lookdev`, `lookdev-auto`, `color-palette-generator` | Real-time Three.js, GLSL shaders, interactive lookdev studios, and glTF checks |
| `sculta` | Builds, checks and exports watertight 3D models in milliseconds |

</details>

---

### 🏗️ Architecture & Construction (40)

*Revit, Rhino, CAD, BIM and building specs.*

<details><summary><b>Architecture, Revit, Rhino & CAD</b>: see all 40 skills</summary>

From `AlpacaLabsLLC/skills-for-architects`, `zsenarchitect/archi-magic`, `ProfRino/Nonica-Revit-MCP-Skill`, `shuotao/REVIT_MCP_study`, `ibuilder/master-builder`, and `flowful-ai/cad-skill`.

| Skill | What it does |
|---|---|
| `master-builder`, `architecture-knowledge`, `spec-writer`, `zoning-envelope` | Full-lifecycle building design, architectural practice, specs, and zoning |
| `am-autocad-draw`, `am-corner-guard`, `am-family-tools`, `am-naming-standards`, `am-pyrevit-docs`, `am-revit2rhino`, `am-rhino2revit`, `am-rhino-layer-cleanup`, `am-rhino-model-health` | Safe Revit/Rhino/CAD interoperability, audits, and drawing standards |
| `nonica-revit-mcp`, `revit-auto-dimension`, `revit-batch-material`, `revit-curtain-wall`, `revit-detect-clashes`, `revit-dwg-beam-import`, `revit-dwg-column-import`, `revit-element-coloring`, `revit-element-query`, `revit-facade-generation`, `revit-finish-schedule-governance`, `revit-ifc-structural-sync`, `revit-scale-drafting-width`, `revit-set-project-units`, `revit-unjoin-geometry` | Revit MCP BIM modeling, DWG/IFC structural sync, clashes, and finishes |
| `rhino-agent-team`, `rhino-batch-image-export`, `rhino-bom`, `rhino-setup` | Rhino 9 multi-agent modeling, BOM takeoffs, and image exports |
| `cad-skill`, `drawing-quantity-extract`, `epd-compare`, `ffe-spec-book`, `lighting-report-extract`, `occupancy-calculator`, `product-cut-sheet`, `studio` | Parametric 3D printing/CAD, quantity takeoffs, FF&E spec books, and compliance |

</details>

---

### 💼 Business & Writing (3)

*Pitches, sales stories and natural writing.*

#### Pitch & Business Development (2)

| Skill | What it does |
|---|---|
| `sales-narrative` | Builds a pitch story in 8 steps, based on April Dunford's *Sales Pitch* ([guia-matthieu/clawfu-skills](https://github.com/guia-matthieu/clawfu-skills)) |
| `pitch-pro` | Coaches pitches: elevator pitch, objections and follow-ups ([dvcrn/openclaw-skills-marketplace](https://github.com/dvcrn/openclaw-skills-marketplace)) |

#### Writing (1)

| Skill | What it does |
|---|---|
| `human-writing-standard` | Makes writing sound natural and human |

---

## Commands

| Command | What it does |
|---|---|
| `./scripts/skills.sh update` | Get the newest skills, check them, install them |
| `./scripts/skills.sh sync` | Get the newest skills into the repo only |
| `./scripts/skills.sh install` | Check and install skills on this machine |
| `./scripts/skills.sh scan` | Check every skill, change nothing |
| `./scripts/skills.sh approve <skill> <APPROVE\|CAUTION> "<reason>"` | Allow a blocked skill after review |
| `./scripts/skills.sh remove <skill>` | Delete a skill everywhere |

**Add a skill:** add a line to [`skills-sources.txt`](skills-sources.txt) (`owner/repo  path/to/skill`), then run `sync`. For your own skill, put its folder in `skills/` and run `install`.

Skills are installed into `~/.claude/skills` (Claude Code), `~/.agents/skills` (Codex), `~/.gemini/skills` (Gemini CLI) and `~/.gemini/antigravity/skills` (Antigravity).

---

## Security

Every skill is scanned with [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) before it is installed. Scans run on your machine (`--no-llm`).

- **SAFE** or **CAUTION**: installed.
- **DO_NOT_INSTALL**: blocked. A new skill waits in `quarantine/`; an updated skill keeps its old version.
- A blocked skill is reviewed with `skill-inspector`, and you decide whether to approve it.
- Each result is saved with the skill's content hash in [`skills-verified.txt`](skills-verified.txt). If a skill changes, it is checked again.

---

## Rules

[`AGENTS.md`](AGENTS.md) holds the rules every agent follows here: plan before coding, test first, check the work before calling it done, and the UI/UX standards.

| Path | What's there |
|---|---|
| `skills/` | Every skill, one folder each |
| `.agents/skills/` | Copy of `skills/` for tools that read `.agents/skills` |
| `skills-sources.txt` | Where each tracked skill comes from |
| `skills-verified.txt` | Security result for each skill |
| `scripts/skills.sh` | The setup script |
| `docs/` | Images for this page |
| `AGENTS.md` | Rules for all agents |
