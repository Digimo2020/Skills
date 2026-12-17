<p align="center">
  <img src="docs/banner.svg" alt="Digimo Skills: 284 agent skills, one prompt, security-checked" width="100%">
</p>

# Digimo Skills

<!-- count -->284<!-- /count --> skills for AI agents: planning, code, design, WordPress, 3D and BIM. One prompt sets them up, and every skill is security-checked before it is installed.

**Contents:** [Quick Start](#quick-start) · [How to Use](#how-to-use) · [Task Orchestrator](#task-orchestrator) · [Skills](#skills) · [Commands](#commands) · [Security](#security) · [Folders](#folders)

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
   - Memory plugin (needed by the memory skills): npx claude-mem install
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

Ask for what you want in normal words, and the agent picks the right skill: *"Plan this feature"*, *"Fix this bug"*, *"Review my code"*, *"Build this page in Elementor"*.

To call a skill by name, type `/skill-name` in Claude Code or `$skill-name` in Codex. Restart your AI tool after setup so it loads the new skills.

---

## Task Orchestrator

<p align="center">
  <img src="docs/task-orchestrator.svg" alt="Task Orchestrator: split, assign an expert skill, pick a model, check each task, check everything together" width="100%">
</p>

[`task-orchestrator`](skills/task-orchestrator/SKILL.md) is the global rule for every task with more than one step. It splits the work into small tasks, gives each one to the matching expert skill, picks a small, medium or large model for it, checks every small task, then checks the whole result together.

---

## Skills

<p align="center">
  <img src="docs/skill-groups.svg" alt="17 skill groups with 284 skills" width="100%">
</p>

Click a group to open its list.

<!-- catalog:start -->
| Group | Skills | Use it for |
|---|---:|---|
| [Plan & Build](#plan) | 16 | Plan, test, debug, verify |
| [Spec Kit](#spec) | 10 | Spec before code |
| [Review & Writing](#review) | 6 | Review, docs, PRs, copy |
| [Memory](#memory) | 8 | Remember past work |
| [Skill Tools & Data](#tools) | 5 | Find, check, Supabase |
| [Design & UI](#design) | 13 | Styles, taste, polish |
| [UX Debate](#ux) | 8 | Six expert viewpoints |
| [WordPress Development](#wpdev) | 35 | Plugins, blocks, themes |
| [WordPress Site Building](#wpsite) | 34 | Pages, audits, SEO |
| [WooCommerce](#woo) | 6 | Products, sales, checkout |
| [Builder Migrations](#migrate) | 16 | Move between page builders |
| [Blender](#blender) | 23 | Model, texture, light, render |
| [3D, Game Art & Web 3D](#art3d) | 29 | Three.js, shaders, CAD |
| [Unreal & Archviz](#unreal) | 18 | Unreal, interiors, maps |
| [Video, Voice & Pitch](#video) | 18 | Remotion, scripts, pitch |
| [Revit, Rhino & CAD](#bim) | 28 | BIM automation |
| [Architecture Practice](#arch) | 11 | Specs, codes, FF&E |

<details id="plan">
<summary><b>Plan & Build</b> (16)</summary>

Task Orchestrator plus [Superpowers](https://github.com/obra/superpowers). Split the work, build it step by step, prove it works.

| Skill | What it does |
|---|---|
| `task-orchestrator` | Splits any task into small tasks, picks the expert skill and model for each, checks each one, then checks the whole result |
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

</details>

<details id="spec">
<summary><b>Spec Kit</b> (10)</summary>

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

</details>

<details id="review">
<summary><b>Review & Writing</b> (6)</summary>

From [google-gemini/gemini-cli](https://github.com/google-gemini/gemini-cli), plus our writing standard.

| Skill | What it does |
|---|---|
| `code-reviewer` | Reviews code changes or a PR |
| `review-duplication` | Finds repeated code |
| `string-reviewer` | Checks text users will see |
| `docs-writer` | Writes and edits docs |
| `pr-creator` | Opens pull requests |
| `human-writing-standard` | Makes writing sound natural and human |

</details>

<details id="memory">
<summary><b>Memory</b> (8)</summary>

From [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem). Needs the plugin: `npx claude-mem install`.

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

</details>

<details id="tools">
<summary><b>Skill Tools & Data</b> (5)</summary>

Find and vet skills ([vercel-labs](https://github.com/vercel-labs/skills), [NVIDIA](https://github.com/NVIDIA/SkillSpector), [rebelytics](https://github.com/rebelytics/one-skill-to-rule-them-all)) and work with [Supabase](https://github.com/supabase/agent-skills).

| Skill | What it does |
|---|---|
| `find-skills` | Finds and installs new skills |
| `skill-inspector` | Checks a skill is safe before install |
| `task-observer` | Learns from your corrections and improves skills |
| `supabase` | Supabase database, auth, storage, CLI and MCP, with a security checklist |
| `supabase-postgres-best-practices` | Postgres rules for tables, migrations, row security and slow queries |

</details>

<details id="design">
<summary><b>Design & UI</b> (13)</summary>

[UI/UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill), [Taste](https://github.com/Leonxlnx/taste-skill), [Impeccable](https://github.com/pbakaus/impeccable), [Agentation](https://github.com/benjitaylor/agentation), [Scroll World](https://github.com/oso95/scroll-world) and more.

| Skill | What it does |
|---|---|
| `ui-ux-pro-max` | Picks styles, colours and fonts for a UI |
| `design` | Designs logos, layouts and visuals |
| `design-system` | Builds design tokens and components |
| `brand` | Sets brand voice and look |
| `taste-skill` | Stops generic, template-looking UI |
| `design-taste-frontend` | Same as taste-skill, under its second name |
| `impeccable` | Designs, audits and polishes a frontend. Try `/impeccable audit` |
| `agentation` | Click any part of your app to give feedback |
| `agentation-self-driving` | Reviews a UI in a browser on its own |
| `scroll-world` | Homepage where scrolling flies a camera through scenes (uses paid AI video) |
| `color-palette-generator` | Makes an HTML colour palette with codes and contrast checks |
| `lookdev` | Local studio with sliders to tune AI output by eye |
| `lookdev-auto` | Lets a vision model rate variants and tune the look in a loop |

</details>

<details id="ux">
<summary><b>UX Debate</b> (8)</summary>

From [hueyexe/frontend-agent-skills](https://github.com/hueyexe/frontend-agent-skills). Looks at a design from several expert angles.

| Skill | What it does |
|---|---|
| `frontend-agent-skills` | Runs the UX debate and picks the best design |
| `ux-usability-foundations` | Makes the UI easy to use |
| `information-architecture-navigation` | Organises pages and menus |
| `accessibility-inclusive-design` | Makes the UI work for everyone |
| `interaction-patterns-components` | Picks the right UI patterns |
| `forms-inputs-checkout` | Makes forms and checkout simple |
| `ui-visual-composition` | Fixes spacing, layout and hierarchy |
| `ux-writing-content-design` | Writes clear button and screen text |

</details>

<details id="wpdev">
<summary><b>WordPress Development</b> (35)</summary>

Code-level work on plugins, blocks, themes, REST and WP-CLI. Start with `wordpress-router`.

| Skill | What it does |
|---|---|
| `wordpress-router` | Classifies a WordPress repo and points to the right skill |
| `wp-project-triage` | Inspects a WordPress repo and reports what it is |
| `wp-plugin-development` | Builds plugins: hooks, settings, security, release |
| `wp-block-development` | Builds Gutenberg blocks |
| `wp-block-themes` | Builds block themes with theme.json and templates |
| `wp-theme-development` | Reviews theme code and block theme patterns |
| `wp-patterns` | Creates and reviews block patterns |
| `wp-interactivity-api` | Builds features with the Interactivity API |
| `wp-rest-api` | Builds and debugs REST API routes |
| `wp-rest-api-development` | Reviews custom REST routes and permissions |
| `wp-abilities-api` | Works with the WordPress Abilities API |
| `wp-ability-development` | Designs and reviews one ability's schema and behaviour |
| `wp-abilities-audit` | Audits a plugin's REST surface and proposes abilities |
| `wp-admin-ui-development` | Reviews admin pages, settings screens and notices |
| `wpds` | Builds UI with the WordPress Design System |
| `wp-acf-and-content-modeling` | Reviews ACF fields, post types and taxonomies |
| `wp-headless-and-wpgraphql` | Reviews headless WordPress and WPGraphQL setups |
| `wp-wpcli-and-ops` | Runs WP-CLI safely: search-replace, database, plugins |
| `jr-wp-wpcli-and-ops` | Review-style checks for WP-CLI and operations |
| `jr-wp-block-development` | Review-style checks for block editor code |
| `wp-phpstan` | Sets up and fixes PHPStan in WordPress projects |
| `wp-phpstan-review` | Reviews a PHPStan setup and baseline |
| `wp-test-strategy` | Plans PHPUnit, integration and end-to-end tests |
| `wp-ci-cd-and-release-engineering` | Reviews pipelines, builds and releases |
| `wp-migration-upgrade-review` | Reviews database migrations and upgrade routines |
| `wp-env` | Sets up a local site with wp-env |
| `wp-playground` | Routes WordPress Playground work to the right skill |
| `wp-playground-development` | Reviews Playground setups and Blueprints |
| `blueprint` | Writes and validates Playground Blueprint JSON |
| `wp-plugin-directory-guidelines` | Checks a plugin against WordPress.org rules |
| `wp-accessibility-review` | Reviews themes, blocks and admin for accessibility |
| `wp-performance-review` | Reviews WordPress PHP code for speed problems |
| `wp-site-audit-and-onboarding` | Audits a site or repo you just inherited |
| `wp-woocommerce-dev` | Reviews WooCommerce extension code |
| `novamira` | Runs Novamira-enabled sites through its CLI |

</details>

<details id="wpsite">
<summary><b>WordPress Site Building</b> (34)</summary>

Build and edit live sites: Elementor, Figma or HTML to pages, audits and content. Most need the Respira MCP.

| Skill | What it does |
|---|---|
| `elementor` | Builds and edits Elementor pages from the CLI on any site |
| `build-elementor-page` | Builds an Elementor page from a brief or mockup |
| `build-oxygen6-page` | Builds pages and templates on Oxygen 6 |
| `figma-to-elementor` | Rebuilds a Figma frame in Elementor |
| `figma-to-gutenberg` | Rebuilds a Figma frame in blocks |
| `figma-to-bricks` | Rebuilds a Figma frame in Bricks |
| `figma-to-divi` | Rebuilds a Figma frame in Divi |
| `html-to-page` | Recreates a finished HTML page in any builder |
| `html-to-bricks` | Converts HTML to Bricks |
| `html-to-breakdance` | Converts HTML to Breakdance |
| `respira-workflow` | Sets how to work on a site through Respira |
| `respira-setup-assistant` | Sets up and fixes the Respira connection |
| `respira-builder-edits` | Makes precise edits inside page-builder pages |
| `respira-site-audit` | Scores a site for SEO, speed and accessibility |
| `wordpress-editing-safety` | Safety rules for editing a live site |
| `site-onboarding` | First connection to a site and what can be done on it |
| `prime-the-agent` | Learns a site's builder, theme and plugins at session start |
| `wordpress-site-dna` | Reports what is running on a site |
| `art-direction` | Loads the site's saved art direction before any page build |
| `design-system-synthesizer` | Extracts design tokens and a style guide from a site |
| `brand-voice-synthesizer` | Extracts your brand voice from existing content |
| `page-template-library` | Saves a page as a reusable template |
| `custom-post-type-architect` | Creates custom post types like portfolio or events |
| `content-portability` | Exports and backs up pages before editing |
| `internal-link-builder` | Builds internal links and fixes orphaned pages |
| `seo-aeo-amplifier` | Audits search and AI-answer visibility |
| `conversion-audit` | Finds what is hurting conversion |
| `mobile-experience-report` | Finds layout problems on phones |
| `stale-content-detector` | Finds old content to refresh or archive |
| `technical-debt-audit` | Finds unused plugins and orphaned shortcodes |
| `wordpress-security-review` | Checks a site for vulnerabilities and hacks |
| `wordpress-ai-image-optimizer` | Audits and compresses the media library |
| `murmur-review-loop` | Sends a page to a client for feedback and reads the replies |
| `activity-report-composer` | Writes a monthly client or activity report |

</details>

<details id="woo">
<summary><b>WooCommerce</b> (6)</summary>

Run a store: catalog, pricing, campaigns and health checks.

| Skill | What it does |
|---|---|
| `respira-woocommerce` | Manages products, categories and orders |
| `woocommerce-health-check` | Finds checkout and cart problems |
| `woo-agent-storefront` | Makes a store visible to AI shopping agents |
| `woo-catalog-perfection` | Fixes product data so AI can read the catalog |
| `woo-marketing-campaigns` | Plans a campaign and writes its copy |
| `woo-pricing-promotions` | Runs sales, coupons and repricing |

</details>

<details id="migrate">
<summary><b>Builder Migrations</b> (16)</summary>

Move a site from one page builder to another. Each skill is named `migrate-<from>-to-<to>`.

| Skill | What it does |
|---|---|
| `migrate-elementor-to-gutenberg` | Elementor to blocks |
| `migrate-elementor-to-bricks` | Elementor to Bricks |
| `migrate-elementor-to-breakdance` | Elementor to Breakdance |
| `migrate-elementor-to-oxygen` | Elementor to Oxygen |
| `migrate-divi-to-gutenberg` | Divi to blocks |
| `migrate-divi-to-bricks` | Divi to Bricks |
| `migrate-divi-to-breakdance` | Divi to Breakdance |
| `migrate-oxygen-to-bricks` | Oxygen to Bricks |
| `migrate-oxygen-to-breakdance` | Oxygen to Breakdance |
| `migrate-wpbakery-to-gutenberg` | WPBakery to blocks |
| `migrate-wpbakery-to-bricks` | WPBakery to Bricks |
| `migrate-beaver-builder-to-gutenberg` | Beaver Builder to blocks |
| `migrate-beaver-builder-to-bricks` | Beaver Builder to Bricks |
| `migrate-brizy-to-gutenberg` | Brizy to blocks |
| `migrate-thrive-architect-to-gutenberg` | Thrive Architect to blocks |
| `migrate-visual-composer-to-gutenberg` | Visual Composer to blocks |

</details>

<details id="blender">
<summary><b>Blender</b> (23)</summary>

Blender 5.x by script or MCP. Start with `global-3d-architectural-rules` and `blender-core`.

| Skill | What it does |
|---|---|
| `global-3d-architectural-rules` | The house rules for all 3D work: no overlapping faces, exact CAD sizes |
| `blender-core` | Foundation for driving Blender by script or MCP |
| `blender-scene-setup` | Sets units, collections and naming like a studio |
| `blender-hardsurface-modeling` | Models props and hard-surface objects |
| `blender-geometry-nodes` | Builds Geometry Nodes setups |
| `blender-pbr-materials` | Makes physically correct materials |
| `blender-texturing` | Paints wear, grime and dust layers |
| `blender-texture-baking` | Bakes normal, AO and colour maps |
| `blender-retopology-uv` | Retopology and UV unwrapping |
| `blender-retopology` | Manual retopology guidance over MCP |
| `quad-retopology` | Clean quad meshes ready for animation |
| `blender-lighting-lookdev` | Studio, product and HDRI lighting with cameras |
| `blender-time-of-day` | Sky and sun for dawn, noon, sunset and night |
| `blender-rendering` | Cycles and EEVEE render settings |
| `blender-archviz` | Interior and exterior architecture renders |
| `blender-environment-kits` | Terrain and modular game environments |
| `blender-clothing` | Game clothing fitted to a body |
| `blender-export-pipelines` | Exports to Unity, Unreal, Roblox and glTF |
| `blender-pipeline-automation` | Batch jobs over many files without the UI |
| `blender-asset-qa` | Review gate for every mesh: z-fighting, loose parts, flipped faces |
| `blender-workflow-recipes` | Start-to-finish playbooks that chain the Blender skills |
| `wireframe-to-3d` | Turns 2D wireframe drawings into a 3D model |
| `gltf-material-uv-binding-audit` | Checks glTF textures have the UVs they need |

</details>

<details id="art3d">
<summary><b>3D, Game Art & Web 3D</b> (29)</summary>

Game art, shaders, 3D printing and Three.js for the web.

| Skill | What it does |
|---|---|
| `3d-modeling` | Topology, UVs and game or film pipelines |
| `3d-games` | 3D game basics: rendering, physics, cameras |
| `game-art` | Picks a visual style and asset pipeline |
| `concept-art` | Concept art from first idea to final sheet |
| `environment-art` | Modular game environments and visual storytelling |
| `lighting-design` | Real-time and baked lighting for games |
| `texture-art` | PBR and hand-painted textures |
| `voxel-art` | Voxel models, palettes and animation |
| `art-consistency` | Keeps characters and style the same across AI images |
| `shader-programming` | Shaders in GLSL, HLSL and ShaderLab |
| `shader-programming-glsl` | Efficient GLSL vertex and fragment shaders |
| `sculta` | Makes and exports watertight 3D solids fast |
| `cad-skill` | Designs parametric objects for 3D printing |
| `threejs-skills` | 3D scenes and effects with Three.js |
| `threejs-geometry` | Three.js shapes, custom geometry and instancing |
| `threejs-materials` | Three.js materials and shaders |
| `threejs-textures` | Three.js textures, UVs and environment maps |
| `threejs-lighting` | Three.js lights and shadows |
| `3d-web-experience` | Web 3D with Three.js, React Three Fiber and Spline |
| `google-vids-production` | Produces long videos in Google Vids |
| `threejs-fundamentals` | Three.js scene, camera and renderer basics |
| `threejs-animation` | Three.js animation and clips |
| `threejs-interaction` | Clicks, drags and controls in Three.js |
| `threejs-loaders` | Loads models and textures in Three.js |
| `threejs-shaders` | Custom shaders in Three.js |
| `threejs-postprocessing` | Bloom, depth of field and other effects |
| `threejs-performance` | Makes Three.js scenes run faster |
| `threejs-asset-pipeline` | Prepares models and textures for the web |
| `threejs-react-three-fiber` | Three.js with React Three Fiber |

</details>

<details id="unreal">
<summary><b>Unreal & Archviz</b> (18)</summary>

Interactive architecture visuals in Unreal and on the web, plus interior and landscape design and Google Maps.

| Skill | What it does |
|---|---|
| `unreal-5-9` | Unreal Engine 5.9 workflow and editor control |
| `ue5-mcp` | Drives Unreal through its MCP server |
| `unreal-blueprints` | Builds Unreal Blueprints |
| `unreal-cpp-gameplay` | Writes Unreal C++ gameplay code |
| `unreal-enhanced-input` | Sets up Enhanced Input |
| `unreal-behavior-trees` | Builds AI with behavior trees |
| `unreal-niagara` | Builds Niagara effects |
| `unreal-packaging` | Packages an Unreal project |
| `unreal-archviz-skill-map` | Maps which skill to use for archviz in Unreal |
| `ue5-interactive-archviz-app` | Builds an interactive archviz app in Unreal |
| `web-3d-interactive-archviz` | Builds an interactive archviz page for the web |
| `interior-design-archviz` | Interior design for archviz scenes |
| `interior-design-expert` | Interior design advice and room layouts |
| `fancy-yard-landscaper` | Garden and yard design with plant lists |
| `photo-composition-critic` | Critiques the framing of a render or photo |
| `plot-map-to-3d-cad` | Turns a plot map into a 3D CAD base |
| `google-maps-platform` | Uses Google Maps APIs in apps and scenes |
| `migrating-navsdk-7x-to-8x-android` | Upgrades the Android Navigation SDK from 7.x to 8.x |

</details>

<details id="video">
<summary><b>Video, Voice & Pitch</b> (18)</summary>

Make videos in code with [Remotion](https://github.com/remotion-dev/skills), then script, voice and pitch them.

| Skill | What it does |
|---|---|
| `remotion-create` | Starts a new Remotion video project |
| `remotion-docs` | Looks up Remotion docs before writing code |
| `remotion-elements` | Builds Remotion scenes, text and shapes |
| `remotion-interactivity` | Adds interactive controls to a video |
| `remotion-captions` | Adds and styles captions |
| `remotion-multimedia` | Works with audio, video and images in a video |
| `remotion-render` | Renders videos from the command line or cloud |
| `remotion-studio` | Uses the Remotion Studio preview |
| `remotion-saas` | Makes product and SaaS videos |
| `remotion-license` | Explains the Remotion license |
| `remotion-upgrade` | Upgrades a Remotion project |
| `director` | Plans and directs a short film or ad |
| `scriptwriting` | Writes scripts for marketing videos |
| `explainer-video-guide` | Plans an explainer video |
| `media-svd` | Generates video from an image with Stable Video Diffusion |
| `voiceover-direction` | Directs voice-over recording and tone |
| `sales-narrative` | Builds a sales story and pitch flow |
| `pitch-pro` | Builds a pitch deck structure |

</details>

<details id="bim">
<summary><b>Revit, Rhino & CAD</b> (28)</summary>

Automate Revit, Rhino and AutoCAD through their MCP tools. Some skills are written in Chinese.

| Skill | What it does |
|---|---|
| `nonica-revit-mcp` | Reads and edits a Revit model through Nonica MCP |
| `revit-element-query` | Finds elements by parameter |
| `revit-element-coloring` | Colours elements by parameter value |
| `revit-auto-dimension` | Adds dimensions to plans automatically |
| `revit-batch-material` | Changes materials in bulk for white-model renders |
| `revit-curtain-wall` | Designs curtain wall panel patterns |
| `revit-facade-generation` | Builds facade panels from a photo analysis |
| `revit-detect-clashes` | Finds pipe and structure clashes |
| `revit-dwg-beam-import` | Creates beams from DWG layers |
| `revit-dwg-column-import` | Creates columns from DWG layers |
| `revit-ifc-structural-sync` | Turns IFC structure into native Revit elements |
| `revit-finish-schedule-governance` | Keeps room finish schedules and codes in order |
| `revit-scale-drafting-width` | Scales table widths and row heights in drafting views |
| `revit-set-project-units` | Switches a project's display units |
| `revit-unjoin-geometry` | Unjoins geometry in bulk |
| `am-corner-guard` | Adds corner guards and tags to a finish plan |
| `am-family-tools` | Searches and works with Revit family files |
| `am-naming-standards` | Renames Revit items to a naming standard |
| `am-pyrevit-docs` | Looks up pyRevit docs before writing scripts |
| `am-revit2rhino` | Sends a Revit 3D view to Rhino |
| `am-rhino2revit` | Sends Rhino geometry to Revit |
| `am-rhino-layer-cleanup` | Tidies Rhino layers after a preview |
| `am-rhino-model-health` | Health report for a Rhino model |
| `am-autocad-draw` | Draws a dimensioned room plan as a DXF file |
| `rhino-setup` | Connects and checks Rhino 9 |
| `rhino-agent-team` | Runs several agents on one Rhino model |
| `rhino-batch-image-export` | Exports many view images in one go |
| `rhino-bom` | Takes quantities from a Rhino model |

</details>

<details id="arch">
<summary><b>Architecture Practice</b> (11)</summary>

Office work for architects: specs, occupancy, zoning, cut sheets and quantities.

| Skill | What it does |
|---|---|
| `master-builder` | Thinks through a whole building project, land to handover |
| `architecture-knowledge` | Explains US practice terms, phases and contracts |
| `occupancy-calculator` | Calculates how many people a space can hold |
| `zoning-envelope` | Makes a 3D viewer of the zoning envelope |
| `spec-writer` | Drafts specification sections in CSI format |
| `ffe-spec-book` | Assembles an FF&E specification book |
| `product-cut-sheet` | Makes a one-product cut sheet from a PDF or URL |
| `drawing-quantity-extract` | Counts furniture or light fittings from drawings |
| `epd-compare` | Compares products on carbon and other impacts |
| `lighting-report-extract` | Checks numbers in lighting simulation reports |
| `studio` | Opens and configures an Arch Studio workspace |

</details>
<!-- catalog:end -->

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

| `python3 scripts/build-catalog.py` | Rebuild the skill lists and images on this page |

**Add a skill:** add a line to [`skills-sources.txt`](skills-sources.txt) (`owner/repo  path/to/skill`), then run `sync`. For your own skill, put its folder in `skills/` and run `install`. Then add one line to [`skills-catalog.tsv`](skills-catalog.tsv) and run `build-catalog.py`.

Skills are installed into `~/.claude/skills` (Claude Code), `~/.agents/skills` (Codex), `~/.gemini/skills` (Gemini CLI) and `~/.gemini/antigravity/skills` (Antigravity).

---

## Security

Every skill is scanned with [NVIDIA SkillSpector](https://github.com/NVIDIA/SkillSpector) before it is installed. Scans run on your machine (`--no-llm`).

- **SAFE** or **CAUTION**: installed.
- **DO_NOT_INSTALL**: blocked. A new skill waits in `quarantine/`; an updated skill keeps its old version.
- A blocked skill is reviewed with `skill-inspector`, and you decide whether to approve it.
- Each result is saved with the skill's content hash in [`skills-verified.txt`](skills-verified.txt). If a skill changes, it is checked again.

---

## Folders

[`AGENTS.md`](AGENTS.md) holds the rules every agent follows here: use the Task Orchestrator, plan before coding, test first, check the work before calling it done, and the UI/UX standards.

| Path | What's there |
|---|---|
| `skills/` | Every skill, one folder each |
| `.agents/skills/` | Copy of `skills/` for tools that read `.agents/skills` |
| `skills-catalog.tsv` | Group and one-line summary for each skill |
| `skills-sources.txt` | Where each tracked skill comes from |
| `skills-verified.txt` | Security result for each skill |
| `scripts/` | `skills.sh` (setup) and `build-catalog.py` (this page's lists) |
| `docs/` | Images for this page |
| `quarantine/` | Blocked skills waiting for review (not committed) |
| `AGENTS.md` | Rules for all agents |
