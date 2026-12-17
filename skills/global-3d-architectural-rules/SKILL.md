---
name: global-3d-architectural-rules
description: Use for ANY 3D, Blender (MCP), archviz, Unreal or interactive-scene work in any project or repository. Enforces zero overlapping or coplanar meshes on any axis (no Z-fighting), explicit Z layer heights and 2 mm X/Y clearances, exact CAD fidelity, clean asset/add-on workflow, bpy hygiene checks and measuring before and after every step.
---

# Global 3D Architectural & Blender MCP Rules

> **Purpose:** Enforce strict geometric hygiene, zero Z-fighting, exact CAD/architectural fidelity, and clean asset/add-on workflows across all AI-assisted 3D projects (Blender MCP, renders, interactive experiences, and game engines).

---

## 1. Zero Z-Fighting & Non-Coplanar Geometry Mandate (CRITICAL)

Never allow two distinct meshes or faces to share the exact same world or local coordinate plane ($X$, $Y$, or $Z$). Overlapping coplanar surfaces cause severe viewport flickering, render artifacts, and physics/shader errors in real-time engines (Unreal, Unity, WebGL).

### Mandatory Elevation ($Z$-Axis) Layer Hierarchy
Every horizontal architectural and site layer **must** maintain a strict, explicit vertical offset ($\Delta Z$). Never leave layered surfaces at $Z = 0.000\text{ m}$.

* **Base Terrain / Context Ground:** $Z = -0.500\text{ m}$ (or depressed beneath roads/plots)
* **Sub-base / Site Grading:** $Z = -0.150\text{ m}$
* **Asphalt Roads / Vehicular Paths:** $Z = 0.000\text{ m}$ (Reference Datum)
* **Road Markings / Painted Lines / Decals:** $Z = +0.003\text{ m}$ ($3\text{ mm}$ minimum offset above road mesh)
* **Sidewalks / Curbs / Pedestrian Walkways:** $Z = +0.150\text{ m}$ (with vertical curb geometry bridging $0.000\text{ m}$ to $+0.150\text{ m}$)
* **Site Hardscape / Plazas / Pool Decks:** $Z = +0.160\text{ m}$ (must never intersect or sit coplanar with sidewalks)
* **Building Finished Floor Level (FFL - Ground Floor):** $Z = +0.300\text{ m}$ (minimum $150\text{ mm}$ step up from exterior hardscape)
* **Interior Floor Finishes (Tile, Wood, Carpet):** Must sit $+0.005\text{ m}$ to $+0.015\text{ m}$ above the structural slab, never coplanar with the slab top face.
* **Water Surfaces (Pools, Fountains):** Must sit at least $-0.050\text{ m}$ below pool coping and $+0.020\text{ m}$ above the pool basin floor.

### Mandatory Horizontal ($X / Y$-Axis) Clearance Rules
* **Adjacent Walls & Partitions:** Never overlap wall end-caps or place two walls back-to-back on the same $X$ or $Y$ plane. Maintain a minimum $0.002\text{ m}$ ($2\text{ mm}$) physical separation or cleanly boolean/join them into a single manifold mesh.
* **Window & Door Frames:** Frames must sit recessed inside structural wall openings with a minimum $0.002\text{ m}$ reveal/clearance. Glass panes must never touch or share coordinates with frame mullions.
* **Trim, Baseboards, & Cladding:** Exterior cladding and interior skirting boards must offset outward from the structural wall face by their true physical thickness (e.g., $+0.015\text{ m}$ to $+0.050\text{ m}$), never flush at $0.000\text{ m}$.
* **No Boolean Overlap Leftovers:** Whenever cutting openings (roads into terrain, windows into walls, pools into decks), delete or hide cutter objects immediately and verify no duplicate faces remain in the exact same coordinates.

---

## 2. CAD & Architectural Drawing Fidelity

All 3D modeling must strictly follow the provided architectural CAD drawings (`.dwg`, `.dxf`, `.pdf` plans, sections, and elevations). **Do not eyeball proportions or guess dimensions.**

1. **Unit & Scale Setup:**
   * Set Blender Scene Units to **Metric (Meters)** with Unit Scale $= 1.0$.
   * Verify imported CAD linework against known reference dimensions (e.g., standard door width $= 0.90\text{ m}$, floor-to-floor height, property boundary length) before building any 3D geometry.
2. **Plan, Section & Elevation Cross-Checking:**
   * **Floor Plans:** Extract exact wall thicknesses, structural grid lines, door swing directions, window widths, and room boundaries.
   * **Sections:** Extract exact slab thicknesses, Finished Floor Levels (FFL), ceiling heights, parapet heights, stair riser/tread counts, and terrain slope grades.
   * **Elevations:** Extract exact window sill heights, lintel heights, facade articulation, roof overhangs, and exterior materiality.
3. **Architectural Detailing Standards:**
   * **Walls:** Build with true structural thickness (e.g., $0.20\text{ m}$ exterior, $0.10\text{ m}–0.15\text{ m}$ interior). Never use single-sided planes for walls.
   * **Doors & Windows:** Model distinct frames, sills, thresholds, and glazing. Doors in interactive/game scenes must have their origin/pivot placed precisely at the hinge edge so they rotate cleanly.
   * **Stairs & Ramps:** Follow exact CAD tread depth and riser height; ensure top and bottom landings connect cleanly without Z-fighting adjacent slabs.

---

## 3. Blender Extensions & Asset Library Workflow

Use Blender's native tools and verified extensions properly to guarantee clean topology, accurate UVs, and optimized performance:

* **BlenderKit / Asset Libraries (PolyHaven, etc.):**
  * Always import assets at real-world scale ($1:1$ metric).
  * Immediately apply scale (`Ctrl + A` -> *Apply Scale*) if any asset is resized.
  * Check imported materials and textures; pack or link textures cleanly and remove unused duplicate material slots (`.001`, `.002`).
  * For vegetation (trees, shrubs, grass), use **Geometry Nodes** or instanced collections (`Alt + D`) rather than heavy duplicated meshes, and snap roots slightly below terrain ($Z - 0.02\text{ m}$) so nothing floats.
* **Architectural Add-ons (Archipack / Archimesh / CAD Transforms):**
  * Use CAD snapping (`Vertex`, `Edge`, `Increment`) for all architectural alignment.
  * Convert parametric add-on objects to clean, manifold meshes before final export to game engines or interactive viewers.

---

## 4. Mesh Hygiene & Game/Render Readiness

Before finishing any modeling phase or running a render/export, the AI agent must run a verification check via Blender Python (`bpy`) to enforce:

1. **Applied Transforms:** All static architectural meshes must have `Location` intentional, `Rotation = (0, 0, 0)`, and `Scale = (1, 1, 1)`.
2. **Consistent Face Normals:** Recalculate normals outside (`Shift + N`) on all meshes. Backface culling must never reveal inside-out walls or roofs.
3. **No Duplicate/Overlapping Geometry:** Run *Merge by Distance* (`0.001 m` threshold) on generated meshes to eliminate overlapping vertices and zero-area faces.
4. **Organized Outliner Hierarchy:** Group all objects into strict collections:
   * `01_CAD_Reference` (Hidden from render)
   * `02_Site_Terrain_Roads`
   * `03_Architecture_Structure` (Sub-collections per floor: `Level_00`, `Level_01`, `Roof`)
   * `04_Doors_Windows`
   * `05_Landscape_Foliage`
   * `06_Lighting_Cameras`

---

## 5. AI Execution Protocol (Before & After Every Tool Call)

1. **Measure First:** Query bounding boxes and $Z$-coordinates of existing neighboring objects before placing a new mesh.
2. **Verify Clearances:** Programmatically assert that `abs(obj_a.z - obj_b.z) >= 0.003` whenever two horizontal surfaces overlap in $X/Y$ space.
3. **Visual Inspection:** Capture a viewport screenshot after major structural steps to confirm zero flickering, zero floating geometry, and accurate alignment with the CAD underlay.
---

## 6. Verification standard used in practice
* Run a scene-wide coplanar scan on TRIANGLES with normals computed from the vertices (n-gons and Blender's stored normals hide overlaps on slightly tilted or non-planar faces). Scripts: `scripts/export_tris.py` (run inside Blender: `export_tris(path)`) then `python3 scripts/scan_overlaps.py tris.json out.json 0.010 0.003` (needs numpy + shapely). Check every face, any orientation, same-facing faces within 10 mm and overlapping more than 5 cm2, between objects and inside one object). A version is only done when the scan reports **0 pairs**. Report the before and after numbers.
* Prefer real height steps of 10 mm or more between visible stacked surfaces (markings, paint zones, finishes) so they never flicker at distance in Unreal.
* Delete faces that can never be seen (bottoms resting on slabs or ground, faces sandwiched against another solid) instead of keeping coincident pairs.
* Where CAD levels differ from the example heights above, the CAD wins; keep the same offset logic.
