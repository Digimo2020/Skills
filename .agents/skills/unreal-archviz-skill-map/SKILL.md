---
name: unreal-archviz-skill-map
description: Use at the start of any Unreal Engine task (archviz, interactive apps, C++, Blueprints, lighting, landscape, packaging) to pick which installed Unreal skills to load and avoid overlapping ones.
---

# Unreal skill map

Several Unreal skill sets may be installed side by side. Load only the 2 or 3 that fit the task. Check which are actually installed first; skip any that are missing rather than guessing their content.

## Who does what

- **How to operate the editor** (drive it through MCP, run editor Python, capture screenshots, package, web build): Epic's official `unreal-mcp` skill, then `unreal-5-9` (chongdashu). For UE 5.7/5.8 with the community MCP server, `ue5-mcp` (ibrews).
- **What is correct in the engine API** (classes, signatures, gotchas, engine source paths): Kevin Buckley's `ue-*` skills. Prefer them over memory for any C++ or Python API detail.
- **Beginner-level overviews**: the gamedev-skills `unreal-*` skills (Blueprints, C++ gameplay, Enhanced Input, Behavior Trees, Niagara, packaging). Use them only when no `ue-*` skill covers the topic.
- **Archviz design and product**: `archviz-blender-unreal-pipeline` (drawings to Blender to UE), `ue5-interactive-archviz-app` (sales app: node tree, slots, dollhouse, unit data), `interior-design-archviz` (layout, lighting levels, composition), `global-3d-architectural-blender-rules` (Blender side).

## Task to skills

| Task | Load |
|---|---|
| Import a Blender/Datasmith model, Nanite, meshes | `archviz-blender-unreal-pipeline`, `ue-importing-content`, `ue-nanite-and-rendering` |
| Light an interior or exterior, Lumen, exposure | `interior-design-archviz`, `ue-lighting-and-lumen` |
| Sky, clouds, time of day with Ultra Dynamic Sky / Weather | `ue-uds-setup-and-modes`, `ue-uds-time`, then the specific `ue-uds-*` or `ue-udw-*` skill |
| Masterplan terrain, roads, vegetation | `ue-landscape-and-foliage`, `ue-landscape-rvt-and-grass`, `ue-auto-landscape-materials` |
| Large sites, streaming, data layers | `ue-levels-and-world-partition` |
| Master materials, configurator swaps | `ue-master-material-authoring`, `ue-materials-and-shaders` |
| Sales app structure, unit data, editor panel | `ue5-interactive-archviz-app`, `ue-data-driven-design`, `ue-editor-scripting-and-python` |
| Touch UI, menus, unit cards | `ue-umg-and-slate`, `ue-enhanced-input` |
| Camera flythroughs, marketing video | `ue-sequencer-and-cinematics`, `ue-sequencer-python` |
| Automate the editor with Python or AI toolsets (5.9) | `unreal-mcp`, `unreal-5-9`, `ue-editor-scripting-and-python`, `ue-ai-toolsets` |
| C++ classes and Blueprint exposure | `ue-cpp-fundamentals`, `ue-blueprint-cpp-integration` |
| Frame rate problems | `ue-profiling-and-optimization` |
| Package .exe, Pixel Streaming, web | `ue-packaging-and-deployment`, `unreal-5-9` packaging and web references, `ue-web-wasm-webgpu` |

## Rules

- Check the engine version of the project (`.uproject` EngineAssociation) before trusting any skill. Kevin's and chongdashu's skills target 5.9; ibrews and gamedev-skills target 5.8 or earlier.
- When two skills disagree on an API, trust the one that cites engine source, then verify in the engine headers or with editor Python before writing code.
