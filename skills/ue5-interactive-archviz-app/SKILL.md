---
name: ue5-interactive-archviz-app
description: Use when building the interactive layer of a UE5 real-estate or archviz sales app: node tree authoring, POI slots, unit data, dollhouse floors, unit selector, touch UI, cameras, packaging and Pixel Streaming.
---

# UE5 interactive archviz sales app

This skill covers what happens after the building is in Unreal: turning a static scene into an app a buyer or sales agent can use on a touch table, a kiosk, a PC or a browser. Geometry, scale and Blender export are covered by `archviz-blender-unreal-pipeline` and `global-3d-architectural-blender-rules`. Follow those first.

The feature set below is the one commercial UE5 archviz templates converge on (for example NCA's template: a project node tree that drives the level and the menus, per-point camera and media slots, unit data cards, a floor-by-floor dollhouse, unit selector with filters fed by a Google Sheet, material configurator, walk / orbit / drone cameras, day-night, photo mode, offline .exe plus Pixel Streaming). Build our own version from these ideas. Do not copy any template's assets, UI art or branding.

## Tools

- Drive the editor through the official Unreal MCP plugin (`ModelContextProtocol` + `AllToolsets`). If the `unreal-mcp` skill from Epic's plugin is installed, follow it for discovery (`list_toolsets`, `describe_toolset`, `call_tool`).
- Most heavy lifting goes through editor Python (`execute_python` or the Python toolset). Make every script re-runnable: guard each create with an exists check and prefix spawned actor labels (`ARCH_`) so you can wipe and rebuild.
- Read back every change (actor transform, material slot, row count, screenshot on disk). A tool returning success is not proof.

## Authoring model: build the project from a node tree

The best commercial templates are editor tools first. A non-programmer builds the whole app by adding nodes, filling slots and pressing Play. Copy that idea, not their code.

- **One tree is the source of truth.** Hierarchy: `Estate > Area > Building/Villa > Room | Amenity`, with children grouped as ROOMS (inside) and OUTSIDE (pool, parking, garden). Every node is a real POI actor in the level (`BP_ARCH_POI` with a marker, kind icon and label component) holding `ParentId`, `Kind`, `Order` and a `RowId` into the unit DataTable. The app's menus and drill-down are generated from this tree, never hand-built in UMG.
- **Editor panel.** Build an Editor Utility Widget with: search; Add Estate / Area / Villa / Room / Amenity (parent = the selected node, or the nearest group); + Child; Duplicate with children (copies the whole villa with its rooms); Delete (cascades to children); Refresh; Sync from data. Clicking a row selects the actor in the viewport.
- **Reconcile tree, level and data.** Show an Issues count and two lists: nodes whose actor is missing from the level, and DataTable rows with no node. Sold or reserved units show their status in the tree.
- **Four slots per POI.** `Pivot` (orbit centre handle), `Walk` (walk-in start handle plus offset), `Shot` (a camera transform captured from the current viewport with one button), `Media` (images and videos assigned from the Content Browser selection with one button). Each slot can be cleared. In Play: tap a node, the camera blends to its Shot (or orbits its Pivot), WALK starts first-person at the Walk handle, MEDIA opens a gallery.
- **Project settings in one Data Asset** (`DA_ArchProject`): project name, start title, home view, theme colours. Add editor actions "Set Home View from Viewport" and "Preview Home View". Play opens with a title card, then flies to the home view.
- **Verify by playing after every step.** Add a node, press Play, check the label, menu entry, card and camera. This loop is how the workflow stays reliable at 25+ units.

## Build order

Work in this order. Each stage ends with a check the user can see.

1. **Project setup.** Games > Blank, C++ or Blueprint, target Desktop, Maximum quality. Turn on Lumen (GI and reflections), Nanite for heavy static meshes, Virtual Shadow Maps. Set the default map and a `GI_ArchApp` GameInstance that holds the loaded unit data. Check: empty level runs in PIE at target frame rate.
2. **Import and level structure.** Bring in the model with Interchange or Datasmith (glTF/FBX from Blender, or Datasmith for Revit/ArchiCAD/SketchUp). Split into levels or World Partition data layers: `L_Masterplan`, `L_Building_<id>`, `L_Interior_<type>`. Keep each apartment's floor/volume as a separate mesh named by unit ID (`UNIT_B1_0402`), because the selector highlights by name. Check: outliner shows one selectable mesh per unit.
3. **Environment.** Landscape and roads, vegetation (foliage tool or PCG), sky (Sky Atmosphere + Volumetric Clouds + Exponential Height Fog), one directional sun. Check: masterplan screenshot at noon.
4. **Node tree and data.** Build the editor panel, add the estate, areas, villas, rooms and amenities, fill the four slots and link each unit node to its row. See "Authoring model" and "Unit data". Check: Issues count is 0 and the row count in the app equals the sheet.
5. **Interaction systems.** Drill-down navigation, camera modes, dollhouse, unit selector, configurator, time of day and weather, photo mode. See "Systems". Check each with a PIE screenshot.
6. **UI.** UMG, touch first. See "Touch UI". Check at the real screen resolution and aspect ratio.
7. **Performance pass.** See "Performance". Check: `stat unit` and `stat gpu` numbers on the target hardware, not the dev PC.
8. **Package and deliver.** Offline Windows build, then Pixel Streaming if asked. See "Delivery".

Ship a demo build to the client after stage 5 and collect feedback before polishing. Commercial studios work in stages for a reason: layout and data changes are cheap before UI polish and expensive after.

## Unit data

- One `UStruct` (`FUnitRow`): `UnitID`, `Building`, `Floors`, `Bedrooms`, `Bathrooms`, `LivingAreaM2`, `PlotAreaM2`, `OutdoorAreaM2`, `Price`, `Status` (Available / Reserved / Sold), `Ownership` (freehold / leasehold), `LeaseYears`, `Completion`, `ExtraFacts` (string map for anything project-specific), `PlanImage`, `TourLevel`.
- The POI node links to its row by `RowId`. Values typed on the node are editor overrides only; the row wins at runtime so the sheet stays the single place to change prices.
- Store it in a DataTable imported from CSV so the editor build works offline.
- For live prices and status, let the app fetch a published Google Sheet as CSV over HTTP at startup (HTTP module in C++, or a runtime CSV/DataTable plugin from Fab), parse it into the same struct, and fall back to the baked DataTable when offline. Cache the last good download to `Saved/`.
- If a CRM is involved, put a small middle service between the CRM and the app that outputs the same CSV/JSON. Never put CRM credentials inside a packaged build.
- Colour code status consistently: available, reserved and sold each get one fixed colour used in the 3D highlight, list and legend.

## Systems

**Camera modes.** One `PlayerController` swaps pawns or camera components:
- Orbit (default for masterplan and building): spring arm around a target, pinch to zoom, one-finger drag to orbit, clamp pitch and distance so the user cannot go underground or lose the building.
- Walk: first-person character, collision on, eye height about 1.65 m, slow speed (about 1.4 m/s) for interiors.
- Third-person and free-fly: optional; free-fly for the sales agent only.
- Drone: free camera with altitude limits for the site.
- Blend between modes with `SetViewTargetWithBlend`. Store named camera presets (entrance, balcony view, lobby) as actors and list them in the UI.

**Unit selector.** On filter change, query the unit array, then set a Custom Primitive Data value or a dynamic material parameter on each unit mesh (highlight / dim / status colour). Avoid spawning new actors per filter change. Tapping a unit mesh opens its card (plan image, area, price, status, buttons for interior tour and view from window).

**Drill-down navigation.** Estate > area > villa > room, each level opening in turn, with labels on child nodes and a back/home button. Generated from the node tree.

**Dollhouse (floor by floor).** One `BP_ARCH_Dollhouse` actor per building, set up with a guided step card in the viewport that ticks off each step:
1. Set roof: pick the roof meshes. At runtime they slide or fade away over `RoofTime`.
2. Set zero: pick the ground floor level so floor heights are measured from it.
3. Add levels: one line per floor at its real height (for example F1 ±0.000, F2 +4.150, taken from the section drawing).
4. Set interior: pick the interior meshes that belong to the house.
5. Bake: assign every mesh to a floor by height. Highlight meshes that cross a floor line, because they would be cut. Let the user exclude a mesh with Ctrl-click (double-height glazing, stair voids) so it stays whole on every floor.
The card shows Ready only when all steps are done. In Play the visitor opens the house one floor at a time. For quick builds a material clip plane driven by one parameter is an acceptable fallback, but it cuts through furniture and glazing.

**Material configurator.** Group options per surface (floor, walls, kitchen, facade). Each option is a Material Instance. Swap with `SetMaterial` on tagged components, or use Variant Manager / Level Variant Sets for larger swaps. Keep separate option sets per interior type.

**Time of day and weather.** One actor holds a `TimeOfDay` float and drives sun rotation, sky light recapture, street-light emissive and fog density. Rain and snow as Niagara systems attached to the camera, plus a wetness parameter in a material parameter collection. Precompute a few presets (morning, noon, sunset, night) for the UI.

**Photo mode.** Hide UI, apply the current post-process, call a high-resolution screenshot (or Movie Render Queue for top quality) at fixed presets (HD, Full HD, 2K, 4K), optional logo overlay and aspect ratio. Save to a user folder and show a thumbnail.

## Touch UI

- Design for the real device: 4K touch tables and 1080p kiosks need different DPI scaling. Set DPI curve and test both.
- Minimum tap target about 10 mm on screen. No hover states as the only feedback.
- Gestures: drag orbits, pinch zooms, two-finger drag pans, double tap focuses. Also support mouse, keyboard and gamepad for desktop builds.
- Keep a persistent home button and an idle timeout that returns to an attract loop (slow orbit) after a few minutes.
- Text and prices come from the data, never typed into widgets.

## Performance

- Target 60 fps on the client's hardware. Commercial templates quote an RTX 4080-class GPU, 32 GB RAM and an i7/Ryzen 7 for full Lumen at 4K. Touch tables often ship with weak built-in PCs: ask early and plan for an external PC if needed.
- Use DLSS or TSR upscaling. Keep Nanite on static meshes, use HLODs for the masterplan, and stream interiors as separate levels.
- Profile with `stat unit`, `stat gpu`, `ProfileGPU` and Unreal Insights before guessing.

## Delivery

- **Offline app:** package Windows Shipping, test the .exe on a clean machine with no Unreal installed, and include a short instruction sheet. Disable the console and debug keys in Shipping.
- **Pixel Streaming:** use the Pixel Streaming 2 plugin (UE 5.5 and later) with Epic's Pixel Streaming Infrastructure signalling server. Check the docs for your engine version's launch arguments before writing them. Each concurrent viewer needs its own GPU instance, so cost scales with viewers; hosted platforms are the usual answer. Treat streaming as a complement to the offline app in the sales office, not a replacement.
- VR is a separate product; do not promise it from this build.

## Before saying it is done

Run the build on target hardware or the closest available, walk every UI path with touch input, change a price in the sheet and confirm the app shows it after restart, and attach screenshots of each camera mode and time preset.
