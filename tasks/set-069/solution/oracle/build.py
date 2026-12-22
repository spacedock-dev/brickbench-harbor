"""Spiral Hill — a sculptural autumn moonlight display in real LDraw parts."""
import math
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from brickagent import Assembly, ID, UP, move, spin, parts, check, view

P2 = {1:'3023', 2:'3022', 3:'3021', 4:'3020', 6:'3795', 8:'3034'}
P1 = {1:'3024', 2:'3023', 3:'3623', 4:'3710', 6:'3666', 8:'3460'}
FRONT = spin((1,0,0),90)


def runs(values):
    seq=sorted(set(values)); out=[]
    for n in seq:
        if not out or n != out[-1][-1]+1: out.append([n])
        else: out[-1].append(n)
    return out


def course(a, xs, top, z, depth=2, shade='black', phase=0, registry=None):
    """Lay staggered plate courses on integer stud centers."""
    table=P2 if depth==2 else P1
    for run in runs(xs):
        x=run[0]; end=run[-1]+1; first=True
        while x<end:
            remaining=end-x
            limit=2+(phase%4) if first and phase%2 else 8
            n=max(k for k in table if k<=min(limit,remaining))
            stem=table[n]
            rotation=spin(UP,90) if n==1 and depth==2 else ID
            p=a.add(stem, pose=move(20*(x+(n-1)/2), top, z)@rotation, color=shade)
            if registry is not None:
                for s in p.stud: registry[tuple(round(v,6) for v in s.at)]=s
            x+=n; first=False


def platform():
    a=Assembly('Obsidian display plinth'); studs={}
    # Two interlaced layers, with the seam direction reversed in the foundation.
    for z in range(-10,12,2):
        course(a,range(-18,20),8,20*(z+.5),phase=z+11)
    for z in (-10,11):
        course(a,range(-18,20),0,20*z,depth=1,shade='black',phase=z+2,registry=studs)
    for z in range(-9,11,2):
        course(a,range(-18,20),0,20*(z+.5),shade='dark brown',phase=z+2,registry=studs)
    for x in range(-18,20):
        for z in (-10,11):
            a.attach('3070b',to=studs[(20*x,0,20*z)],by=('hole',0),color='black')
    for z in range(-9,11):
        for x in (-18,19):
            a.attach('3070b',to=studs[(20*x,0,20*z)],by=('hole',0),color='black')
    return a,studs


def inside(point, polygon):
    x,y=point; result=False
    for (ax,ay),(bx,by) in zip(polygon,polygon[1:]+polygon[:1]):
        if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax: result=not result
    return result


def hill_shape():
    body=[(-16,0),(0,0),(1,6),(0,12),(1,17),(4,20),(6,22),
               (5,23),(2,22),(-1,18),(-4,13),(-8,8),(-12,4),(-16,0)]
    ctrl=np.array([(5,22.2),(7.2,23.2),(10,22),(12,19.5),(10.8,16.8),
                   (8.1,16.1),(6.4,17.4),(6.6,19),(8.2,19.7),(9,18.8)])
    t=np.linspace(0,1,len(ctrl)); u=np.linspace(0,1,240)
    line=CubicSpline(t,ctrl,axis=0)(u)
    radius=1.16-.71*u**1.6
    layers={}
    for k in range(61):
        h=(k+.5)*.4
        cols=[]
        for x in range(-17,15):
            if inside((x,h),body) or np.any(np.sum((line-(x,h))**2,axis=1)<radius**2):
                cols.append(x)
        layers[k]=cols
    return layers


def spiral_hill():
    a=Assembly('Crooked hill and open spiral'); grid={}; layers=hill_shape()
    outcrops=[(-10,7),(-6,17),(-3,28)]
    for k,xs in layers.items():
        if not xs: continue
        h=k*.4
        depth=8 if h<5.2 else 6 if h<10.4 else 4
        for row in range(0,depth,2):
            reserved={x+j for x,level in outcrops if level<=k<level+3 for j in (0,1)} if row==0 else set()
            course(a,[x for x in xs if x not in reserved],-8*(k+1),20*(-2+row+.5),shade='black',phase=k+row,registry=grid)
    for x,k in outcrops:
        assert all(x in layers[t] and x+1 in layers[t] for t in range(k,k+3))
        rock=a.add('11211',pose=move(20*(x+.5),-8*(k+3),-40),color='black')
        a.add('3004',pose=move(20*(x+.5),-8*(k+3),-20),color='black')
        a.attach('15068',to=rock.open[0],by=('hole',2),orient=FRONT,color='black')
    # Small saddle beneath the figure, following the crown of the curl.
    crown={x:max(k for k,cols in layers.items() if x in cols)+1 for x in (6,7,8)}
    high=max(crown.values())
    for x,h in crown.items():
        for k in range(h,high):
            course(a,[x],-8*(k+1),-30,shade='black',registry=grid)
    return a,grid,high


def moon():
    a=Assembly('Harvest moon'); grid={}
    for k in range(37):
        xs=range(-5,2) if k==36 else range(-5,0)
        course(a,xs,-8*(k+1),150,shade='black',phase=1 if k==36 else k)
    # SNOT inserts provide sockets for a handful of subtle lunar craters.
    inserts=[(-8,78,'3960'),(11,80,'3960'),(-10,62,'14769'),(10,103,'14769'),(-3,111,'14769')]
    for k in range(37,123):
        h=(k+.5)*.4
        width=math.sqrt(max(0,17**2-(h-32)**2))
        xs=[x for x in range(-16,19) if abs(x-1)<=width]
        reserved={x+j for x,level,stem in inserts if level<=k<level+3 for j in (0,1)}
        course(a,[x for x in xs if x not in reserved],-8*(k+1),150,shade='light yellow',phase=k,registry=grid)
    for x,k,stem in inserts:
        front=a.add('11211',pose=move(20*(x+.5),-8*(k+3),140),color='light yellow')
        a.add('3004',pose=move(20*(x+.5),-8*(k+3),160),color='light yellow')
        socket=front.open[0]
        if stem!='3960':
            spacer=a.attach('6141',to=socket,by=('tube',0),orient=FRONT,color='light yellow'); socket=spacer.stud[0]
        crater=a.attach(stem,to=socket,by=('tube',0),orient=FRONT,color='light yellow')
        if stem=='3960':
            a.attach('98138',to=crater.stud[0],by=('tube',0),color='tan')
    return a,grid


def long_arm(left=False):
    a=Assembly('Left striped sleeve' if left else 'Right striped sleeve')
    root=a.add('14418',pose=spin(UP,180) if left else ID,color='black')
    target=root.open[1 if left else 0]
    for _ in range(4):
        b=a.attach('3005pz3',to=target,by=('hole',0),orient=ID,color='black'); target=b.stud[0]
    cuff=a.attach('3024',to=target,by=('hole',0),color='white')
    palm=a.attach('3023',to=cuff.stud[0],by=('hole',0),color='white')
    a.attach('15208',to=palm.stud[0],by=('hole',0),color='white')
    return a,root.ball[0]


def skeleton(feet_heights):
    a=Assembly('The pinstriped skeleton'); legs=[]
    # Feet are connected to the actual two elevations of the hill crown.
    for x,base in zip((-20,20),feet_heights):
        sole=a.add('3023',pose=move(x,-8*base-8,-10)@spin(UP,90),color='black')
        p=sole
        stud=sole.stud.near((x,-8*base-8,0))
        for _ in range(6):
            p=a.attach('3005pz3',to=stud,by=('hole',0),orient=ID,color='black'); stud=p.stud[0]
        legs.append(p)
    hip=a.attach('3020',to=legs[0].stud[0],by=('tube',0),orient=ID,color='black')
    # Four studs of printed fabric across the chest, two studs deep.
    front=hip.stud[0]; rear=hip.stud[1]
    for i in range(4):
        front_piece=a.attach('3010py9' if i==3 else '3010pya',to=front,by=('hole',0),orient=ID,color='black')
        rear_piece=a.attach('3010',to=rear,by=('hole',0),orient=ID,color='black')
        front=front_piece.stud[0]; rear=rear_piece.stud[0]
    shoulder_parts=[]
    for left,target in ((True,front_piece.stud[0]),(False,front_piece.stud[2])):
        ball=a.attach('22890',to=target,by=('hole',1 if left else 0),
                      orient=spin(UP,180) if left else ID,color='black')
        shoulder_parts.append(ball)
        sleeve,end=long_arm(left)
        a.attach(sleeve,to=ball.ball[0],by=end,orient=spin((0,0,1),-160 if left else 158),color='black')
    # Raised collar, a thin white neck, then a rounded white skull with printed face.
    jumper=a.attach('3794b',to=rear_piece.stud[1],by=('hole',0),orient=ID,color='black')
    neck=a.attach('3062b',to=jumper.open[0],by=('tube',0),color='white')
    headbase=a.attach('3020',to=neck.open[0],by=('tube',1),orient=ID,color='white')
    sides=[]
    for target in (headbase.stud[0],headbase.stud[4]):
        block=a.attach('11211',to=target,by=('hole',0),orient=ID,color='white'); sides.append(block)
    back=a.attach('3010',to=headbase.stud[1],by=('hole',0),orient=ID,color='white')
    a.attach('2431pzp',to=sides[0].open[0],by=('hole',0),orient=FRONT,color='white')
    upper=[]
    for block in sides:
        b=a.attach('11211',to=block.stud[0],by=('hole',0),orient=ID,color='white'); upper.append(b)
    back2=a.attach('3010',to=back.stud[0],by=('hole',0),orient=ID,color='white')
    a.attach('2431pzq',to=upper[0].open[0],by=('hole',0),orient=FRONT,color='white')
    cap=a.attach('3020',to=upper[0].stud[0],by=('hole',0),orient=ID,color='white')
    for idx in (2,3):
        a.attach('3023',to=cap.stud[idx],by=('hole',0),orient=ID,color='white')
    for idx,angle in ((0,-90),(6,90)):
        a.attach('15068',to=cap.stud[idx],by=('hole',2),orient=spin(UP,angle),color='white')
    return a


def wooden_fence(angle):
    a=Assembly('Leaning timber fence '+str(angle))
    foot=a.add('3937',color='dark brown')
    hinge=a.attach('3938',to=foot.hinge[0],by=('hinge',0),yaw=angle,color='reddish brown')
    sill=a.attach('3460',to=hinge.open[0],by=('hole',3),color='dark brown')
    posts=[]
    for idx in (0,4,7):
        p=a.attach('87087',to=sill.stud[idx],by=('hole',0),color='reddish brown')
        low=p
        p=a.attach('3005',to=p.stud[0],by=('hole',0),color='dark brown')
        p=a.attach('87087',to=p.stud[0],by=('hole',0),color='reddish brown')
        upper=p
        p=a.attach('3005',to=p.stud[0],by=('hole',0),color='reddish brown')
        a.attach('3040b',to=p.stud[0],by=('hole',1),color='dark brown')
        posts.append((low,upper))
    a.attach('4162',to=posts[0][0].open[0],by=('hole',0),color='dark brown')
    a.attach('4162',to=posts[0][1].open[0],by=('hole',0),color='reddish brown')
    return a,foot.hole[0]


def great_pumpkin():
    a=Assembly('Four-stud rounded pumpkin')
    root=a.add('6143',color='orange')
    rim=a.attach('60474',to=root.stud[0],by=('hole',3),orient=ID,color='dark orange')
    body=a.attach('79850',to=rim.stud[3],by=('hole',3),orient=ID,color='orange')
    cap=a.attach('30367c',to=body.open[0],by=('tube',0),color='orange')
    stem=a.attach('3062b',to=cap.open[0],by=('tube',0),color='dark brown')
    a.attach('32607',to=stem.open[0],by=('tube',0),yaw=25,color='olive green')
    return a,root.tube[0]


def build():
    scene=Assembly('Spiral Hill — Pumpkin Moon')
    ground,groundstuds=platform(); base=scene.add(ground)
    def floor(x,z): return base.connector(groundstuds[(20*x,0,20*z)])
    hill,hillgrid,crown=spiral_hill(); scene.add(hill)
    disc,moongrid=moon(); scene.add(disc)
    jack=skeleton((crown,crown)); scene.add(jack,pose=move(140,0,-20))
    occupied=set()
    def reserve(x,z,r=1):
        for dx in range(-r,r+1):
            for dz in range(-r,r+1): occupied.add((x+dx,z+dz))
    for x,z in ((-6,-6),(5,-7),(14,-4)):
        pumpkin,end=great_pumpkin()
        pad=scene.attach('6141',to=floor(x,z),by=('tube',0),color='dark brown')
        scene.attach(pumpkin,to=pad.stud[0],by=end,color='orange'); reserve(x,z,2)
    locations=[(-15,-7),(-11,-8),(-3,-9),(1,-6),(9,-7),(13,-8),(17,-7),
               (-17,0),(4,-3),(8,-3),(11,-2),(17,0),(-17,3),
               (5,2),(9,2),(14,0),(-15,7),(-11,8),(7,8),(12,8),(16,9)]
    for i,(x,z) in enumerate(locations):
        pad=scene.attach('6141',to=floor(x,z),by=('tube',0),color='dark brown')
        p=scene.attach('51270',to=pad.stud[0],by=('tube',0),color='orange' if i%4 else 'dark orange')
        scene.attach('33183',to=p.clip[0],by=('bar',0),yaw=45*(i%4),color='dark green')
        reserve(x,z)
    for i,(x,z) in enumerate(((-1,-6),(2,-9),(10,-9),(-17,8),(17,6))):
        pad=scene.attach('6141',to=floor(x,z),by=('tube',0),color='dark brown')
        p=scene.attach('3626cpb2',to=pad.stud[0],by=('hole',0),color='orange')
        scene.attach('6141',to=p.open[0],by=('tube',0),color='dark green'); reserve(x,z)
    for x,z,angle in ((-13,-4,-15),(14,5,-22)):
        fence,end=wooden_fence(angle)
        scene.attach(fence,to=floor(x,z),by=end,color='reddish brown')
        for fx in range(x-4,x+6): reserve(fx,z,1)
    for x,z,angle in ((-16,4,30),(3,5,-25),(16,1,65)):
        pad=scene.attach('6141',to=floor(x,z),by=('tube',0),color='dark brown')
        holder=scene.attach('3062b',to=pad.stud[0],by=('tube',0),color='dark green')
        scene.attach('1997',to=holder.open[0],by=('post',0),yaw=angle,color='dark green')
        reserve(x,z,1)
    # Scattered foliage and flat earth clods soften the exposed stud field.
    for z in range(-9,11):
        for x in range(-17,19):
            if (x,z) in occupied: continue
            if -17<=x<=2 and -3<=z<=6: continue
            if -6<=x<=2 and z in (7,8): continue
            seed=(x*71+z*137)%100
            if seed<18 and -15<=x<=16 and -8<=z<=9 and all((x+dx,z+dz) not in occupied for dx in range(-1,2) for dz in range(-1,2)):
                scene.attach('32607',to=floor(x,z),by=('tube',0),yaw=(seed%4)*90,
                             color='olive green' if seed%3 else 'dark green')
                reserve(x,z,2)
            elif seed<39:
                scene.attach('98138',to=floor(x,z),by=('tube',0),color='dark tan' if seed%3==0 else 'dark brown')
            elif seed<46:
                scene.attach('24866',to=floor(x,z),by=('tube',0),color='dark orange')
    return scene

if __name__ == '__main__':
    model=build()
    output=Path(__file__).resolve().parent
    print('Pieces:',len(parts(model)),flush=True)
    check(model)
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=12,el=12,width=1400,height=1600)
