"""The whole house for the end of the Arki-Boy Reels: an 8 x 6 m Filipino bungalow whose front right room is the 4 x 3 m bedroom of the lessons.
python house.py OUT STAGE WIDTH SPP CAM...   (same cameras and axes as room.py)
STAGE: bare:K (the block walls standing in the finished garden) | slab | block:C (first C courses; 24 for all) | plaster | h:K   K 0 paint, floor, doors and windows; 1 sala; 2 kitchen; 3 bedrooms and bath; 4 roof; 5 garden; 6 lights on | mask:K (white where the outside paint shows)
The outside paint is rendered white; orbit_house.py and the page tint it, so one render serves every colour."""
import sys,os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'room.py')).read();a,b=src.index('H=2.4;T=.12'),src.index('# light: sun');exec(src[:a])
MASK=stage=='mask';K={'slab':-3,'block':-2,'plaster':-1,'h':KN,'mask':KN,'bare':KN}[stage];BARE=stage=='bare';HC=.2*KN if stage=='block' and KN<8*3 else 99
H=2.7;X0,X1,Y0,Y1=-4,4,-3,3;t2=.075;R=random.Random(7)
E=lambda m,c,s:(m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].__setattr__('default_value',(*c,1)),m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',s))
def wall(ax,at0,at1,a0,a1,m,ops=(),h=H,z0=0):
    """a straight wall from a0 to a1 along x or y, split around its openings (a, b, sill, head)"""
    put=lambda p,q,z,w:q-p>1e-4 and (w:=min(w,HC))>z and w-z>1e-4 and (box((p,at0,z),(q,at1,w),m) if ax=='x' else box((at0,p,z),(at1,q,w),m))
    c=a0
    for p,q,z,w in sorted(ops):put(c,p,z0,h);put(p,q,z0,z);put(p,q,w,h);c=q
    put(c,a1,z0,h)
con=mat('conc',(.5,.5,.5),.88,noiseM('85888a','a3a4a2',7,.3,.005))
if stage in('block','bare'):ex=mat('bx',(.5,.5,.5),.92,chbM(0));ey=mat('by',(.5,.5,.5),.92,chbM(1));ix,iy=ex,ey
elif stage=='plaster':ex=ey=ix=iy=plaster('palitada','#b9b8b3','#a3a29d','#8d8c87')
elif os.environ.get('EXT'):ex=ey=plaster('ext',*os.environ['EXT'].split(','))   # a fixed outside colour, for Reels that do not repaint
else:ex=ey=plaster('ext','#d9d9d9','#cfcfcf','#c2c2c2')
if stage not in('block','plaster','bare'):ix=iy=plaster('int','#eee6d8','#e6dccb','#d8ccb8')
FRONT=[(-1.25,-.3,0,2.1),(-3.35,-1.75,.85,2.1),(1.05,2.95,.85,2.1)];RIGHT=[(-2.2,-.8,.85,2.1),(.95,2.2,.95,2.1)];LEFT=[(-2.1,-.7,.85,2.1),(1.2,2.2,1.1,2.1)];BACK=[(-3.2,-1.5,1.1,2.1),(.6,1.2,1.5,2.1),(2.3,3.4,.95,2.1)]
SL=math.tan(math.radians(21));RZ=H+3*SL
box((X0-.12,Y0-.12,-.32),(X1+.12,Y1+.12,-.01),con);box((-3.7,-4.75,-.32),(.15,-3.1,-.03),con)
if K>=-2:
    wall('x',Y0,Y0+t2,X0,X1,ex,FRONT);wall('x',Y1-t2,Y1,X0,X1,ex,BACK);wall('y',X1-t2,X1,Y0+t2,Y1-t2,ey,RIGHT);wall('y',X0,X0+t2,Y0+t2,Y1-t2,ey,LEFT)
    wall('x',Y0+t2,Y0+2*t2,X0+t2,X1-t2,ix,FRONT);wall('x',Y1-2*t2,Y1-t2,X0+t2,X1-t2,ix,BACK);wall('y',X1-2*t2,X1-t2,Y0+2*t2,Y1-2*t2,iy,RIGHT);wall('y',X0+t2,X0+2*t2,Y0+2*t2,Y1-2*t2,iy,LEFT)
    wall('y',-.06,.06,Y0+2*t2,Y1-2*t2,iy,[(-.95,-.15,0,2.1),(.35,1.05,0,2.1)]);wall('x',-.06,.06,.06,X1-2*t2,ix,[(1.9,2.7,0,2.1)]);wall('y',1.65,1.75,.06,Y1-2*t2,iy)
    for x0,x1 in((X1-.15,X1),(X0,X0+.15)) if HC>H else ():   # gable ends
        v=[(x,y,z) for x in(x0,x1) for y,z in((Y0,H),(Y1,H),(0,RZ))];o=mesh(v,[(0,2,1),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],ey,'gable',False)
if K>=0 and not BARE:
    alu=mat('alu',lin('1d2023'),.35,Metallic=.6);oak=oakS('oak','#ad7f52','#7c5631');dk=oakS('walnut','#6d4830','#4a2e1c');wh=mat('white',lin('f3f0e9'),.4);narra=oakS('narra','#8a5432','#5f3620')
    # floor of 40 cm tiles
    box((X0+.1,Y0+.1,-.012),(X1-.1,Y1-.1,-.002),mat('grout',lin('57534d'),.9));tm=mat('tile',(.8,.8,.78),.13,tileM,Coat_Weight=.35,Coat_Roughness=.05)
    for i in range(20):
        for j in range(15):box((X0+.4*i+.005,Y0+.4*j+.005,-.004),(X0+.4*i+.395,Y0+.4*j+.395,.006),tm)
    # glass that shows the room behind it and a little of the sky
    gl=D.materials.new('glass');gl.use_nodes=True;n=gl.node_tree.nodes;l=gl.node_tree.links;n.clear();o=n.new('ShaderNodeOutputMaterial');mx=n.new('ShaderNodeMixShader');fr=n.new('ShaderNodeFresnel');fr.inputs[0].default_value=1.5;tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.93,.96,.97,1);g=n.new('ShaderNodeBsdfGlossy');g.inputs['Roughness'].default_value=.02;l.new(fr.outputs[0],mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(g.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],o.inputs[0])
    cu=cloth('curtain','#efe6d4','#ddd0b8');E(cu,(1,.72,.42),.9 if K>=6 else 0)
    def window(ax,at0,a,b,z,w,sg):
        """sliding window set in the wall; sg points outdoors"""
        f=lambda p,q,u,v,d0,d1,m,bv=.004:box((p,min(at0+sg*d0,at0+sg*d1),u),(q,max(at0+sg*d0,at0+sg*d1),v),m,bv) if ax=='x' else box((min(at0+sg*d0,at0+sg*d1),p,u),(max(at0+sg*d0,at0+sg*d1),q,v),m,bv)
        for p,q,u,v in((a,a+.05,z,w),(b-.05,b,z,w),(a,b,z,z+.05),(a,b,w-.05,w),((a+b)/2-.025,(a+b)/2+.025,z,w)):f(p,q,u,v,-.09,-.03,alu)
        d_=at0-sg*.06;q_=[(a+.05,z+.05),(b-.05,z+.05),(b-.05,w-.05),(a+.05,w-.05)];mesh([(p,d_,u) if ax=='x' else (d_,p,u) for p,u in q_],[(0,1,2,3) if (ax=='x')==(sg<0) else (3,2,1,0)],gl,'pane',False);f(a-.07,b+.07,z-.07,z,-.1,.05,wh);f(a-.07,b+.07,w,w+.06,-.02,.035,wh);f(a-.07,a,z,w,-.02,.035,wh);f(b,b+.07,z,w,-.02,.035,wh)
        for p,q in((a-.03,a+(b-a)*(.36 if sg<0 or ax=='y' else .27)),(b-(b-a)*(.36 if sg<0 or ax=='y' else .27),b+.03)):
            N=36;v=[];fc=[]
            for i in range(N+1):
                c=p+(q-p)*i/N;d=at0-sg*(.20+.022*math.sin(i/N*2*math.pi*4))
                for h in(z-.05,(z+w)/2,w+.05):v.append((c,d,h) if ax=='x' else (d,c,h))
            for i in range(N):
                for j in(0,1):fc.append((i*3+j,i*3+3+j,i*3+4+j,i*3+1+j))
            mesh(v,fc,cu,'curtain')
    for o_ in FRONT[1:]:window('x',Y0,*o_,-1)
    for o_ in BACK:window('x',Y1,*o_,1)
    for o_ in RIGHT:window('y',X1,*o_,1)
    for o_ in LEFT:window('y',X0,*o_,-1)
    # front door in narra, with a side trim
    board((-1.2,Y0+.02,.0),(-.35,Y0+.07,2.06),narra,.004)
    for z in(.35,.75,1.15,1.55):box((-1.1,Y0+.012,z),(-.45,Y0+.022,z+.02),alu)
    box((-.5,Y0-.035,.9),(-.47,Y0-.01,1.35),alu,.004)
    for p,q,u,v in((-1.32,-1.25,0,2.17),(-.3,-.23,0,2.17),(-1.32,-.23,2.1,2.17)):box((p,Y0-.035,u),(q,Y0+.05,v),wh)
    # darker base of the wall
    base=mat('base',lin('54585a'),.9,noiseM('4c5052','5f6365',14,.4,.006))
    for a_,b_ in(((X0-.02,Y0-.022,-.01),(-1.32,Y0,.32)),((-.23,Y0-.022,-.01),(X1+.02,Y0,.32)),((X1,Y0-.02,-.01),(X1+.022,Y1+.02,.32))):box(a_,b_,base)
gr=lambda c,q=.6:mat('m'+c,lin(c),q)
if K>=1 and not BARE:   # sala
    sofa=cloth('sofa','#6d7f86','#56666d');rug=cloth('rug','#d8c7a6','#bfa986');cus=cloth('cus','#d08a4a','#bb7236')
    box((-3.3,-2.35,.006),(-.95,-.75,.02),rug,.006);soft((-3.78,-2.5,.12),(-2.95,-.6,.45),sofa,2,.05);soft((-3.8,-2.55,.12),(-3.52,-.55,.85),sofa,2,.05)
    for y in(-2.62,-.62):soft((-3.78,y,.12),(-2.95,y+.17,.62),sofa,2,.05)
    for y in(-2.2,-1.1):p=soft((-3.5,y,.45),(-3.36,y+.42,.85),cus,2,.05);p.rotation_euler=(0,-.25,0)
    box((-2.5,-1.9,.3),(-1.75,-1.1,.35),oak,.01)
    for x in(-2.45,-1.85):
        for y in(-1.85,-1.2):box((x,y,0),(x+.05,y+.05,.3),alu)
    board((-.5,-2.5,.08),(-.1,-1.05,.5),dk,.008,'y');box((-.2,-2.35,.75),(-.14,-1.2,1.42),gr('0b0d0f',.15),.006)
if K>=2 and not BARE:   # kitchen and dining
    top=mat('top',lin('3b3d40'),.25,noiseM('33363a','4c4f52',30,.1,.002))
    box((-3.82,2.2,.02),(-1.0,2.82,.86),wh,.004);box((-3.84,2.16,.86),(-.98,2.84,.9),top,.004);box((-3.82,.95,.02),(-3.22,2.2,.86),wh,.004);box((-3.84,.93,.86),(-3.2,2.2,.9),top,.004);box((-2.6,2.3,.895),(-1.95,2.68,.905),alu,.02);box((-3.7,1.3,.9),(-3.3,1.85,.915),gr('0c0d0f',.1),.01)
    box((-.85,2.12,.02),(-.2,2.8,1.75),mat('ref',lin('b9bec2'),.25,Metallic=.8),.02);box((-2.55,.35,.71),(-1.15,1.2,.76),oak,.012)
    for x in(-2.45,-1.3):
        for y in(.42,1.08):box((x,y,0),(x+.05,y+.05,.71),oak)
    for x,y in((-2.25,-.12),(-1.6,-.12),(-2.25,1.3),(-1.6,1.3)):
        box((x-.2,y-.02 if y<0 else y,.42),(x+.2,y+.36 if y<0 else y+.38,.46),dk,.01);yb=y-.04 if y<0 else y+.36;box((x-.2,yb,.46),(x+.2,yb+.035,.9),dk,.01)
        for p in(x-.18,x+.14):
            for q in(y,y+.31):box((p,q,0),(p+.04,q+.04,.42),dk)
if K>=3 and not BARE:   # bedrooms and bath
    sh=cloth('sheet','#ece7dc','#dcd5c7');pil=cloth('pillow','#f5f1e8','#e6dfd2')
    def bed(x0,y0,x1,y1,c):
        bl=mat('bl'+c,lin(c),.92,noiseM(c,c,70,.5,.003));box((x0-.02,y0-.02,.08),(x1+.02,y1,.3),oak,.012);box((x0-.04,y1,0),(x1+.04,y1+.06,.95),oak,.012);soft((x0,y0,.27),(x1,y1-.01,.52),sh,2,.06);soft((x0-.025,y0-.02,.36),(x1+.025,y0+(y1-y0)*.62,.55),bl,2,.05);w=(x1-x0)
        for i in range(2 if w>1.1 else 1):q=x0+.06+i*w/2;p=soft((q,y1-.44,.5),(q+(w/2 if w>1.1 else w)-.12,y1-.06,.66),pil,2,.06);p.rotation_euler=(.16,0,0)
    bed(1.5,-2.35,2.9,-.13,'c4622d');bed(2.7,.75,3.65,2.7,'4f7f9a')
    for x in(1.0,3.02):box((x,-.55,.02),(x+.4,-.12,.48),dk,.006)
    board((.09,-2.8,.05),(.62,-1.1,2.0),dk,.006);box((1.84,2.2,.02),(2.4,2.8,1.7),dk,.006)
    cer=mat('ceramic',lin('f7f7f5'),.12);box((.95,2.35,0),(1.35,2.8,.4),cer,.05);box((.95,2.65,.4),(1.35,2.82,.8),cer,.03);box((.12,1.9,.55),(.5,2.45,.85),cer,.04)
if K>=4 and not BARE:   # roof: ribbed long-span sheets on steel, white ceiling and fascia, and the porch
    RC=os.environ.get('ROOF')   # ROOF=f2f2ee paints the roof; OV is the width of the eaves
    rf=mat('roof',lin(RC),.5,noiseM(RC,RC,5,.05,.002)) if RC else mat('roof',lin('3a4046'),.42,noiseM('343a40','434a51',5,.05,.002),Metallic=.35);ov=float(os.environ.get('OV',.62));ry=3+ov;zl=RZ-ry*SL
    for sg in(-1,1):
        v=[];f=[];n_=0;xs=[];x=X0-ov
        while x<X1+ov-1e-6:xs+=[(x,0),(x+.19,0),(x+.205,.035),(x+.235,.035),(x+.25,0)];x+=.25
        for x,h in xs:v+=[(x,sg*ry,zl+.1+h),(x,0,RZ+.1+h)]
        f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(len(xs)-1)];o=mesh(v,f,rf,'roof',False);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.02
        v=[(x,y,z) for x in(X0-ov+.02,X1+ov-.02) for y,z in((sg*(ry-.02),zl+.02),(0,RZ+.02),(0,RZ+.08),(sg*(ry-.02),zl+.08))];mesh(v,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(0,3,2,1),(4,5,6,7)],wh,'soffit',False)
        box((X0-ov,sg*ry-.02,zl-.06),(X1+ov,sg*ry+.02,zl+.12),wh)
        for x in(X0-ov,X1+ov):   # barge board
            v=[(x+d,y,z) for d in(-.02,.02) for y,z in((sg*ry,zl-.06),(0,RZ-.06),(0,RZ+.14),(sg*ry,zl+.14))];mesh(v,[(0,1,2,3),(4,7,6,5),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],wh,'barge',False)
    box((X0-ov,-.14,RZ+.09),(X1+ov,.14,RZ+.155),rf,.03);box((X0+.1,Y0+.1,H),(X1-.1,Y1-.1,H+.02),wh)
    box((-3.75,-4.7,2.34),(.2,-3.0,2.5),wh,.006);box((-3.75,-4.7,2.5),(.2,-3.0,2.53),rf)
    for i in range(13):box((-3.68,-4.62+i*.125,2.322),(.13,-4.52+i*.125,2.342),oak)
    for x in(-3.6,.0):box((x,-4.6,-.03),(x+.09,-4.51,2.34),alu,.004)
    box((-1.55,-5.08,-.32),(.0,-4.75,-.17),con)
    for x in(-2.9,-.75):   # downlights and a bench
        q=mat('dl',(1,.8,.5),.5);E(q,(1,.7,.4),30 if K>=6 else 0);lathe([(0,2.318),(.05,2.318),(.05,2.322)],q,(x,-3.8,0),24)
    box((-3.2,-3.5,.36),(-1.85,-3.14,.41),oak,.008)
    for x in(-3.1,-2.0):box((x,-3.46,-.03),(x+.05,-3.18,.36),alu)
def leafy(c,r,n,s,m,loc,sq=1.,seed=1,fl=None):
    """a bush: small leaves scattered through a rounded shape"""
    q=random.Random(seed);v=[];f=[];w=[];g=[]
    for i in range(n):
        u=q.uniform(-1,1);a=q.uniform(0,2*math.pi);d=q.uniform(.55,1.03)**.6;b=1+.16*math.sin(3*a+seed)+.12*math.sin(5*u*2+seed);k=math.sqrt(1-u*u);p=(r*d*b*k*math.cos(a),r*d*b*k*math.sin(a),r*sq*d*b*u);y=q.uniform(0,6.28);e=q.uniform(-.9,.9);z=s*q.uniform(.7,1.3);cx,sx=math.cos(y),math.sin(y);ce,se=math.cos(e),math.sin(e)
        V,Fc=(w,g) if fl and q.random()<.35 and d>.9 else (v,f);j=len(V)
        for lx,ly in((-1,0),(0,.42),(1,0),(0,-.42)):lx*=z;ly*=z;V.append((loc[0]+p[0]+lx*cx*ce-ly*sx,loc[1]+p[1]+lx*sx*ce+ly*cx,loc[2]+p[2]+lx*se))
        Fc.append((j,j+1,j+2,j+3))
    mesh(v,f,m,'bush',False)
    if g:mesh(w,g,fl,'bloom',False)
def palm(x,y,h,lean,seed,leaf,trunk):
    q=random.Random(seed);v=[];f=[];n=14;L=26;c=lambda u:(x+lean[0]*u*u,y+lean[1]*u*u,-.3+(h+.3)*u)
    for i in range(L+1):
        u=i/L;r=(.115-.045*u)*(1.10 if i%2 else .96)+.08*math.exp(-u*14);p=c(u);v+=[(p[0]+r*math.cos(2*math.pi*k/n),p[1]+r*math.sin(2*math.pi*k/n),p[2]) for k in range(n)]
    f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(L) for k in range(n)];mesh(v,f,trunk,'trunk');T=c(1);v=[];f=[]
    for i in range(17):
        a=i*2.4+q.uniform(-.2,.2);el=1.05-1.25*(i/16)+q.uniform(-.1,.1);ln=q.uniform(1.45,1.85);pr=None;m=34
        for k in range(m+1):
            u=k/m;rr=ln*(u*math.cos(el)*.95+.12*u*u);z=ln*(u*math.sin(el)-(.62+.25*math.cos(el))*u*u);p=(T[0]+rr*math.cos(a),T[1]+rr*math.sin(a),T[2]+z)
            if pr:
                w=.42*math.sin(math.pi*min(1,.12+u*.92))**.7*(1-.25*u)
                for sg in(-1,1):
                    s_=(-math.sin(a)*sg,math.cos(a)*sg);dr=.38+.3*u;j=len(v);e=(p[0]+s_[0]*w*.86+math.cos(a)*w*.5,p[1]+s_[1]*w*.86+math.sin(a)*w*.5,p[2]-w*dr);wd=.016;v+=[(pr[0],pr[1],pr[2]),(p[0]-math.cos(a)*.012,p[1]-math.sin(a)*.012,p[2]),(e[0]+math.cos(a)*wd,e[1]+math.sin(a)*wd,e[2]),(e[0],e[1],e[2])];f.append((j,j+1,j+2,j+3))
            pr=p
    mesh(v,f,leaf,'fronds',False)
    for i in range(6):a=i*1.05;lathe([(0,-.09),(.06,-.07),(.085,0),(.06,.07),(0,.09)],coco,(T[0]+.15*math.cos(a),T[1]+.15*math.sin(a),T[2]-.17),14)
if K>=5:   # garden on a cut piece of ground
    G=-.32;GX0,GX1,GY0,GY1=-5.5,5.5,-6.3,4.3;soil=mat('soil',lin('4a3626'),.95,noiseM('3c2b1e','5e4631',6,.8,.02));turf=mat('turf',lin('4d6a2c'),.95,noiseM('3f5a25','5f7b35',5,.5,.01))
    box((GX0,GY0,G-.42),(GX1,GY1,G-.05),soil,.01);box((GX0-.005,GY0-.005,G-.06),(GX1+.005,GY1+.005,G),turf,.01)
    lf=[mat(f'g{i}',lin(c),.55,Subsurface_Weight=.0) for i,c in enumerate(('55762f','67893a','486828','7b9547'))];lg=mat('lg',lin('3d6b34'),.45,noiseM('335d2d','5c8a45',9,.1,.002));lg2=mat('lg2',lin('5d8a3f'),.45,noiseM('4c7834','86a852',9,.1,.002));bg=mat('boug',lin('c8347a'),.6,noiseM('b82a6c','e0609a',9,.1,.002));pl=mat('palm',lin('4f7a37'),.4,noiseM('426b2f','6f9546',3,.1,.002));tk=mat('trunk',lin('7d6a55'),.9,noiseM('6a5846','94806a',9,.6,.01));coco=mat('coco',lin('7f8a3a'),.5)
    PATH=[(-1.45,-6.3+i*.62,.0) for i in range(3)]
    for i,(x,y,_) in enumerate(PATH):box((x,y+.04,G),(x+1.35,y+.55,G+.045),con,.012)
    if not MASK:   # grass: a few tuft shapes, repeated
        tf=[]
        for k in range(8):
            v=[];f=[]
            for i in range(20):
                a=R.uniform(0,6.28);d=R.uniform(0,.06);h=R.uniform(.045,.10);le=R.uniform(.01,.045);b_=R.uniform(0,6.28);w=.0045;j=len(v);x,y=d*math.cos(a),d*math.sin(a);v+=[(x-w*math.sin(b_),y+w*math.cos(b_),0),(x+w*math.sin(b_),y-w*math.cos(b_),0),(x+le*math.cos(b_),y+le*math.sin(b_),h)];f.append((j,j+1,j+2))
            me=D.meshes.new('tuft');me.from_pydata(v,[],f);me.materials.append(lf[k%4]);tf.append(me)
        for i in range(15000):
            x,y=R.uniform(GX0+.03,GX1-.03),R.uniform(GY0+.03,GY1-.03)
            if X0-.13<x<X1+.13 and Y0-.13<y<Y1+.13 or -3.72<x<.17 and -5.4<y<-3 or any(px-.02<x<px+1.37 and py+.02<y<py+.57 for px,py,_ in PATH):continue
            o=D.objects.new('t',R.choice(tf));o.location=(x,y,G);o.rotation_euler=(0,0,R.uniform(0,6.28));s_=R.uniform(.7,1.25);o.scale=(s_,s_,s_);S.collection.objects.link(o)
    for i,(x,y,r_,m,fl) in enumerate(((.75,-3.55,.34,lg,None),(1.45,-3.6,.40,lg2,None),(2.2,-3.55,.36,lg,None),(2.95,-3.6,.42,lg,bg),(3.75,-3.55,.38,lg2,None),(4.55,-2.6,.36,lg,None),(4.6,-1.75,.32,lg2,None),(4.55,-.4,.42,lg,bg),(4.6,.7,.34,lg2,None),(4.55,2.3,.38,lg,None),(-4.5,-3.6,.45,lg,bg),(-4.6,-2.5,.36,lg2,None))):leafy(None,r_,900,.055,m,(x,y,G+r_*.72),.85,i+2,fl)
    if K>=6 or MASK:palm(-4.7,3.6,5.4,(-.5,.1),5,pl,tk);palm(3.3,3.85,5.0,(.25,.2),8,pl,tk)
    for i in range(9):   # stones by the path
        x=-1.62 if i%2 else .08;lathe([(0,.0),(.09,.0),(.10,.04),(.05,.075),(0,.08)],con,(x+R.uniform(-.05,.05),-6.1+i*.13,G),12)
# light: a low, warm afternoon sun, sky from the left, and lamps indoors for the last picture
tail=src[b:];tail=tail[:tail.index("light('SUN'")]+tail[tail.index('w=D.worlds'):];LATE=K>=6
exec(tail.split('r=S.render')[0].replace('default_value=.32','default_value=%s'%(.30 if LATE else .55)))
light('SUN',(-3.4,-5.2,3.3 if LATE else 6.2),(0,0,0),1.9 if LATE else 4.4,angle=.02,color=(1,.70,.46) if LATE else (1,.90,.76));light('AREA',(9,-9,9),(0,0,1),430 if LATE else 520,size=7,color=(.80,.90,1))
if LATE:
    for x,y,e in((-2.2,-1.6,260),(2.2,-1.6,230),(2.9,1.6,170),(-2,1.5,170),(.9,1.6,50)):
        p=D.lights.new('in','POINT');p.energy=e;p.color=(1,.66,.34);p.shadow_soft_size=.18;q=D.objects.new('in',p);q.location=(x,y,2.25);S.collection.objects.link(q)
    for x in(-2.9,-.75):p=D.lights.new('po','SPOT');p.energy=150;p.color=(1,.70,.40);p.spot_size=2.2;p.spot_blend=.8;p.shadow_soft_size=.05;q=D.objects.new('po',p);q.location=(x,-3.8,2.3);S.collection.objects.link(q)
if MASK:
    for m in D.materials:
        t=m.node_tree;t.nodes.clear() if m.name!='glass' else None
        if m.name=='glass':continue
        o=t.nodes.new('ShaderNodeOutputMaterial');e=t.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=(1,1,1,1) if m.name=='ext' else (0,0,0,1);t.links.new(e.outputs[0],o.inputs[0])
tail=tail.replace('math.radians(32)','2*math.atan(math.tan(math.radians(16))/float(os.environ.get("ZOOM",1)))')   # ZOOM=.7 is a wider lens from the same spot
exec('r=S.render'+tail.split('r=S.render',1)[1].replace("c.max_bounces=6","c.max_bounces=5;c.transparent_max_bounces=12").replace('S.view_settings.exposure=.45','S.view_settings.exposure=.45').replace("'AgX - Medium High Contrast'","'AgX - Medium High Contrast'") if not MASK else 'r=S.render'+tail.split('r=S.render',1)[1].replace('c.use_denoising=True','c.use_denoising=False').replace("S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.45","S.view_settings.view_transform='Raw'"))
