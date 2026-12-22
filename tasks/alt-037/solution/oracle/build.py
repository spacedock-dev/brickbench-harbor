"""Cloudstride: a silver Pegasus on a rocky ledge."""
from pathlib import Path
from brickagent import Assembly, Pose, ID, UP, spin, check, view, parts

YAW = lambda a: spin(UP, a)

def seated(a, stem, target, by, orient=ID, color=None):
    return a.attach(stem, to=target, by=by, orient=orient, color=color)


def wing():
    w = Assembly('feathered_wing')
    root = w.add('92582', color='black')
    flare = seated(w, '3004', root.stud[0], ('hole', 0), YAW(90), 'white')
    spar = seated(w, '3010', flare.stud[0], ('hole', 1), YAW(90), 'medium azure')
    rows = []
    for i in (0, 2):
        rib = seated(w, '2877', spar.stud[i], ('hole', 0), YAW(90), 'white')
        rows.append(rib)
    cap = seated(w, '6215', rows[0].stud[1], ('hole', 0), YAW(-90), 'white')
    rows[1] = seated(w, '3004', rows[1].stud[0], ('hole', 0), YAW(90), 'white')
    lead = seated(w, '3005', cap.stud[1], ('hole', 0), color='white')
    long_feather = seated(w, '60481a', lead.stud[0], ('hole', 2), color='white')
    seated(w, '3069b', long_feather.stud[0], ('hole',1), YAW(90), 'white')
    seated(w, '60481a', rows[1].stud[0], ('hole', 2), color='white')
    rear = seated(w, '3005', rows[1].stud[1], ('hole', 0), color='white')
    seated(w, '3040b', rear.stud[0], ('hole', 1), YAW(180), 'white')
    return w, root.hinge[0]


def build():
    a = Assembly('Cloudstride — the winged horse')
    meadow = a.add('3028', color='bright green')
    base = seated(a, '3029', meadow.stud.near((-110,0,-30)), ('hole',0), color='dark bluish gray')
    rocktop=[]
    for x,z,angle in ((-70,-10,-90),(-50,-10,0),(-70,10,180),(-50,10,90)):
        r = seated(a, '3676', base.stud.near((x,0,z)), ('hole',0), YAW(angle), 'dark bluish gray')
        rocktop.extend((*r.stud,*r.open))
    rock_stud = lambda x,z: min(rocktop,key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
    ledge = seated(a, '3001', rock_stud(-70,-30), ('hole',1), YAW(90), 'dark bluish gray')
    seated(a, '14769', ledge.stud.near((-70,-56,-10)), ('hole',0), color='dark bluish gray')
    seated(a, '2431', rock_stud(-90,-30), ('hole',0), YAW(90), 'light bluish gray')
    seated(a, '87079', base.stud.near((10,0,-30)), ('hole',0), YAW(90), 'light bluish gray')
    # Rounded rubble breaks up the ledge's outline at the front.
    for z in (-50,50):
        rubble = seated(a, '3004', meadow.stud.near((-110,0,z)), ('hole',1), color='dark bluish gray')
        if z<0:
            seated(a, '14769', rubble.stud[0], ('hole',0), color='dark bluish gray')
        else:
            for c in rubble.stud:
                seated(a, '6141', c, ('tube',0), color='dark bluish gray')
    # Four individually attached legs; the front pair stand on the raised rock.
    legs = {}
    for z in (-30, 30):
        for front in (True, False):
            x = -60 if front else 50
            support = ledge.stud.near((x-10,-56,z)) if front else base.stud.near((x-10,0,z))
            hoof = seated(a, '3004', support, ('hole',0), color='black')
            lower = seated(a, '3245c', hoof.stud[0], ('hole',0), color='light bluish gray')
            upper = lower if front else seated(a, '3245c', lower.stud[0], ('hole',0), color='light bluish gray')
            legs[front,z] = upper
    shoulders=[]
    for front in (True,False):
        for z in (-30,30):
            shoulders.append(seated(a, '3660b', legs[front,z].stud[0], ('hole',1 if z<0 else 0), YAW(180 if z<0 else 0), 'white'))
    shoulder = shoulders[0]
    belly = seated(a, '3034', shoulder.open.near((-70,-144,-10)), ('hole',0), color='light bluish gray')
    halves = []
    for col in (0, 4):
        halves.append(seated(a, '3001', belly.stud[2*col], ('hole',0), color='light bluish gray'))
    top = []
    for b in halves:
        for zi in (0,1):
            top.append(seated(a, '3010', b.stud[zi], ('hole',0), color='light bluish gray'))
    # Neck rises from the chest; its rear edge carries the flowing blue mane.
    neck=[]
    for zi in (0,1):
        neck.append(seated(a, '3004', top[zi].stud[0], ('hole',1), color='light bluish gray'))
    mane_mount = seated(a, '99206', neck[0].stud[1], ('hole',0), YAW(90), 'light bluish gray')
    head_floor = seated(a, '3020', mane_mount.stud[0], ('hole',6), color='medium azure')
    muzzle = seated(a, '6215', head_floor.stud[0], ('hole',3), YAW(180), 'white')
    dome = seated(a, '30367c', head_floor.stud[4], ('hole',0), color='white')
    eye_holder = seated(a, '47905', dome.open[0], ('hole',0), color='black')
    for zi in (0,1):
        seated(a, '98138p07', eye_holder.open[zi], ('tube',0), spin((1,0,0),90 if zi==0 else -90), 'white')
    brow = seated(a, '30367c', eye_holder.stud[0], ('tube',0), color='white')
    ears = seated(a, '3023b', brow.open[0], ('post',0), YAW(90), 'dark azure')
    for zi in (0,1):
        seated(a, '54200', ears.stud[zi], ('hole',0), YAW(90 if zi==0 else -90), 'medium azure')
    for zi in (0,1):
        seated(a, '50950', mane_mount.open[zi], ('hole',3), spin((0,0,1),90) @ YAW(-90), 'medium azure')
    # The tail hangs behind the rear legs, with four curved sections of hair.
    rump = seated(a, '3069b', top[2].stud[2], ('hole',0), YAW(90), 'white')
    for zi in (0,1):
        mount = seated(a, '47905', top[2+zi].stud[3], ('hole',0), YAW(90), 'black')
        tail = seated(a, '3460', mount.open[0], ('hole',0), spin((0,0,1),90), 'medium azure')
        for si in (3,7):
            seated(a, '93273', tail.stud[si], ('hole',2), spin((0,0,1),90) @ YAW(90), 'medium azure')
    # The wing hinges sit on a crosswise spar, with the forks facing the body.
    spar = seated(a, '3034', top[2].stud[1], ('hole',6), YAW(90), 'light bluish gray')
    w, joint = wing()
    pair = Assembly('open_wing')
    h = pair.add('60471', color='black')
    seated(pair, w, h.hinge[0], joint, spin((1,0,0),-90) @ YAW(90))
    pedestals = []
    for z in (-50,50):
        pedestals.append(seated(a, '3023b', spar.stud.near((10,-208,z)), ('hole',0), color='dark azure'))
    far = seated(a, pair, pedestals[1].stud[1], h.hole[1], color=None)
    near = Assembly('mirrored_open_wing')
    # Each element has a native symmetry plane; reflect positions and compose
    # two reflections to retain a proper, physically realizable rotation.
    for p in parts(far):
        local = (1,1,-1) if p.stem in ('92582','6215') else (-1,1,1)
        world = (1,1,-1)
        rot = tuple(world[i]*p.pose.rot[3*i+j]*local[j] for i in range(3) for j in range(3))
        pos = tuple(world[i]*p.pos[i] for i in range(3))
        near.add(p.stem, pose=Pose(rot,pos), color=p.color)
    a.add(near)
    # Small wildflowers flank the path behind the horse.
    for z in (-30,30):
        leaf = seated(a, '4727', base.stud.near((110,0,z)), ('tube',0), color='bright green')
        flower = seated(a, '98262', leaf.open[0], ('tube',0), color='yellow')
        seated(a, '33291', flower.stud[0], ('tube',0), color='bright light orange')
    return a

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=325, el=23)
    view(model, output / 'back.png', az=115, el=25)
