README (v2.0) - 2026-12-11

<p align="center">
  <img src="docs/banner.svg" alt="Digimo Skills: 235 agent skills, one prompt, security-checked" width="100%">
</p>

# Digimo Skills

235 skills for AI coding agents, in 22 groups. They help with planning, coding, design, WordPress and WooCommerce, 3D modeling (Blender, pure-quad retopology, PBR, Three.js), architecture (Revit, Rhino, CAD), code review, memory and writing. One prompt sets them up, and every skill is security-checked before it is installed.

**Contents:** [Quick Start](#quick-start) · [How to Use](#how-to-use) · [Skills](#skills) · [Skills Catalog](SKILLS.md) · [Commands](#commands) · [Security](#security) · [Rules](#rules)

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

**Chat-only apps** (Claude.ai, the Claude desktop app, ChatGPT, Gemini web) can't run commands. Add skills one at a time instead:

1. Open the skill's folder in `skills/` (the [Skills Catalog](SKILLS.md) lists them all).
2. Download that folder and zip it. The zip must contain the folder itself, not only the files inside it.
3. In Claude, go to **Settings > Capabilities > Skills** and upload the zip.
4. Skills marked "Instructions only" in the catalog are a single `SKILL.md` file, so they are the easiest to add. Skills with scripts may need tools that a chat app can't run.

You can also paste [`AGENTS.md`](AGENTS.md) into your custom instructions to get the shared rules.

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

235 skills in 22 groups. Each name links to its folder. For the full details of every skill (when to use it, its files and its security result), see the **[Skills Catalog](SKILLS.md)**.

| Group | Skills |
|---|---|
| [Superpowers](#superpowers) | 15 |
| [Spec Kit](#spec-kit) | 10 |
| [UX Debate](#ux-debate) | 8 |
| [Memory: Claude Mem](#memory-claude-mem) | 8 |
| [Code Review](#code-review) | 5 |
| [UI/UX Pro Max](#uiux-pro-max) | 4 |
| [Skill Tools](#skill-tools) | 3 |
| [Taste](#taste) | 2 |
| [Agentation](#agentation) | 2 |
| [Impeccable](#impeccable) | 1 |
| [Writing](#writing) | 1 |
| [Scroll World](#scroll-world) | 1 |
| [Supabase](#supabase) | 2 |
| [Blender](#blender) | 19 |
| [3D Modeling & Art](#3d-modeling--art) | 12 |
| [Three.js, Shaders & Lookdev](#threejs-shaders--lookdev) | 12 |
| [Architecture, Revit, Rhino & CAD](#architecture-revit-rhino--cad) | 40 |
| [WordPress: Building Pages](#wordpress-building-pages) | 16 |
| [WordPress: Moving Between Page Builders](#wordpress-moving-between-page-builders) | 16 |
| [WordPress: Site Care, SEO & Audits](#wordpress-site-care-seo--audits) | 18 |
| [WooCommerce](#woocommerce) | 7 |
| [WordPress: Developer Skills](#wordpress-developer-skills) | 33 |

### Superpowers
From [obra/superpowers](https://github.com/obra/superpowers). Build software step by step, with tests and checks.

| Skill | What it does |
|---|---|
| [`using-superpowers`](skills/using-superpowers) | Shows the agent how to find and use skills |
| [`brainstorming`](skills/brainstorming) | Explores ideas before building |
| [`writing-plans`](skills/writing-plans) | Turns a task into a step-by-step plan |
| [`executing-plans`](skills/executing-plans) | Follows a plan step by step |
| [`subagent-driven-development`](skills/subagent-driven-development) | Gives plan steps to helper agents |
| [`dispatching-parallel-agents`](skills/dispatching-parallel-agents) | Runs separate tasks at the same time |
| [`test-driven-development`](skills/test-driven-development) | Writes the test first, then the code |
| [`systematic-debugging`](skills/systematic-debugging) | Finds the real cause of a bug |
| [`verification-before-completion`](skills/verification-before-completion) | Proves the work runs before saying it's done |
| [`requesting-code-review`](skills/requesting-code-review) | Asks for a review before merging |
| [`receiving-code-review`](skills/receiving-code-review) | Checks review feedback before acting on it |
| [`using-git-worktrees`](skills/using-git-worktrees) | Works in a separate copy of the repo |
| [`finishing-a-development-branch`](skills/finishing-a-development-branch) | Merges, opens a PR or cleans up when done |
| [`writing-skills`](skills/writing-skills) | Creates and tests new skills |
| [`diagnosing-superpowers`](skills/diagnosing-superpowers) | Explains why a session went wrong |

### Spec Kit
From [github/spec-kit](https://github.com/github/spec-kit). Write the spec first, then build from it.

| Skill | What it does |
|---|---|
| [`spec-kit`](skills/spec-kit) | Runs the whole spec-first workflow |
| [`speckit-constitution`](skills/speckit-constitution) | Sets the project's rules |
| [`speckit-specify`](skills/speckit-specify) | Writes the feature spec |
| [`speckit-clarify`](skills/speckit-clarify) | Answers open questions in the spec |
| [`speckit-plan`](skills/speckit-plan) | Writes the technical plan |
| [`speckit-checklist`](skills/speckit-checklist) | Checks the spec's quality |
| [`speckit-tasks`](skills/speckit-tasks) | Splits the plan into tasks |
| [`speckit-analyze`](skills/speckit-analyze) | Checks spec, plan and tasks match |
| [`speckit-implement`](skills/speckit-implement) | Builds from the tasks |
| [`speckit-converge`](skills/speckit-converge) | Makes the build match the spec |

### UX Debate
From [hueyexe/frontend-agent-skills](https://github.com/hueyexe/frontend-agent-skills). Looks at a design from several expert angles.

| Skill | What it does |
|---|---|
| [`frontend-agent-skills`](skills/frontend-agent-skills) | Runs the debate and picks the best design |
| [`ux-usability-foundations`](skills/ux-usability-foundations) | Makes the UI easy to use |
| [`information-architecture-navigation`](skills/information-architecture-navigation) | Organises pages and menus |
| [`accessibility-inclusive-design`](skills/accessibility-inclusive-design) | Makes the UI work for everyone |
| [`interaction-patterns-components`](skills/interaction-patterns-components) | Picks the right UI patterns |
| [`forms-inputs-checkout`](skills/forms-inputs-checkout) | Makes forms and checkout simple |
| [`ui-visual-composition`](skills/ui-visual-composition) | Fixes spacing, layout and hierarchy |
| [`ux-writing-content-design`](skills/ux-writing-content-design) | Writes clear button and screen text |

### Memory: Claude Mem
From [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem). Remembers your past sessions. Needs the plugin: `npx claude-mem install`.

| Skill | What it does |
|---|---|
| [`mem-search`](skills/mem-search) | Searches what you did in past sessions |
| [`smart-explore`](skills/smart-explore) | Reads code structure without opening whole files |
| [`make-plan`](skills/make-plan) | Writes a phased plan with research |
| [`do`](skills/do) | Carries out a plan with helper agents |
| [`handoff`](skills/handoff) | Writes notes so a new session can continue |
| [`how-it-works`](skills/how-it-works) | Explains how the memory works |
| [`timeline-report`](skills/timeline-report) | Writes the story of a project's history |
| [`knowledge-agent`](skills/knowledge-agent) | Builds a searchable knowledge base from memory |

### Code Review
From [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli).

| Skill | What it does |
|---|---|
| [`code-reviewer`](skills/code-reviewer) | Reviews code changes or a PR |
| [`review-duplication`](skills/review-duplication) | Finds repeated code |
| [`string-reviewer`](skills/string-reviewer) | Checks text users will see |
| [`docs-writer`](skills/docs-writer) | Writes and edits docs |
| [`pr-creator`](skills/pr-creator) | Opens pull requests |

### UI/UX Pro Max
From [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill).

| Skill | What it does |
|---|---|
| [`ui-ux-pro-max`](skills/ui-ux-pro-max) | Picks styles, colours and fonts for a UI |
| [`design`](skills/design) | Designs logos, layouts and visuals |
| [`design-system`](skills/design-system) | Builds design tokens and components |
| [`brand`](skills/brand) | Sets brand voice and look |

### Skill Tools
Find new skills, check them for safety, and improve them over time.

| Skill | What it does |
|---|---|
| [`find-skills`](skills/find-skills) | Finds and installs new skills ([vercel-labs/skills](https://github.com/vercel-labs/skills)) |
| [`skill-inspector`](skills/skill-inspector) | Checks a skill is safe before install ([NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector)) |
| [`task-observer`](skills/task-observer) | Learns from your corrections and improves skills ([rebelytics](https://github.com/rebelytics/one-skill-to-rule-them-all)) |

### Taste
From [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill).

| Skill | What it does |
|---|---|
| [`taste-skill`](skills/taste-skill) | Stops generic, template-looking UI |
| [`design-taste-frontend`](skills/design-taste-frontend) | Same idea, for frontend code. Comes with ready backgrounds and components |

### Agentation
From [benjitaylor/agentation](https://github.com/benjitaylor/agentation).

| Skill | What it does |
|---|---|
| [`agentation`](skills/agentation) | Click any part of your app to give feedback |
| [`agentation-self-driving`](skills/agentation-self-driving) | Reviews a UI in a browser on its own |

### Impeccable
From [pbakaus/impeccable](https://github.com/pbakaus/impeccable).

| Skill | What it does |
|---|---|
| [`impeccable`](skills/impeccable) | Designs, audits and polishes a frontend. Try `/impeccable audit` |

### Writing
Your own writing rules.

| Skill | What it does |
|---|---|
| [`human-writing-standard`](skills/human-writing-standard) | Makes writing sound natural and human |

### Scroll World
From [oso95/scroll-world](https://github.com/oso95/scroll-world).

| Skill | What it does |
|---|---|
| [`scroll-world`](skills/scroll-world) | Builds a homepage where scrolling flies a camera through scenes. Uses paid AI video (Monid, Higgsfield) |

### Supabase
From [supabase/agent-skills](https://github.com/supabase/agent-skills).

| Skill | What it does |
|---|---|
| [`supabase`](skills/supabase) | Works with Supabase the current way: database, auth, storage, CLI and MCP, with a security checklist |
| [`supabase-postgres-best-practices`](skills/supabase-postgres-best-practices) | Postgres rules for tables, migrations, row security, indexes and slow queries |

### Blender
From `EL4CTEO/blender-skills`, `MushroomFleet/BlenderRetopology-Skill` and `RobLe3/cc-blender-skill`. Most of these come with Python scripts that run inside Blender 5.x.

| Skill | What it does |
|---|---|
| [`blender-core`](skills/blender-core) | The base for every Blender job: runs Blender's Python safely, live or in the background |
| [`blender-scene-setup`](skills/blender-scene-setup) | Sets up a clean scene: real-world scale, collections, naming, origins |
| [`blender-workflow-recipes`](skills/blender-workflow-recipes) | Step-by-step playbooks that chain the other Blender skills, with checks between steps |
| [`blender-hardsurface-modeling`](skills/blender-hardsurface-modeling) | Models props and hard objects with clean bevels and modifiers |
| [`blender-archviz`](skills/blender-archviz) | Interior and exterior architecture renders: scale, cameras, materials, lighting |
| [`blender-retopology`](skills/blender-retopology) | Guides manual retopology to clean, low-poly quad meshes |
| [`blender-retopology-uv`](skills/blender-retopology-uv) | Automatic retopology and UV unwrapping, with texel-density checks |
| [`blender-pbr-materials`](skills/blender-pbr-materials) | Builds realistic PBR materials with correct values and colour spaces |
| [`blender-texturing`](skills/blender-texturing) | Adds wear, dirt, rust and decals to textures |
| [`blender-texture-baking`](skills/blender-texture-baking) | Bakes normal, AO and other maps from high to low poly |
| [`blender-lighting-lookdev`](skills/blender-lighting-lookdev) | Lighting, HDRI and camera setups, plus turntables |
| [`blender-time-of-day`](skills/blender-time-of-day) | Sky, sun, fog and mood for any time of day, from dawn to night |
| [`blender-rendering`](skills/blender-rendering) | Renders with Cycles or EEVEE using good quality presets |
| [`blender-geometry-nodes`](skills/blender-geometry-nodes) | Builds Geometry Nodes setups: scattering, instancing, procedural shapes |
| [`blender-environment-kits`](skills/blender-environment-kits) | Terrain, scattering and modular kits for game environments |
| [`blender-clothing`](skills/blender-clothing) | Makes game clothing that fits a body, with weights and cloth draping |
| [`blender-export-pipelines`](skills/blender-export-pipelines) | Exports to Roblox, Unity, Unreal and Godot/web with tested settings |
| [`blender-pipeline-automation`](skills/blender-pipeline-automation) | Runs Blender jobs on whole folders of files in the background |
| [`blender-asset-qa`](skills/blender-asset-qa) | Required final check: finds z-fighting, loose parts, flipped normals and bad scale |

### 3D Modeling & Art
From `omer-metin` and other 3D art libraries.

| Skill | What it does |
|---|---|
| [`3d-modeling`](skills/3d-modeling) | Topology, UVs and game or film-ready modeling in any 3D tool |
| [`quad-retopology`](skills/quad-retopology) | Rebuilds a mesh as clean, animation-ready quads |
| [`wireframe-to-3d`](skills/wireframe-to-3d) | Turns 2D front/side/top drawings into a 3D Blender model (glTF/GLB) |
| [`sculta`](skills/sculta) | Makes, edits, renders and exports watertight 3D models very fast with the Sculta tool ([wrong-nebula/sculta](https://github.com/wrong-nebula/sculta)) |
| [`3d-games`](skills/3d-games) | Basics of 3D games: rendering, shaders, physics and cameras |
| [`game-art`](skills/game-art) | Picks a visual style and asset workflow for a game |
| [`environment-art`](skills/environment-art) | Builds game worlds with modular pieces and good visual flow |
| [`lighting-design`](skills/lighting-design) | Real-time and baked lighting for games |
| [`texture-art`](skills/texture-art) | PBR and hand-painted textures (Substance, Quixel and others) |
| [`voxel-art`](skills/voxel-art) | Voxel art with MagicaVoxel: palettes, animation, export |
| [`concept-art`](skills/concept-art) | Concept art from first idea to final design |
| [`art-consistency`](skills/art-consistency) | Keeps characters and style the same across AI images and videos |

### Three.js, Shaders & Lookdev
Real-time 3D on the web, shader code and visual tuning.

| Skill | What it does |
|---|---|
| [`3d-web-experience`](skills/3d-web-experience) | 3D on websites: Three.js, React Three Fiber, Spline, product configurators |
| [`threejs-skills`](skills/threejs-skills) | Builds 3D scenes and interactive effects with Three.js |
| [`threejs-geometry`](skills/threejs-geometry) | Shapes, custom meshes and instancing in Three.js |
| [`threejs-materials`](skills/threejs-materials) | Materials and shaders in Three.js |
| [`threejs-lighting`](skills/threejs-lighting) | Lights, shadows and environment lighting in Three.js |
| [`threejs-textures`](skills/threejs-textures) | Textures, UVs and environment maps in Three.js |
| [`shader-programming`](skills/shader-programming) | Writes shaders in GLSL, HLSL and Unity ShaderLab |
| [`shader-programming-glsl`](skills/shader-programming-glsl) | Writes fast GLSL shaders for web and games |
| [`gltf-material-uv-binding-audit`](skills/gltf-material-uv-binding-audit) | Checks each texture in a glTF file points to the right UV set |
| [`lookdev`](skills/lookdev) | Opens a small local studio with sliders so you can tune a result by eye |
| [`lookdev-auto`](skills/lookdev-auto) | Lets an AI vision model compare versions and pick the best one |
| [`color-palette-generator`](skills/color-palette-generator) | Makes a colour palette page from a mood, text or image, with contrast checks |

### Architecture, Revit, Rhino & CAD
From `AlpacaLabsLLC/skills-for-architects`, `zsenarchitect/archi-magic`, `ProfRino/Nonica-Revit-MCP-Skill`, `shuotao/REVIT_MCP_study`, `ibuilder/master-builder` and `flowful-ai/cad-skill`. The `revit-*` skills are written in Chinese but work in any language.

| Skill | What it does |
|---|---|
| [`master-builder`](skills/master-builder) | Thinks about a whole building project, from land to handover and running it |
| [`architecture-knowledge`](skills/architecture-knowledge) | Explains architecture practice terms, phases, roles and contracts (US) |
| [`spec-writer`](skills/spec-writer) | Drafts project specification sections in CSI MasterFormat |
| [`zoning-envelope`](skills/zoning-envelope) | Shows the buildable zoning shape as an interactive 3D view |
| [`occupancy-calculator`](skills/occupancy-calculator) | Works out how many people a space can legally hold |
| [`studio`](skills/studio) | Opens and sets up an Arch Studio workspace |
| [`am-autocad-draw`](skills/am-autocad-draw) | Draws a simple room plan as a DXF file, no AutoCAD needed |
| [`am-corner-guard`](skills/am-corner-guard) | Adds corner guards and their tags to a Revit finish plan |
| [`am-family-tools`](skills/am-family-tools) | Searches a folder of Revit families without opening Revit |
| [`am-naming-standards`](skills/am-naming-standards) | Checks and fixes type names across a Revit model |
| [`am-pyrevit-docs`](skills/am-pyrevit-docs) | Looks up the pyRevit docs before writing pyRevit tools |
| [`am-revit2rhino`](skills/am-revit2rhino) | Sends a Revit 3D view to Rhino 8 or 9 |
| [`am-rhino2revit`](skills/am-rhino2revit) | Sends Rhino geometry into Revit, with the right units |
| [`am-rhino-layer-cleanup`](skills/am-rhino-layer-cleanup) | Previews, then tidies, Rhino layers |
| [`am-rhino-model-health`](skills/am-rhino-model-health) | Read-only health check of a Rhino model |
| [`nonica-revit-mcp`](skills/nonica-revit-mcp) | Reads and checks a Revit model through the Nonica MCP |
| [`revit-auto-dimension`](skills/revit-auto-dimension) | Adds dimensions to rooms, corridors and walls automatically |
| [`revit-batch-material`](skills/revit-batch-material) | Changes material colours in bulk for white-model renders |
| [`revit-curtain-wall`](skills/revit-curtain-wall) | Designs curtain wall panel patterns and applies them |
| [`revit-detect-clashes`](skills/revit-detect-clashes) | Finds clashes between pipes/ducts and the structure |
| [`revit-dwg-beam-import`](skills/revit-dwg-beam-import) | Builds Revit beams from DWG layers in batches |
| [`revit-dwg-column-import`](skills/revit-dwg-column-import) | Builds Revit columns from DWG layers in batches |
| [`revit-element-coloring`](skills/revit-element-coloring) | Colours elements by a parameter value |
| [`revit-element-query`](skills/revit-element-query) | Finds and filters elements by their parameters |
| [`revit-facade-generation`](skills/revit-facade-generation) | Designs facade panels from a photo and applies them |
| [`revit-finish-schedule-governance`](skills/revit-finish-schedule-governance) | Keeps room finish schedules and material codes in order |
| [`revit-ifc-structural-sync`](skills/revit-ifc-structural-sync) | Turns IFC structure into native Revit beams and columns |
| [`revit-scale-drafting-width`](skills/revit-scale-drafting-width) | Scales tables in drafting views (column width and row height) |
| [`revit-set-project-units`](skills/revit-set-project-units) | Changes the whole project's units in one step |
| [`revit-unjoin-geometry`](skills/revit-unjoin-geometry) | Unjoins geometry in bulk before renders or analysis |
| [`rhino-setup`](skills/rhino-setup) | Connects Rhino 9 and checks it is ready |
| [`rhino-agent-team`](skills/rhino-agent-team) | Lets several agents work on one Rhino 9 model safely |
| [`rhino-batch-image-export`](skills/rhino-batch-image-export) | Exports many Rhino views as images and checks each one |
| [`rhino-bom`](skills/rhino-bom) | Takes quantities from a Rhino model as a bill of quantities |
| [`cad-skill`](skills/cad-skill) | Designs 3D-printable parts with CadQuery and exports STL/3MF |
| [`drawing-quantity-extract`](skills/drawing-quantity-extract) | Counts furniture or light fittings on drawings, with proof |
| [`lighting-report-extract`](skills/lighting-report-extract) | Checks the numbers in lighting simulation PDFs |
| [`epd-compare`](skills/epd-compare) | Compares products' carbon footprint (EPDs) fairly |
| [`product-cut-sheet`](skills/product-cut-sheet) | Makes a product cut sheet from a PDF or web page |
| [`ffe-spec-book`](skills/ffe-spec-book) | Puts cut sheets together into an FF&E spec book |

### WordPress: Building Pages
From [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress) and [get-proofpilot/claude-elementor-skill](https://github.com/get-proofpilot/claude-elementor-skill). Most Respira skills need the Respira plugin on your WordPress site.

| Skill | What it does |
|---|---|
| [`build-elementor-page`](skills/build-elementor-page) | Builds an Elementor page from a brief, screenshot or mockup |
| [`build-oxygen6-page`](skills/build-oxygen6-page) | Builds pages, headers and footers on Oxygen 6 |
| [`elementor`](skills/elementor) | Builds and edits Elementor pages on any WordPress site from the command line |
| [`html-to-page`](skills/html-to-page) | Rebuilds a finished HTML page in WordPress, in any builder |
| [`html-to-breakdance`](skills/html-to-breakdance) | Turns HTML (Webflow, Framer, CodePen) into a Breakdance page |
| [`html-to-bricks`](skills/html-to-bricks) | Turns HTML (Webflow, Framer, CodePen) into a Bricks page |
| [`figma-to-elementor`](skills/figma-to-elementor) | Rebuilds a Figma design in Elementor |
| [`figma-to-bricks`](skills/figma-to-bricks) | Rebuilds a Figma design in Bricks |
| [`figma-to-divi`](skills/figma-to-divi) | Rebuilds a Figma design in Divi |
| [`figma-to-gutenberg`](skills/figma-to-gutenberg) | Rebuilds a Figma design with WordPress blocks |
| [`page-template-library`](skills/page-template-library) | Saves a page you built as a reusable template |
| [`respira-builder-edits`](skills/respira-builder-edits) | Makes small, careful edits inside page builder content |
| [`art-direction`](skills/art-direction) | Loads your saved look before any page build or redesign |
| [`design-system-synthesizer`](skills/design-system-synthesizer) | Pulls colours, fonts and spacing from your site into a design system |
| [`brand-voice-synthesizer`](skills/brand-voice-synthesizer) | Learns your writing style before writing site copy |
| [`custom-post-type-architect`](skills/custom-post-type-architect) | Sets up custom content types: portfolio, team, events, podcasts |

### WordPress: Moving Between Page Builders
From [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress). Each one reads the old builder's content and rebuilds it in the new one.

| Skill | What it does |
|---|---|
| [`migrate-elementor-to-gutenberg`](skills/migrate-elementor-to-gutenberg) | Elementor to WordPress blocks |
| [`migrate-elementor-to-bricks`](skills/migrate-elementor-to-bricks) | Elementor to Bricks |
| [`migrate-elementor-to-breakdance`](skills/migrate-elementor-to-breakdance) | Elementor to Breakdance |
| [`migrate-elementor-to-oxygen`](skills/migrate-elementor-to-oxygen) | Elementor to Oxygen |
| [`migrate-divi-to-gutenberg`](skills/migrate-divi-to-gutenberg) | Divi to WordPress blocks |
| [`migrate-divi-to-bricks`](skills/migrate-divi-to-bricks) | Divi to Bricks |
| [`migrate-divi-to-breakdance`](skills/migrate-divi-to-breakdance) | Divi to Breakdance |
| [`migrate-wpbakery-to-gutenberg`](skills/migrate-wpbakery-to-gutenberg) | WPBakery to WordPress blocks |
| [`migrate-wpbakery-to-bricks`](skills/migrate-wpbakery-to-bricks) | WPBakery to Bricks |
| [`migrate-oxygen-to-bricks`](skills/migrate-oxygen-to-bricks) | Oxygen to Bricks |
| [`migrate-oxygen-to-breakdance`](skills/migrate-oxygen-to-breakdance) | Oxygen to Breakdance |
| [`migrate-beaver-builder-to-gutenberg`](skills/migrate-beaver-builder-to-gutenberg) | Beaver Builder to WordPress blocks |
| [`migrate-beaver-builder-to-bricks`](skills/migrate-beaver-builder-to-bricks) | Beaver Builder to Bricks |
| [`migrate-brizy-to-gutenberg`](skills/migrate-brizy-to-gutenberg) | Brizy to WordPress blocks |
| [`migrate-thrive-architect-to-gutenberg`](skills/migrate-thrive-architect-to-gutenberg) | Thrive Architect to WordPress blocks |
| [`migrate-visual-composer-to-gutenberg`](skills/migrate-visual-composer-to-gutenberg) | Visual Composer to WordPress blocks |

### WordPress: Site Care, SEO & Audits
From [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress). For looking after a live site safely.

| Skill | What it does |
|---|---|
| [`respira-setup-assistant`](skills/respira-setup-assistant) | Sets up Respira and fixes connection problems |
| [`respira-workflow`](skills/respira-workflow) | Ground rules for working on a site: say what changed, stay honest |
| [`wordpress-editing-safety`](skills/wordpress-editing-safety) | Safety rules: read first, back up, get approval, roll back |
| [`site-onboarding`](skills/site-onboarding) | First connection to your site and a tour of what's possible |
| [`prime-the-agent`](skills/prime-the-agent) | Quick briefing on an existing site: builder, plugins, setup |
| [`wordpress-site-dna`](skills/wordpress-site-dna) | Finds every builder and plugin, and which ones are dead weight |
| [`respira-site-audit`](skills/respira-site-audit) | Scores a site or page: SEO, readability, accessibility, speed |
| [`seo-aeo-amplifier`](skills/seo-aeo-amplifier) | Improves search ranking and the chance AI tools quote your site |
| [`internal-link-builder`](skills/internal-link-builder) | Adds internal links and fixes pages nothing links to |
| [`stale-content-detector`](skills/stale-content-detector) | Finds old pages to refresh or archive |
| [`technical-debt-audit`](skills/technical-debt-audit) | Finds bloat: unused plugins, old shortcodes, database junk |
| [`mobile-experience-report`](skills/mobile-experience-report) | Finds why the site looks wrong on phones |
| [`conversion-audit`](skills/conversion-audit) | Finds what stops visitors from buying or signing up |
| [`wordpress-security-review`](skills/wordpress-security-review) | Runs a security audit and helps fix weak plugins |
| [`wordpress-ai-image-optimizer`](skills/wordpress-ai-image-optimizer) | Compresses, resizes, renames and converts images to WebP |
| [`content-portability`](skills/content-portability) | Exports or backs up your content, or moves it to another site |
| [`activity-report-composer`](skills/activity-report-composer) | Writes a client or monthly report of what was done |
| [`murmur-review-loop`](skills/murmur-review-loop) | Sends a page to a client for review and works through the feedback |

### WooCommerce
Run and improve an online shop. Store skills come from [respira-press/agent-skills-wordpress](https://github.com/respira-press/agent-skills-wordpress); `wp-woocommerce-dev` from [jorgerosal/wordpress-skills](https://github.com/jorgerosal/wordpress-skills).

| Skill | What it does |
|---|---|
| [`respira-woocommerce`](skills/respira-woocommerce) | Lists, creates, edits and copies products, categories and tags |
| [`woocommerce-health-check`](skills/woocommerce-health-check) | Finds why checkout or cart is broken |
| [`woo-catalog-perfection`](skills/woo-catalog-perfection) | Fills in missing product details so Google and AI accept them |
| [`woo-agent-storefront`](skills/woo-agent-storefront) | Sets up product feeds so ChatGPT and Google can show your products |
| [`woo-pricing-promotions`](skills/woo-pricing-promotions) | Plans sales, coupons and price changes, with a preview first |
| [`woo-marketing-campaigns`](skills/woo-marketing-campaigns) | Plans a campaign and writes the copy from what you actually sell |
| [`wp-woocommerce-dev`](skills/wp-woocommerce-dev) | Reviews WooCommerce extension code: HPOS, payments, cart |

### WordPress: Developer Skills
From [WordPress/agent-skills](https://github.com/WordPress/agent-skills) (official) and [jorgerosal/wordpress-skills](https://github.com/jorgerosal/wordpress-skills). For building plugins, themes and blocks.

| Skill | What it does |
|---|---|
| [`wordpress-router`](skills/wordpress-router) | Works out what kind of WordPress project this is and picks the right skill |
| [`wp-project-triage`](skills/wp-project-triage) | Inspects a WordPress repo and writes a structured report |
| [`wp-site-audit-and-onboarding`](skills/wp-site-audit-and-onboarding) | Reviews an unfamiliar WordPress codebase for risks |
| [`wp-plugin-development`](skills/wp-plugin-development) | Builds plugins: hooks, settings, data, security, release |
| [`wp-plugin-directory-guidelines`](skills/wp-plugin-directory-guidelines) | Checks a plugin meets WordPress.org directory rules and GPL |
| [`wp-theme-development`](skills/wp-theme-development) | Reviews theme code and block theme patterns |
| [`wp-block-themes`](skills/wp-block-themes) | Builds block themes: theme.json, templates, style variations |
| [`wp-block-development`](skills/wp-block-development) | Builds Gutenberg blocks: block.json, attributes, rendering |
| [`jr-wp-block-development`](skills/jr-wp-block-development) | Reviews Gutenberg block code |
| [`wp-patterns`](skills/wp-patterns) | Creates and reviews block patterns |
| [`wp-interactivity-api`](skills/wp-interactivity-api) | Builds interactive front-end features with the Interactivity API |
| [`wp-admin-ui-development`](skills/wp-admin-ui-development) | Builds and reviews admin pages and settings screens |
| [`wpds`](skills/wpds) | Builds UIs with the WordPress Design System |
| [`wp-acf-and-content-modeling`](skills/wp-acf-and-content-modeling) | Reviews Advanced Custom Fields and content structure |
| [`wp-rest-api`](skills/wp-rest-api) | Builds and debugs REST API endpoints |
| [`wp-rest-api-development`](skills/wp-rest-api-development) | Reviews REST API routes, permissions and schemas |
| [`wp-headless-and-wpgraphql`](skills/wp-headless-and-wpgraphql) | Reviews headless WordPress and WPGraphQL setups |
| [`wp-abilities-api`](skills/wp-abilities-api) | Works with the WordPress Abilities API |
| [`wp-ability-development`](skills/wp-ability-development) | Designs and reviews a single ability's schema and behaviour |
| [`wp-abilities-audit`](skills/wp-abilities-audit) | Audits a plugin's REST surface and proposes abilities |
| [`wp-performance-review`](skills/wp-performance-review) | Finds slow code, heavy queries and caching problems |
| [`wp-accessibility-review`](skills/wp-accessibility-review) | Checks themes, blocks and admin screens for accessibility |
| [`wp-migration-upgrade-review`](skills/wp-migration-upgrade-review) | Reviews database migrations and upgrade routines |
| [`wp-test-strategy`](skills/wp-test-strategy) | Plans and reviews tests: PHPUnit, end-to-end, Playwright |
| [`wp-phpstan`](skills/wp-phpstan) | Sets up and fixes PHPStan checks in WordPress projects |
| [`wp-phpstan-review`](skills/wp-phpstan-review) | Reviews PHPStan setup, levels and CI jobs |
| [`wp-ci-cd-and-release-engineering`](skills/wp-ci-cd-and-release-engineering) | Reviews build, deploy and release pipelines |
| [`wp-wpcli-and-ops`](skills/wp-wpcli-and-ops) | Runs WP-CLI jobs safely: search-replace, database, plugins |
| [`jr-wp-wpcli-and-ops`](skills/jr-wp-wpcli-and-ops) | Reviews WP-CLI commands and maintenance plans |
| [`wp-env`](skills/wp-env) | Sets up a local WordPress with wp-env (Docker) |
| [`wp-playground`](skills/wp-playground) | Runs WordPress Playground: local runs, share links, previews |
| [`wp-playground-development`](skills/wp-playground-development) | Reviews Playground Blueprints and demos |
| [`blueprint`](skills/blueprint) | Creates and checks WordPress Playground Blueprint files |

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
| `SKILLS.md` | Full catalog: every skill, when to use it, its files and security result |
| `.agents/skills/` | Copy of `skills/` for tools that read `.agents/skills` |
| `skills-sources.txt` | Where each tracked skill comes from |
| `skills-verified.txt` | Security result for each skill |
| `scripts/skills.sh` | The setup script |
| `docs/` | Images for this page |
| `AGENTS.md` | Rules for all agents |
