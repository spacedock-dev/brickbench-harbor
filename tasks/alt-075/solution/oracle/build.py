from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

TURN = spin(UP, -90)
SIDE = spin((0,0,1), -90)

def bird():
    """Build in a stud-facing frame; SIDE turns it upright beside the tree."""
    b = Assembly('Woodpecker')
    core = b.add('3002', color='black')
    lower = b.attach('3004', to=core.stud[0], by=('hole',1), orient=spin(UP,-90), color='black')
    upper = b.attach('3004', to=core.stud[4], by=('hole',1), orient=spin(UP,-90), color='black')
    wing = b.attach('47905', to=core.stud[2], by=('hole',0), orient=ID, color='black')
    b.attach('3069b', to=wing.open[0], by=('hole',1), orient=spin((1,0,0),90), color='white')
    feather = b.attach('3005', to=wing.open[1], by=('hole',0), orient=spin((1,0,0),-90), color='white')
    b.attach('3069b', to=feather.stud[0], by=('hole',1), orient=spin((1,0,0),-90), color='white')
    front = b.attach('3002', to=upper.stud[1], by=('hole',0), orient=ID, color='black')
    # Two tapering tail feathers, below the folded wings.
    for i in (0,1):
        b.attach('3040b', to=lower.stud[i], by=('hole',1), orient=spin(UP,-90), color='black')
    for i in (0,1):
        b.attach('3040b', to=front.stud[i], by=('hole',1), orient=spin(UP,-90), color='white')
    for i in (2,3):
        b.attach('85984', to=front.stud[i], by=('hole',0), orient=ID, color='black')
    # Upright head; its rear hollow stud locks into the body.
    upright = SIDE.inv @ TURN
    head = b.attach('47905', to=front.hole[4], by=('open',0), orient=upright, color='black')
    crown = b.attach('47905', to=head.stud[0], by=('hole',0), orient=SIDE.inv, color='black')
    for side in (0,1):
        b.attach('98138p07', to=crown.open[side], by=('tube',0), color='white')
    b.attach('59900', to=head.open[1], by=('tube',0), color='trans orange')
    b.attach('60481a', to=crown.stud[0], by=('hole',0), orient=SIDE.inv @ spin(UP,90), color='red')
    return b, core.hole[2]

def build():
    """Return the complete, inventory-limited woodland display."""
    m = Assembly('The Crimson Crest - Woodland Encounter')
    base = m.add('3028', color='bright green')
    # A two-by-four trunk with alternating courses of natural bark colors.
    def put(stem,x,y,z,clr,rot=ID):
        return m.add(stem, pose=move(x,y,z) @ rot, color=clr)
    for level in (1,3):
        for z in (-20,20): put('30136',50,-24*level,z,'dark orange',TURN)
    put('3010',70,-24,0,'reddish brown',TURN)
    for z in (-20,20): put('3004',70,-72,z,'medium nougat',TURN)
    for z in (-20,20): put('3003',60,-120,z,'medium nougat' if z < 0 else 'dark tan')
    for level in (2,4):
        put('3002',60,-24*level,-10,'reddish brown',TURN)
        put('30136',60,-24*level,30,'dark orange')
    put('3010',70,-144,0,'reddish brown',TURN)
    holder = put('30414',50,-144,0,'tan',TURN)
    woodpecker, socket = bird()
    m.attach(woodpecker, to=holder.open[2], by=socket, orient=SIDE)
    ankle = m.attach('3023b', to=holder.open[3], by=('hole',0), orient=SIDE, color='tan')
    m.attach('61252', to=ankle.stud[0], by=('hole',0), orient=SIDE @ spin(UP,-90), color='light bluish gray')
    m.attach('6141', to=holder.open[0], by=('tube',0), orient=SIDE, color='dark bluish gray')
    # The opening is an actual empty rounded frame, surrounded by bark.
    put('30044',50,-208,0,'reddish brown',TURN)
    for z in (-30,30):
        put('3005',50,-168,z,'medium nougat')
        put('3005',50,-192,z,'medium nougat')
        put('6141',50,-200,z,'reddish brown')
        put('6141',50,-208,z,'reddish brown' if z < 0 else 'dark bluish gray')
    for z in (-30,30):
        put('3005',70,-184,z,'medium nougat')
        put('3005',70,-208,z,'medium nougat')
    # Hidden SNOT support holds the little segmented worm in the cavity.
    worm_holder = put('4070',70,-184,0,'green',TURN)
    m.attach('3062b', to=worm_holder.stud[0], by=('tube',0), color='reddish brown')
    w = worm_holder
    target = w.open[0]
    for _ in range(3):
        w = m.attach('33291', to=target, by=('tube',0), color='dark pink')
        target = w.open[0]
    # Upper trunk ties the window and the rear courses together.
    put('3010',50,-232,0,'reddish brown',TURN)
    put('3010',70,-232,0,'reddish brown',TURN)
    put('3003',60,-256,-20,'medium nougat')
    put('3003',60,-256,20,'medium nougat')
    # Cantilevered branch, rising above the red crest.
    put('3002',60,-280,-10,'reddish brown',TURN)
    put('30136',60,-280,30,'dark orange')
    branch = put('3009',20,-304,10,'dark orange')
    put('3004',70,-304,-20,'medium nougat',TURN)
    for x,angle in [(-30,35),(10,-25),(50,110)]:
        tip = branch.stud.near((x,-304,10))
        if x == 10:
            twig = m.attach('3062b', to=tip, by=('tube',0), color='reddish brown')
            tip = twig.open[0]
        leaf = m.attach('4727', to=tip, by=('tube',0), yaw=angle, color='bright green')
        m.attach('85984', to=leaf.open[0], by=('hole',0), yaw=angle+25, color='green')
    # Roots, moss and flowers at the foot of the tree.
    for x,z,angle in [(10,-30,90),(110,30,-90)]:
        m.attach('3040b', to=base.stud.near((x,0,z)), by=('hole',1), orient=spin(UP,angle), color='reddish brown')
    for x,z in [(-90,-30),(-50,30)]:
        m.attach('98262', to=base.stud.near((x,0,z)), by=('tube',0), color='yellow')
    for x,z in [(-10,-50),(90,-50)]:
        m.attach('33291', to=base.stud.near((x,0,z)), by=('tube',0), color='bright green')
    return m

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=315, el=15)
