"""Realistic 4 x 3 m bedroom for the Arki-Boy Reels, rendered with Blender Cycles.
python room.py OUT STAGE WIDTH SPP CAM...   STAGE: floor | block | plaster | done:K
done:0 is the painted room with door and window; K adds curtains, wardrobe, bed, night table, drawing, plant, lamp; 8 lights the lamp.
Plaster, oak and cloth come from the Blender Motion Graphics Skill by Seif Hashish (MIT), in .claude/skills.
Each CAM is az,el,R,tx,ty,tz in the same axes as the CAD pass (y up, z towards the viewer).
Several cameras give OUT-0000.png, OUT-0001.png and so on; one gives OUT."""
import bpy,sys,math,random,time,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../.claude/skills/blender-motion-graphics/blender'))
from surfaces import plaster,oak as oakS,cloth
out,stage,W,spp=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]);cams=[tuple(map(float,c.split(','))) for c in sys.argv[5:]]
stage,_,KN=stage.partition(':');KN=int(KN or 8);random.seed(4);D=bpy.data;S=bpy.context.scene
for o in list(D.objects):D.objects.remove(o,do_unlink=True)
def mat(name,col,rough=.5,build=None,**k):
    m=D.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    if build:build(m.node_tree,n,m.node_tree.links,b)
    return m
def lin(h):
    c=[int(h[i:i+2],16)/255 for i in(0,2,4)];return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
def ramp(n,stops):
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for x,(p,c) in zip(e,stops):x.position=p;x.color=(*c,1)
    return r
def bump(n,l,b,src,s,d=.01):
    q=n.new('ShaderNodeBump');q.inputs['Strength'].default_value=s;q.inputs['Distance'].default_value=d;l.new(src,q.inputs['Height']);l.new(q.outputs[0],b.inputs['Normal'])
def tileM(t,n,l,b):
    # soft veined porcelain; every tile gets its own patch of the pattern
    g=n.new('ShaderNodeNewGeometry');o=n.new('ShaderNodeObjectInfo');v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY_ADD';l.new(g.outputs['Position'],v.inputs[0]);v.inputs[1].default_value=(1,1,1);cb=n.new('ShaderNodeCombineXYZ');mu=n.new('ShaderNodeMath');mu.operation='MULTIPLY';mu.inputs[1].default_value=37;l.new(o.outputs['Random'],mu.inputs[0]);l.new(mu.outputs[0],cb.inputs[0]);l.new(mu.outputs[0],cb.inputs[2]);l.new(cb.outputs[0],v.inputs[2])
    x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=2.1;x.inputs['Detail'].default_value=11;x.inputs['Roughness'].default_value=.62;x.inputs['Distortion'].default_value=.55;l.new(v.outputs[0],x.inputs['Vector']);r=ramp(n,[(.30,lin('c6c1b7')),(.46,lin('ddd9d0')),(.5,lin('cbc6bb')),(.55,lin('e4e0d8'))]);l.new(x.outputs[0],r.inputs[0])
    h=n.new('ShaderNodeHueSaturation');q=n.new('ShaderNodeMapRange');q.inputs[3].default_value=.86;q.inputs[4].default_value=1.05;l.new(o.outputs['Random'],q.inputs[0]);l.new(q.outputs[0],h.inputs['Value']);l.new(r.outputs[0],h.inputs['Color']);l.new(h.outputs[0],b.inputs['Base Color'])
def woodM(a,c,sc=1.):
    def f(t,n,l,b):
        g=n.new('ShaderNodeTexCoord');m=n.new('ShaderNodeMapping');m.inputs['Scale'].default_value=(9*sc,9*sc,.9*sc);l.new(g.outputs['Object'],m.inputs[0]);x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=2.4;x.inputs['Detail'].default_value=8;x.inputs['Distortion'].default_value=.7;l.new(m.outputs[0],x.inputs['Vector']);r=ramp(n,[(.32,lin(a)),(.68,lin(c))]);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);bump(n,l,b,x.outputs[0],.15,.004)
    return f
def noiseM(a,c,sc,bs=.2,bd=.004,det=6):
    def f(t,n,l,b):
        g=n.new('ShaderNodeNewGeometry');x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=sc;x.inputs['Detail'].default_value=det;l.new(g.outputs['Position'],x.inputs['Vector']);r=ramp(n,[(.35,lin(a)),(.65,lin(c))]);l.new(x.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);bump(n,l,b,x.outputs[0],bs,bd)
    return f
def chbM(axis):
    # 40 x 20 cm concrete hollow blocks with mortar joints
    def f(t,n,l,b):
        g=n.new('ShaderNodeNewGeometry');s=n.new('ShaderNodeSeparateXYZ');c=n.new('ShaderNodeCombineXYZ');l.new(g.outputs['Position'],s.inputs[0]);l.new(s.outputs[axis],c.inputs[0]);l.new(s.outputs[2],c.inputs[1])
        k=n.new('ShaderNodeTexBrick');k.inputs['Scale'].default_value=1;k.inputs['Brick Width'].default_value=.4;k.inputs['Row Height'].default_value=.2;k.inputs['Mortar Size'].default_value=.009;k.inputs['Mortar Smooth'].default_value=.3;k.inputs['Color1'].default_value=(*lin('8d8f8f'),1);k.inputs['Color2'].default_value=(*lin('a3a5a4'),1);k.inputs['Mortar'].default_value=(*lin('c4c3bd'),1);l.new(c.outputs[0],k.inputs['Vector'])
        x=n.new('ShaderNodeTexNoise');x.inputs['Scale'].default_value=60;x.inputs['Detail'].default_value=5;l.new(g.outputs['Position'],x.inputs['Vector']);m=n.new('ShaderNodeMix');m.data_type='RGBA';m.blend_type='MULTIPLY';m.inputs[0].default_value=.45;l.new(k.outputs[0],m.inputs[6]);l.new(x.outputs[0],m.inputs[7]);l.new(m.outputs[2],b.inputs['Base Color']);bump(n,l,b,k.outputs[1],-.6,.01)
    return f
def box(a,b,m,bev=0,name='b',seg=3):
    me=D.meshes.new(name);x0,y0,z0=a;x1,y1,z1=b;c=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2);h=((x1-x0)/2,(y1-y0)/2,(z1-z0)/2)
    v=[(i*h[0],j*h[1],k*h[2]) for i in(-1,1) for j in(-1,1) for k in(-1,1)];me.from_pydata(v,[],[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]);me.materials.append(m)
    o=D.objects.new(name,me);o.location=c;S.collection.objects.link(o)
    if bev:
        q=o.modifiers.new('b','BEVEL');q.width=bev;q.segments=seg;q.limit_method='NONE';[setattr(p,'use_smooth',True) for p in me.polygons]
    return o
def board(a,b,m,bev=0,axis='z'):
    # a box whose long grain (local x) runs up (z) or away from the viewer (y)
    c=[(p+q)/2 for p,q in zip(a,b)];h=[(q-p)/2 for p,q in zip(a,b)];hh=(h[2],h[1],h[0]) if axis=='z' else (h[1],h[0],h[2])
    o=box([-v for v in hh],hh,m,bev);o.location=c;o.rotation_euler=(0,-math.pi/2,0) if axis=='z' else (0,0,math.pi/2);return o
def mesh(v,f,m,name='m',smooth=True,loc=(0,0,0)):
    me=D.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(m);[setattr(p,'use_smooth',smooth) for p in me.polygons];o=D.objects.new(name,me);o.location=loc;S.collection.objects.link(o);return o
def lathe(pr,m,loc,n=48):
    v=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for r,z in pr for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(pr)-1) for i in range(n)];return mesh(v,f,m,'lathe',True,loc)
def soft(a,b,m,lv=3,bev=.05):
    o=box(a,b,m,bev);s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=lv;return o
H=2.4;T=.12
slab=mat('slab',(.4,.4,.4),.9,noiseM('8b8d8c','a7a8a5',9,.4,.006))
conc=mat('conc',(.4,.4,.4),.85,noiseM('7d8082','898c8d',48,.3,.003))
box((-2-T,-1.5-.02,-.12),(2.02,1.5+T,-.012),slab)
box((-2,-1.5,-.012),(2,1.5,-.002),mat('grout',lin('57534d'),.9) if stage!='block' else conc)
if stage!='block':
    tm=mat('tile',(.8,.8,.78),.13,tileM,Coat_Weight=.35,Coat_Roughness=.05)
    for i in range(10):
        for j in range(8):
            y1=1.5-.4*j;y0=max(-1.5,y1-.4);box((-2+.4*i+.005,y0+.005,-.004),(-1.6+.4*i-.005,y1-.005,.006),tm,.002,'tile',2)
if stage!='floor':
    if stage=='block':wb=mat('chbx',(.5,.5,.5),.92,chbM(0));wl=mat('chby',(.5,.5,.5),.92,chbM(1))
    else:
        if stage=='plaster':wb=wl=plaster('palitada','#b9b8b3','#a3a29d','#8d8c87')
        else:wb=plaster('pinta_b','#54756c','#4a695f','#40594f');wl=plaster('pinta_l','#e9e0d0','#dccfba','#cbbb9f')
    # back wall with window opening x -.1..1.3, z .95..2.05; left wall with door opening y -.95..-.15, z 0..2.05
    for a,b in[((-2-T,1.5,0),(-.1,1.5+T,H)),((1.3,1.5,0),(2,1.5+T,H)),((-.1,1.5,0),(1.3,1.5+T,.95)),((-.1,1.5,2.05),(1.3,1.5+T,H))]:box(a,b,wb)
    for a,b in[((-2-T,-1.5,0),(-2,-.95,H)),((-2-T,-.15,0),(-2,1.5,H)),((-2-T,-.95,2.05),(-2,-.15,H))]:box(a,b,wl)
if stage=='done':
    top=mat('cut',lin('f4f1ea'),.8);box((-2-T,1.499,H),(2,1.5+T,H+.012),top);box((-2-T,-1.5,H),(-1.999,1.4985,H+.012),top)
    alu=mat('alu',lin('22262a'),.35,Metallic=.7);oak=oakS('oak','#ad7f52','#7c5631');dk=oakS('walnut','#6d4830','#4a2e1c');wh=mat('white',lin('f3f0e9'),.4)
    for a,b in[((-.1,1.5+.02,.95),(-.05,1.6,2.05)),((1.25,1.52,.95),(1.3,1.6,2.05)),((-.1,1.52,.95),(1.3,1.6,1.0)),((-.1,1.52,2.0),(1.3,1.6,2.05)),((.575,1.52,1.0),(.625,1.6,2.0))]:box(a,b,alu,.004)
    box((-.16,1.44,.915),(1.36,1.53,.95),wh,.006)
    for a,b in[((-1.999,-1.0,0),(-1.975,-.95,2.05)),((-1.999,-.15,0),(-1.975,-.1,2.05)),((-1.999,-1.0,2.05),(-1.975,-.1,2.1))]:box(a,b,wh)
    board((-2.06,-.945,.01),(-2.02,-.155,2.045),oak,.004);box((-2.02,-.25,.98),(-1.95,-.23,1.0),alu,.004);box((-1.965,-.36,.98),(-1.95,-.23,1.0),alu,.004)
    for a,b in[((-2,1.485,.006),(2,1.5,.09)),((-2,-1.5,.006),(-1.985,-1.0,.09)),((-2,-.1,.006),(-1.985,1.5,.09))]:box(a,b,wh,.003)
    sky=mat('sky',(0,0,0),1);q=sky.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(.55,.75,1,1);q.inputs['Emission Strength'].default_value=1.5;o=box((-.1,1.605,.95),(1.3,1.61,2.05),sky);o.visible_shadow=False;o.visible_diffuse=False
    # wardrobe
    if KN>=2:
     board((-1.98,.38,.06),(-1.42,1.47,2.0),dk,.006);box((-1.96,.42,0),(-1.46,1.43,.06),alu)
     for y in(.395,.93):board((-1.42,y,.09),(-1.4,y+.525,1.975),dk,.004)
     for y in(.875,.96):box((-1.395,y,.9),(-1.375,y+.014,1.15),alu,.003)
    # bed
    if KN>=3:
     lin1=cloth('sheet','#ece7dc','#dcd5c7');blk=mat('blanket',lin('c4622d'),.92,noiseM('b65826','c96a35',70,.5,.003));pil=cloth('pillow','#f5f1e8','#e6dfd2')
     board((.64,-.42,.08),(1.94,1.43,.3),oak,.012,'y');box((.62,1.43,0),(1.96,1.485,.82),oak,.012)
     for x in(.7,1.84):
         for y in(-.38,1.3):box((x,y,0),(x+.05,y+.05,.09),alu)
     soft((.67,-.39,.27),(1.91,1.42,.52),lin1,2,.06);soft((.645,-.41,.36),(1.935,.74,.55),blk,2,.05);soft((.645,.62,.52),(1.935,.84,.575),lin1,2,.02)
     for x in(.74,1.33):p=soft((x,.98,.5),(x+.52,1.38,.66),pil,3,.07);p.rotation_euler=(.16,0,.03 if x<1 else -.05)
    # night table, then the lamp
    if KN>=4:
     box((.1,1.06,.1),(.52,1.46,.48),dk,.006);box((.115,1.045,.13),(.505,1.06,.29),dk,.003);box((.115,1.045,.3),(.505,1.06,.46),dk,.003)
     for x in(.13,.45):
         for y in(1.09,1.4):box((x,y,0),(x+.035,y+.035,.1),alu)
    if KN>=7:
     lathe([(.0,.48),(.075,.48),(.075,.495),(.03,.52),(.05,.58),(.05,.64),(.012,.69),(.012,.76)],wh,(.31,1.27,0));sh=mat('shade',(1,.85,.6),.8);e=sh.node_tree.nodes['Principled BSDF'];e.inputs['Emission Color'].default_value=(1,.62,.28,1);e.inputs['Emission Strength'].default_value=3.2 if KN>=8 else .0;lathe([(.075,.93),(.115,.72)],sh,(.31,1.27,0))
     pt=D.lights.new('lamp','POINT');pt.energy=9 if KN>=8 else 0;pt.color=(1,.62,.32);pt.shadow_soft_size=.05;q=D.objects.new('lamp',pt);q.location=(.31,1.27,.84);S.collection.objects.link(q)
    # curtains
    if KN>=1:
     cu=cloth('curtain','#e6dbc6','#d3c5ab')
     for x0,x1 in((-.38,-.06),(1.26,1.58)):
         n=60;v=[];f=[]
         for i in range(n+1):
             u=i/n;x=x0+(x1-x0)*u;y=1.40+.026*math.sin(u*2*math.pi*5)
             for z in(.86,1.4,2.2):v.append((x,y,z))
         for i in range(n):
             for j in(0,1):f.append((i*3+j,i*3+3+j,i*3+4+j,i*3+1+j))
         mesh(v,f,cu,'curtain')
     r=lathe([(.011,-1.02),(.011,1.02)],alu,(.6,1.40,2.21),16);r.rotation_euler=(0,math.pi/2,0)
    # framed drawing
    if KN>=5:
     box((-1.12,1.47,1.35),(-.62,1.495,2.0),alu,.004);box((-1.09,1.465,1.38),(-.65,1.472,1.97),wh)
     for a,b in[((-1.02,1.463,1.5),(-.72,1.466,1.506)),((-1.02,1.463,1.85),(-.72,1.466,1.856)),((-1.02,1.463,1.5),(-1.014,1.466,1.856)),((-.726,1.463,1.5),(-.72,1.466,1.856)),((-.9,1.463,1.5),(-.894,1.466,1.7)),((-1.02,1.463,1.694),(-.894,1.466,1.7))]:box(a,b,alu)
    # snake plant
    if KN>=6:
     lathe([(0,0),(.12,0),(.155,.27),(.14,.27),(.13,.24),(0,.24)],wh,(1.66,-1.14,.006));lf=mat('leaf',lin('3e6b3a'),.45,noiseM('2f5a33','6f9350',26,.1,.002))
     for i in range(13):
         a=i*2.4;r0=.02+.055*(i%4)/3;h=.42+.32*((i*7)%5)/4;w=.032;tl=.10+.10*((i*3)%4)/3;v=[];f=[]
         for k in range(9):
             u=k/8;rr=r0+tl*u*u;ww=w*(1-u**3)*(.7+.6*math.sin(math.pi*min(1,u*1.2)));cx,cy=rr*math.cos(a),rr*math.sin(a);tx,ty=-math.sin(a+.5*u),math.cos(a+.5*u)
             v+=[(cx-tx*ww,cy-ty*ww,.24+h*u),(cx-.012*math.cos(a),cy-.012*math.sin(a),.24+h*u),(cx+tx*ww,cy+ty*ww,.24+h*u)]
         for k in range(8):
             for j in(0,1):f.append((k*3+j,k*3+1+j,k*3+4+j,k*3+3+j))
         mesh(v,f,lf,'leaf',True,(1.66,-1.14,0))
# light: sun through the window, a soft key from the viewer's side, dim sky
def light(kind,loc,to,e,**k):
    from mathutils import Vector
    L=D.lights.new(kind,kind);L.energy=e;[setattr(L,a,v) for a,v in k.items()];o=D.objects.new(kind,L);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();S.collection.objects.link(o)
light('SUN',(2.6,4.2,4.3),(0,0,.4),5.2,angle=.012,color=(1,.86,.68))
light('AREA',(1.5,-5,5.5),(0,0,.4),260,size=4.5,color=(.86,.93,1));light('AREA',(5,-1,3),(0,.3,.6),60,size=3,color=(1,.95,.88))
w=D.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.65,.8,1);w.node_tree.nodes['Background'].inputs[1].default_value=.32
r=S.render;r.engine='CYCLES';c=S.cycles;c.samples=spp;c.use_adaptive_sampling=True;c.adaptive_threshold=.03;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=4
r.resolution_x=W;r.resolution_y=W*16//9;r.film_transparent=True;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGBA';r.use_persistent_data=True;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.45
if os.environ.get('BORDER'):r.use_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=map(float,os.environ['BORDER'].split(','))
cd=D.cameras.new('c');cd.sensor_fit='VERTICAL';cd.angle=math.radians(32);co=D.objects.new('c',cd);S.collection.objects.link(co);S.camera=co
from mathutils import Matrix
for i,(az,el,R,tx,ty,tz) in enumerate(cams):
    s,k,se,ce=math.sin(az),math.cos(az),math.sin(el),math.cos(el);f=(s*ce,se,k*ce);rt=(k,0,-s);up=(-s*se,ce,-k*se);p=(tx+f[0]*R,ty+f[1]*R,tz+f[2]*R);B=lambda q:(q[0],-q[2],q[1]);a,b,d,e=map(B,(rt,up,f,p))
    co.matrix_world=Matrix(((a[0],b[0],d[0],e[0]),(a[1],b[1],d[1],e[1]),(a[2],b[2],d[2],e[2]),(0,0,0,1)));r.filepath=out if len(cams)==1 else out.replace('.png','')+f'-{i:04d}.png';t=time.time();bpy.ops.render.render(write_still=True);print('frame',i,round(time.time()-t,1),'s',flush=True)
