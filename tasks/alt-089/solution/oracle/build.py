"""The Scarlet Gull: a compact brick-built pirate vessel.

Coordinates are LDraw units internally. Every structural placement is seated
through an exact stud connector; the lattice panes and cannon use fitted joints.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    ship = Assembly('Scarlet Gull')
    seated = []

    def put(stem, color, x, y, z, turn=0):
        orient = spin(UP, turn) if turn else ID
        pose = move(x * 20, y, z * 20) @ orient
        # Find an exact supported hole. Half-stud placements are allowed only
        # where the receiving part genuinely exposes a matching connector.
        for hole in connectors(stem):
            if hole.sub not in ('hole', 'tube'):
                continue
            wanted = pose(hole.at)
            for support in reversed(seated):
                for kind in ('stud', 'open'):
                    for stud in getattr(support, kind):
                        if max(abs(a-b) for a,b in zip(wanted, stud.at)) < 1e-6:
                            obj = ship.attach(stem, to=stud, by=(hole.sub, hole.index), orient=orient, color=color)
                            seated.append(obj)
                            return obj
        raise ValueError(f'No seated support for {stem} at {(x,y,z)}')

    keel = ship.add('3029', color='dark bluish gray')
    seated.append(keel)

    # Broad central hull, narrow ends, and an upward-flaring wooden sheer.
    put('2456', 'dark red', 0, -24, 0)
    for x in (-3.5, 3.5):
        put('3004', 'dark red', x, -24, 0, 90)
    for x in (-2, 2):
        for z in (-2, 2):
            put('3001', 'dark azure', x, -24, z)
    for x in (-5.5, 5.5):
        for z in (-1, 1):
            put('3002', 'reddish brown', x, -24, z)
    for z in (-2, 2):
        put('2456', 'black', 0, -48, z)
    for x in (-2, 2):
        put('3001', 'tan', x, -48, 0)
    for x in (-5, 5):
        put('3003', 'medium nougat', x, -48, 0)
        for z in (-1.5, 1.5):
            put('3660b', 'reddish brown', x, -48, z, 0 if z < 0 else 180)
    put('3002', 'black', 7.5, -48, 0)
    for z in (-.5, .5):
        put('3676', 'dark bluish gray', -6.5, -48, z, 270 if z < 0 else 180)

    # Deck with warm central boards, long outer strips, and flared stern floor.
    put('3032', 'yellow', 0, -56, 0)
    for x in (-3.5, 3.5):
        for z in (-1, 1):
            put('3023b', 'tan', x, -56, z, 90)
    for x in (-5, 5):
        put('3795', 'reddish brown', x, -56, 0, 90)
    for z in (-2.5, 2.5):
        put('3460', 'medium azure', 0, -56, z)
    put('3020', 'tan', -7, -56, 0, 90)
    for x in (7, 9):
        put('3034', 'light bluish gray', x, -56, 0, 90)

    # Bow shaping and projecting wooden bowsprit.
    for z in (-1.5, -.5, .5, 1.5):
        put('3040b', 'black', -7.5, -80, z, 270)
    put('3010', 'reddish brown', -9, -104, -.5)
    put('3040b', 'reddish brown', -10.5, -128, -.5, 270)
    for z in (-1, 1):
        put('3004', 'black', -6.5, -80, z, 90)

    for x in (-3, 3):
        put('3009', 'dark orange', x, -80, 2.5)
    for x in (-5, -1, 1, 3, 5):
        put('30136', 'dark orange', x, -80, -2.5)

    # A small winding capstan on the forecastle.
    put('3062b', 'dark orange', -6.5, -104, .5)
    put('14769', 'dark bluish gray', -6.5, -112, .5)

    # Broadside cannon: the black rim supplies a deep, open-looking muzzle.
    gun = put('2458', 'dark bluish gray', -3, -80, -2.5)
    ship.attach('55981', to=gun.pin[0], by=('socket', 0), orient=ID,
                seat='-end', color='black')
    put('30136', 'black', -3, -104, -2.5)

    # Elevated stern cabin. Rounded diamond-lattice windows give it an old
    # wooden ship character; the roof carries a white captain's balcony.
    for z in (-2.5, 2.5):
        put('3710', 'blue', 8, -64, z)
    for x in (6.5, 9.5):
        put('3023b', 'orange', x, -64, 0, 90)
        for z in (-2, 2):
            for y in (-88, -112):
                if x == 6.5 and y == -112:
                    mount = put('47905', 'black', x, y, z + (.5 if z > 0 else -.5))
                    ship.attach('6141', to=mount.open[1 if z > 0 else 0], by=('tube', 0),
                                orient=spin((1,0,0), -90 if z > 0 else 90), color='trans orange')
                else:
                    put('3004', 'dark blue', x, y, z, 90)
        for y in (-88, -112):
            put('3004', 'black' if x == 6.5 else 'dark blue', x, y, 0, 90)
        put('3710', 'blue', x, -120, 0, 90)
    for z in (-2.5, 2.5):
        window = put('30044', 'reddish brown', 8, -128, z)
        ship.attach('30046', to=window.hinge[0 if z < 0 else 1],
                    by=('hinge', 0), orient=ID, color='black')
    for z in (-2, 2):
        put('3031', 'blue', 8.5, -136, z)
    for z in (-3.5, 3.5):
        put('15332', 'white', 8.5, -184, z)
        put('2431', 'light bluish gray', 8.5, -192, z)

    # A ship's wheel on a wooden pedestal on the captain's balcony.
    put('3004', 'tan', 7, -160, 0, 90)
    wheel_post = put('2458', 'dark bluish gray', 7, -184, 0, 270)
    ship.attach('55981', to=wheel_post.pin[0], by=('socket', 0),
                orient=spin(UP, 270), seat='-end', color='black')
    put('85984', 'black', 7, -184, 0, 90)

    # Smooth wooden deck boards beside the mast.
    for x in (-2, 2):
        for z in (-1, 1):
            put('3068b', 'dark tan', x, -64, z)

    # Lower mast and a broad striped sail. Narrow mast continuation behind
    # the sail keeps the entire assembly tied together without a floating panel.
    for y in (-80, -104, -128):
        put('30136', 'dark orange', .5, y, 0, 90)
    put('3003', 'medium nougat', 0, -152, 0)
    for y in range(-176, -297, -24):
        put('3004', 'medium nougat', .5, y, 0, 90)
    put('3009', 'red', -.5, -176, 0, 90)
    for z in (-3, -1, 1, 3):
        put('3004', 'white', -.5, -200, z, 90)
    put('3009', 'red', -.5, -224, -1, 90)
    put('3004', 'red', -.5, -224, 3, 90)
    for z in (-3, -1, 1, 3):
        put('2877', 'white', -.5, -248, z, 90)
    for z in (-3, -1, 1, 3):
        put('3004', 'red', -.5, -272, z, 90)
    put('6215', 'white', -1, -296, -1, 270)
    put('6215', 'white', -1, -296, 1, 90)

    # Narrow upper mast and a solid black pennant at its highest point.
    for y in (-320, -344):
        put('3062b', 'dark orange', .5, y, -.5)
    for y in (-368, -392):
        put('3062b', 'reddish brown', .5, y, -.5)
    flag_mount = put('47905', 'black', .5, -416, -.5)
    ship.attach('3002', to=flag_mount.open[1], by=('hole', 0),
                orient=spin((1,0,0), -90), color='black')
    return ship


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=315, el=23)
