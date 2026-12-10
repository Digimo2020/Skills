---
name: "plot-map-to-3d-cad"
description: "Analyze a Google Maps location or plot coordinates to gather site context and terrain notes, and produce CAD/3D drawing specs and starter scripts (DXF or 3D massing)."
---

# Plot Map to 3D / CAD Skill

## When to Use
Use this skill when the user provides a Google Maps URL, latitude/longitude, address, or plot description and wants site analysis plus instructions or scripts to start a 2D/3D CAD or 3D modelling file.

## Inputs to Extract First
1. **Location anchor:** latitude/longitude, plus code, address, or Google Maps URL.
2. **Plot / AOI scope:** parcel boundary (if known), radius or bounding box (e.g. 100–500 m context), and target units (metric/imperial).
3. **Deliverable target:** 2D site plan (`.dxf`), 3D massing/terrain model, or visualization context, plus target software (AutoCAD, CADCraft, Blender, Unreal).

## Workflow
1. **Normalize and verify location:** convert the link or address to decimal degrees (`lat`, `lon`) and flag any ambiguity or missing plot polygon.
2. **Site and context analysis:** summarize
   - road network, access points, adjacent parcels and land use;
   - terrain/elevation profile and slope (note where official survey, LiDAR or cadastral data is needed vs. approximate map data);
   - surrounding building massing and setback clues from aerial or street views.
3. **CAD / 3D layer and drawing plan:** define standard layers and datum conventions, e.g. `0_SITE_BOUNDARY`, `TOPO_CONTOURS`, `ROADS_CURBS`, `ADJACENT_BUILDINGS`, `VEGETATION_TREES`, `ANNOTATIONS`, with origin `(0,0,0)` documented.
4. **Starter script (when requested):** output a clean, runnable script (e.g. Python with `ezdxf` for DXF layers/polylines, or a Blender Python mesh script) with clear placeholders where survey coordinates or heights must go.
5. **Accuracy guardrails:** state clearly what is approximated from map data and what must be verified from official surveys or architectural drawings.

## Google Maps Platform data for site work

When the work needs real Google Maps data rather than reading a link, use the official Google Maps Platform APIs, and load the `google-maps-platform` skill (googlemaps/agent-skills) if it is installed: it routes to the current, non-deprecated product docs. Never invent coordinates, addresses or heights from memory.

| Need | Product |
|---|---|
| Address or link to lat/lon, and back | Geocoding API |
| Ground heights on a grid or along a road profile | Elevation API (approximate; not a survey) |
| Aerial or satellite underlay for the site plan | Maps Static API or Map Tiles API (2D tiles) |
| Real 3D context (surrounding buildings, trees, terrain) | Map Tiles API, Photorealistic 3D Tiles: in Unreal via Cesium for Unreal; in Blender via a 3D Tiles add-on |
| Roof planes, building heights, sun exposure | Solar API (building insights and data layers, including a surface model where covered) |
| Nearby amenities for a sales app (schools, beaches, golf, transport) | Places API (New) |
| Travel times shown in a location page | Routes API |

- **API key:** read it from an environment variable or the project's `.env`, never hardcode it or paste it into chat. Restrict it to the APIs used and to the app or IP. A free Maps Demo Key works for prototypes.
- **Terms:** Google Maps Platform terms apply, and EEA terms apply to projects billed in Portugal or elsewhere in the EEA. Do not scrape Google Maps pages or save Maps content beyond what the terms allow. Photorealistic 3D Tiles have caching and attribution rules: keep them streamed with the required attribution, and do not bake them into a delivered model as if they were your own survey. Check the current policies before shipping.
- **Use map data as context only.** Design geometry for the plot itself comes from the survey (topographic levantamento), cadastre and approved drawings. In Portugal, cross-check with the municipal PDM and national open data from DGT where available. Hand the plot polygon and levels to `archviz-blender-unreal-pipeline`; for licensing limits use `archviz-pt-licensing-review`.
