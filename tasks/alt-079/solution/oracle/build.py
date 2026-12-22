"""At the Pasture Gate — a brick-built farm vignette."""
from pathlib import Path

from brickagent import Assembly, UP, move, spin, check, view


def brick(a, stem, color, x=0, y=0, z=0, turn=0):
    return a.add(stem, color=color, pose=move(x, y, z) @ spin(UP, turn))


def sheep(white=True):
    a = Assembly('Cloud the white sheep' if white else 'Bramble the black sheep')
    # The two log bricks read as four short, cloven hooves.
    for x in (-30, 30):
        brick(a, '30136', 'black', x, -24, 0, 90)
    brick(a, '3020', 'tan', 0, -32)
    if white:
        for x in (-20, 20):
            for z, turn in ((-10, 0), (10, 180)):
                brick(a, '3660b', 'white', x, -56, z, turn)
        for x, turn in ((-20, 180), (20, 0)):
            for z in (-20, 20):
                brick(a, '6215', 'white', x, -80, z, turn)
        for z in (-20, 20):
            brick(a, '30367c', 'white', -20, -104, z)
        brick(a, '3004', 'white', 40, -104, -10)
    else:
        for x in (-20, 20):
            brick(a, '3002', 'black', x, -56, 10, 90)
        brick(a, '87081', 'black', 0, -80)
        for x in (-30,):
            for z, turn in ((-10, 0), (10, 180)):
                brick(a, '3040b', 'black', x, -104, z, turn)
        brick(a, '85984', 'black', 20, -80, 30, 180)
        brick(a, '3004', 'black', 40, -104, -10)
    # A narrow black face with eyes on both cheeks and a small woolly poll.
    head = brick(a, '47905', 'black', 50, -128, -10)
    for i in (0, 1):
        pattern = '98138p07' if i == (0 if white else 1) else '98138p0c'
        a.attach(pattern, color='white', to=head.open[i], by=('tube', 0))
    ear_holder = brick(a, '47905', 'black', 30, -128, -10)
    for i, turn in ((0, 90), (1, -90)):
        a.attach('3040b', color='white' if white else 'black',
                 to=ear_holder.open[i], by=('hole', 1), orient=spin((1, 0, 0), turn) @ spin(UP, 180 if i else 0))
    if white:
        brick(a, '3069b', 'white', 40, -136, -10)
    else:
        brick(a, '85984', 'black', 40, -128, -10)
    return a


def farmer():
    a = Assembly('Farmer holding a tied bundle of hay')
    for x in (-30, 30):
        for y in (-24, -48):
            brick(a, '3004', 'dark blue', x, y, 0, 90)
    brick(a, '3001', 'blue', 0, -72)
    brick(a, '3001', 'red', 0, -96)
    brick(a, '3004', 'red', 0, -120, 10)
    brick(a, '3004', 'red', 0, -120, -10)
    forward = spin((1, 0, 0), 90)
    hands = []
    for x, by in ((-30, 0), (30, 1)):
        shoulder = brick(a, '47905', 'red', x, -120, -10)
        a.attach('54200', color='red', to=shoulder.open[1], by=('hole', 0))
        arm = a.attach('3004', color='red', to=shoulder.open[0], by=('hole', by), orient=forward)
        hand = a.attach('3023b', color='tan', to=arm.stud[by], by=('hole', by), orient=forward)
        hands.append(hand)
    for x in (-20, 20):
        brick(a, '3022', 'tan', x, -128)
    cheeks = brick(a, '30414', 'tan', 0, -152, -10)
    brick(a, '3622', 'tan', 10, -152, 10)
    face = brick(a, '30414', 'tan', 0, -176, -10)
    for x in (-20, 20):
        brick(a, '3004', 'tan', x, -176, 10)
    for i in (0, 3):
        a.attach('98138p07', color='white', to=face.open[i], by=('tube', 0))
    nose = a.attach('3023b', color='tan', to=face.open[1], by=('hole', 0), orient=forward)
    a.attach('3023b', color='tan', to=nose.stud[0], by=('hole', 0), orient=forward)
    a.attach('3069b', color='white', to=cheeks.open[1], by=('hole', 0), orient=forward)
    # Plate brim, warm brown crown: a recognizable farmer's field hat.
    brick(a, '3795', 'reddish brown', 0, -184)
    for z in (-10, 10):
        brick(a, '3010', 'reddish brown', 0, -208, z)
    # Four individual stalk groups and a contrasting binding, cradled in both hands.
    hay = a.attach('3001', color='yellow', to=hands[0].stud[0], by=('hole', 0), orient=forward)
    stalk_orient = forward @ spin(UP, 90)
    stalks = []
    for i in (0, 2, 4, 6):
        long_stalk = i in (2, 4)
        stalks.append(a.attach('3010' if long_stalk else '3004', color='bright light yellow',
                               to=hay.stud[i], by=('hole', 1 if long_stalk else 0), orient=stalk_orient))
    # A contrasting binding seats on the two central stalks.
    a.attach('3068b', color='dark tan', to=stalks[1].stud[1], by=('hole', 0), orient=forward)
    return a


def build():
    a = Assembly('At the Pasture Gate')
    ground = brick(a, '91405', 'bright green')
    # A structural lower rail links the two timber posts to the ground.
    for z in (-50, 50):
        brick(a, '30136', 'dark orange', 0, -24, z)
    brick(a, '3795', 'reddish brown', 0, -32, 0, 90)
    for z in (-50, 50):
        for y in (-56, -80, -104):
            brick(a, '30136', 'dark orange', 0, y, z)
        cap = brick(a, '3062b', 'reddish brown', 10, -128, z)
        a.attach('6141', color='reddish brown', to=cap.open[0], by=('tube', 0))
    for z in (-30, 30):
        for y in (-56, -104):
            brick(a, '3005', 'medium nougat', 10, y, z)
    for y in (-80, -128):
        brick(a, '3010', 'reddish brown', 10, y, 0, 90)
    a.add(sheep(True), pose=move(-100, 0, -40))
    a.add(sheep(False), pose=move(100, 0, -40) @ spin(UP, 180))
    a.add(farmer(), pose=move(-60, 0, 100))
    # A short path meets the gate, with wildflowers at the pasture edges.
    for z in (-120, -80, 80):
        brick(a, '3068b', 'dark tan', 0, -8, z)
    for x, z, flower, shade in ((-130, -110, '98262', 'yellow'),
                                (130, 90, '98262', 'yellow'),
                                (-130, 130, '33291', 'dark pink')):
        leaves = a.attach('4727', color='bright green', to=ground.stud.near((x, 0, z)), by=('tube', 0))
        a.attach(flower, color=shade, to=leaves.open[0], by=('tube', 0))
    return a


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=-35, el=30)
