"""Fork & Feather: a woodland bird family, built entirely from the supplied stock."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view


def chick(label, sleepy=False):
    bird = Assembly(label)
    body = bird.add('3004', pose=spin(UP, 90), color='bright light yellow')
    bill = bird.attach('3023b', to=body.stud[0], by=('hole', 1),
                       orient=spin(UP, 90), color='tan')
    head = bird.attach('47905', to=bill.stud[1], by=('hole', 0),
                       orient=spin(UP, 90), color='black')
    for eye in head.open:
        bird.attach('98138p0c' if sleepy else '98138p07', to=eye, by=('tube',0), color='white')
    bird.attach('3069b', to=head.stud[0], by=('hole', 0),
                orient=spin(UP, 90), color='white')
    bird.attach('54200', to=bill.stud[0], by=('hole', 0), color='red')
    bird.attach('3040b', to=body.stud[1], by=('hole', 1),
                orient=spin(UP, 180), color='white')
    return bird, body.hole[0]


def parent_bird():
    bird = Assembly('Bluebird parent')
    feet = bird.add('3023b', color='orange')
    breast = bird.attach('3660b', to=feet.stud[0], by=('hole',0), color='white')
    bird.add('3660b', pose=move(0,-24,20) @ spin(UP,180), color='medium azure')
    left = bird.attach('30414', to=breast.open[1], by=('hole', 0),
                       orient=spin(UP, 90), color='blue')
    right = bird.attach('30414', to=breast.open[0], by=('hole', 3),
                        orient=spin(UP, -90), color='blue')
    bird.attach('93273', to=left.open[0], by=('hole', 2),
                orient=spin((0,0,1), 90), color='medium azure')
    bird.attach('93273', to=right.open[3], by=('hole', 2),
                orient=spin((0,0,1), -90), color='medium azure')
    neck = bird.add('3003', pose=move(0,-72,10), color='medium azure')
    bill_base = bird.add('3023b', pose=move(0,-56,-20), color='orange')
    for c in bill_base.stud:
        bird.attach('6091', to=c, by=('hole',0), color='red')
    crown_base = bird.attach('3022', to=neck.stud[0], by=('hole',0), color='tan')
    face = bird.attach('99206', to=crown_base.stud[0], by=('hole', 0), color='light bluish gray')
    for c in face.open:
        bird.attach('98138p07', to=c, by=('tube', 0), color='white')
    bird.attach('3023b', to=face.stud[2], by=('hole',0), color='dark azure')
    for c in face.stud[:2]:
        bird.attach('50950', to=c, by=('hole',1), color='medium azure')
    for x in (-10,10):
        bird.add('50950', pose=move(x,-72,60), color='medium azure')
    return bird, feet.hole[0]


def build():
    scene = Assembly('Fork and Feather — woodland family')
    ground = scene.add('3028', pose=move(10,0,0), color='bright green')
    # Interlocked trunk, with log bricks providing visible bark texture.
    for level in range(6):
        y = -24*(level+1)
        if level % 2 == 0:
            scene.add('3002', pose=move(0,y,0), color='reddish brown')
        else:
            for z in (-10,10):
                scene.add('30136', pose=move(-10,y,z), color='dark orange')
                scene.add('3005', pose=move(20,y,z), color='medium nougat')
    # Two pairs of inverted slopes create the widening Y-shaped fork.
    forks = []
    for sign in (-1,1):
        first = scene.add('3660b', pose=move(sign*20,-168,0) @ spin(UP,sign*90),
                          color='reddish brown')
        second = scene.attach('3660b', to=first.open[0], by=('hole',0),
                              orient=spin(UP,sign*90), color='reddish brown')
        forks.append(second)
        for z in (-10,10):
            top = -216 if sign < 0 else -256
            scene.add('3062b', pose=move(sign*60,top,z), color='dark orange')
            if sign < 0:
                scene.add('30136', pose=move(-70,top-24,z), color='dark orange')
            elif z < 0:
                scene.add('3002', pose=move(80,top-24,0), color='reddish brown')
            scene.add('3010', pose=move(sign*110,top-48,z), color='reddish brown')
    # The nest bridges the fork; the floor and rim lock the two halves together.
    floor_plates = []
    for z in (-20,20):
        support_z = -10 if z < 0 else 10
        underside_index = 1 if z < 0 else 0
        scene.attach('3795', to=forks[0].stud.near((-40,-192,support_z)),
                     by=('hole',underside_index), orient=ID, color='reddish brown')
        floor_plates.append(scene.add('3020', pose=move(10,-208,z), color='tan'))
    for x in (-40,60):
        scene.add('3710', pose=move(x,-208,0) @ spin(UP,90), color='tan')
    for x in (-40,60):
        if x < 0:
            scene.add('50950', pose=move(x,-232,-10), color='tan')
        else:
            scene.add('3622', pose=move(x,-232,-10) @ spin(UP,90), color='tan')
        corner = scene.add('3005', pose=move(x,-232,30), color='medium nougat')
        scene.attach('6141', to=corner.stud[0], by=('tube',0), color='reddish brown')
    for z in (-30,30):
        scene.add('15207', pose=move(10,-232,z) @ spin(UP,0 if z<0 else 180),
                  color='reddish brown')
    # Locate a floor stud through its actual connector, preserving grid alignment.
    for x, label in ((-20,'Chick — awake'),(20,'Chick — asleep')):
        unit, mount = chick(label, sleepy=(x > 0))
        scene.attach(unit, to=floor_plates[0].stud.near((x,-208,-10)),
                     by=mount, orient=ID)
    adult, mount = parent_bird()
    # Parent faces inward toward the nest from the higher right-hand branch.
    perch = scene.add('6141', pose=move(100,-312,10), color='reddish brown')
    scene.attach(adult, to=perch.stud[0], by=mount, orient=spin(UP,-65))
    # Compact foliage fans at the branch tips, kept clear of the family.
    scene.add('3021', pose=move(-120,-272,0), color='green')
    scene.add('4287c', pose=move(-100,-296,-10) @ spin(UP,-90), color='green')
    scene.add('4287c', pose=move(-120,-296,10) @ spin(UP,90), color='green')
    for x in (-130,-90):
        scene.add('3039', pose=move(x,-320,-10), color='green')
        scene.add('3039', pose=move(x,-320,10) @ spin(UP,180), color='lime')
    for x,z in ((-140,-10),(-80,10)):
        leaves = scene.add('4727', pose=move(x,-344,z), color='bright green')
        scene.attach('33291', to=leaves.open[0], by=('tube',0), color='bright green')
    leaves = scene.attach('4727', to=ground.stud.near((100,0,50)), by=('tube',0), color='bright green')
    scene.attach('33291', to=leaves.open[0], by=('tube',0), color='bright light orange')
    # Low roots and woodland plants finish the display base.
    for x, angle in ((-40,-90),(40,90)):
        scene.add('3040b', pose=move(x,-24,-10) @ spin(UP,angle), color='reddish brown')
    for x,z,angle in ((-90,-30,0),(90,-30,0)):
        scene.add('3039', pose=move(x,-24,z) @ spin(UP,angle), color='green')
    for x,z,c in ((-40,-50,'dark pink'),(40,-50,'bright light orange'),(-20,50,'dark pink'),(40,50,'bright light orange')):
        scene.attach('33291', to=ground.stud.near((x,0,z)), by=('tube',0), color=c)
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=-28, el=22, width=1400, height=1200)
    view(model, output / 'back.png', az=210, el=25, width=1400, height=1200)
