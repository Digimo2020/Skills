---
name: web-3d-interactive-archviz
description: Use when building a browser-based interactive archviz or real-estate unit selector with three.js or React Three Fiber, without Unreal or Pixel Streaming.
---

# Web 3D interactive archviz (three.js / R3F)

Use this when the client needs the interactive experience to open in a normal browser, on phones, or embedded on a website, and a Pixel Streaming server is too costly. It gives up Lumen-quality lighting in exchange for zero hosting GPUs and instant loading. For the Unreal version, use `ue5-interactive-archviz-app`.

For exact API details, rely on the `threejs-*` skills (CloudAI-X/threejs-skills) if installed, because three.js changes often between releases. Check the installed `three` version in `package.json` before writing code.

## Stack

- React Three Fiber + drei for scene and UI glue, or plain three.js for a small embed.
- Models as glTF/GLB exported from Blender, compressed with gltf-transform (Draco or Meshopt geometry, KTX2 textures).
- Lighting baked in Blender (lightmaps or baked textures) plus an HDR environment for reflections. Real-time shadows only for the sun on the masterplan.
- Unit data from a JSON or CSV endpoint (a published Google Sheet works), same fields as the Unreal skill's `FUnitRow`.
- A project tree in JSON, the same model as the Unreal skill: nodes `Estate > Area > Villa > Room | Amenity`, each with `id`, `parentId`, `kind`, `rowId`, and four slots: `pivot` (orbit target), `walk` (first-person start), `shot` (saved camera position and target), `media` (list of image/video URLs). Menus, labels and drill-down are generated from this tree. Build a small dev-only editor mode that captures the current camera into a node's `shot` with one key, so slots are authored in the browser rather than typed.

## Build order

1. **Export from Blender.** One mesh per unit named by unit ID, applied transforms, metres, Y-up on export. Bake lighting for interiors. Check file size per level: aim under about 20 MB for the first load.
2. **Scene shell.** Canvas, camera, environment, loader with progress bar. Lazy-load interiors only when a unit tour is opened.
3. **Camera modes.** `OrbitControls` (or drei `CameraControls`) with clamped polar angle and distance for masterplan and building; pointer-lock or joystick first-person for interiors; smooth fly-to between saved camera presets.
4. **Unit selector.** Raycast on tap or click, map mesh name to unit row, colour by status by swapping a shared material or setting per-instance colour. Filters (rooms, area, price, status) live in app state and only change material parameters, never reload meshes.
5. **Dollhouse.** Per building, list floor heights from the section drawing (for example 0.000 and 4.150). Assign meshes to floors by height at export time in Blender (name or custom property), and keep double-height elements on every floor. Hide the roof, then show floors one at a time; use a clipping plane (`material.clippingPlanes`) only as a fallback since it cuts furniture and glazing.
6. **Configurator and time of day.** Material swaps by preloaded texture sets. Time of day as a few baked presets plus sun direction and environment intensity, since full dynamic GI is not available.
7. **UI.** HTML overlay (React) for filters, unit card, floor plan image and contact form. Touch first: large tap targets, pinch zoom, a home button.
8. **Performance.** Cap device pixel ratio at 2, use instancing for repeated objects (trees, chairs), frustum culling, and test on a mid-range phone. Watch draw calls in `renderer.info`.
9. **Deploy.** Static hosting (Vercel, Netlify or the client's server). Set long cache headers on GLB and KTX2 files.

## Rules

- Check the three.js version first and follow the matching `threejs-*` skill. Do not use APIs from memory that were renamed in recent releases.
- Never ship CRM or sheet-editing credentials to the browser. Read-only published data only.
- Verify in a real browser at phone and desktop sizes, with a screenshot of each camera mode and the unit card, before saying it is done.
