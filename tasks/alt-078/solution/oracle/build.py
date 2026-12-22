"""Acorn Keeper — a seated woodland squirrel, built from the supplied stock."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    model = Assembly('Acorn Keeper')
    placed = []

    def seat(stem, color, x, y, z, rotation=ID):
        """Seat at an authored grid position, recording an exact stud connection."""
        desired = move(x, y, z) @ rotation
        for kind in ('hole', 'tube'):
            for i, source in enumerate(connectors(stem, kind)):
                point = desired(source.at)
                axis = desired.dir(source.axis)
                for receiver in reversed(placed):
                    for target_kind in ('stud', 'open'):
                        for target in receiver.connectors(target_kind):
                            if (sum((a-b)**2 for a,b in zip(point,target.at)) < 1e-10
                                and sum((a-b)**2 for a,b in zip(axis,target.axis)) < 1e-10):
                                child = model.attach(stem, color=color, to=target,
                                                     by=(kind, i), orient=rotation)
                                placed.append(child)
                                return child
        raise ValueError(f'No support for {stem} at {(x,y,z)}')

    ground = model.add('3028', color='bright green')
    placed.append(ground)

    # Two interlocking bark courses and an octagonal cut surface.
    for height in (-24, -48):
        for x in (-30, 30):
            seat('3002', 'reddish brown', x, height, 0)
        for z in (-30, 30):
            for x in (-20, 20):
                seat('30136', 'dark orange', x, height, z)
    seat('3020', 'tan', -20, -56, 0)
    seat('3022', 'tan', 40, -56, 0)
    for z in (-30, 30):
        seat('3710', 'tan', 0, -56, z)

    # Wide seated haunches, a narrow upright chest, and outstretched paws.
    for x in (-20, 20):
        seat('3003', 'medium nougat', x, -80, 0)
    seat('3004', 'tan', 0, -80, -30)
    for x in (-30, 30):
        seat('6091', 'tan', x, -72, -30)
    seat('3003', 'medium nougat', 0, -104, 20)
    seat('3004', 'tan', 0, -104, -10)
    for x in (-20, 20):
        seat('3004', 'medium nougat', x, -104, -30)
    for x in (-10, 30):
        seat('3005', 'medium nougat', x, -128, -30)
    seat('3062b', 'dark orange', 10, -128, -30)
    seat('6141', 'reddish brown', 10, -136, -30)
    seat('3003', 'medium nougat', 0, -128, 0)

    seat('3022', 'tan', 0, -136, 0)

    # Head: side-stud face, printed eyes, projecting muzzle and button nose.
    face = seat('30414', 'tan', 0, -160, -10)
    for x in (-20, 20):
        seat('3004', 'medium nougat', x, -160, 10)
    front = spin((1, 0, 0), 90)
    for index in (0, 3):
        eye = model.attach('98138p07', to=face.open[index], by=('tube', 0),
                           orient=front, color='white')
        placed.append(eye)
    muzzle = model.attach('3023b', to=face.open[1], by=('hole', 0),
                          orient=front, color='tan')
    placed.append(muzzle)
    nose = model.attach('6141', to=muzzle.stud[0], by=('tube', 0),
                        orient=front, color='dark bluish gray')
    placed.append(nose)
    # Crown and pointed ears preserve the squirrel's distinctive silhouette.
    for x, angle in ((-30, -90), (30, 90)):
        seat('3005', 'medium nougat', x, -184, 10)
        seat('3040b', 'medium nougat', x, -208, 10, spin(UP, angle))
    for x in (-10, 10):
        seat('6091', 'tan', x, -192, 10)

    # A thick, flared tail rises behind the back and has a rounded tip.
    seat('3003', 'orange', 0, -80, 40)
    seat('3660b', 'reddish brown', 0, -104, 50, spin(UP, 180))
    for x, angle in ((-10, -90), (10, 90)):
        seat('3660b', 'reddish brown', x, -128, 60, spin(UP, angle))
    seat('3004', 'orange', 0, -128, 30)
    seat('3001', 'orange', 0, -152, 60)
    seat('3010', 'orange', 0, -152, 30)
    for z in (50, 70):
        seat('3009', 'dark orange', 0, -176, z)
    seat('3010', 'orange', 0, -176, 30)
    seat('3001', 'orange', 0, -200, 60)
    for x in (-50, 50):
        seat('3004', 'orange', x, -200, 60, spin(UP, 90))
    seat('3010', 'orange', 0, -200, 30)
    seat('3003', 'orange', 0, -224, 60)
    for x, angle in ((-30, -90), (30, 90)):
        seat('3039', 'bright light orange', x, -224, 60, spin(UP, angle))
    for x in (-10, 10):
        seat('50950', 'tan', x, -248, 70)

    # Two loose acorns sit at the front, with restrained woodland foliage.
    for x in (-50, 50):
        seat('3062b', 'dark orange', x, -24, -50)
        seat('6141', 'reddish brown', x, -32, -50)
    for x, z in ((-90, 10), (90, -10), (-90, -30)):
        seat('4727', 'bright green', x, -24, z)
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=22)
