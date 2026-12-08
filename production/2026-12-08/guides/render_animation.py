"""Render the approved CPU guide scene to two separate PNG sequences."""
from pathlib import Path
import bpy
OUT=Path(__file__).resolve().parent
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.device='CPU';scene.cycles.samples=8
scene.render.threads_mode='FIXED';scene.render.threads=4
scene.render.resolution_x=960;scene.render.resolution_y=540;scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG';scene.render.fps=12
for camera_name,dirname in [('Wide','frames-wide'),('Waterline','frames-waterline')]:
    scene.camera=bpy.data.objects[camera_name]
    target=OUT/dirname;target.mkdir(exist_ok=True)
    for frame in range(1,121):
        scene.frame_set(frame);scene.render.filepath=str(target / ('frame-%04d.png'%frame))
        bpy.ops.render.render(write_still=True)
