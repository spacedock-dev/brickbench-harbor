"""Gold seam: a timber mine portal, loaded rail cart, and brick-built miner."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view
from pathlib import Path
import numpy as np

X = (1, 0, 0)
Z = (0, 0, 1)

def put(a, stem, color, x, y, z, turn=0, orient=None):
    """Seat a planned grid placement by a real connector whenever one is present."""
    orient = spin(UP, turn) if orient is None else orient
    pose = move(x, y, z) @ orient
    for typ in ('hole', 'tube', 'post'):
        for c in connectors(stem, typ):
            p = pose(c.at)
            axis = orient.dir(c.axis)
            for old in reversed(a.children):
                if isinstance(old.what, Assembly): continue
                for st in ('stud', 'open'):
                    for target in getattr(old, st):
                        if np.linalg.norm(np.array(p)-target.at) < 1e-7 and np.linalg.norm(np.array(axis)-target.axis)<1e-7:
                            if compatible(c, target):
                                return a.attach(stem, to=target, by=(typ,c.index), orient=orient, color=color)
    return a.add(stem, pose=pose, color=color)


def cart():
    a = Assembly('ore_cart')
    # Chassis height makes the four tyres rest exactly on the tiled rails.
    mounts = [put(a,'2926','black',0,-46,z) for z in (-30,30)]
    for m in mounts:
        for side in (0,1):
            rim=a.attach('6014b',to=m.hinge[side],by=('hinge',0),color='yellow')
            a.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    put(a,'3032','yellow',0,-54,0,90)
    for x in (-30,30):
        put(a,'3010','light bluish gray',x,-78,0,90)
        for z in (-50,50): put(a,'3005','light bluish gray',x,-78,z)
        put(a,'15207','reddish brown',x,-102,0,90 if x<0 else -90)
    for z in (-50,50):
        put(a,'3004','light bluish gray',0,-78,z)
        put(a,'3010','light bluish gray',0,-102,z)
    # Dense, asymmetric ore load, with individually stepped exposed nuggets.
    for z in (-20,20): put(a,'3003','yellow',0,-78,z)
    put(a,'3037','yellow',-10,-102,0,90)
    put(a,'3039','bright light orange',0,-126,10,180)
    put(a,'3005','yellow',-10,-126,-30)
    put(a,'3005','yellow',10,-150,10)
    return a


def miner():
    a=Assembly('miner_with_pickaxe')
    for x in (-10,10):
        put(a,'3004','black',x,-24,0,90)
        for y in (-48,-72): put(a,'3004','dark blue',x,y,0,90)
    put(a,'3004','orange',0,-96,-10)
    put(a,'3004','dark blue',0,-96,10)
    # Head bridges the shoulders and gives the small figure a broad cartoon face.
    for x in (-30,30): put(a,'3004','orange',x,-96,0,90)
    head=put(a,'30414','tan',0,-120,10,180)
    for i in (1,2): a.attach('98138p07',to=head.open[i],by=('tube',0),color='white')
    put(a,'6081','yellow',0,-152,-10,180)
    # A gloved hand uses a side stud to hold a vertically oriented bar clip.
    put(a,'3005','yellow',-30,-72,10)
    glove=put(a,'47905','black',30,-72,10)
    spacer=a.attach('6141',to=glove.open[1],by=('tube',0),orient=spin(X,-90),color='dark bluish gray')
    spacer=a.attach('6141',to=spacer.stud[0],by=('tube',0),orient=spin(X,-90),color='dark bluish gray')
    clip=a.attach('4081b',to=spacer.stud[0],by=('hole',0),orient=spin(Z,90)@spin(X,-90),color='blue')
    shaft=a.attach('3957b',to=clip.clip[0],by=('bar',0),orient=spin(X,180),slide=16.5,color='light bluish gray')
    head=a.attach('47905',to=shaft.tube[0],by=('open',0),orient=spin(X,90),color='black')
    cross=a.attach('3023b',to=head.open[1],by=('hole',0),orient=ID,color='tan')
    a.attach('85984',to=cross.stud[0],by=('hole',1),orient=ID,color='black')
    a.attach('85984',to=cross.stud[1],by=('hole',1),orient=spin(UP,180),color='black')
    return a


def build():
    a=Assembly('mine_site')
    put(a,'91405','bright green',0,0,0)
    # A solid dark tunnel sits behind an open, timber-framed portal.
    for y in (-24,-48): put(a,'2456','black',-20,y,-140)
    for y in (-72,-96,-120,-144):
        for x in (-50,10): put(a,'3002','black',x,y,-140)
    for x in (-100,60):
        for y in (-24,-48): put(a,'3002','reddish brown',x,y,-90,90)
        for y in (-72,-96,-120,-144): put(a,'30136','dark orange',x,y,-70)
    # Paired lintels and a binding plate bridge both timber posts.
    for x in (-60,20):
        for z in (-90,-70): put(a,'3010','reddish brown',x,-168,z)
    put(a,'3795','reddish brown',-20,-176,-80)
    # Stratified rock shoulders, irregular earth/grass cap.
    for x in (-140,100):
        put(a,'3001','dark bluish gray',x,-24,-80,90)
        for zz in (-90,-50): put(a,'3676','dark bluish gray',x-10,-48,zz)
        for xx in (x-10,x+10):
            for zz in (-100,-60):
                if not (x==100 and zz==-60):
                    put(a,'3245c','light bluish gray',xx,-96,zz,90)
        if x==100:
            for zz in (-70,-50): put(a,'3004','light bluish gray',x,-72,zz)
            put(a,'3003','yellow',x,-96,-60)
        put(a,'3001','light bluish gray',x,-120,-80,90)
        put(a,'3001','dark tan',x,-144,-80,90)
        for zz in (-100,-60): put(a,'3039','green',x,-168,zz+10,180)
    put(a,'3001','dark bluish gray',-20,-200,-80)
    # Sloping stone at the two lintel ends breaks the rectangular skyline.
    for x in (-90,50): put(a,'3023b','tan',x,-176,-80,90)
    for z in (-90,-70):
        put(a,'3040b','tan',-70,-200,z,-90)
        put(a,'3040b','tan',30,-200,z,90)
    for x in (-50,-30): put(a,'3040b','medium nougat',x,-224,-70)
    # Stone blocks finish the rear edge of the tunnel.
    for x in (-60,20): put(a,'3004','dark bluish gray',x,-168,-130)
    # Rail beds and smooth running surfaces.
    for x in (-80,40):
        put(a,'3034','light bluish gray',x,-8,40,90)
        for z in (0,80): put(a,'87079','light bluish gray',x,-16,z,90)
    # Small soil patches keep the exposed ground varied.
    put(a,'3020','tan',-140,-8,100,90)
    put(a,'3020','tan',100,-8,120)
    put(a,'3068b','dark tan',-20,-8,60)
    # Gravel path and timber sleepers occupy the space between the tracks.
    for z in (-30,130): put(a,'3710','tan',-20,-8,z)
    for z in (-10,90): put(a,'3068b','dark tan',-20,-8,z+10)
    a.add(cart(),pose=move(-20,0,60))
    a.add(miner(),pose=move(100,0,60))
    for x in (-150,130): put(a,'85080','light bluish gray',x,-24,10)
    # Small rooted plants soften the cut rock and the edge of the vignette.
    for x,z in ((-130,110),(130,-10),(-130,10)):
        put(a,'4727','bright green',x,-32 if z==110 else -48,z)
    for x,z in ((-110,150),(110,130)):
        put(a,'3062b','dark orange',x,-32 if x==110 else -24,z)
        put(a,'33291','bright green',x,-40 if x==110 else -32,z)
    # Present the open portal to BrickAgent's standard three-quarter camera.
    model=Assembly('Gold_Seam_Mine')
    model.add(a,pose=spin(UP,180))
    return model

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=24)
