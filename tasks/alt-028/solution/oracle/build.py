"""Desert Switcher: a yellow industrial diesel beside a flowering saguaro."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

R90 = spin(UP, 90)
R180 = spin(UP, 180)


def on(a, stem, support, x, z, color, orient=ID, hole=0):
    """Seat a part at the specified horizontal origin, using an exact stud join."""
    c = connectors(stem, 'hole')[hole]
    p = orient(c.at)
    supports = support if isinstance(support, (list, tuple)) else [support]
    studs = [c for s in supports for c in (s.stud or s.open)]
    target = min(studs, key=lambda c: (c.at[0]-x-p[0])**2 + (c.at[2]-z-p[2])**2)
    assert abs(target.at[0] - x - p[0]) < 1e-6 and abs(target.at[2] - z - p[2]) < 1e-6
    return a.attach(stem, to=target, by=('hole', hole), orient=orient, color=color)


def locomotive():
    a = Assembly('Yellow desert diesel')
    chassis = a.add('3029', pose=move(0, -8, 0) @ R90, color='dark bluish gray')
    # Two axle carriers under the single, rigid chassis.
    for z in (-70, 70):
        carrier = a.add('2926', pose=move(0, 0, z), color='black')
        for i in (0, 1):
            rim = a.attach('6014b', to=carrier.hinge[i], by=('hinge', 0), color='yellow')
            a.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')

    # Alternating vertical hazard stripes and amber marker lights.
    for i, x in enumerate((-30, -10, 10, 30)):
        b = on(a, '47905' if i % 2 == 0 else '3005', chassis, x, -110,
               'black' if i % 2 == 0 else 'yellow')
        if i % 2 == 0:
            a.attach('6141', to=b.open[0], by=('tube', 0), color='trans orange')
        if i == 0:
            bumper = b
    on(a, '2431', bumper, 0, -110, 'light bluish gray')

    # Short hood with a gently peaked yellow top.
    hood_front = on(a, '3001', chassis, 0, -60, 'yellow')
    hood_rear = on(a, '3001', chassis, 0, -20, 'yellow')
    on(a, '3037', hood_front, 0, -50, 'yellow')
    hood_top = on(a, '3037', hood_rear, 0, -30, 'yellow', R180)
    # A low, soot-black diesel exhaust, set back from the nose.
    exhaust = on(a, '3004', hood_top, 0, -30, 'black')
    a.attach('6141', to=exhaust.stud[1], by=('tube', 0), color='dark bluish gray')

    # Tall cab: yellow sill, broad clear windshield, black-framed side windows.
    sill_front = on(a, '3001', chassis, 0, 20, 'yellow')
    sill_rear = on(a, '3001', chassis, 0, 80, 'yellow')
    console = on(a, '30136', sill_front, 0, 30, 'black')
    on(a, '85984', console, 0, 30, 'black')
    for x in (-20, 20):
        on(a, '87544', sill_front, x, 10, 'trans clear')
    sides = []
    for x in (-30, 30):
        sill = on(a, '3004', sill_front, x, 40, 'bright light yellow', R90)
        sides.append(on(a, '60592', sill, x, 40, 'black', R90))
    for x in (-20, 20):
        wall = on(a, '3003', sill_rear, x, 80, 'yellow')
        wall = on(a, '3003', wall, x, 80, 'yellow')
        on(a, '3065', wall, x, 90, 'trans clear')
    roof = on(a, '3032', sides[0], 0, 40, 'yellow', R90, hole=11)
    on(a, '3037', roof, 0, 30, 'yellow')
    on(a, '3037', roof, 0, 50, 'yellow', R180)

    # Rear step and paired red tail lamps.
    for x in (-30, 30):
        tail = on(a, '47905', chassis, x, 110, 'black', R90)
        a.attach('6141', to=tail.open[0 if x > 0 else 1], by=('tube', 0), color='red')
    on(a, '2431', tail, 0, 110, 'light bluish gray', hole=3)
    return a


def cactus():
    a = Assembly('Flowering saguaro on sand')
    # The island's local ground is at tyre height; build() lowers it to the track floor.
    base_front = a.add('3020', pose=move(0, 22.000008359368, -20), color='tan')
    base_rear = a.add('3020', pose=move(0, 22.000008359368, 20), color='tan')

    def trunk(support):
        left = on(a, '3004', support, 0, -10, 'dark green')
        right = on(a, '3004', support, 0, 10, 'dark green')
        return [left, right]

    t = trunk([base_front, base_rear])
    t = trunk(t)
    lower_arm = on(a, '3001', t, -20, 0, 'green', hole=4)
    branch = on(a, '3003', lower_arm, -40, 0, 'green')
    on(a, '3039', branch, -40, 10, 'green')
    t = trunk(lower_arm)
    upper_arm = on(a, '3001', t, 20, 0, 'green')
    branch = on(a, '3003', upper_arm, 40, 0, 'green')
    cap = on(a, '3039', branch, 40, 10, 'green')
    a.attach('33291', to=cap.stud[1], by=('tube', 0), color='dark pink')
    t = trunk(upper_arm)
    crown = on(a, '3003', t, 0, 0, 'green')
    on(a, '3039', crown, 0, 10, 'green')
    # Low sandstone rocks frame the root without competing with the silhouette.
    on(a, '3023b', base_front, -20, -30, 'tan')
    on(a, '3040b', base_rear, 30, 30, 'tan')
    return a


def track():
    a = Assembly('Short display track')
    for z in (-60, 60):
        sleeper = a.add('3795', pose=move(0, 38.000008359368, z), color='reddish brown')
        for x in (-40, 40):
            on(a, '87079', sleeper, x, -40 if z < 0 else 40, 'light bluish gray', R90, hole=0 if z < 0 else 6)
    return a


def build():
    scene = Assembly('Desert Switcher')
    scene.add(locomotive())
    scene.add(track())
    scene.add(cactus(), pose=move(160, 16, 40))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=30, el=24)
