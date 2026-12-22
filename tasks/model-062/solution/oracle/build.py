"""The Orchard Keeper — a squat, characterful apple tree."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

BROWN = 'reddish brown'
DARK = 'dark brown'
FACE = spin((1, 0, 0), 90)
SPRAYS = (
    (4, 3, 1, 270, 'green'), (4, 8, 1, 0, 'bright green'), (4, 5, 0, 225, 'green'), (4, 10, 0, 45, 'green'),
    (5, 3, 1, 270, 'green'), (5, 8, 1, 0, 'bright green'), (5, 5, 0, 225, 'green'), (5, 10, 0, 45, 'green'),
    (6, 3, 1, 90, 'green'), (6, 8, 1, 180, 'bright green'), (6, 5, 0, 45, 'green'), (6, 10, 0, 180, 'green'),
    (7, 3, 1, 90, 'green'), (7, 8, 1, 180, 'bright green'), (7, 5, 0, 45, 'green'), (7, 10, 0, 180, 'green'),
    (0, 3, 1, 270, 'green'), (0, 8, 1, 0, 'green'), (0, 5, 1, 180, 'green'), (4, 0, 1, 0, 'green'),
    (1, 3, 1, 270, 'green'), (1, 8, 1, 0, 'green'), (5, 11, 1, 270, 'green'), (1, 10, 1, 90, 'green'),
    (2, 3, 1, 90, 'green'), (2, 8, 1, 180, 'green'), (6, 11, 1, 0, 'green'), (2, 10, 1, 270, 'green'),
    (3, 3, 1, 90, 'green'), (3, 8, 1, 180, 'green'), (3, 5, 1, 0, 'green'), (7, 0, 1, 270, 'green'),
)


def hanging_apple():
    """Reusable two-piece fruit unit, connected by the top of its brown stem."""
    fruit = Assembly('Apple and wooden stem')
    stem = fruit.add('6141', color=DARK)
    fruit.attach('20953', to=stem.tube[0], by=('stud', 0), orient=ID, color='red')
    return fruit, stem.stud[0]


def build():
    m = Assembly('The Orchard Keeper')
    studs = {}
    def key(p): return tuple(round(v, 7) for v in p)
    def register(p):
        for typ in ('stud', 'open'):
            for c in getattr(p, typ):
                studs[key(c.at)] = c
        return p
    def put(stem, x=0, y=0, z=0, col=BROWN, turn=0):
        """Grid placement, authored through an exact underlying stud when available."""
        rot = spin(UP, turn)
        pose = move(x, y, z) @ rot
        for typ in ('hole', 'tube'):
            for i, c in enumerate(connectors(stem, typ)):
                target = studs.get(key(pose(c.at)))
                if target is not None and key(pose.dir(c.axis)) == key(target.axis):
                    return register(m.attach(stem, to=target, by=(typ, i), orient=rot, color=col))
        return register(m.add(stem, pose=pose, color=col))

    # Low, irregular mossy ground: the stepped outline follows the roots.
    for x in (-60, 60): put('3958', x, 0, 0, 'olive green') # 6 x 6
    for z in (-80, 80): put('3034', 0, 0, z, 'olive green')
    for x in (-140, 140): put('3020', x, 0, 0, 'olive green', 90)
    # Plates bridge the seams and provide a single secure root bed.
    for z in (-20, 20): put('3034', 0, -8, z, DARK)
    for x in (-120, 120): put('3020', x, -8, 0, DARK)
    for z in (-60, 60): put('3020', 0, -8, z, DARK)

    # Radiating buttress roots, finished with tapered fingers.
    for x in (-30, 30):
        put('4286', x, -32, -50, BROWN)
        put('4286', x, -32, 50, BROWN, 180)
    for x, turn in ((-90, 270), (90, 90)):
        for z in (-10, 10): put('4286', x, -32, z, BROWN, turn)
    # Rounded shoulders make the side roots flow out of the thick trunk.
    for x in (-70,70):
        put('30136',x,-32,0,BROWN,90)
        put('11477',x,-32,0,BROWN)
    # Round-grained trunk: a stepped section avoids a rectangular silhouette.
    face_holders = {}
    for row in range(7):
        y = -32 - row * 24
        put('3001', 0, y, 0, BROWN)
        for x in (-50, 50): put('30136', x, y, 0, DARK if row in (1, 4, 6) else BROWN, 90)
        put('30137', 0, y, 30, DARK if row in (2, 5) else BROWN)
        if row in (2, 4, 5):
            centre = put('3004' if row == 5 else '11211', 0, y, -30, BROWN)
            face_holders[row] = centre
            for x in (-30, 30):
                side = put('87087' if row == 5 else '3005', x, y, -30, BROWN)
                if row == 5: face_holders[x] = side
        else: put('30137', 0, y, -30, BROWN)

    # Face. A jumper centers the mouth and nose between the trunk's stud columns.
    mouth_mount = m.attach('3794b', to=face_holders[2].open[0], by=('hole', 0), orient=FACE, color=BROWN)
    mouth_spacer = m.attach('6141', to=mouth_mount.open[0], by=('tube',0), orient=FACE, color=BROWN)
    lip = m.attach('43898', to=mouth_spacer.stud[0], by=('tube', 0), orient=FACE, color=BROWN)
    m.attach('14769', to=lip.open[0], by=('tube', 0), orient=FACE, color='black')
    nose_mount = m.attach('3794b', to=face_holders[4].open[0], by=('hole', 0), orient=FACE, color=BROWN)
    nose = m.attach('3062b', to=nose_mount.open[0], by=('tube', 0), orient=FACE, color=BROWN)
    nose = m.attach('4589', to=nose.open[0], by=('tube', 0), orient=FACE, color='dark orange')
    m.attach('98138', to=nose.open[0], by=('tube', 0), orient=FACE, color=BROWN)
    for x in (-30, 30):
        m.attach('1126', to=face_holders[x].open[0], by=('hole', 1), orient=FACE @ spin(UP, 90), color='black')

    # Brown, spreading branch skeleton; its green cladding is built in tiers.
    for z in (-10, 10): put('3666', 0, -184, z, DARK) # plate 1 x 6
    for z in (-20, 20): put('3034', 0, -192, z, DARK)
    for x in (-60, 60): put('3020', x, -200, 0, 'dark green', 90)
    for x in (-20, 20): put('3020', x, -200, 0, 'dark green', 90)

    def leaf(target, by=3, turn=0, col='green'):
        return register(m.attach('2417', to=target, by=('tube', by), orient=spin(UP, turn), color=col))
    # Each quadrant has its own broad lower frond and unobstructed fruit.
    lower = []
    for x,z,by,turn in [(-70,-30,5,0),(70,-30,1,0),(-70,30,1,180),(70,30,5,180)]:
        lower.append(leaf(studs[key((x,-200,z))],by,turn,'dark green'))
    fruit, stem_top = hanging_apple()
    for li, ti in [(0,2),(0,0),(1,2),(1,4),(2,2),(2,0),(3,2),(3,4)]:
        m.attach(fruit, to=lower[li].tube[ti], by=stem_top, orient=ID)

    # Interleaved tiers fill the crown without hiding the hanging fruit.
    for z in (-10,10): put('3710',0,-208,z,'dark green')
    for z in (-40,0,40): put('3034',0,-216,z,'dark green')
    upper=[]
    for x,z,turn in [(-50,-30,0),(50,-30,0),(-50,30,180),(50,30,180)]:
        target=studs[key((x,-216,z))]
        if z > 0:
            for _ in range(2):
                p=m.attach('6141',to=target,by=('tube',0),orient=ID,color='green')
                target=p.stud[0]
        p=leaf(target,3,turn,'green')
        upper.append(p)
        m.attach('6255',to=p.open[7],by=('tube',0),orient=spin(UP,180 if z < 0 else 0),color='green')
    for li,oi,turn in [(0,0,180),(1,12,180),(2,12,0),(3,0,0)]:
        m.attach('6255',to=lower[li].open[oi],by=('tube',0),orient=spin(UP,turn),color='green')

    # Small leaf sprays bridge the larger elements into a dense canopy.
    fronds=lower+upper
    for fi,oi,height,turn,shade in SPRAYS:
        target=fronds[fi].open[oi]
        for _ in range(height):
            riser=m.attach('6141',to=target,by=('tube',0),orient=ID,color='green')
            target=riser.stud[0]
        m.attach('32607',to=target,by=('tube',0),orient=spin(UP,turn),color=shade)

    # A little moss and rounded earth texture finish the exposed ground.
    for x,z in [(-80,-50),(0,90),(-100,30),(100,-30)]:
        put('1748',x,-8,z,'olive green')
    for x,z in [(-110,-50),(-50,-90),(110,50),(50,90)]:
        put('98138',x,-8,z,'dark tan')
    for x,z,turn in [(-70,-70,180),(-70,50,120),(90,50,0),(110,-50,250)]:
        moss=m.attach('6141',to=studs[key((x,0,z))],by=('tube',0),orient=ID,color='olive green')
        m.attach('32607',to=moss.stud[0],by=('tube',0),orient=spin(UP,turn),color='olive green')

    # Fallen apple, attached discreetly to the ground in front of the tree.
    apple = put('20953', 70, -40, -90, 'red')
    sprig = m.attach('32607', to=apple.stud[0], by=('tube',0), orient=spin(UP,30), color='green')
    m.attach('6141', to=sprig.open[0], by=('tube',0), orient=ID, color=DARK)
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    folder = Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model, folder / 'preview.png', az=25, el=28)
