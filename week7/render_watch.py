"""Render a sightline study using the existing student model, Blender 5.2.
blender --background --factory-startup --python week7/render_watch.py
"""
from pathlib import Path
import sys
import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "week8" / "scene"))
import build_bridge as ship

bpy.ops.wm.read_factory_settings(use_empty=True)
ship.build_materials()
ship.build_ship()
ship.build_night()
scene = bpy.context.scene
scene.render.engine = "CYCLES"
scene.cycles.samples = 24
scene.cycles.use_denoising = True
scene.cycles.device = "CPU"
scene.render.threads_mode = 'FIXED'
scene.render.threads = 6
scene.view_settings.view_transform = "AgX"
scene.view_settings.exposure = 1.65
scene.render.resolution_x, scene.render.resolution_y = 1280, 720
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "JPEG"
scene.render.image_settings.quality = 94
# Q7425, Q7426, Q7428, Q7438. Bearing is starboard (-Y).
# Optical stand-ins at a compressed range. Angular sizes are exaggerated.
white = ship.material("distant white", (1,.84,.54), emission=(1,.84,.54),strength=14)
red = ship.material("port light", (.9,.02,.01), emission=(1,.02,.01),strength=16)
amber = ship.material("after glow", (.9,.57,.18), emission=(1,.6,.23),strength=4)
ship.sphere("masthead", .70, (1,-380,5.5),mat=white)
ship.sphere("red side", .54, (3,-380,1),mat=red)
for k in range(4):
    ship.sphere("aft light", .38, (-3-k*1.3,-380,.3),mat=amber)
# Camera and lighting are interpretive. No name or identifiable hull is drawn.
data=bpy.data.cameras.new("watch")
data.lens=23
cam=bpy.data.objects.new("watch",data)
cam.location=(-.56,.52,1.67)
cam.rotation_euler=ship.look_rotation(cam.location,(.38,-3.6,.88))
bpy.context.collection.objects.link(cam)
scene.camera=cam
scene.render.filepath=str(HERE/"watch.jpg")
bpy.ops.render.render(write_still=True)
