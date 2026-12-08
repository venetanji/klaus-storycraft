"""Empty council-room composition blockout. Blender CPU; no historical calibration.
Pattern adapted from ../cog-terra/cog_guide.py (box/material/camera helpers).
"""
from pathlib import Path
import bpy
from mathutils import Vector
OUT = Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)
bpy.context.preferences.filepaths.save_version = 0
s = bpy.context.scene
s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=16; s.cycles.use_denoising=True
s.render.threads_mode='FIXED'; s.render.threads=4
s.render.resolution_x=960; s.render.resolution_y=540; s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'; s.view_settings.view_transform='AgX'
s.world.use_nodes=True; s.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.32,.39,.48,1); s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.25

def mat(name,color,rough=.8,emission=None):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1); p.inputs['Roughness'].default_value=rough
    if emission: p.inputs['Emission Color'].default_value=(*color,1); p.inputs['Emission Strength'].default_value=emission
    return m
stone=mat('Warm grey stone',(.34,.32,.29)); mortar=mat('Dark joints',(.19,.18,.16)); oak=mat('Oak',(.23,.105,.045)); edge=mat('Dark oak edges',(.12,.057,.027)); paper=mat('Plain folded parchment',(.78,.70,.53)); glass=mat('Cool high window',(.42,.62,.75),emission=.8); wax=mat('Beeswax',(.69,.54,.31)); flame=mat('Flame', (1,.43,.08),emission=8)
def box(name,loc,scale,material):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material); return o
def cylinder(name,loc,radius,depth,material):
    bpy.ops.mesh.primitive_cylinder_add(vertices=12,radius=radius,depth=depth,location=loc); o=bpy.context.object; o.name=name; o.data.materials.append(material); return o
def aim(o,target): o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,kind,loc,power,color,size,target=None):
    bpy.ops.object.light_add(type=kind,location=loc); o=bpy.context.object; o.name=name; o.data.energy=power; o.data.color=color
    if kind=='AREA': o.data.shape='DISK'; o.data.size=size
    if target: aim(o,target)
    return o
# Room is 8 m wide (X), 9 m long (Y), 5 m high. Camera side is open.
box('Floor',(0,0,-.12),(8,9,.24),stone)
box('Back wall',(0,4.45,2.5),(8,.2,5),stone)
box('Left wall',(-3.95,0,2.5),(.2,9,5),stone)
box('Right wall',(3.95,0,2.5),(.2,9,5),stone)
# Thin joints suggest masonry without claiming a surveyed building.
for z in (.65,1.3,1.95,2.6,3.25,3.9,4.55): box('Back masonry seam',(0,4.337,z),(7.8,.012,.012),mortar)
for x in (-3.5,-2.5,-1.5,-.5,.5,1.5,2.5,3.5):
    for row in range(7): box('Back vertical joint',(x+(row%2)*.35,4.33,.325+row*.65),(.012,.012,.64),mortar)
# Window sits in front of solid wall as luminous plane: an illustrative opening, not constructed glazing.
box('High cool window',(0,4.29,3.45),(1.65,.04,1.9),glass)
for x in (-.86,0,.86): box('Window vertical mullion',(x,4.245,3.45),(.07,.07,2.0),edge)
for z in (2.46,3.44,4.44): box('Window horizontal mullion',(0,4.24,z),(1.8,.07,.07),edge)
for x in (-3,-1.5,0,1.5,3): box('Ceiling beam',(x,0,4.84),(.22,8.9,.27),edge)
# Table along Y; declaration at near (Margaret) end, lords' benches opposite/across sides.
for x in (-.48,0,.48): box('Oak table plank',(x,0,.79),(.47,4.0,.12),oak)
for x in (-.56,.56):
    for y in (-1.6,1.6): box('Table leg',(x,y,.37),(.18,.18,.74),edge)
for x in (-1.25,1.25):
    box('Long bench',(x,.30,.48),(.42,3.7,.12),oak)
    for y in (-1.2,1.8): box('Bench support',(x,y,.23),(.30,.14,.46),edge)
box('Far end bench',(0,2.38,.48),(1.5,.4,.12),oak)
for x in (-.58,.58): box('End bench support',(x,2.38,.23),(.14,.3,.46),edge)
# Two overlapping plain sheets form an explicit folded declaration, no invented writing.
p=box('Folded declaration lower',(0,-1.05,.864),(.57,.40,.018),paper); p.rotation_euler.z=.11
p=box('Folded declaration upper',(.02,-1.12,.877),(.54,.25,.012),paper); p.rotation_euler.z=.11
for x,y in ((-.46,.9),(.46,.9),(-.46,-.15),(.46,-.15)):
    cylinder('Candle',(x,y,.985),.045,.27,wax); cylinder('Candle flame',(x,y,1.145),.025,.08,flame)
    light('Candle glow','POINT',(x,y,1.2),13,(1,.48,.19),0)
light('Cool window light','AREA',(0,3.96,3.4),550,(.58,.73,1),2.4,(0,0,.7))
light('Soft camera side fill','AREA',(-1,-4.0,3.3),160,(.75,.77,.82),4,(0,0,1))
def camera(name,loc,target,lens):
    bpy.ops.object.camera_add(location=loc); o=bpy.context.object; o.name=name; o.data.lens=lens; aim(o,target); return o
wide=camera('Council wide',(-2.9,-4.0,2.1),(0,.50,1.55),28)
close=camera('Declaration angle',(1.8,-3.2,1.75),(0,-.20,1.0),38)
s.camera=wide
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'lund-guide.blend'))
for cam,name in ((wide,'council-wide.png'),(close,'declaration-angle.png')):
    s.camera=cam; s.render.filepath=str(OUT/name); bpy.ops.render.render(write_still=True)
