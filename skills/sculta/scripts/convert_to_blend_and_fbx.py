import os
import sys
import bpy

# Parse args after '--'
argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
if len(argv) < 3:
    print("Usage: blender --background --factory-startup --python convert_to_blend_and_fbx.py -- <input.glb> <out.blend> <out.fbx>")
    sys.exit(2)

in_glb, out_blend, out_fbx = [os.path.abspath(p) for p in argv[:3]]

# 1. Start from an empty scene and import the GLB (which Sculta exports in meters, Y-up -> Blender Z-up)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=in_glb)

# 2. Configure Blender unit scale for millimeter-scale CAD work (1 BU = 1 m, displayed in mm)
scene = bpy.context.scene
scene.unit_settings.system = "METRIC"
scene.unit_settings.length_unit = "MILLIMETERS"
scene.unit_settings.scale_length = 1.0

# Adjust viewport clipping for small mm-scale assemblies if any 3D view exists
for window in bpy.context.window_manager.windows:
    for area in window.screen.areas:
        if area.type == "VIEW_3D":
            for space in area.spaces:
                if space.type == "VIEW_3D":
                    space.clip_start = 0.001
                    space.clip_end = 100.0

# 3. Save .blend
os.makedirs(os.path.dirname(out_blend), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=out_blend)
print(f"Saved Blender file: {out_blend}")

# 4. Export .fbx with clean metric scale
os.makedirs(os.path.dirname(out_fbx), exist_ok=True)
bpy.ops.export_scene.fbx(
    filepath=out_fbx,
    use_selection=False,
    global_scale=1.0,
    apply_unit_scale=True,
    apply_scale_options="FBX_SCALE_ALL",
    use_space_transform=True,
    bake_space_transform=True,
    axis_forward="-Z",
    axis_up="Y",
    object_types={"MESH"},
    mesh_smooth_type="FACE",
)
print(f"Saved FBX file: {out_fbx}")

# 5. Verify FBX round-trip dimensions & mesh count
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=out_fbx)
meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
print(f"Verified FBX import: {len(meshes)} mesh objects")
for obj in sorted(meshes, key=lambda o: o.name):
    dims_mm = [round(d * 1000.0, 2) for d in obj.dimensions]
    mats = [m.name for m in obj.data.materials if m]
    print(f"  - {obj.name}: size_mm={dims_mm}, materials={mats}")
