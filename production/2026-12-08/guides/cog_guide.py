"""CPU Blender blockout adapted from Thor Lunch Lab cog_blockout.py.

Procedural composition/motion guide only: not a calibrated vessel, fluid
solver, sail simulation, historical reconstruction or final FLUX image.
Run with blender --background --factory-startup --python this_file.
"""
import math
from pathlib import Path
import bpy
from mathutils import Vector

OUT=Path(__file__).resolve().parent
LENGTH=28.0
BEAM=8.0
FREEBOARD=2.4
PERSON_HEIGHT=1.75
WAVE_AMPLITUDE=.22
WAVE_LENGTH=42.0
WAVE_SPEED=4.0
BOAT_SPEED=.35
TIME=2.0
# A crest starts at the stern (x=-14) and travels along +x faster than the boat.
def water(x,y,t):
    return WAVE_AMPLITUDE*math.cos(2*math.pi*(x+LENGTH/2-WAVE_SPEED*t)/WAVE_LENGTH)+.04*math.sin(.16*y-.35*t)

def pose(x,t):
    stern=water(x-LENGTH/2,0,t);bow=water(x+LENGTH/2,0,t)
    port=water(x,-BEAM/2,t);starboard=water(x,BEAM/2,t)
    return (stern+bow)/2,math.atan2(stern-bow,LENGTH),math.atan2(starboard-port,BEAM)

bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
bpy.context.preferences.filepaths.save_version=0
s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=8;s.cycles.use_denoising=True;s.render.threads_mode='FIXED';s.render.threads=4;s.render.resolution_x=960;s.render.resolution_y=540;s.render.resolution_percentage=100;s.render.image_settings.file_format='PNG';s.world.color=(.50,.53,.54);s.view_settings.view_transform='Standard'
def mat(name,color):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True;m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*color,1);m.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.8;return m
wood=mat('Oak hull',(.25,.13,.075));deckmat=mat('Oak deck',(.50,.32,.18));canvas=mat('Open working sail',(.82,.77,.65));rope=mat('Rigging',(.12,.10,.075));sea_mat=mat('Sea',(.20,.34,.38));crewmat=mat('Anonymous crew',(.22,.27,.29));skin=mat('Proxy heads',(.63,.48,.35));dark=mat('Hatch and rails',(.18,.10,.06))
def mesh(name,verts,faces,material,parent=None):
    d=bpy.data.meshes.new(name);d.from_pydata(verts,[],faces);d.update();o=bpy.data.objects.new(name,d);s.collection.objects.link(o);o.data.materials.append(material);o.parent=parent;return o
def box(name,loc,scale,material,parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(material);o.parent=parent;return o
def spar(name,a,b,r,material,parent=None):
    a,b=Vector(a),Vector(b);v=b-a;bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=v.length,location=(a+b)/2);o=bpy.context.object;o.name=name;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();o.data.materials.append(material);o.parent=parent;return o
def person(i,x,y,z,parent):
    # Head at 1.75 m above the deck, not hero-scale proxies.
    for sign in (-1,1):box('Crew %02d leg'%i,(x,y+sign*.11,z+.37),(.18,.16,.74),crewmat,parent)
    box('Crew %02d torso'%i,(x,y,z+1.09),(.34,.38,.70),crewmat,parent)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=8,ring_count=4,radius=.15,location=(x,y,z+1.60));o=bpy.context.object;o.name='Crew %02d head'%i;o.data.materials.append(skin);o.parent=parent

def vessel(name,scale=1,crew=False):
    parent=bpy.data.objects.new(name,None);s.collection.objects.link(parent)
    outline=[(14,0),(11,2.5),(7,3.8),(-7,4),(-12,3.1),(-14,1.8),(-14,-1.8),(-12,-3.1),(-7,-4),(7,-3.8),(11,-2.5)]
    n=len(outline);verts=[(x,y,FREEBOARD) for x,y in outline]+[(x*.94,y*.78,-1.25) for x,y in outline]+[(x*.78,y*.08,-2.0) for x,y in outline];faces=[]
    for r in (0,1):
        for i in range(n):faces.append((r*n+i,r*n+(i+1)%n,(r+1)*n+(i+1)%n,(r+1)*n+i))
    mesh(name+' high-sided hull',verts,faces,wood,parent);mesh(name+' long working deck',[(x,y,FREEBOARD) for x,y in outline],[tuple(range(n))],deckmat,parent)
    for i,(x,y) in enumerate(outline):
        nx,ny=outline[(i+1)%n];spar('Rail',(x,y,3.35),(nx,ny,3.35),.075,dark,parent);spar('Rail post',(x,y,2.4),(x,y,3.35),.05,dark,parent)
    if crew: box('Sterncastle',(-10.9,0,3.15),(5.2,5.2,1.5),wood,parent)
    box('Hatch',(1.0,0,2.60),(4.0,2.4,.4),dark,parent)
    spar('Mast',(-.8,0,2.4),(-.8,0,17.5),.19,wood,parent);spar('Yard',(-.8,-5.7,15.6),(-.8,5.7,15.6),.12,wood,parent)
    vertices=[]
    for iz in range(7):
        for iy in range(13):
            yy=-5.4+iy*.9;zz=15.45-iz*1.35;xx=-.8+1.0*math.sin(math.pi*iy/12)*math.sin(math.pi*iz/6);vertices.append((xx,yy,zz))
    faces=[(iz*13+iy,iz*13+iy+1,(iz+1)*13+iy+1,(iz+1)*13+iy) for iz in range(6) for iy in range(12)];mesh('Full drawing square sail',vertices,faces,canvas,parent)
    for x,y in [(11,0),(-12,0),(-.8,-3.7),(-.8,3.7)]:spar('Standing rigging',(x,y,2.5),(-.8,0,17),.035,rope,parent)
    spar('Stern steering oar',(-13.5,-2.1,3.5),(-15,-3,-1),.12,wood,parent)
    if crew:
        positions=[(10,-1.4,2.4),(8,1.8,2.4),(6,-3,2.4),(5,3,2.4),(3,-2.9,2.4),(2.5,2.9,2.4),(.5,-3.1,2.4),(.5,3.1,2.4),(-2,-3,2.4),(-2,3,2.4),(-4,-2.8,2.4),(-4,2.8,2.4),(-6,-2.7,2.4),(-6,2.7,2.4),(-8,-2.2,2.4),(-8,2.2,2.4),(-10,-1.7,3.9),(-10,1.7,3.9),(-12,-1.7,3.9),(-12,1.7,3.9)]
        for i,pos in enumerate(positions,1):person(i,*pos,parent)
    parent.scale=(scale,scale,scale);return parent
cog=vessel('28m cog',crew=True)
target=vessel('Distant coaster',scale=.64);target.rotation_euler.z=.03
verts=[(-80+200*x/90,-65+130*y/60,0) for y in range(61) for x in range(91)];faces=[(y*91+x,y*91+x+1,(y+1)*91+x+1,(y+1)*91+x) for y in range(60) for x in range(90)];sea=mesh('Analytic water surface',verts,faces,sea_mat)
sea.shape_key_add(name='Basis')
wavekeys=[]
for name,fn in [('xcos',lambda x,y:WAVE_AMPLITUDE*math.cos(2*math.pi*(x+LENGTH/2)/WAVE_LENGTH)),('xsin',lambda x,y:WAVE_AMPLITUDE*math.sin(2*math.pi*(x+LENGTH/2)/WAVE_LENGTH)),('ysin',lambda x,y:.04*math.sin(.16*y)),('ycos',lambda x,y:.04*math.cos(.16*y))]:
    key=sea.shape_key_add(name=name);key.slider_min=-1;key.slider_max=1
    for i,(x,y,z) in enumerate(verts):key.data[i].co.z=fn(x,y)
    wavekeys.append(key)
s.render.fps=12;s.frame_start=1;s.frame_end=120
for frame in range(1,121):
    t=(frame-1)/12;x=BOAT_SPEED*t;h,pitch,roll=pose(x,t);cog.location=(x,0,h);cog.rotation_euler=(roll,pitch,0)
    target.location=(52+x,5,water(52+x,5,t))
    for ob in (cog,target):ob.keyframe_insert(data_path='location',frame=frame);ob.keyframe_insert(data_path='rotation_euler',frame=frame)
    omega=2*math.pi*WAVE_SPEED/WAVE_LENGTH
    for key,value in zip(wavekeys,[math.cos(omega*t),math.sin(omega*t),math.cos(.35*t),-math.sin(.35*t)]):key.value=value;key.keyframe_insert(data_path='value',frame=frame)
s.frame_set(25)
bpy.ops.object.light_add(type='SUN',location=(-20,-20,40));light=bpy.context.object;light.data.energy=2.0;light.rotation_euler=(.35,-.45,-.5)
s.world.use_nodes=True;s.world.node_tree.nodes.get('Background').inputs['Strength'].default_value=.8
bpy.ops.object.camera_add(location=(-34,-50,21));wide=bpy.context.object;wide.name='Wide';wide.data.lens=30;wide.rotation_euler=(Vector((12,1,5))-wide.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.object.camera_add(location=(-25,-43,3.5));side=bpy.context.object;side.name='Waterline';side.data.lens=38;side.rotation_euler=(Vector((0,0,6))-side.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.wm.save_as_mainfile(filepath=str(OUT/'cog-guide.blend'))
for cam,name in ((wide,'wide.png'),(side,'waterline.png')):
    s.camera=cam;s.render.filepath=str(OUT/name);bpy.ops.render.render(write_still=True)
print('GUIDE_READY',*pose(BOAT_SPEED*TIME,TIME))
