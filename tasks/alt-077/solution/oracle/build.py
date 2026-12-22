"""A warm-coloured kangaroo and joey beside a sculpted grass tussock."""
from brickagent import Assembly, UP, move, spin, connectors, check, view
import numpy as np
from pathlib import Path


def build():
    scene = Assembly('Outback — Kangaroo and Joey')
    placed = []

    def put(stem, color, x, y, z, turn=0):
        orient = spin(UP, turn)
        pose = move(x, y, z) @ orient
        # Seat each piece on an existing, exactly coincident stud. This also
        # records the authored join; the other contacts are inferred by check.
        for hole in (*connectors(stem, 'hole'), *connectors(stem, 'tube')):
            pt = pose(hole.at)
            for support in reversed(placed):
                for kind in ('stud', 'open'):
                    for stud in getattr(support, kind):
                        if np.linalg.norm(np.array(stud.at)-pt) < 1e-6:
                            child = scene.attach(stem, to=stud, by=(hole.type, hole.index),
                                                 orient=orient, color=color)
                            placed.append(child)
                            return child
        if placed:
            raise ValueError(f'No exact supporting stud for {stem} at {(x, y, z)}')
        child = scene.add(stem, pose=pose, color=color)
        placed.append(child)
        return child

    put('91405', 'bright green', 0, 0, 0)
    # Character coordinates are centred left of the grass.
    shift = 0
    lift = 0
    def roo(stem, color, x, y, z, turn=0):
        return put(stem, color, x-40, y+lift, z+shift, turn)

    # Separate long hind feet; the knees widen into sloping haunches.
    for x in (-30, 30):
        roo('3010', 'reddish brown', x, -24, -60, 90)
        roo('50950', 'tan', x, -48, -70)
    for x in (-20, 20):
        roo('3660b', 'reddish brown', x, -48, -30, 180)
        roo('3002', 'reddish brown', x, -72, -10, 90)

    # A thick root narrows to a long ground-resting tail and a rounded tip.
    for x in (-10, 10):
        roo('3010', 'reddish brown', x, -24, 60, 90)
        roo('3040b', 'reddish brown', x, -48, 30, 180)
        roo('3062b', 'reddish brown', x, -72, 30)
    roo('30136', 'dark orange', -10, -24, 120, 90)

    shift = 10
    lift = -8
    roo('3020', 'tan', 0, -72, -10)
    roo('3020', 'tan', 0, -80, -30)
    for y in (-96, -120):
        for x in (-20, 20):
            roo('3003', 'medium nougat', x, y, 10)
    roo('3003', 'medium nougat', 0, -144, 10)
    for x in (-30, 30):
        roo('3040b', 'medium nougat', x, -144, 0)
    roo('3004', 'medium nougat', 0, -168, 0)

    # Long, slim muzzle, eyes on the sides and upright tapered ears.
    for x, turn in ((-10, -90), (10, 90)):
        head = roo('30414', 'tan', x, -192, -10, turn)
        target = head.open.near((x-40 + (-10 if x < 0 else 10), -190, 0))
        eye = scene.attach('98138p07', to=target, by=('tube', 0), color='white')
        placed.append(eye)
    roo('85984', 'black', 0, -192, -40)
    for x in (-20, 20):
        roo('3023b', 'tan', x, -200, 20)
    for x in (-30, 30):
        for y in (-224, -248):
            roo('3005', 'medium nougat', x, y, 20)
        roo('3040b', 'tan', x, -272, 20)

    # Joey: a separate face above the open, rounded pouch rim.
    roo('3004', 'medium nougat', 0, -104, -20)
    baby = roo('99206', 'light bluish gray', 0, -120, -40)
    for target in baby.open:
        eye = scene.attach('98138p07', to=target, by=('tube', 0), color='white')
        placed.append(eye)
    roo('3004', 'medium nougat', 0, -136, -20)
    roo('3710', 'tan', 0, -128, -40)
    for x in (-30, 30):
        roo('3040b', 'tan', x, -152, -60, 180)
    roo('15207', 'reddish brown', 0, -104, -40)
    for x in (-30, 30):
        roo('3005', 'medium nougat', x, -104, -20)
        roo('3023b', 'tan', x, -112, -30, 90)

    # Tall grass blades have staggered heights and alternating directions.
    for x, z, n, turn in ((90,-40,2,0),(130,20,3,180),(70,40,1,0),(110,-20,1,0)):
        for i in range(n):
            put('3004','dark green',x,-24*(i+1),z,90)
        put('60481a','dark green',x,-24*n-48,z+(10 if turn==0 else -10),turn)
    for x,z in ((50,-70),(130,70),(50,90)):
        put('4727','bright green',x,-24,z)
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    folder = Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model, folder / 'preview.png', az=315, el=22)
    view(model, folder / 'back.png', az=200, el=20)
