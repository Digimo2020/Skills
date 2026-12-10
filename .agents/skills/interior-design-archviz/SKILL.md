---
name: interior-design-archviz
description: Use in any project with interior or architectural 3D work (Blender, Unreal, three.js, renders, walkthroughs): room layout, furniture scale and clearances, lighting levels and colour temperature, materials, style, render composition.
---

# Interior design for 3D archviz

Use this whenever you furnish, light, colour or frame an interior (or a terrace or garden seen from inside) in a 3D scene, whatever the project. It gives the design judgement; the build steps live in `archviz-blender-unreal-pipeline`, `global-3d-architectural-blender-rules`, `ue5-interactive-archviz-app` and `web-3d-interactive-archviz`. Work in metres and millimetres at real scale.

Adapted from `interior-design-expert` and `photo-composition-critic` in curiositech/some_claude_skills (MIT, Erich Owens).

## Order of work

1. Read the plan: room sizes, door swings, windows, ceiling heights, which way the sun comes in.
2. Draw circulation paths before placing any furniture.
3. Place the anchor piece of each room (bed, sofa, dining table, kitchen island), then the rest, checking clearances below.
4. Pick a style and a palette of 3 to 5 colours plus 2 or 3 materials.
5. Light in layers. Check day and evening.
6. Frame the hero shots and review them with the composition checklist.

## Space planning (real-world numbers)

- Circulation: main paths 900 to 1200 mm, paths between furniture 600 to 900 mm, squeeze points 450 mm minimum and never on a daily route.
- Sofa to coffee table 450 to 500 mm. Coffee table about two thirds of sofa length.
- Dining chair push-back 900 mm from table edge to wall or obstacle. Allow about 600 mm of table edge per seat.
- Bed: 600 mm minimum on each used side, 900 mm at the foot if it is a path.
- Kitchen: 1000 to 1200 mm between counter runs or counter and island. Counter height about 900 mm, upper cabinets start about 500 to 600 mm above the counter.
- Desk area 900 x 900 mm for the chair.
- Wardrobe or closet: 750 mm clear in front, more for swing doors.
- Wheelchair-accessible units: 1500 mm turning circle, 800 mm clear doors.
- Rugs: at least the front legs of every seat in the group sit on the rug. Leave 300 to 450 mm of floor showing at the room edges.
- Art: centre at about 1450 to 1550 mm above the floor. Over a sofa, about two thirds of the sofa width.
- Eye height for walkthrough cameras about 1600 to 1700 mm standing, 1150 to 1200 mm seated.

Scale mistakes are the most common reason a render "feels off". Measure every imported furniture asset against a known size (door 2100 mm high, kitchen counter 900 mm) before placing it.

## Lighting

Layer it: ambient (most of the light), task (2 to 3 times ambient on the work surface), accent (3 to 5 times ambient on the feature), plus daylight.

Target illuminance (IES ranges, lux):

| Space | Lux |
|---|---|
| Living, general | 150 to 300 |
| Reading or detail work | 300 to 500 |
| Kitchen counters | 300 to 750 |
| Bathroom vanity (on the face) | 300 to 500 |
| Bedroom, general | 50 to 150 |
| Hallway | 50 to 100 |
| Dining, ambient | 100 to 200 |

Colour temperature: warm 2700 to 3000 K for evening living and bedrooms, 3000 to 4000 K for kitchens and bathrooms, 4000 to 5000 K for offices. Do not mix very different temperatures in one view unless it is deliberate (for example warm interior against blue dusk).

In 3D:
- Use real fixture values. In Unreal, set lights to physical units (lumens or candela) and use IES profiles for spots and downlights; check with the exposure fixed, not auto. In Blender, use watts converted from fixture lumens and IES textures where available.
- Daylight first, then artificial. Show each room by day and at dusk; dusk interiors sell.
- Avoid a single overhead source. Add lamps, under-cabinet strips, cove light or picture lights so the room has depth.
- Keep contrast comfortable: no black holes and no blown windows in a hero shot.

## Colour and materials

- Pick a dominant neutral (about 60 percent), a secondary (30 percent) and an accent (10 percent).
- Real paint colours shift with light (metamerism). Check the palette under both daylight and 2700 K before presenting it.
- Use real-world material values: wood and fabric roughness high, no pure black or pure white albedo, visible texture scale correct to the metre (a 200 mm floorboard must read as 200 mm).
- Match exterior and interior: the facade material or floor can continue onto the terrace to tie inside and outside together.

## Styles (short reference)

- Scandinavian: light oak, white and warm grey, linen and wool, lots of daylight, little ornament.
- Japandi: low furniture, natural wood and stone, earth tones, negative space, paper or linen shades.
- Mid-century modern: walnut, tapered legs, mustard, teal and olive, organic curves.
- Contemporary Mediterranean (common in Portuguese and coastal villas): lime plaster, terracotta or stone floors, oak or rattan, white and sand tones, arches, shaded terraces.
- Modern luxury: large-format stone, brushed metal, fluted wood, dark accents, cove and linear lighting.
- Maximalist: layered pattern and colour, gallery walls, many lamps; still keep circulation clear.

Keep one style per unit type in a sales app, so the configurator swaps palettes within that style.

## Render and camera composition

Before showing a still or a saved camera (Shot slot), check:
1. First look: where does the eye land? It should land on the selling feature (view, island, double-height void).
2. Verticals vertical. Use a level camera or shift lens; no converging walls in interiors.
3. Lens: about 24 to 35 mm full-frame equivalent for interiors; wider only for very small rooms, and never so wide that furniture stretches at the edges.
4. Height: about 1200 to 1600 mm, slightly lower for living rooms to show depth.
5. Depth: foreground, middle and background layers. A plant or chair edge in the foreground helps.
6. Edges: nothing important cut by the frame, no half-objects at the border, no light fixture growing out of a head of a person.
7. Light: windows not blown out, shadows with detail, colour temperature consistent.
8. Story: the room looks lived in but not messy (a book, a throw, a cup), never empty and never cluttered.

## Rules

- Never change structure, walls or openings to make a layout work. Report the conflict; structure belongs to the architect.
- Building code and licensing limits come first (see `archviz-pt-licensing-review` for Portuguese projects).
- Say which numbers are rules of thumb. Lighting design for construction needs a lighting calculation (for example DIALux), not these ranges.
- Verify in the scene: measure, screenshot, and state the clearance or lux value you checked.
