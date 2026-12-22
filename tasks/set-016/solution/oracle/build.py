"""Harbor Break — a brick-built waterfront action diorama.
All coordinates use a single integer stud lattice; heights are plate counts.
"""
from brickagent import Assembly, ID, UP, at, move, spin, check, view
from pathlib import Path
import random

PLATES = {(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',
          (2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',
          (4,4):'3031',(6,4):'3032',(8,4):'3035',(8,6):'3036'}
BRICKS = {(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',
          (2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
TILES = {(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',(6,1):'6636',(8,1):'4162',
         (2,2):'3068b',(4,2):'87079'}

def rect(a, table, x,z,w,d,h,c):
    """Place a rectangle whose lower left stud is (x,z), top at h plates."""
    if (w,d) in table:
        stem=table[w,d]; rot=ID
    else:
        stem=table[d,w]; rot=spin(UP,90)
    return a.add(stem, pose=at(x=x+(w-1)/2,y=-h,z=z+(d-1)/2)@rot,color=c)

def plate(a,x,z,w,d,h,c):return rect(a,PLATES,x,z,w,d,h,c)
def brick(a,x,z,w,d,h,c):return rect(a,BRICKS,x,z,w,d,h,c)
def tile(a,x,z,w,d,h,c):return rect(a,TILES,x,z,w,d,h,c)

def pier():
    a=Assembly('Quay and tidal harbor')
    # Two crossed layers lock all forty-eight studs of the plinth together.
    for x in range(-24,24,8):
        for z in range(-14,22,6):plate(a,x,z,8,6,0,'black')
    for x in range(-24,24,6):
        plate(a,x,-14,6,4,1,'dark bluish gray')
        for z in (-10,-2,6,14):plate(a,x,z,6,8,1,'dark bluish gray')
    # Reinforced raised concrete platform, with a continuous water-facing wall.
    for z in range(-14,10,2):
        for x in range(-24,24,8):
            brick(a,x,z,8,2,4,'dark bluish gray' if z in (-14,8) or x in (-24,16) else 'light bluish gray')
    for x in range(-24,24,8):
        plate(a,x,-14,8,2,5,'light bluish gray')
        for z in (-12,-8,-4,0,4):plate(a,x,z,8,4,5,'light bluish gray')
        plate(a,x,8,8,2,5,'light bluish gray')
    # Reserve studs for feet, concealed chassis supports, and bollards.
    occupied=set()
    def reserve(x,z,w,d):occupied.update((xx,zz) for xx in range(x,x+w) for zz in range(z,z+d))
    reserve(-18,-6,4,3);reserve(-20,-1,4,3)
    reserve(2,-2,4,2);reserve(8,-2,4,2)
    for x in (-22,-11,0,11,20):reserve(x,6,3,3)
    for x,z in [(-8,-3),(-8,-6),(-5,-7),(-1,-7),(0,-6),(4,-7)]:reserve(x,z,1,1)
    reserve(-9,0,2,1)
    # Staggered small concrete tiles, a parking bay, and a hazard edge.
    rng=random.Random(42)
    for z in range(-14,10):
        x=-24
        while x<24:
            if (x,z) in occupied:x+=1;continue
            w=2 if x+1<24 and (x+1,z) not in occupied else 1
            c='light bluish gray'
            if rng.random()<.13:c='dark bluish gray'
            if z in (-9,5) and -7<=x<19:c='white'
            if z==9:c='yellow' if ((x+24)//2)%2==0 else 'black'
            if z==-14:c='dark bluish gray'
            tile(a,x,z,w,1,6,c);x+=w
    # Water: darker depth under many translucent ripples.
    for z in (10,14,18):
        plate(a,-24,z,4,4,2,'dark azure')
        for x in (-20,-12,-4,4,12):plate(a,x,z,8,4,2,'dark azure')
        plate(a,20,z,4,4,2,'dark azure')
    # Long irregular color bands suggest rippling harbor water rather than a checkerboard.
    import math
    crests={(-20,13),(-18,13),(-16,14),(-14,14),(-2,18),(0,18),(2,19),(14,12),(16,12),(18,13),(8,16),(10,16)}
    for z in range(10,22):
        for x in range(-24,24,2):
            wave=(z+round(1.5*math.sin(x*.23)))%6
            c={0:'medium azure',1:'dark azure',2:'dark azure',3:'blue',4:'dark blue',5:'blue'}[wave]
            if z==21 or x==-24 or x==22:c='dark blue'
            if (x,z) in crests:
                b=plate(a,x,z,2,1,3,c)
                a.attach('3069b',to=b.stud[0],by=('hole',0),orient=ID,color='white' if x%4 else 'trans clear')
            else:tile(a,x,z,2,1,3,c)
    # Posts stand on the quay and clearly silhouette against the water.
    for x in (-22,-11,0,11,20):
        plate(a,x,6,3,2,6,'dark bluish gray')
        plate(a,x,8,3,1,6,'dark bluish gray')
        b=a.add('3941',pose=at(x=x+.5,y=-9,z=7.5),color='reddish brown')
        b=a.attach('3941',to=b.stud[0],by=('hole',0),orient=ID,color='dark tan')
        b=a.attach('3941',to=b.stud[0],by=('hole',0),orient=ID,color='reddish brown')
        b=a.attach('4032',to=b.stud[0],by=('hole',0),orient=ID,color='black')
        a.attach('14769',to=b.stud[0],by=('hole',0),orient=ID,color='black')
    return a

def fighter():
    a=Assembly('Barefoot karate fighter')
    # Bare feet with tan toes; wide staggered stance.
    for x,z in [(-18,-6),(-20,-1)]:
        plate(a,x,z,4,2,6,'tan')
        plate(a,x,z+2,4,1,6,'tan')
        plate(a,x,z,3,2,7,'tan')
        plate(a,x,z+2,3,1,7,'tan')
        for zz in range(z,z+3):tile(a,x+3,zz,1,1,7,'tan')
    # Legs climb in a stepped lunge, joined by the waist.
    for h in (10,13,16):
        brick(a,-17,-6,2,3,h,'white')
        brick(a,-19,-1,2,3,h,'white')
    plate(a,-17,-6,2,1,17,'white')
    for z in (-5,-3,-1):plate(a,-19,z,6,2,17,'white')
    plate(a,-19,1,2,1,17,'white')
    # Belt encircles a tighter body, with an unmistakable knot and hanging ends.
    plate(a,-19,-5,6,2,18,'black');plate(a,-19,-3,6,2,18,'black');plate(a,-19,-1,6,2,18,'black')
    knot=a.add('87087',pose=at(x=-14,y=-21,z=-3)@spin(UP,90),color='black')
    a.attach('3069b',to=knot.open[0],by=('hole',0),orient=spin((0,0,1),90),color='black')
    for h in (21,24):
        for z in (-5,-3,-1):brick(a,-18,z,4,2,h,'white')
    for z in (-5,-3,-1):brick(a,-18,z,3,2,27,'white')
    for z in range(-5,1):
        b=a.add('87087',pose=at(x=-15,y=-27,z=z)@spin(UP,90),color='tan' if z in (-3,-2) else 'white')
        if z in (-4,-1):
            lapel=a.attach('3623',to=b.open[0],by=('hole',1),orient=spin((1,0,0),-25 if z==-4 else 25)@spin((0,0,1),90),color='light bluish gray')
            a.attach('63864',to=lapel.stud[0],by=('hole',0),orient=lapel.pose,color='white')
    plate(a,-18,-5,4,4,28,'white')
    # This shoulder plate joins the guarded arm positively to the torso.
    plate(a,-18,-1,4,4,28,'white')
    # Rear guard arm, tucked with the bare fist at the ribs.
    brick(a,-18,1,4,2,24,'white')
    brick(a,-18,1,2,2,21,'white')
    brick(a,-16,1,2,2,21,'tan')
    plate(a,-18,1,4,2,25,'white')
    plate(a,-18,1,4,2,26,'white')
    plate(a,-18,1,4,2,27,'white')
    # The striking sleeve is a real ball-jointed assembly, angled down at impact.
    base=a.add('22890',pose=at(x=-15.5,y=-29,z=0),color='white')
    arm=Assembly('Extended striking arm')
    socket=arm.add('14418',color='white')
    slab=arm.attach('3034',to=socket.open[0],by=('hole',12),orient=ID,color='white')
    # The eight-stud underside plate carries a six-stud sleeve and tan closed fist.
    # Compute positions from the carrier's actual origin, avoiding half-stud guesses.
    sx,sy,sz=slab.pose.t
    arm.add('2456',pose=move(sx+20,sy-24,sz),color='white')
    arm.add('3004',pose=move(sx-50,sy-24,sz)@spin(UP,90),color='tan')
    for zz in (sz-10,sz+10):
        knuckle=arm.add('87087',pose=move(sx-70,sy-24,zz)@spin(UP,-90),color='tan')
        if zz==sz-10:
            impact=arm.attach('3022',to=knuckle.open[0],by=('hole',3),orient=spin(UP,-90)@spin((1,0,0),90),color='dark blue')
            arm.attach('3069b',to=impact.stud[0],by=('hole',0),orient=impact.pose,color='light bluish gray')
    arm.add('3022',pose=move(sx-60,sy-32,sz),color='tan')
    a.attach(arm,to=base.ball[0],by=socket.ball[0],orient=spin((0,0,1),35)@spin(UP,180))
    # Neck and head: broad, expressive face, black hair, continuous red band.
    brick(a,-17,-3,2,2,31,'tan')
    for h in (34,37):
        brick(a,-17,-4,3,2,h,'tan');brick(a,-17,-2,3,2,h,'tan')
        for z in range(-4,0):
            b=a.add('87087',pose=at(x=-14,y=-h,z=z)@spin(UP,90),color='tan')
            if h==37 and z in (-4,-1):
                a.attach('98138pz0',to=b.open[0],by=('tube',0),color='black')
            if h==37 and z in (-3,-2):
                a.attach('3070b',to=b.open[0],by=('hole',0),color='tan')
            if h==34 and z in (-4,-1):
                a.attach('98138',to=b.open[0],by=('tube',0),color='tan')
            if h==34 and z==-3:
                a.attach('2412b',to=b.open[0],by=('hole',0),orient=spin(UP,90)@spin((1,0,0),90),color='white')
    plate(a,-17,-4,4,1,38,'red');plate(a,-19,-3,6,1,38,'red')
    plate(a,-19,-2,6,1,38,'red');plate(a,-17,-1,4,1,38,'red')
    plate(a,-17,-4,4,2,39,'black');plate(a,-17,-2,4,2,39,'black')
    tile(a,-17,-4,4,1,40,'black');tile(a,-17,-3,4,1,40,'black')
    tile(a,-17,-2,4,1,40,'black');tile(a,-17,-1,4,1,40,'black')
    return a

def sedan():
    a=Assembly('Crumpled blue sedan')
    for x in (2,8):brick(a,x,-2,4,2,8,'black')
    for x in range(-6,18,8):
        for z in (-3,-1,1):plate(a,x,z,8,2,9,'black')
    # Four real wheel/tyre pairs on short Technic axles.
    for x in (-3,13):
        for z,sgn in [(-3,-1),(2,1)]:
            hub=a.add('3700',pose=at(x=x+.5,y=-12,z=z),color='black')
            ax=a.attach('3704',to=hub.socket[0],by=('axle',0),slide=-sgn*20,color='black')
            rim=a.attach('55982',to=ax.axle[0],by=('cross',0),orient=ID if sgn==-1 else spin(UP,180),color='light bluish gray')
            a.attach('30391',to=rim.fixed[0],by=('fixed',0),color='black')
    # Engine bay and trunk start as a narrow, rigid central tub.
    for x in (-4,-2,0,2,4,6,8,10,12,14):
        for z in (-2,0):brick(a,x,z,2,2,12,'dark bluish gray')
    for x in (-5,16):
        for z in (-2,0):brick(a,x,z,1,2,12,'dark bluish gray')
    # Front and rear faces use outward studs for headlights and lamps.
    for x,turn in [(-6,-90),(17,90)]:
        for z in range(-3,3):
            b=a.add('87087',pose=at(x=x,y=-12,z=z)@spin(UP,turn),color='dark blue')
            c=('trans yellow' if z in (1,2) else 'light bluish gray') if x==-6 else ('trans red' if z in (-3,-2,1,2) else 'light bluish gray')
            if x==17 and z==-1:
                a.attach('3069bpa1',to=b.open[0],by=('hole',0),orient=spin(UP,90)@spin((1,0,0),90),color='black')
            elif x!=17 or z!=0:
                a.attach('3070b',to=b.open[0],by=('hole',0),color=c)
    # Studded cabin pan and sills.
    for x in (-6,0,6,12):
        for z in (-3,-1,1):plate(a,x,z,6,2,13,'dark blue' if x>=0 else 'dark bluish gray')
    for z in (-4,3):
        brick(a,0,z,6,1,12,'dark blue');brick(a,6,z,6,1,12,'dark blue')
        plate(a,0,z,6,1,13,'dark blue');plate(a,6,z,6,1,13,'dark blue')
        brick(a,6,z,6,1,16,'dark blue');plate(a,6,z,4,1,17,'dark blue')
    brick(a,0,3,6,1,16,'dark blue');plate(a,2,3,3,1,17,'dark blue')
    # Fenders arch over an open wheel well; no brick fills the tyre clearance.
    for x in (-3,13):
        for z in (-3,2):
            brick(a,x,z,2,1,16,'dark blue')
            plate(a,x-1,z-1 if z==-3 else z,4,2,17,'dark blue')
            tile(a,x-1,z-1 if z==-3 else z+1,4,1,18,'dark blue')
    # Seats, dashboard, and center console remain visible through shattered glass.
    for x in (3,7):
        brick(a,x,-2,2,4,16,'dark tan');plate(a,x,-2,2,4,17,'dark tan')
        brick(a,x+1,0,1,2,20,'dark tan')
    brick(a,1,-2,1,4,16,'black')
    a.add('3829c01',pose=at(x=1,y=-17,z=-1.5)@spin(UP,90),color='black')
    tile(a,4,-1,4,1,18,'black')
    # Sloping A and C pillars narrow the cabin toward its eight-stud roof.
    for x,turn in [(0,-90),(11,90)]:
        for z in (-4,2):
            if x==0 and z==-4:brick(a,x,z,1,2,16,'dark blue')
            else:brick(a,x,z+1 if z==-4 else z,1,1,16,'dark blue')
            for xx,h in [(x+(1 if x==0 else -1),19),(x+(2 if x==0 else -2),22)]:
                a.add('3039',pose=at(x=xx,y=-h,z=z+.5)@spin(UP,turn),color='dark blue')
    for z in (-4,3):
        # Slim black B pillar divides front and rear side windows.
        brick(a,5,z,1,1,19,'black');brick(a,5,z,1,1,22,'black')
    # Glass fragments follow lower window edges, leaving jagged, empty centers.
    for z in (-2,-1,0,1):
        brick(a,11,z,1,1,16,'trans light blue')
    for z in (-2,1):brick(a,0,z,1,1,16,'trans light blue')
    brick(a,11,-2,1,1,19,'trans light blue')
    for x,z in [(3,3),(7,3),(8,-4)]:
        plate(a,x,z,2,1,18,'trans light blue')
        brick(a,x,z,1,1,21,'trans light blue')
    # Front window shards are tilted cheese slopes seated on the remaining glass.
    for z in (-2,1):
        b=a.add('3024',pose=at(x=0,y=-17,z=z),color='trans light blue')
        a.attach('54200',to=b.stud[0],by=('hole',0),orient=ID,color='trans light blue')
    # Roof frame and smooth blue roof, with a thin black weather seal.
    plate(a,2,-4,4,1,23,'black');plate(a,6,-4,4,1,23,'black')
    plate(a,2,3,4,1,23,'black');plate(a,6,3,4,1,23,'black')
    for x in (2,8):plate(a,x,-3,2,6,23,'black')
    for x in (2,6):
        for z in (-4,0):plate(a,x,z,4,4,24,'dark blue')
        for z in (-4,-2,0,2):tile(a,x,z,4,2,25,'dark blue')
    # Trunk and bumper: recognizably a sedan with a separate rear deck.
    for x in (12,14,16):
        for z in (-2,0):
            brick(a,x,z,2,2,16,'dark blue')
            tile(a,x,z,2,2,17,'dark blue')
    # Low exposed engine, with ribs visible between folded hood panels.
    for x in (-5,):
        for z in (-2,0):
            p=plate(a,x,z,2,2,14,'black')
            a.attach('2412b',to=p.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    # Two genuine hinge folds raise different panels out of the engine bay.
    for z,angle in [(-1.5,-45),(.5,-22)]:
        # Base occupies one stud along X and two along Z.
        b=a.add('3937',pose=at(x=-2,y=-16,z=z)@spin(UP,90),color='dark blue')
        t=a.attach('3938',to=b.hinge[0],by=('hinge',0),yaw=angle,color='dark blue')
        p=a.attach('3020',to=t.open[0],by=('hole',1),orient=t.pose@spin(UP,90),color='dark blue')
        a.attach('87079',to=p.stud[0],by=('hole',0),orient=p.pose,color='dark blue')
    # The shattered front corner folds down around the striking fist.
    for z in (1,):
        b=a.add('3024',pose=at(x=-6,y=-14,z=z),color='dark blue')
        a.attach('54200',to=b.stud[0],by=('hole',0),orient=spin(UP,90),color='dark blue')
    # A door hangs from one ball joint, both open and sagging.
    brick(a,3,-4,1,2,16,'dark blue');plate(a,3,-4,1,2,17,'dark blue')
    mount=a.add('22890',pose=at(x=3,y=-18,z=-3.5)@spin(UP,-90),color='dark bluish gray')
    door=Assembly('Door hanging from a single hinge')
    sock=door.add('14418',color='dark bluish gray')
    skin=door.attach('3031',to=sock.open[0],by=('hole',8),orient=ID,color='dark blue')
    sx,sy,sz=skin.pose.t
    # Door skin, a chrome handle, and an incomplete glass window in a blue frame.
    glass=door.add('3020',pose=move(sx-20,sy-8,sz-40)@spin(UP,90),color='trans light blue')
    door.add('3710',pose=move(sx+30,sy-8,sz-40)@spin(UP,90),color='dark blue')
    door.add('3023',pose=move(sx+10,sy-8,sz-20)@spin(UP,90),color='dark blue')
    door.add('3710',pose=move(sx,sy-16,sz-70),color='dark blue')
    door.add('3070b',pose=move(sx+30,sy-16,sz-50),color='dark blue')
    door.add('3070b',pose=move(sx-30,sy-16,sz-50),color='trans light blue')
    door.add('2431',pose=move(sx,sy-16,sz-30),color='dark blue')
    door.add('3069b',pose=move(sx-20,sy-16,sz-10),color='light bluish gray')
    door.add('3069b',pose=move(sx+20,sy-16,sz-10),color='dark blue')
    lower=door.add('3020',pose=move(sx,sy-8,sz+20),color='dark blue')
    door.attach('87079',to=lower.stud[0],by=('hole',0),orient=ID,color='dark blue')
    a.attach(door,to=mount.ball[0],by=sock.ball[0],orient=spin(UP,-25)@spin((0,0,1),8)@spin(UP,180)@spin((1,0,0),-90))
    return a

def debris():
    a=Assembly('Glass and wreckage on the concrete')
    for i,(x,z) in enumerate([(-8,-3),(-8,-6),(-5,-7),(-1,-7),(0,-6),(4,-7)]):
        b=plate(a,x,z,1,1,6,'light bluish gray')
        a.attach('54200',to=b.stud[0],by=('hole',0),orient=spin(UP,(i%4)*90),color='trans light blue' if i%2 else 'trans clear')
    b=plate(a,-9,0,2,1,6,'dark bluish gray')
    a.attach('2412b',to=b.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    return a

def build():
    scene=Assembly('HARBOR BREAK')
    scene.add(pier())
    scene.add(fighter())
    scene.add(sedan())
    scene.add(debris())
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=45,el=32,width=1600,height=1100)
    view(model,output / 'waterfront.png',az=210,el=30,width=1600,height=1100)
