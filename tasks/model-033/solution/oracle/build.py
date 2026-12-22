"""Lunar legionary: a brick-built little alien display model."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, placement, compatible, check, view


def put(a, stem, x=0, y=0, z=0, color='light bluish gray', rot=ID):
    """Place a grid-aligned piece, recording a real join wherever it seats."""
    desired = move(x,y,z) @ rot
    sources = [c for c in connectors(stem) if c.type in ('hole','tube')]
    for old in reversed(a.children):
        if isinstance(old.what, Assembly):
            continue
        for target in (*old.stud, *old.open):
            for source in sources:
                if compatible(target,source) and sum((v-w)**2 for v,w in zip(desired(source.at),target.at)) < 1e-8:
                    try:
                        p = placement(target,source,orient=rot)
                    except ValueError:
                        continue
                    if max(abs(v-w) for v,w in zip(p.t,desired.t)) < 1e-6:
                        return a.attach(stem,to=target,by=source,orient=rot,color=color)
    return a.add(stem,pose=desired,color=color)


def eye():
    a=Assembly('white_capsule_eye')
    base=put(a,'3021',color='black')
    # Quarter-circle tiles form a tall white oval on a black backing.
    for x in (-20,20):
        for z in (-10,10):
            # Native quarter tile has its round outside corner at +X,-Z.
            angle = {(20,-10):0, (20,10):90, (-20,10):180, (-20,-10):270}[x,z]
            put(a,'25269',x,-8,z,'white',spin(UP,angle))
    for z in (-10,10):
        put(a,'3070b',0,-8,z,'white')
    return a, base.tube[0]


def arm(name, armed=False):
    a=Assembly(name)
    socket=put(a,'14418',color='red')
    put(a,'3710',-20,-8,0,'red')
    put(a,'11477',0,-8,0,'red',spin(UP,90))
    glove=put(a,'11211',-40,-32,0,'white')
    put(a,'1126',-40,-40,0,'white')
    a.attach('98138',to=glove.open[1],by=('tube',0),color='white')
    if not armed:
        a.attach('98138',to=glove.open[0],by=('tube',0),color='white')
    return a,socket.ball[0],glove.open[0]


def raygun():
    a=Assembly('small_atomic_raygun')
    grip=put(a,'3005',color='black')
    body=put(a,'87087',0,-24,0,'dark turquoise')
    put(a,'3070b',0,-32,0,'light bluish gray')
    barrel=a.attach('3062b',to=body.open[0],by=('tube',0),color='light bluish gray')
    rim=a.attach('4740',to=barrel.open[0],by=('tube',0),color='light bluish gray')
    a.attach('98138',to=rim.open[0],by=('tube',0),color='trans bright green')
    return a,grip.hole[0]


def build():
    a=Assembly('Lunar Legionary')
    # A layered, rounded moon rock. Interleaved plates lock its foundation together.
    for x in (-120,-40,40,120):
        for z in (-120,-40,40,120):
            if abs(x)==120 and abs(z)==120:
                angle={(-120,-120):270,(120,-120):0,(120,120):90,(-120,120):180}[x,z]
                put(a,'30565',x,0,z,'dark bluish gray',spin(UP,angle))
            else:
                put(a,'3031',x,0,z,'dark bluish gray')
    for z in (-100,-60,-20,20,60,100):
        put(a,'4282',0,-8,z)
    for z in (-140,140):
        for x in (-60,60):
            put(a,'3795',x,-8,z)
    # The raised, rocky center has sloped edges and a studded walking surface.
    for x in (-60,60):
        for z in (-20,20):
            put(a,'2456',x,-32,z)
    for x in (-100,-60,-20,20,60,100):
        put(a,'3039',x,-32,-50,'light bluish gray')
        put(a,'3039',x,-32,50,'light bluish gray',spin(UP,180))
    for x,angle in ((-130,-90),(130,90)):
        for z in (-20,20):
            put(a,'3039',x,-32,z,'dark bluish gray',spin(UP,angle))
    for x in (-60,60):
        put(a,'3958',x,-40,0)
    # Four open rings, with dark floors, read as recessed impact craters.
    for cx,cz in ((-80,-120),(80,-120),(-80,120),(80,120)):
        for angle in (0,90,180,270):
            r=spin(UP,angle)
            # Corner ring's native center is (-10,+10), outside its solid arc.
            dx,_,dz=r((10,0,-10))
            bx,_,bz=r((30,0,-30))
            put(a,'2420',cx+bx,-16,cz+bz,'dark bluish gray',r @ spin(UP,90))
            put(a,'27925',cx+dx,-24,cz+dz,'light bluish gray',r)
        put(a,'14769',cx,-16,cz,'dark bluish gray')
    # Small scattered lunar stones and dark impact pits.
    for x,z in ((-150,-70),(150,70),(-130,70),(10,-90),(10,130),(-30,-130)):
        put(a,'54200',x,-8,z,'dark bluish gray',spin(UP,90 if x>0 else 270))
    for x,z in ((-150,90),(150,-90),(-10,-110),(10,110)):
        put(a,'98138',x,-16,z,'dark bluish gray')

    # Huge white sneakers with separate soles, rounded toes and grille laces.
    for x in (-60,60):
        put(a,'3032',x,-48,0,'white',spin(UP,90))
        put(a,'3032',x,-56,0,'white',spin(UP,90))
        for dx in (-20,20):
            put(a,'24309',x+dx,-80,-30,'white')
        put(a,'3001',x,-80,20,'white')
        put(a,'3010',x,-80,50,'white')
        put(a,'3031',x,-88,20,'white')
        put(a,'2412b',x,-96,-10,'light bluish gray')
        for dx in (-30,30):
            put(a,'3069b',x+dx,-96,40,'white',spin(UP,90))
        # Narrow red legs contrast with the broad shoes.
        put(a,'3941',x,-112,20,'red')
        put(a,'3941',x,-136,20,'red')
    # Flared Roman tunic/skirt, made with outward slopes.
    put(a,'3035',0,-144,20,'green')
    for x,angle in ((-50,-90),(50,90)):
        for z in (0,40):
            put(a,'3039',x,-168,z,'green',spin(UP,angle))
    put(a,'3037',0,-168,10,'green')
    put(a,'3037',0,-168,30,'green',spin(UP,180))
    put(a,'3031',0,-176,20,'green')
    for x in (-50,50):
        put(a,'2431',x,-176,20,'green',spin(UP,90))
    # Two-brick red torso, with shoulder balls integrated in a plate course.
    for z in (0,40):
        put(a,'3001',0,-200,z,'red')
    right_ball=put(a,'22890',40,-208,-10,'red')
    left_ball=put(a,'22890',-40,-208,-10,'red',spin(UP,180))
    put(a,'3023',0,-208,-10,'red')
    put(a,'3020',0,-208,20,'red')
    put(a,'3710',0,-208,50,'red')
    for x in (-50,50):
        put(a,'3070b',x,-216,-10,'red')
    for z in (0,40):
        put(a,'3001',0,-232,z,'red')
    put(a,'3031',0,-240,20,'red')

    # A large black head, smooth inset face, and two oversized white eyes.
    put(a,'3031',0,-248,20,'black')
    put(a,'3001',0,-272,20,'black',spin(UP,90))
    for x,angle in ((-30,-90),(30,90)):
        for z in (0,40):
            put(a,'3660b',x,-272,z,'black',spin(UP,angle))
    for y in (-296,-320):
        put(a,'2456',0,y,20,'black')
        put(a,'3009',0,y,50,'black')
        if y==-296:
            front=[]
            for x in (-50,-30,-10,10,30,50):
                front.append(put(a,'87087' if x in (-30,30) else '3005',x,y,-10,'black'))
        else:
            put(a,'3009',0,y,-10,'black')
    # Capsule eyes seat on the center tubes, allowing the half-stud spacing.
    e,reference=eye()
    face_rot=spin((1,0,0),90) @ spin(UP,-90)
    for holder in (front[1],front[4]):
        a.attach(e,to=holder.open[0],by=reference,orient=face_rot,color='white')

    # Broad helmet brim, curved shell, cheek guards, and yellow brush crest.
    put(a,'3035',0,-328,20,'green')
    put(a,'3795',0,-328,-40,'green')
    put(a,'3795',0,-328,80,'green')
    put(a,'6636',0,-336,-50,'green')
    put(a,'6636',0,-336,90,'green')
    put(a,'2456',0,-352,20,'green',spin(UP,90))
    for x,angle in ((-50,-90),(50,90)):
        for z in (-20,20,60):
            put(a,'24309',x,-352,z,'green',spin(UP,angle))
    # Cheek guards hang from the brim behind the exposed eyes.
    for x in (-70,70):
        for y in (-320,-296):
            put(a,'3004',x,y,40,'green',spin(UP,90))
    put(a,'3795',0,-360,20,'green',spin(UP,90))
    put(a,'2877',-10,-384,20,'yellow',spin(UP,90))
    put(a,'2877',10,-384,20,'yellow',spin(UP,-90))
    put(a,'3039',0,-384,-10,'yellow')
    put(a,'3039',0,-384,50,'yellow',spin(UP,180))
    for z in (-10,10,30,50):
        put(a,'2412b',0,-392,z,'yellow')

    # The two arms share a sleeve design but have independent ball-joint poses.
    raised,ball,hand=arm('raised_red_sleeve',armed=True)
    raised_rot=spin((0,0,1),-35) @ spin(UP,180)
    arm_copy=a.attach(raised,to=right_ball.ball[0],by=ball,orient=raised_rot)
    gun,grip=raygun()
    gun_rot=raised_rot @ spin((1,0,0),90) @ spin(UP,-90)
    a.attach(gun,to=arm_copy.connector(hand),by=grip,orient=gun_rot)
    lowered,ball,_=arm('lowered_red_sleeve')
    a.attach(lowered,to=left_ball.ball[0],by=ball,orient=spin((0,0,1),-40))
    return a


if __name__=='__main__':
    model=build()
    check(model)
    folder=Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model,folder / 'preview.png',az=25,el=18,width=1400,height=1200)
    view(model,folder / 'back.png',az=210,el=22,width=1200,height=1200)
