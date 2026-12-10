<p align="center">
  <img src="docs/banner.svg" alt="Digimo Skills: 171 agent skills, one prompt, security-checked" width="100%">
</p>

# Digimo Skills

171 skills for AI coding agents. They help with planning, coding, design, 3D modeling (Blender, pure-quad retopology, PBR, Three.js), architecture (Revit, Rhino, CAD), interactive archviz (Unreal, web, Google Maps), code review, memory and writing. One prompt sets them up, and every skill is security-checked before it is installed.

**Contents:** [Quick Start](#quick-start) · [How to Use](#how-to-use) · [Skills](#skills) · [Interactive Archviz](#interactive-archviz-unreal-web-interiors--maps-26) · [Commands](#commands) · [Security](#security) · [Rules](#rules)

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
  <img src="docs/skill-groups.svg" alt="13 skill groups with 62 skills" width="100%">
</p>

### Superpowers (15)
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

### Spec Kit (10)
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

### UX Debate (8)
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

### Memory: Claude Mem (8)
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

### Code Review (5)
From [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

| Skill | What it does |
|---|---|
| `code-reviewer` | Reviews code changes or a PR |
| `review-duplication` | Finds repeated code |
| `string-reviewer` | Checks text users will see |
| `docs-writer` | Writes and edits docs |
| `pr-creator` | Opens pull requests |

### UI/UX Pro Max (4)
From [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).

| Skill | What it does |
|---|---|
| `ui-ux-pro-max` | Picks styles, colours and fonts for a UI |
| `design` | Designs logos, layouts and visuals |
| `design-system` | Builds design tokens and components |
| `brand` | Sets brand voice and look |

### Skill Tools (3)

| Skill | What it does |
|---|---|
| `find-skills` | Finds and installs new skills ([vercel-labs/skills](https://github.com/vercel-labs/skills)) |
| `skill-inspector` | Checks a skill is safe before install ([NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)) |
| `task-observer` | Learns from your corrections and improves skills ([rebelytics](https://github.com/rebelytics/one-skill-to-rule-them-all)) |

### Taste (2)
From [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill).

| Skill | What it does |
|---|---|
| `taste-skill` | Stops generic, template-looking UI |
| `design-taste-frontend` | Same idea, for frontend code |

### Agentation (2)
From [benjitaylor/agentation](https://github.com/benjitaylor/agentation).

| Skill | What it does |
|---|---|
| `agentation` | Click any part of your app to give feedback |
| `agentation-self-driving` | Reviews a UI in a browser on its own |

### Impeccable (1)
From [pbakaus/impeccable](https://github.com/pbakaus/impeccable).

| Skill | What it does |
|---|---|
| `impeccable` | Designs, audits and polishes a frontend. Try `/impeccable audit` |

### Writing (1)

| Skill | What it does |
|---|---|
| `human-writing-standard` | Makes writing sound natural and human |

### Scroll World (1)
From [oso95/scroll-world](https://github.com/oso95/scroll-world).

| Skill | What it does |
|---|---|
| `scroll-world` | Builds a homepage where scrolling flies a camera through scenes. Uses paid AI video (Monid, Higgsfield) |

### Supabase (2)
From [supabase/agent-skills](https://github.com/supabase/agent-skills).

| Skill | What it does |
|---|---|
| `supabase` | Works with Supabase the current way: database, auth, storage, CLI and MCP, with a security checklist |
| `supabase-postgres-best-practices` | Postgres rules for tables, migrations, row security, indexes and slow queries |

### 3D Modeling, Blender & Quad Topology (29)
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

### Architecture, Revit, Rhino & CAD (29)
From `AlpacaLabsLLC/skills-for-architects`, `zsenarchitect/archi-magic`, `ProfRino/Nonica-Revit-MCP-Skill`, `shuotao/REVIT_MCP_study`, `ibuilder/master-builder`, and `flowful-ai/cad-skill`.

| Skill | What it does |
|---|---|
| `master-builder`, `architecture-knowledge`, `spec-writer`, `zoning-envelope` | Full-lifecycle building design, architectural practice, specs, and zoning |
| `am-autocad-draw`, `am-corner-guard`, `am-family-tools`, `am-naming-standards`, `am-pyrevit-docs`, `am-revit2rhino`, `am-rhino2revit`, `am-rhino-layer-cleanup`, `am-rhino-model-health` | Safe Revit/Rhino/CAD interoperability, audits, and drawing standards |
| `nonica-revit-mcp`, `revit-auto-dimension`, `revit-batch-material`, `revit-curtain-wall`, `revit-detect-clashes`, `revit-dwg-beam-import`, `revit-dwg-column-import`, `revit-element-coloring`, `revit-element-query`, `revit-facade-generation`, `revit-finish-schedule-governance`, `revit-ifc-structural-sync`, `revit-scale-drafting-width`, `revit-set-project-units`, `revit-unjoin-geometry` | Revit MCP BIM modeling, DWG/IFC structural sync, clashes, and finishes |
| `rhino-agent-team`, `rhino-batch-image-export`, `rhino-bom`, `rhino-setup` | Rhino 9 multi-agent modeling, BOM takeoffs, and image exports |
| `cad-skill`, `drawing-quantity-extract`, `epd-compare`, `ffe-spec-book`, `lighting-report-extract`, `occupancy-calculator`, `product-cut-sheet`, `studio` | Parametric 3D printing/CAD, quantity takeoffs, FF&E spec books, and compliance |

### Interactive Archviz: Unreal, Web, Interiors & Maps (26)
Added 10 Dec 2026 for interactive real-estate and archviz apps (UE5 sales apps, browser unit selectors, walkthroughs). Each copied skill keeps its licence file (`LICENSE`, plus `NOTICE` for Apache) inside its folder.

**Fahim's own skills** (written in Claude, no third-party licence):

| Skill | What it does |
|---|---|
| `ue5-interactive-archviz-app` | Builds the interactive layer of a UE5 sales app: node tree, POI slots, unit data, dollhouse floors, unit selector, touch UI, cameras, packaging, Pixel Streaming |
| `web-3d-interactive-archviz` | The same kind of unit selector in the browser with three.js or React Three Fiber, without Unreal or Pixel Streaming |
| `interior-design-archviz` | Design judgement for any 3D interior: layout, furniture scale and clearances, light levels and colour temperature, materials, render composition |
| `unreal-archviz-skill-map` | Picks which installed Unreal skills to load for a task, so overlapping ones don't compete |
| `plot-map-to-3d-cad` | Turns a Google Maps location or plot coordinates into site notes and CAD/3D specs. This copy includes the new "Google Maps Platform data for site work" section |

**Copied from licensed GitHub repos:**

| Skill | What it does | Source | Licence |
|---|---|---|---|
| `threejs-animation`, `threejs-asset-pipeline`, `threejs-fundamentals`, `threejs-interaction`, `threejs-loaders`, `threejs-performance`, `threejs-postprocessing`, `threejs-react-three-fiber`, `threejs-shaders` | Current three.js r186 / R3F 9 API: scenes, loaders, interaction, post-processing, shaders, performance | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) | MIT |
| `unreal-5-9` | Field lessons for driving UE 5.9 over Unreal MCP: editor Python, captures, packaging, web builds. Scripts talk only to the local editor (127.0.0.1:8000); `ue_relaunch.sh` is macOS-only and deletes the project's `Saved/Autosaves` and `Binaries/Mac` | [chongdashu/unreal-5.9-skill](https://github.com/chongdashu/unreal-5.9-skill) | MIT |
| `ue5-mcp` | Engine gotchas and crash patterns for UE 5.7 / 5.8 over any MCP server. Use `unreal-5-9` instead on 5.9 | [ibrews/ue5-mcp](https://github.com/ibrews/ue5-mcp) | MIT |
| `unreal-blueprints`, `unreal-cpp-gameplay`, `unreal-enhanced-input`, `unreal-behavior-trees`, `unreal-niagara`, `unreal-packaging` | Beginner-level Unreal overviews (UE 5.8) | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) | Apache 2.0 |
| `interior-design-expert`, `fancy-yard-landscaper`, `photo-composition-critic` | Interior design theory, garden and privacy planting, and photo/render composition critique | [curiositech/some_claude_skills](https://github.com/curiositech/some_claude_skills) | MIT |
| `google-maps-platform` | Google's official router to current Maps docs: Maps JS, 3D maps, Places, Geocoding, Elevation, Routes, Map Tiles, Solar. Fetches its index from gstatic.com and adds Google's usage tags to generated code | [googlemaps/agent-skills](https://github.com/googlemaps/agent-skills) | Apache 2.0 |

The repo already had `threejs-geometry`, `threejs-lighting`, `threejs-materials`, `threejs-textures` and `threejs-skills` from another source, so CloudAI-X's versions of those four were not added (same folder names would clash). Get them from the CloudAI-X repo if you prefer its r186 versions.

**Epic's official Unreal plugin** isn't a folder here. Install it inside Claude Code:

```text
/plugin install unreal-engine-skills-for-claude-code@claude-plugins-official
```

**Install from source (no licence, so not copied here).** These repos have no licence file, which means they aren't cleared for redistribution. Clone them yourself for personal use.

| Repo | What it is | Install |
|---|---|---|
| [kevinpbuckley/unreal-engine-skills](https://github.com/kevinpbuckley/unreal-engine-skills) | 83 UE 5.9 skills (`ue-*`): Lumen, Nanite, World Partition, landscape, materials, Sequencer, UMG, editor Python, packaging, plus Ultra Dynamic Sky and Weather. The best Unreal set for archviz | See below |
| [mrSutivu/Unreal-Engine-5-C-Expert-Skills](https://github.com/mrSutivu/Unreal-Engine-5-C-Expert-Skills) | 124 single files on multiplayer, GAS and low-level C++. Not skill folders, little archviz value | `git clone --depth 1 https://github.com/mrSutivu/Unreal-Engine-5-C-Expert-Skills.git ~/src/ue5-cpp-expert` and point Claude at it when needed |
| [rastian/design-thinking-skills](https://github.com/rastian/design-thinking-skills) | UX/product design-thinking workshop method, not 3D | `git clone https://github.com/rastian/design-thinking-skills.git ~/.claude/skills/design-thinking` |

Kevin Buckley's skills, Mac:

```bash
git clone --depth 1 https://github.com/kevinpbuckley/unreal-engine-skills.git ~/src/unreal-engine-skills
mkdir -p ~/.claude/skills
cp -R ~/src/unreal-engine-skills/skills/*/ue-* ~/.claude/skills/
```

Windows (PowerShell):

```powershell
git clone --depth 1 https://github.com/kevinpbuckley/unreal-engine-skills.git "$env:USERPROFILE\src\unreal-engine-skills"
Get-ChildItem "$env:USERPROFILE\src\unreal-engine-skills\skills\*\ue-*" -Directory | Copy-Item -Recurse -Destination "$env:USERPROFILE\.claude\skills"
```

**Not recommended:**

- [gmapsscraper/google-maps-agent-skills](https://github.com/gmapsscraper/google-maps-agent-skills): lead-list and email-harvesting skills tied to a paid scraping service. Scraping Google Maps breaks Google's terms, and cold-email harvesting raises GDPR issues.
- [Mahanaicoach/google-maps-scraper-kit](https://github.com/Mahanaicoach/google-maps-scraper-kit): a scraper built to dodge Google's bot detection, with hooks that run a script after every shell command, under AGPL-3.0.

**Install just this group** into `~/.claude/skills` (the full `scripts/skills.sh install` also works and security-checks everything first).

Mac (Terminal), from the repo folder:

```bash
mkdir -p ~/.claude/skills
for s in ue5-interactive-archviz-app web-3d-interactive-archviz interior-design-archviz unreal-archviz-skill-map plot-map-to-3d-cad \
  threejs-animation threejs-asset-pipeline threejs-fundamentals threejs-interaction threejs-loaders threejs-performance threejs-postprocessing threejs-react-three-fiber threejs-shaders \
  unreal-5-9 ue5-mcp unreal-blueprints unreal-cpp-gameplay unreal-enhanced-input unreal-behavior-trees unreal-niagara unreal-packaging \
  interior-design-expert fancy-yard-landscaper photo-composition-critic google-maps-platform; do
  cp -R "skills/$s" ~/.claude/skills/
done
```

Windows (PowerShell), from the repo folder:

```powershell
$dst = "$env:USERPROFILE\.claude\skills"; New-Item -ItemType Directory -Force $dst | Out-Null
$set = 'ue5-interactive-archviz-app','web-3d-interactive-archviz','interior-design-archviz','unreal-archviz-skill-map','plot-map-to-3d-cad',
  'threejs-animation','threejs-asset-pipeline','threejs-fundamentals','threejs-interaction','threejs-loaders','threejs-performance','threejs-postprocessing','threejs-react-three-fiber','threejs-shaders',
  'unreal-5-9','ue5-mcp','unreal-blueprints','unreal-cpp-gameplay','unreal-enhanced-input','unreal-behavior-trees','unreal-niagara','unreal-packaging',
  'interior-design-expert','fancy-yard-landscaper','photo-composition-critic','google-maps-platform'
foreach ($s in $set) { Copy-Item -Recurse -Force "skills\$s" $dst }
```

Pick `unreal-5-9` for UE 5.9 or `ue5-mcp` for 5.7 / 5.8, not both. If a skill with the same name is already saved in your Claude account (for example `plot-map-to-3d-cad`), keep one copy only, or the two will compete. Start a new Claude Code session afterwards.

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
