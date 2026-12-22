from pathlib import Path

from brickagent import Assembly, ID, UP, spin, check, view

FRONT = spin((1, 0, 0), 90)
VERTICAL_PANEL = FRONT @ spin(UP, 90)


def bloom():
    """Four red petals and a golden heart, reused in life and in the painting."""
    a = Assembly('red blossom')
    disk = a.add('11212', color='dark bluish gray')
    a.attach('3004', to=disk.stud.near((-20, 0, 20)), by=('hole', 0), orient=ID, color='red')
    a.attach('85984', to=disk.stud.near((20, 0, 0)), by=('hole', 0), orient=spin(UP, 90), color='red')
    a.attach('3004', to=disk.stud.near((0, 0, -20)), by=('hole', 0), orient=ID, color='red')
    a.attach('85984', to=disk.stud.near((-20, 0, -20)), by=('hole', 0), orient=spin(UP, 90), color='red')
    heart = a.attach('3005', to=disk.stud[4], by=('hole', 0), orient=ID, color='yellow')
    a.attach('6141', to=heart.stud[0], by=('tube', 0), color='trans orange')
    return a, disk.hole[4]


def easel():
    a = Assembly('wooden easel and still life')
    foot = a.add('3795', color='reddish brown')
    # Two broad feet, narrow wooden legs, and a projecting canvas shelf.
    legs = []
    for x in (-30, 30):
        leg = a.attach('3004', to=foot.stud.near((x, 0, -10)), by=('hole', 0), orient=spin(UP, 90), color='tan')
        for _ in range(2):
            leg = a.attach('3005', to=leg.stud.near((x, -24, 10)), by=('hole', 0), color='medium nougat')
        legs.append(leg)
    shelf = a.attach('3020', to=legs[0].stud[0], by=('hole',1), orient=ID, color='tan')
    rail = a.attach('30414', to=shelf.stud.near((-30, -80, 10)), by=('hole', 0), color='tan')
    # A mast behind the canvas and a second rail lock both halves together.
    mast = rail
    for _ in range(4):
        mast = a.attach('3004', to=mast.stud.near((-10, 0, 10)), by=('hole', 0), color='medium nougat')
    upper = a.attach('30414', to=mast.stud[0], by=('hole', 1), color='tan')
    cap = a.attach('3004', to=upper.stud[1], by=('hole', 0), color='medium nougat')
    a.attach('3004', to=cap.stud[0], by=('hole', 0), orient=ID, color='tan')
    panels = []
    for index in (0, 2):
        panels.append(a.attach('3034', to=rail.open[index], by=('hole', 1), orient=VERTICAL_PANEL, color='light bluish gray'))
    def canvas_stud(x, y):
        return min((s for p in panels for s in p.stud), key=lambda s: (s.at[0]-x)**2+(s.at[1]-y)**2)
    # The relief uses the same bloom as the specimen on the table.
    flower, mount = bloom()
    a.attach(flower, to=canvas_stud(-10, -214), by=mount, orient=FRONT)
    a.attach('4070', to=canvas_stud(-10, -174), by=('hole', 1), orient=FRONT, color='green')
    a.attach('3039', to=canvas_stud(-10, -134), by=('hole', 0), orient=FRONT, color='blue')
    # A horizontal tabletop line gives the picture a composed still-life setting.
    a.attach('3710', to=canvas_stud(-30, -114), by=('hole', 0), orient=FRONT, color='tan')
    return a, foot.hole[0]


def table():
    a = Assembly('small oak table with blue vase')
    # The four legs are tied by both a lower stretcher and the tabletop.
    sole = a.add('3020', color='tan')
    legs = []
    for x in (-30, 30):
        for z in (-10, 10):
            leg = a.attach('3062b', to=sole.stud.near((x, 0, z)), by=('tube', 0), color='dark orange')
            leg = a.attach('3005', to=leg.open[0], by=('hole', 0), color='medium nougat')
            legs.append(leg)
    tops = []
    for i in (0, 2):
        tops.append(a.attach('3004', to=legs[i].stud[0], by=('hole', 0), orient=spin(UP,90), color='medium nougat'))
    top = a.attach('3795', to=tops[0].stud[0], by=('hole', 2), orient=ID, color='reddish brown')
    vase = a.attach('3942c', to=top.stud.near((-10, -80, -10)), by=('hole', 0), color='blue')
    leaves = a.attach('4727', to=vase.open[0], by=('tube', 0), color='bright green')
    stem = a.attach('4070', to=leaves.open[0], by=('hole', 1), orient=ID, color='green')
    stem = a.attach('4070', to=stem.stud[0], by=('hole', 1), orient=ID, color='green')
    spacer = a.attach('6141', to=stem.open[0], by=('tube', 0), orient=FRONT, color='reddish brown')
    flower, mount = bloom()
    a.attach(flower, to=spacer.stud[0], by=mount, orient=FRONT)
    return a, sole.hole[0]


def painter():
    a = Assembly('painter in white smock and black beret')
    floor = a.add('3021', color='green')
    feet = []
    for x in (-20, 20):
        shoe = a.attach('3004', to=floor.stud.near((x, 0, -10)), by=('hole', 0), orient=spin(UP, 90), color='black')
        leg = shoe
        for _ in range(2):
            leg = a.attach('3004', to=leg.stud[0], by=('hole', 0), orient=spin(UP,90), color='dark blue')
        feet.append(leg)
    chest = []
    for i in (0, 1):
        lower = a.attach('2877', to=feet[0].stud[i], by=('hole',0), orient=ID, color='white')
        a.attach('3005', to=feet[1].stud[i], by=('hole',0), orient=ID, color='white')
        chest.append(a.attach('3004', to=lower.stud[1], by=('hole',0), orient=ID, color='white'))
        a.attach('3005', to=lower.stud[0], by=('hole',0), orient=ID, color='white')
    body = chest[0]
    apron = a.attach('44728', to=body.stud.near((0, -120, -10)), by=('hole', 1), orient=ID, color='white')
    left_hand = a.attach('3005', to=apron.open[2], by=('hole', 0), orient=FRONT, color='yellow')
    palette = a.attach('3022', to=left_hand.stud[0], by=('hole', 1), orient=FRONT, color='tan')
    for stud, tint in zip(palette.stud, ('red', 'dark purple', 'trans orange', 'reddish brown')):
        a.attach('6141', to=stud, by=('tube', 0), orient=FRONT, color=tint)
    shoulder = a.attach('47905', to=body.stud[1], by=('hole', 0), orient=ID, color='black')
    a.attach('3069b', to=shoulder.open[1], by=('hole',0), orient=spin((1,0,0),-90), color='white')
    sleeve = a.attach('3004', to=shoulder.open[0], by=('hole', 0), orient=FRONT, color='white')
    hand = a.attach('3005', to=sleeve.stud[0], by=('hole', 0), orient=FRONT, color='yellow')
    grip = a.attach('61252', to=hand.stud[0], by=('hole', 0), orient=FRONT @ spin(UP,180), color='light bluish gray')
    brush = a.attach('3957b', to=grip.clip[0], by=('bar', 0), orient=spin((0,0,1),90), color='light bluish gray')
    ferrule = a.attach('3062b', to=brush.bar[0], by=('clip', 0), orient=spin((0,0,1),90), slide=39, color='reddish brown')
    a.attach('6141', to=ferrule.open[0], by=('tube', 0), color='red')
    jaw = a.attach('3003', to=apron.stud[1], by=('hole', 2), orient=ID, color='yellow')
    eye_row = a.attach('99206', to=jaw.stud[0], by=('hole', 0), orient=ID, color='light bluish gray')
    for i in (0,1):
        a.attach('98138p07', to=eye_row.open[i], by=('tube', 0), orient=FRONT, color='white')
    forehead = a.attach('3003', to=eye_row.stud[0], by=('hole', 0), orient=ID, color='yellow')
    a.attach('92582', to=forehead.stud[0], by=('hole', 0), orient=ID, color='black')
    return a, floor.hole[0]


def build():
    scene = Assembly('The Garden Painter')
    lawn = scene.add('91405', color='bright green')
    stand, join = easel()
    scene.attach(stand, to=lawn.stud.near((50, 0, 10)), by=join, orient=ID)
    stand, join = table()
    scene.attach(stand, to=lawn.stud.near((-150, 0, 10)), by=join, orient=ID)
    stand, join = painter()
    scene.attach(stand, to=lawn.stud.near((30, 0, -110)), by=join, orient=spin(UP,90))
    # A low garden fence and paving keep the vignette open around the three subjects.
    for x in (-130, -50):
        scene.attach('15332', to=lawn.stud.near((x, 0, 130)), by=('hole', 0), orient=ID, color='white')
    for x,z in ((-130,-130), (-130,-90), (-110,-50)):
        scene.attach('3068b', to=lawn.stud.near((x, 0, z)), by=('hole', 0), orient=ID, color='dark tan')
    for x in (-130, 110):
        leaves = scene.attach('4727', to=lawn.stud.near((x,0,90)), by=('tube',0), orient=ID, color='bright green')
        flower = scene.attach('98262', to=leaves.open[0], by=('tube',0), orient=ID, color='yellow')
        scene.attach('33291', to=flower.stud[0], by=('tube',0), color='dark pink')
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=25, el=20)
