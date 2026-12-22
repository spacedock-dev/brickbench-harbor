"""High Water: a small flooded cottage and a resident signalling from the roof.
All dimensions below are in native LDraw units; -Y is up.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    scene = Assembly('High Water - flooded cottage')
    seats = {}

    def remember(p):
        for typ in ('stud', 'open'):
            for c in p.connectors(typ):
                if tuple(round(v, 7) for v in c.axis) == (0.0, 1.0, 0.0):
                    seats[tuple(round(v, 7) for v in c.at)] = c
        return p

    def put(stem, col, x, y, z, turn=0):
        orientation = spin(UP, turn) if turn else ID
        pose = move(x, y, z) @ orientation
        # Seat rectangular work by an actual matching stud, including rotations.
        for h in connectors(stem, 'hole'):
            v = pose.matrix[:3, :3] @ h.at + pose.matrix[:3, 3]
            key = tuple(round(float(t), 7) for t in v)
            if key in seats:
                p = scene.attach(stem, to=seats[key], by=h, orient=orientation, color=col)
                return remember(p)
        # Only the ground plates are intentionally independent at insertion.
        p = scene.add(stem, pose=pose, color=col)
        return remember(p)

    # Compact plinth. The cottage foundations bridge the two ground plates.
    put('3028', 'bright green', 0, 0, -60)
    put('3029', 'dark bluish gray', 0, 0, 40)

    # Water volume, with a darker band at its base.
    for level, cols in enumerate((
        ['blue', 'dark green', 'blue', 'blue', None, 'blue'],
        ['dark azure', 'dark green', 'dark azure', 'blue', 'dark azure', 'blue'],
        ['medium azure', 'dark green', 'medium azure', 'medium azure', 'dark azure', 'medium azure'],
    )):
        k = 0
        for z in (40, 80):
            for x in (-80, 0, 80):
                if cols[k] is None:
                    for bx in (-20, 20):
                        put('3003', 'blue', bx, -24 * (level + 1), z)
                else:
                    put('3001', cols[k], x, -24 * (level + 1), z)
                k += 1
    # Right-hand water channel, two studs wide.
    for level in range(2):
        for z in (-70, -10):
            put('3002', 'blue', 100, -24 * (level + 1), z, 90)
    for z in (-80, -40, 0):
        put('3003', 'medium azure', 100, -72, z)
    # One-stud channels at the back and down both sides.
    channels = [(x, -110, 0) for x in (-100, -60, -20, 20, 60, 100)]
    channels += [(-110, z, 90) for z in (-80, -40, 0)]
    channels += [(70, z, 90) for z in (-80, -40, 0)]
    for level in range(2):
        for i, (x, z, rot) in enumerate(channels):
            col = 'dark blue' if level == 0 or i < 4 else 'dark azure'
            put('3004', col, x, -24 * (level + 1), z, rot)
    for x in (-80, 0, 80):
        put('3010', 'medium azure', x, -72, -110)
    put('3010', 'medium azure', -110, -72, -60, 90)
    put('3004', 'medium azure', -110, -72, 0, 90)
    for z in (-80, -40, 0):
        put('3004', 'medium azure', 70, -72, z, 90)

    # Calm water surface, with the deep green core enclosed by blue outer walls.
    for x in (-80, 0, 80):
        put('3031', 'blue', x, -80, 60)
    for z in (-110,):
        put('3460', 'medium azure', -40, -80, z)
        put('3710', 'blue', 80, -80, z)
    put('3666', 'medium azure', -110, -80, -40, 90)
    put('3666', 'medium azure', 70, -80, -40, 90)
    put('3020', 'medium azure', 100, -80, -60, 90)
    for z in (-10, 10):
        put('3023b', 'dark azure', 100, -80, z)

    # Cottage foundations lift its window sills to the water surface, y=-80.
    put('3034', 'light bluish gray', -20, -8, 0)
    for x in (-60, 20):
        put('3020', 'tan', x, -8, -80)
    for x in (-80, 40):
        put('3022', 'tan', x, -8, -40)

    for layer in range(3):
        y = -8 - 24 * (layer + 1)
        for x in (-80, 40):
            put('3004', 'bright light yellow', x, y, 10)
        for x in (-90, 50):
            put('3010', 'bright light yellow', x, y, -40, 90)
        for x in (-60, 20):
            put('3010', 'orange' if layer < 2 else 'reddish brown', x, y, -90)

    door = put('60599', 'white', -20, -152, 0)
    scene.attach('60623', to=door.hinge[0], by=('hinge', 0), orient=ID, color='yellow')
    for x in (-80, 40):
        put('60592', 'white', x, -128, 10)
        put('3004', 'white', x, -152, 10)
    # A third window on the visible side, between warm masonry piers.
    put('60592', 'white', 50, -128, -40, 90)
    for y in (-104, -128, -152):
        for z in (-70, -10):
            put('3005', 'medium nougat', 50, y, z)
        for z in (-70, -10):
            put('3005', 'white' if y != -152 else 'medium nougat', -90, y, z)
        for x in (-40, 0):
            put('3004', 'orange', x, y, -90)
    put('3004', 'white', 50, -152, -40, 90)
    put('60592', 'black', -90, -128, -40, 90)
    put('3004', 'white', -90, -152, -40, 90)
    for x in (-80, 40):
        put('60593', 'tan', x, -152, -90)

    # Two continuous pitched roof courses; their inner ends rest on cross-bricks.
    for z, rot in ((-70, 0), (-10, 180)):
        for x in (-60, 20):
            put('3037', 'magenta', x, -176, z, rot)
    for x in (-60, 20):
        put('3001', 'light bluish gray', x, -176, -40)
    for z, rot in ((-50, 0), (-30, 180)):
        for x in (-80, -40, 0, 40):
            put('3039', 'magenta', x, -200, z, rot)
    put('2456', 'dark red', -40, -224, -40)
    put('3003', 'dark red', 40, -224, -40)

    # Chimney in bonded gray masonry with an overhanging cap.
    for y in (-248, -272, -296):
        for z in (-50, -30):
            put('3004', 'light bluish gray', -80, y, z)
    for z in (-50, -30):
        put('2431', 'light bluish gray', -80, -304, z)

    # The resident: black boots, a green sweater, oversized glasses and swept hair.
    for x in (10, 30):
        put('3023b', 'tan', x, -232, -40, 90)
        put('3004', 'black', x, -256, -40, 90)
    put('3003', 'green', 20, -280, -40)
    shoulders = []
    for x, rot in ((10, -90), (30, 90)):
        shoulders.append(put('4070', 'green', x, -304, -30, rot))
    put('3004', 'dark green', 20, -304, -50)
    put('3003', 'yellow', 20, -328, -40)
    face = put('99206', 'light bluish gray', 20, -344, -30, 180)
    for eye in face.open:
        scene.attach('98138p07', to=eye, by=('tube', 0),
                     orient=spin((1, 0, 0), -90), color='white')
    put('85984', 'black', 20, -336, -50)
    put('85984', 'black', 20, -344, -30, 180)
    # One arm hangs down and the other signals for help beside the head.
    for shoulder, right in zip(shoulders, (False, True)):
        spacer = scene.attach('6141', to=shoulder.open[0], by=('tube', 0),
                              orient=spin((0, 0, 1), 90 if right else -90), color='dark bluish gray')
        arm = scene.attach('3004', to=spacer.stud[0], by=('hole', 1),
                           orient=spin((0, 0, 1), 90 if right else -90), color='dark green')
        scene.attach('3005', to=arm.stud[0], by=('hole', 0),
                     orient=spin((0, 0, 1), 90 if right else -90), color='yellow')

    # Flat-bottomed dinghy: expanding ends, thin gunwales, and a pale bench.
    put('3795', 'reddish brown', 20, -88, 80)
    for x, rot in ((-30, -90), (70, 90)):
        put('3660b', 'reddish brown', x, -112, 80, rot)
    put('15207', 'reddish brown', 20, -112, 70)
    put('15207', 'reddish brown', 20, -112, 90, 180)
    put('3069b', 'white', -30, -120, 80, 90)
    rowlock = put('4081b', 'blue', 90, -120, 90, 180)
    scene.attach('3957b', to=rowlock.clip[0], by=('bar', 0),
                 orient=spin((0, 0, 1), 90), color='light bluish gray')

    # Low rounded ripples frame the boat and wrap around the flooded walls.
    for x, z, rot in ((-110, -40, 0), (70, -60, 0), (-20, 30, 90)):
        put('93273', 'medium azure', x, -80, z, rot)
    put('3069b', 'white', -80, -88, 30)
    put('3069b', 'white', 100, -88, -90)
    presentation = Assembly('High Water')
    presentation.add(scene, pose=spin(UP, 180))
    return presentation


if __name__ == '__main__':
    model = build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model, destination / 'preview.png', az=30, el=24)
