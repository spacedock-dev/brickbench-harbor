"""The Junction — a compact, physically connected trolley dilemma diorama."""
from brickagent import Assembly, ID, UP, move, spin, check, view


def peg(model, stud, shirt, lying=False):
    """A deliberately simple peg silhouette, with a small smiling yellow head."""
    orient = spin((1,0,0),90) if lying else ID
    body = model.attach('3062b', to=stud, by=('tube',0), orient=orient, color=shirt)
    body2 = model.attach('3062b', to=body.open[0], by=('tube',0), orient=orient, color=shirt)
    head_orient = orient @ spin(UP,180) if lying else ID
    head = model.attach('3626bp01', to=body2.open[0], by=('hole',0), orient=head_orient, color='yellow')
    model.attach('98138', to=head.open[0], by=('tube',0), orient=orient, color='yellow')


def branch(title, victims, outer):
    unit = Assembly(title)
    pivot = unit.add('3679', pose=move(40,-8,0), color='black')
    unit.add('3035', pose=move(80,-16,0), color='dark bluish gray')
    unit.add('3032', pose=move(220,-16,0), color='dark bluish gray')
    unit.add('3020', pose=move(160,-8,0), color='dark bluish gray')
    # Sleepers support uninterrupted metallic rails.
    sleepers = {}
    for x in range(10,280,20):
        if x in (10,30):
            continue
        wide = x in victims
        sleepers[x] = unit.add('3666' if wide else '3710', pose=move(x,-24,0) @ spin(UP,90), color='black')
    for z in (-30,30):
        unit.add('3623' if z == outer else '3023', pose=move(10 if z == outer else 20,-24,z), color='black')
        if z == outer:
            unit.add('3069b', pose=move(-20,-32,z), color='light bluish gray')
        unit.add('4162', pose=move(80,-32,z), color='light bluish gray')
        unit.add('6636', pose=move(220,-32,z), color='light bluish gray')
    for x, shirt in victims.items():
        sleeper = sleepers[x]
        lift = unit.attach('3024', to=sleeper.stud.near((x,-24,50)), by=('hole',0), orient=ID, color='black')
        foot = unit.attach('87087', to=lift.stud[0], by=('hole',0), orient=ID, color='black')
        peg(unit, foot.open[0], shirt, lying=True)
    return unit, pivot.hinge[0]


def trolley():
    t = Assembly('Crimson trolley')
    # A hidden pillar firmly fixes the vehicle to the display track.
    anchor = t.add('3003', pose=move(0,-48,0), color='black')
    t.add('3022', pose=move(0,-56,0), color='black')
    t.add('3022', pose=move(0,-64,0), color='black')
    t.add('3035', pose=move(0,-72,0) @ spin(UP,90), color='black')
    for z in (-50,50):
        axle = t.add('2926', pose=move(0,-64,z), color='black')
        for i in (0,1):
            t.attach('50254', to=axle.hinge[i], by=('hinge',0), color='black')
    # Lower scarlet cabin, with a gold waist line.
    for x in (-30,30):
        t.add('3009', pose=move(x,-96,0) @ spin(UP,90), color='red')
        t.add('3666', pose=move(x,-104,0) @ spin(UP,90), color='tan')
    for z in (-70,70):
        if z == 70:
            t.add('3010', pose=move(0,-96,z), color='red')
        else:
            for x in (-30,-10,10,30):
                front = t.add('87087', pose=move(x,-96,z), color='red')
                if x in (-10,10):
                    t.attach('98138', to=front.open[0], by=('tube',0), color='trans yellow')
        t.add('3710', pose=move(0,-104,z), color='tan')
    # End windows are flanked by red pillars; three windows run down each side.
    for z in (-70,70):
        for x in (-30,30):
            t.add('3005', pose=move(x,-128,z), color='red')
            t.add('3005', pose=move(x,-152,z), color='red')
        t.add('60592c01', pose=move(0,-152,z), color='tan')
    for x in (-30,30):
        for z in (-40,0,40):
            t.add('60592c01', pose=move(x,-152,z) @ spin(UP,90), color='tan')
    # A smooth arched red roof, with a contrasting black eave.
    t.add('3035', pose=move(0,-160,0) @ spin(UP,90), color='black')
    for x in (-20,20):
        for z in (-60,-20,20,60):
            t.add('15068', pose=move(x,-160,z) @ spin(UP,-90 if x < 0 else 90), color='dark red')
    return t, anchor.hole[0]


def build():
    scene = Assembly('The Junction')
    # Nine green panels, tied together by four staggered panels beneath.
    ground = []
    for x in (-160,0,160):
        for z in (-160,0,160):
            ground.append(scene.add('41539', pose=move(x,0,z), color='green'))
    for x in (-80,80):
        for z in (-80,80):
            scene.add('41539', pose=move(x,8,z), color='dark green')
    def stud(x,z):
        candidates = [p.stud.near((x,0,z)) for p in ground]
        return min(candidates, key=lambda c: (c.at[0]-x)**2+(c.at[2]-z)**2)

    for side, angle, victims in [
        (-1,-135,{50:'blue',90:'orange',130:'medium azure',190:'dark pink',250:'white'}),
        (1,-45,{170:'blue'}),
    ]:
        riser = scene.attach('3022', to=stud(side*60-10,-50), by=('hole',0), orient=ID, color='black')
        base = scene.attach('3680', to=riser.stud[0], by=('hole',0), orient=ID, color='black')
        rail, hinge = branch('Five on the left' if side < 0 else 'One on the right', victims, side*30)
        scene.attach(rail, to=base.hinge[0], by=hinge, orient=spin(UP,angle))
    # Straight approach, raised to exactly the same level as the two arms.
    support = scene.attach('3022', to=stud(-10,90), by=('hole',0), orient=ID, color='black')
    scene.attach('3022', to=support.stud[0], by=('hole',0), orient=ID, color='black')
    approach = scene.add('3030', pose=move(0,-24,140) @ spin(UP,90), color='dark bluish gray')
    for z in range(50,240,20):
        if z not in (50,70,130,150):
            scene.add('3710', pose=move(0,-32,z), color='black')
    for x in (-30,30):
        scene.add('4162', pose=move(x,-40,160) @ spin(UP,90), color='light bluish gray')
        scene.add('3069b', pose=move(x,-32,60) @ spin(UP,90), color='light bluish gray')
    # A compact crossing frog closes the two inner rail ends.
    frog = scene.attach('18674', to=stud(-10,-30), by=('hole',0), orient=ID, color='black')
    connector = frog.open[0]
    for _ in range(3):
        riser = scene.attach('6141', to=connector, by=('tube',0), color='black')
        connector = riser.stud[0]
    scene.attach('3070b', to=connector, by=('hole',0), color='light bluish gray')
    # Vehicle attaches to exposed center studs, rather than sitting loose on tiles.
    tram, anchor = trolley()
    scene.attach(tram, to=approach.stud.near((-10,-24,130)), by=anchor, orient=ID)

    # Switch operator and the black lever are immediately beside the fork.
    pad = scene.attach('3020', to=stud(70,30), by=('hole',0), orient=ID, color='dark tan')
    peg(scene, pad.stud.near((130,-8,50)), 'reddish brown')
    lever_base = scene.attach('4592', to=pad.stud.near((90,-8,30)), by=('tube',0), color='black')
    scene.attach('4593', to=lever_base.hinge[0], by=('hinge',0), yaw=25, color='black')
    # Smooth dark-green edging gives the small green base a finished outline.
    for z in (-230,230):
        for x in (-200,-120,-40,40,120,200):
            scene.add('2431', pose=move(x,-8,z), color='dark green')
    for x in (-230,230):
        for z in (-160,-80,0,80,160):
            scene.add('2431', pose=move(x,-8,z) @ spin(UP,90), color='dark green')
        for z in (-210,210):
            scene.attach('3070b', to=stud(x,z), by=('hole',0), color='dark green')
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=25, el=45)
