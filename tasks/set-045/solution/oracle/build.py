"""RELATIVITY COURT — three gravity directions in a monochrome stair sculpture."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'
TURN = spin(UP, 90)


def person(title, shirt, trousers, hair):
    fig = Assembly(title)
    hips = fig.add('3815b', color=trousers)
    legs = [fig.attach(s, to=hips.hinge[i], by=('hinge',0), color=trousers)
            for i,s in enumerate(('3816c','3817c'))]
    torso = fig.attach('973', to=hips.fixed[1], by=('fixed',0), color=shirt)
    for i,s in enumerate(('3818','3819')):
        arm = fig.attach(s, to=torso.hinge[i], by=('hinge',0), yaw=210 if i==0 else 150, color=shirt)
        fig.attach('3820', to=arm.hinge[1], by=('hinge',0), color='yellow')
    head = fig.attach('3626bp01', to=torso.pin[0], by=('socket',0), color='yellow')
    fig.attach(hair, to=head.open[0], color='black')
    return fig, legs[0].hole[2]


def flight(title, shirt, trousers, hair, bridge=False):
    """A connected 12 x 4 stair flight, with a rear-facing mounting hole."""
    a = Assembly(title)
    # Subfloor: one-stud transverse ribs, united by two staggered plate courses.
    mount = a.add('4070', color=GRAY)
    a.add('3622', pose=move(0,0,-40) @ TURN, color=GRAY)
    for x in range(20,240,20):
        a.add('3010', pose=move(x,0,-30) @ TURN, color=GRAY)
    for x in (30,110,190):
        a.add('3031', pose=move(x,-8,-30), color=GRAY)
    for x in (70,150):
        a.add('3031',pose=move(x,-16,-30),color=GRAY)
    for x in (10,210):
        a.add('3020',pose=move(x,-16,-30) @ TURN,color=GRAY)
    front_mount = None
    # Six broad treads, with a four-stud top landing.
    for j in range(12):
        h = 0 if j<2 else min(j-1,6)*16
        y = -16
        for k in range(h//24):
            y -= 24
            if bridge and j==11 and k==3:
                a.add('3622',pose=move(j*20,y,-20) @ TURN,color=GRAY)
                front_mount = a.add('87087',pose=move(j*20,y,-60),color=GRAY)
            else:
                a.add('3010', pose=move(j*20,y,-30) @ TURN, color=GRAY)
        for k in range((h%24)//8):
            y -= 8
            a.add('3710', pose=move(j*20,y,-30) @ TURN, color=GRAY)
        # Top landing has a two-stud attachment island for the resident.
        if j in (9,10):
            a.add('3070b', pose=move(j*20,y-8,-60), color=GRAY)
            a.add('3069b', pose=move(j*20,y-8,-10) @ TURN, color=GRAY)
        elif j in (8,11):
            # Leave the rear stud exposed for the portal's piers.
            a.add('63864', pose=move(j*20,y-8,-40) @ TURN, color=GRAY)
            a.add('3024', pose=move(j*20,y-8,0), color=GRAY)
        else:
            a.add('2431', pose=move(j*20,y-8,-30) @ TURN, color=DARK if 2<=j<=7 else GRAY)
    # Arched doorway, with clean layered capitals and a tiled lintel.
    for x in (160,220):
        for k in range(4):
            a.add('3005', pose=move(x,-120-24*(k+1),0), color=GRAY)
    arch = a.add('6182', pose=move(190,-264,0), color=GRAY)
    cap = a.attach('3710', to=arch.stud[0], by=('hole',0), orient=ID, color=DARK)
    a.attach('2431', to=cap.stud[0], by=('hole',0), orient=ID, color=GRAY)
    # The figure's feet snap to its own landing, regardless of the flight's rotation.
    fig, foot = person(title+' resident',shirt,trousers,hair)
    island = a.add('3023', pose=move(190,-120,-40), color=GRAY)
    a.attach(fig,to=island.stud[0],by=foot,orient=ID)
    return a, mount.hole[0], None if front_mount is None else front_mount.open[0]


def build():
    scene = Assembly('RELATIVITY COURT')
    # A wide, interlocked three-course exhibition plinth, 32 x 12 studs.
    for x in range(-230,331,80):
        for z in (-70,10,90):
            scene.add('3031',pose=move(x,24,z),color='black')
    # Large plates stagger across seams in both horizontal directions.
    for x,stem in ((-210,'3958'),(-70,'3036'),(90,'3036'),(270,'3033')):
        for z in (-50,70):
            scene.add(stem,pose=move(x,16,z),color=DARK)
    # Solid platform course, banded sides and tiled exposed floor.
    for x in range(-230,331,80):
        for z in (-70,10,90):
            scene.add('3031',pose=move(x,8,z),color=DARK)
    for x in range(-250,351,40):
        for z in range(-90,111,40):
            if (z==70 and x not in (-170,-130,-90,-50,70,110,150,190,230,350)) or (x in range(-210,0,40) and z in (-10,30)):
                continue
            scene.add('3022' if (x,z) in ((10,-50),(170,-50)) else '3068b',pose=move(x,0,z),color=DARK)
    for x in (-200,320):
        for z in (60,80):
            scene.add('3070b',pose=move(x,0,z),color=DARK)
    # The wall is a pair of twelve-stud arches, with a shared central pier.
    # Stud grid extends from -260 through 360; all wall parts stand on the plinth.
    anchors = {}
    tower_x = set((-260,-240,-220,-20,0,20,40,260,280,300))
    # Piers rise from exposed plinth studs; open clerestories frame the upper flight.
    for course in range(1,23):
        y = 8-24*course
        xs = set(range(-260,301,20)) if course==19 else set(tower_x)
        if 16<=course<=18:
            xs -= set(range(-240,-19,20)) | set(range(40,261,20))
        for z in (60,80):
            for x in sorted(xs):
                # special mount locations are selected after the course offset.
                special = z==60 and (x,course) in ((-220,1),(40,13))
                b = scene.add('87087' if special else '3005',pose=move(x,y,z),color=GRAY)
                if special: anchors[(x,course)] = b
    for x in (-130,150):
        for z in (60,80):
            arch = scene.add('6108',pose=move(x,8-432,z),color=GRAY)
            for i in (8,9,10,11):
                b = scene.attach('3005',to=arch.stud[i],by=('hole',0),orient=ID,color=GRAY)
                if i>=10:
                    scene.attach('3005',to=b.stud[0],by=('hole',0),orient=ID,color=GRAY)
    # Two overlapping lintel courses make the roof one rigid span.
    for z in (60,80):
        for x,stem in ((-190,'3008'),(-70,'3010'),(-20,'3005'),(0,'87087' if z==60 else '3005'),(90,'3008'),(210,'3010'),(280,'3622')):
            b = scene.add(stem,pose=move(x,8-552,z),color=GRAY)
            if x==0 and z==60:
                anchors[(0,23)] = b
        for x,stem in ((-230,'3010'),(-110,'3008'),(50,'3008'),(210,'3008'),(300,'3005')):
            scene.add(stem,pose=move(x,8-576,z),color=GRAY)
    # Smooth clerestory sills, leaving a studded rear edge for depth.
    for x in (-130,150):
        scene.add('2431',pose=move(x-40,-456,60),color=GRAY)
        scene.add('2431',pose=move(x+40,-456,60),color=GRAY)
    # Flat roof coping, plus an understated dark perimeter stripe.
    for x in range(-230,291,80):
        scene.add('3020',pose=move(x,8-584,70),color=DARK)
        scene.add('87079',pose=move(x,8-592,70),color=GRAY)
    scene.add('3023',pose=move(300,8-584,70) @ TURN,color=DARK)
    scene.add('3069b',pose=move(300,8-592,70) @ TURN,color=GRAY)
    # Three independently posed inhabitants and their local floors.
    specs = [('upright promenade','sand blue','dark brown','3901',(-220,1),0),
             ('ceiling promenade','dark red','black','3901',(0,23),180),
             ('wall promenade','tan','dark bluish gray','3901',(40,13),90)]
    for title,shirt,trousers,hair,key,angle in specs:
        unit, hole, front = flight(title,shirt,trousers,hair,bridge=angle==0)
        placed = scene.attach(unit,to=anchors[key].open[0],by=hole,orient=spin((0,0,1),angle))
        if front is not None:
            promenade_anchor = placed.connector(front)
    # A shared projecting landing turns from the upright stair into the wall stair.
    bracket = scene.attach('4070',to=promenade_anchor,by=('hole',0),orient=ID,color=GRAY)
    landing = scene.attach('3832',to=bracket.stud[0],by=('hole',1),orient=ID,color=DARK)
    for x in (30,110):
        scene.add('87079',pose=move(x,-144,-50),color=GRAY)
    scene.add('3068b',pose=move(170,-144,-50),color=GRAY)
    for x in (10,170):
        for k in range(3):
            scene.add('3003',pose=move(x,-24*(k+1),-50),color=GRAY)
        scene.add('3022',pose=move(x,-80,-50),color=GRAY)
    for i in (2,3):
        scene.attach('3308a',to=landing.hole[i],by=('stud',0),orient=ID,color=GRAY)
    for x in (0,180):
        scene.add('3069b',pose=move(x,-88,-50) @ TURN,color=GRAY)
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    folder = Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model,folder / 'preview.png',az=15,el=16,width=1600,height=1200)
