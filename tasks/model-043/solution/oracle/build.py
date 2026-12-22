"""Balloon Dog — a blue sculpture on a tiled white gallery plinth."""
from brickagent import Assembly, ID, UP, move, spin, check, view

BLUE = 'blue'

def balloon(label, rings):
    """A smooth two-stud balloon with ovoid ends and a narrow neck."""
    a = Assembly(label)
    lower = a.add('24947', color=BLUE)
    last = lower
    for i in range(rings):
        last = a.attach('6143', to=(last.open[0] if i == 0 else last.stud[0]),
                        by=('hole', 0), orient=ID, color=BLUE)
    tip = a.attach('30367c', to=(last.open[0] if rings == 0 else last.stud[0]),
                   by=('hole', 0), orient=ID, color=BLUE)
    return a, lower.tube[0], tip.open[0]


def build():
    scene = Assembly('Balloon Dog | Blue on White')
    dog = Assembly('Blue balloon dog')
    front = dog.add('4733', pose=move(-80, -132, 0), color=BLUE)
    torso, low, high = balloon('Long torso', 4)
    torso_occ = dog.attach(torso, to=front.open[4], by=low,
                           orient=spin((0, 0, 1), 90))
    rear = dog.attach('4733', to=torso_occ.connector(high), by=('hole', 0),
                      orient=spin((0, 0, 1), 90), color=BLUE)

    for label, hip in [('Front', front), ('Rear', rear)]:
        for side, idx, rotation, down, up in [('near', 3, -90, 3, 2), ('far', 2, 90, 2, 3)]:
            twist = dog.attach('3062b', to=hip.open[idx], by=('tube', 0),
                               orient=spin((1, 0, 0), rotation), color=BLUE)
            joint = dog.attach('4733', to=twist.open[0], by=('hole', 0),
                               orient=spin((1, 0, 0), rotation), color=BLUE)
            leg, foot, top = balloon(label + ' ' + side + ' leg', 2)
            leg_occ = dog.attach(leg, to=joint.open[down], by=foot,
                                 orient=spin((1, 0, 0), 180))
            dog.attach('98138', to=leg_occ.connector(top), by=('tube', 0), color=BLUE)
            dog.attach('6908', to=joint.open[up], by=('hole', 0), color=BLUE)
            for unused in [0, 1, 4]:
                dog.attach('98138', to=joint.open[unused], by=('tube', 0), color=BLUE)

    neck, low, high = balloon('Upright neck', 1)
    neck_occ = dog.attach(neck, to=front.open[0], by=low, orient=ID)
    head = dog.attach('4733', to=neck_occ.connector(high), by=('hole', 0), orient=ID, color=BLUE)
    muzzle, low, high = balloon('Long muzzle', 1)
    muzzle_occ = dog.attach(muzzle, to=head.open[1], by=low, orient=spin((0, 0, 1), -90))
    knot = dog.attach('6141', to=muzzle_occ.connector(high), by=('tube', 0), color=BLUE)
    dog.attach('98138', to=knot.stud[0], by=('tube', 0), color=BLUE)
    dog.attach('98138', to=head.open[4], by=('tube', 0), color=BLUE)
    dog.attach('98138', to=head.open[0], by=('tube', 0), color=BLUE)
    for label, idx, rotation, up in [('Near ear', 3, -90, 2), ('Far ear', 2, 90, 3)]:
        joint = dog.attach('4733', to=head.open[idx], by=('hole', 0),
                           orient=spin((1, 0, 0), rotation), color=BLUE)
        ear, low, high = balloon(label, 1)
        ear_occ = dog.attach(ear, to=joint.open[up], by=low, orient=ID)
        dog.attach('98138', to=ear_occ.connector(high), by=('tube', 0), color=BLUE)
        for unused in [0, 1, 4]:
            dog.attach('98138', to=joint.open[unused], by=('tube', 0), color=BLUE)
    tail, low, high = balloon('Raised tail', 1)
    tail_occ = dog.attach(tail, to=rear.open[1], by=low, orient=ID)
    dog.attach('98138', to=tail_occ.connector(high), by=('tube', 0), color=BLUE)
    dog.attach('98138', to=rear.open[0], by=('tube', 0), color=BLUE)
    dog.attach('98138', to=front.open[1], by=('tube', 0), color=BLUE)
    dog.attach('98138', to=rear.open[4], by=('tube', 0), color=BLUE)
    scene.add(dog)

    # A tiled 20 x 12 stud pedestal with interlocked masonry courses.
    # The four rounded feet rest on its surface at y=0.
    pedestal = Assembly('White gallery plinth')
    for x in [-180, -100, -20, 60, 140]:
        for z in [-100, -60, -20, 20, 60, 100]:
            pedestal.add('3001', pose=move(x, 64, z), color='white')
    for x in range(-200, 161, 40):
        for z in [-80, 0, 80]:
            pedestal.add('3001', pose=move(x, 40, z) @ spin(UP, 90), color='white')
    for z in [-100, -60, -20, 20, 60, 100]:
        for x in [-160, -40, 80]:
            pedestal.add('2456', pose=move(x, 16, z), color='white')
        pedestal.add('3003', pose=move(160, 16, z), color='white')
    for z in [-60, 60]:
        pedestal.add('3036', pose=move(-140, 8, z), color='white')
        pedestal.add('3028', pose=move(60, 8, z), color='white')
    for x in range(-200, 161, 40):
        for z in range(-100, 101, 40):
            pedestal.add('3068b', pose=move(x, 0, z), color='white')
    scene.add(pedestal)
    return scene

if __name__ == '__main__':
    model = build()
    check(model)
    from pathlib import Path
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=22)
