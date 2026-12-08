"""Kinematic cask contact study. CPU-only Blender, no physics simulation."""
from pathlib import Path
import math
import bpy
from mathutils import Vector
OUT=Path(__file__).resolve().parent
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
bpy.context.preferences.filepaths.save_version=0
s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=4; s.cycles.use_denoising=True
s.render.threads_mode='FIXED'; s.render.threads=4
s.render.resolution_x=640; s.render.resolution_y=360; s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG'; s.render.fps=12; s.frame_start=1; s.frame_end=60
s.view_settings.view_transform='AgX'; s.world.use_nodes=True; s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.5

def mat(name,c):
    m=bpy.data.materials.new(name); m.diffuse_color=(*c,1); m.use_nodes=True; p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*c,1); p.inputs['Roughness'].default_value=.85; return m
wood=mat('Cask staves',(.40,.22,.105)); end=mat('Cask end grain',(.55,.34,.17)); dark=mat('Stave seams',(.16,.075,.035)); hoop=mat('Wooden hoops',(.68,.47,.25)); deck=mat('Gangway boards',(.29,.20,.12)); brace=mat('Cross reinforcement',(.18,.11,.06)); hemp=mat('Hemp line',(.63,.52,.34)); mark=mat('Fork mark',(.07,.045,.025))
def box(name,loc,scale,material):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc); o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material); return o
def cylinder(name,loc,r,depth,material,verts=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=depth,location=loc); o=bpy.context.object; o.name=name; o.data.materials.append(material); return o
def bar(name,a,b,r,material):
    a,b=Vector(a),Vector(b); v=b-a; o=cylinder(name,(a+b)/2,r,v.length,material,12); o.rotation_euler=v.to_track_quat('Z','Y').to_euler(); return o
def aim(o,target): o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
# Axis X is travel; three independent ramp boards and transverse reinforcement.
slope=.10; ramp_angle=-math.atan(slope)
boards=[]
for y in (-.34,0,.34):
    o=box('Reinforced gangway board',( -.55,y,.28),(2.9,.31,.10),deck); o.rotation_euler.y=ramp_angle; boards.append(o)
for x in (-1.65,-.7,.25): box('Underside cross brace',(x,0,.16+slope*(x+.55)),(.16,1.2,.12),brace)
# Hold deck begins beyond ramp, level with its high end.
for y in (-.36,0,.36): box('Hold floor',(1.05,y,.425),(1.3,.34,.10),deck)
box('Boat hold rim',(1.64,.0,.43),(.18,1.6,.42),brace)
bar('Fixed mooring line',(1.64,.66,.66),(2.08,1.35,.45),.025,hemp)
# Low chock immediately in front of stationary cask at final position.
chock=box('Low safety chock',(1.40,0,.51),(.13,1.05,.14),hoop)
root=bpy.data.objects.new('Rolling cask root',None); s.collection.objects.link(root)
def parent(o): o.parent=root; return o
body=parent(cylinder('Plain cylindrical cask',(0,0,0),.43,.74,wood)); body.rotation_euler.x=math.pi/2
for y in (-.38,.38):
    o=parent(cylinder('Cask end',(0,y,0),.414,.022,end)); o.rotation_euler.x=math.pi/2
for y in (-.27,.27):
    o=parent(cylinder('Wooden hoop',(0,y,0),.438,.055,hoop)); o.rotation_euler.x=math.pi/2
# Thin stave lines and Y-shaped mark stay attached to the rotating cask.
for i in range(16):
    t=2*math.pi*i/16; parent(bar('Stave seam',(.432*math.sin(t),-.34,.432*math.cos(t)),(.432*math.sin(t),.34,.432*math.cos(t)),.005,dark))
y=-.395
for a,b in [((0,y,-.18),(0,y,.06)),((0,y,.06),(-.16,y,.20)),((0,y,.06),(.16,y,.20))]: parent(bar('Fork mark',a,b,.015,mark))
# Fixed hold-side anchor hauls the centre of the visible end face uphill.
anchor=Vector((2.1,-.42,1.7)); initial_end=Vector((-1.32,-.42,.75))
rope=bar('Taut hauling line',anchor,initial_end,.025,hemp)
rope_length=(initial_end-anchor).length
# The sampled kinematic path uses arc length on the slope then the level hold.
r=.438; x0=-1.32; transition=.82; xend=.96
for frame in range(1,61):
    t=(frame-1)/59; u=min(1,t/.86); u=u*u*(3-2*u); x=x0+(xend-x0)*u
    # Four millimetres of shallow rigid-board dip at mid-crossing; returns to rest.
    dip=.004*math.sin(math.pi*u); z=(.28+slope*(min(x,transition)+.55)+.05+r)-dip if x<transition else .475+r
    distance=(min(x,transition)-x0)*math.sqrt(1+slope*slope)+max(0,x-transition)
    root.location=(x,0,z); root.rotation_euler=(0,distance/r,0)
    root.keyframe_insert(data_path='location',frame=frame); root.keyframe_insert(data_path='rotation_euler',frame=frame)
    for o in boards:
        o.location.z=.28-dip; o.keyframe_insert(data_path='location',frame=frame)
    a=anchor; b=Vector((x,-.42,z)); v=b-a
    rope.location=(a+b)/2; rope.rotation_euler=v.to_track_quat('Z','Y').to_euler(); rope.scale.z=v.length/rope_length
    rope.keyframe_insert(data_path='location',frame=frame); rope.keyframe_insert(data_path='rotation_euler',frame=frame); rope.keyframe_insert(data_path='scale',frame=frame)
# Soft daylight, tight enough to see route and landing.
bpy.ops.object.light_add(type='AREA',location=(-2,-3,5)); key=bpy.context.object; key.data.energy=500; key.data.size=4; aim(key,(0,0,.5))
bpy.ops.object.camera_add(location=(3.3,-6.6,3.0)); cam=bpy.context.object; cam.name='Contact camera'; cam.data.lens=37; aim(cam,(0,0,.8)); s.camera=cam
s.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'cask-contact.blend'))
s.frame_set(25); s.render.filepath=str(OUT/'cask-still.png'); bpy.ops.render.render(write_still=True)
s.render.filepath=str(OUT/'frames'/'frame-'); bpy.ops.render.render(animation=True)
