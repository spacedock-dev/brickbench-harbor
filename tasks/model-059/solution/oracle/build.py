"""The First Night: a tiny grass-roofed dirt shelter, open at the rear."""
from pathlib import Path
from brickagent import (
    Assembly, ID, UP, move, spin, connectors, parts, check, view
)


def steve():
    fig = Assembly('Steve')
    hips = fig.add('3815b', color='blue')
    right = fig.attach('3816c', to=hips.hinge[0], by=('hinge', 0), color='blue')
    fig.attach('3817c', to=hips.hinge[1], by=('hinge', 0), color='blue')
    torso = fig.attach('973px6', to=hips.fixed[1], by=('fixed', 0), color='medium azure')
    for stem, shoulder in [('3818', 0), ('3819', 1)]:
        arm = fig.attach(stem, to=torso.hinge[shoulder], by=('hinge', 0), yaw=180,
                         color='medium azure')
        fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='light nougat')
    fig.attach('19729p02', to=torso.stud[0], by=('tube', 0), orient=ID,
               color='reddish brown')
    return fig, right.hole[2]


def build():
    model = Assembly('The First Night - Dirt Shelter')
    studs = {}

    def key(p):
        return tuple(round(float(v), 6) for v in p)

    def register(p):
        for typ in ('stud', 'open'):
            for c in getattr(p, typ):
                studs[key(c.at)] = c
        return p

    def put(stem, x, y, z, color, orient=ID):
        """Seat on an existing stud, then verify the intended grid position."""
        desired = move(x, y, z) @ orient
        for h in (*connectors(stem, 'hole'), *connectors(stem, 'tube')):
            m = desired.matrix
            pos = tuple(sum(m[i][j] * h.at[j] for j in range(3)) + m[i][3]
                        for i in range(3))
            target = studs.get(key(pos))
            if target is not None:
                p = model.attach(stem, to=target, by=h, orient=orient, color=color)
                actual = tuple(p.pose.matrix[i][3] for i in range(3))
                assert key(actual) == key((x, y, z)), (stem, actual, (x, y, z))
                return register(p)
        raise ValueError(f'No stud under {stem} at {(x, y, z)}')

    quarter = spin(UP, 90)
    half = spin(UP, 180)

    # A shallow 16 x 12 soil slice. Every bottom brick rests on the same ground.
    for rz, z in enumerate((-100, -60, -20, 20, 60, 100)):
        for cx, x in enumerate((-120, -40, 40, 120)):
            col = 'dark brown' if (rz + 2 * cx) % 5 == 0 else 'reddish brown'
            register(model.add('3001', pose=move(x, 0, z), color=col))
    # These large grass plates bind the individual soil blocks.
    for z in (-80, 0, 80):
        for x in (-80, 80):
            put('3035', x, -8, z, 'green')

    # The 12 x 8 footprint has a continuous dirt floor.
    for z in (-40, 40):
        for x in (-60, 60):
            put('3032', x, -16, z, 'reddish brown')

    # Low red bed: four feet, wooden frame, white mattress edge and pillow.
    for x in (-70, -50):
        for z in (-30, 70):
            put('3024', x, -24, z, 'dark brown')
    put('3795', -60, -32, 20, 'reddish brown', quarter)
    put('3795', -60, -40, 20, 'white', quarter)
    put('3069b', -60, -48, -30, 'white')
    put('3068b', -60, -48, 0, 'red')
    put('3068b', -60, -48, 40, 'red')
    put('3069b', -60, -48, 70, 'red')

    # A square crafting block, with a printed nine-cell grid and slatted sides.
    base = put('3022', 60, -24, 40, 'dark brown')
    front = put('11211', 60, -48, 30, 'medium nougat')
    back = put('11211', 60, -48, 50, 'medium nougat', half)
    put('3068bpx1', 60, -56, 40, 'reddish brown')
    for side in (front, back):
        model.attach('2412b', to=side.open[0], by=('hole', 0), color='dark brown')

    # A seated studded patch in an otherwise tiled floor holds Steve securely.
    step = put('3023', 0, -24, 50, 'dark tan')
    fig, foot = steve()
    model.attach(fig, to=step.stud[1], by=foot, orient=half)

    # Flat, subtly mottled dirt floor. Furniture footprints retain their studs.
    occupied = {(x, z) for x in (-70, -50) for z in (-30, -10, 10, 30, 50, 70)}
    occupied |= {(x, z) for x in (50, 70) for z in (30, 50)}
    occupied |= {(-10, 50), (10, 50)}
    cells = {(x, z) for x in range(-90, 100, 20) for z in range(-50, 80, 20)} - occupied
    for z in range(-50, 80, 20):
        for x in range(-90, 100, 20):
            if (x, z) not in cells:
                continue
            patch = {(x, z), (x+20, z), (x, z+20), (x+20, z+20)}
            tone = 'dark tan' if (x // 20 + z // 20) % 4 else 'reddish brown'
            if patch <= cells:
                put('3068b', x+10, -24, z+10, tone)
            elif {(x, z), (x+20, z)} <= cells:
                patch = {(x, z), (x+20, z)}
                put('3069b', x+10, -24, z, tone)
            else:
                patch = {(x, z)}
                put('3070b', x, -24, z, tone)
            cells -= patch

    # A traditional four-pane oak door rotates on a stud at the threshold.
    door = put('3861c', -30, -136, -70, 'dark orange', spin(UP, -90))

    def dirt(length, x, y, z, layer, serial, rotation=ID):
        """Small scattered strata supply pixel-sized dirt flecks, not masonry."""
        col = ('dark brown' if (serial + layer * 3) % 7 == 1 else
               'medium nougat' if (serial * 2 + layer) % 13 == 4 else 'reddish brown')
        if (serial + layer * 2) % 9 == 3:
            plate = '3024' if length == 1 else '3023'
            put(plate, x, y+16, z, 'reddish brown', rotation)
            put(plate, x, y+8, z, 'dark tan' if layer % 2 else 'dark brown', rotation)
            return put(plate, x, y, z, 'reddish brown', rotation)
        return put('3005' if length == 1 else '3004', x, y, z, col, rotation)

    # Five courses; there is deliberately no rear wall.
    torch_mount = None
    for layer in range(5):
        y = -40 - layer * 24
        serial = 0
        for start in (-120, 40):
            lengths = [2, 2] if layer % 2 == 0 else [1, 2, 1]
            cursor = start
            for length in lengths:
                x = cursor + length * 10
                dirt(length, x, y, -70, layer, serial)
                serial += 1
                cursor += length * 20
        for x in (-110, 110):
            lengths = [2, 2, 2, 1] if layer % 2 == 0 else [1, 2, 2, 2]
            if layer == 1 and x == 110:
                lengths = [1, 2, 1, 1, 2]
            cursor = -60
            for length in lengths:
                z = cursor + length * 10
                if layer == 1 and x == 110 and z == 30:
                    torch_mount = put('87087', x, y, z, 'reddish brown', spin(UP, -90))
                else:
                    dirt(length, x, y, z, layer, serial, quarter)
                serial += 1
                cursor += length * 20

    # The single torch is fixed to the interior face of the right wall.
    upright = spin((1, 0, 0), -90)
    torch = model.attach('3959', to=torch_mount.clip[0], by=('bar', 0),
                         orient=quarter @ upright, color='reddish brown')
    model.attach('6126b', to=torch.cross[0], by=('bar', 0), slide=3, orient=spin((1, 0, 0), 90),
                 color='trans orange')

    # One extra plate above the five brick courses gives only 7 LDU headroom.
    for x in (-80, 0, 80):
        put('3710', x, -144, -70, 'reddish brown')
    for x in (-110, 110):
        put('3710', x, -144, -20, 'reddish brown', quarter)
        put('3623', x, -144, 50, 'reddish brown', quarter)

    # A fully enclosed, thin flat roof, carried by both side walls.
    for z in (-40, 40):
        for x in (-60, 60):
            put('3032', x, -152, z, 'reddish brown')
    # Grass plates bridge both roof seams. The green lip reads as turf over dirt.
    for z in (-60, 60):
        for x in (-80, 0, 80):
            col = 'bright green' if (x, z) == (80, 60) else 'green'
            put('3020', x, -160, z, col)
    for x in (-100, -60, -20, 20, 60, 100):
        col = 'bright green' if x == -60 else 'dark green' if x == 60 else 'green'
        put('3020', x, -160, 0, col, quarter)
    # Sparse flat patches break up the studs without changing the roof silhouette.
    for x, z, col in [(-80, -60, 'green'), (-40, 0, 'bright green'),
                      (60, 20, 'dark green'), (20, 60, 'green')]:
        put('3068b', x, -168, z, col)

    # A short wooden threshold and a few low square grass patches on the soil slice.
    put('2431p03', 0, -16, -90, 'dark tan')
    for x, z, col in [(-140, -100, 'bright green'), (140, 80, 'dark green'),
                      (-140, 60, 'green'), (140, -60, 'bright green')]:
        put('3022', x, -16, z, col)
    assert len(parts(model)) <= 400
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model, Path(__file__).with_name('front.png'), az=30, el=24)
    view(model, Path(__file__).with_name('back.png'), az=205, el=18)
