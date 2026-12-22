"""The Low Office — a compact architectural cutaway, built from real LDraw parts."""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts

X = (1, 0, 0)
FRONT = spin(X, 90)
TURN = spin(UP, 90)


def employee(female=False, bend=70):
    fig = Assembly('Hunched clerk' if female else 'Stooping visitor')
    clothes = 'dark blue' if female else 'tan'
    hips = fig.add('3815b', pose=spin(X, bend), color='dark bluish gray')
    right = fig.attach('3816c', to=hips.hinge[0], by=('hinge', 0), orient=ID, color='dark bluish gray')
    fig.attach('3817c', to=hips.hinge[1], by=('hinge', 0), orient=ID, color='dark bluish gray')
    torso = fig.attach('973p9w' if female else '973p18', to=hips.fixed[1], by=('fixed', 0), color=clothes)
    swings = (290, 70) if female else (210, 150)
    for stem, index, swing in [('3818', 0, swings[0]), ('3819', 1, swings[1])]:
        arm = fig.attach(stem, to=torso.hinge[index], by=('hinge', 0), yaw=swing, color=clothes)
        fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='yellow')
    head = fig.attach('3626cp8l' if female else '3626cpm2', to=torso.pin[0], by=('socket', 0), yaw=60 if female else -50, color='yellow')
    fig.attach('6093a' if female else '3901', to=head.open[0], color='reddish brown' if female else 'black')
    return fig, right.hole[2]


def filing_cabinet():
    cabinet = Assembly('Three-drawer filing cabinet')
    for level in range(3):
        front = cabinet.add('11211', pose=move(0, -24 * (level + 1), -10), color='light bluish gray')
        cabinet.add('3004', pose=move(0, -24 * (level + 1), 10), color='light bluish gray')
        drawer = cabinet.attach('3794b', to=front.open[0], by=('hole', 0), orient=FRONT, color='light bluish gray')
        cabinet.attach('15712', to=drawer.open[0], by=('hole', 0), orient=FRONT @ spin(UP, 90), color='light bluish gray')
    cabinet.add('3068b', pose=move(0, -80, 0), color='dark bluish gray')
    return cabinet


def build():
    m = Assembly('THE LOW OFFICE')
    def put(stem, x, y, z, color, orient=ID):
        return m.add(stem, pose=move(x, y, z) @ orient, color=color)

    # The tiled display floor ties together the underlying plates.
    put('92438', 0, 0, 0, 'black')
    for x in (-180, 180):
        put('3034', x, 0, 0, 'black', TURN)
    for x in (-100, 100):
        for z in (-100, 100):
            put('3832', x, 0, z, 'black')
    for x in (-140, 140):
        for z in (-80, 80):
            put('3020', x, 8, z, 'black', TURN)

    for x in (-160, 160):
        for z in (0,):
            put('3020', x, 8, z, 'black')

    occupied = {(x, 90) for x in range(-170, 171, 20)}
    occupied |= {(-170, z) for z in (-70, -50, 50, 70, 90)}
    occupied |= {(170, z) for z in range(-70, 91, 20)}
    occupied |= {(-150, -50), (-150, 50)}
    occupied |= {(x, z) for x in (-70, -50, -30, -10) for z in (50, 70)}
    occupied |= {(x, z) for x in (30, 130) for z in (-50, -30)}
    occupied |= {(-170, -10), (-170, 10), (70, 50), (90, 50)}
    floor = []
    for x in range(-180, 181, 40):
        for z in range(-100, 101, 40):
            shade = 'dark tan' if ((x + z) // 40) % 2 else 'tan'
            if abs(x) == 180 or abs(z) == 100:
                shade = 'dark bluish gray'
            cells = [(x + dx, z + dz) for dx in (-10, 10) for dz in (-10, 10)]
            active = [q for q in cells if q in occupied]
            if len(active) in (0, 4):
                floor.append(put('3022' if active else '3068b', x, -8, z, shade))
            elif len(active) == 2 and active[0][1] == active[1][1]:
                for dz in (-10, 10):
                    floor.append(put('3023' if z + dz == active[0][1] else '3069b', x, -8, z + dz, shade))
            elif len(active) == 2 and active[0][0] == active[1][0]:
                for dx in (-10, 10):
                    floor.append(put('3023' if x + dx == active[0][0] else '3069b', x + dx, -8, z, shade, TURN))
            else:
                for sx, sz in cells:
                    floor.append(put('3024' if (sx, sz) in occupied else '3070b', sx, -8, sz, shade))

    def floor_stud(x, z):
        candidates = [s for p in floor for s in p.stud]
        return min(candidates, key=lambda s: (s.at[0] - x) ** 2 + (s.at[2] - z) ** 2)

    # Three low masonry courses; a restrained sage dado and ivory plaster.
    for row, shade in enumerate(('sand green', 'tan', 'tan')):
        y = -32 - 24 * row
        for x in (-80, 80):
            if row == 1 and x == 80:
                put('3009', 60, y, 90, shade)
                clock_mount = put('11211', 140, y, 90, shade)
            else:
                put('3008', x, y, 90, shade)
        put('3008', 170, y, 0, shade, TURN)
        put('3005', 170, y, 90, shade)
        # Left wall opens into a deliberately abbreviated doorway.
        put('3004', -170, y, -60, shade, TURN)
        put('3622', -170, y, 70, shade, TURN)
    for y in (-88, -96):
        for x in (-80, 80):
            put('3460', x, y, 90, 'dark tan')
        for x in (-170, 170):
            if x == -170:
                put('3023', x, y, -60, 'dark tan', TURN)
                put('3623', x, y, 70, 'dark tan', TURN)
            else:
                put('3460', x, y, 0, 'dark tan', TURN)
            if x == 170:
                put('3024', x, y, 90, 'dark tan')
    # Door header projects down below the already low ceiling.
    put('3010', -170, -96, 0, 'dark tan', TURN)
    # Thin contrasting jamb faces communicate the doorway from the cut side.
    for z in (-50, 50):
        put('3005', -150, -32, z, 'dark tan')
        put('3005', -150, -56, z, 'dark tan')
        put('3005', -150, -80, z, 'dark tan')
        put('3024', -150, -88, z, 'dark tan')
        put('3024', -150, -96, z, 'dark tan')

    # The roof is cut back along the viewing side, leaving its depth readable.
    for x in (-80, 80):
        put('3035', x, -104, 60, 'white')
        lip = put('3460', x, -104, 10, 'white')
        if x == -80:
            lamp_roof = lip
        put('87079', x - 40, -112, 60, 'white')
        put('87079', x + 40, -112, 60, 'white')
        put('3034', x, -112, 20, 'white')
        put('2431', x - 40, -120, 10, 'dark bluish gray')
        put('2431', x + 40, -120, 10, 'dark bluish gray')
        put('2431', x - 40, -120, 30, 'white')
        put('2431', x + 40, -120, 30, 'white')
        put('4162', x, -112, 90, 'white')
    for x in (-170, 170):
        put('3460', x, -104, 0, 'white', TURN)
        put('3024', x, -104, 90, 'white')
        put('4162', x, -112, 0, 'dark bluish gray', TURN)
        put('3070b', x, -112, 90, 'dark bluish gray')

    # Two full-height drawer towers stop one plate short of the ceiling.
    cabinet = filing_cabinet()
    for x in (-60, -20):
        m.add(cabinet, pose=move(x, -8, 60))

    # Compact desk with a low knee opening and a broad wood top.
    for x in (30, 130):
        for y in (-16,):
            put('3023', x, y, -40, 'dark bluish gray', TURN)
    desk = put('3032', 80, -24, -40, 'reddish brown')
    for x in (40, 80, 120):
        for z in (-70, -50, -30, -10):
            if x == 40 and z in (-70, -50, -30):
                continue
            if x == 80 and z == -30:
                put('3069bp01', x, -32, z, 'white')
            elif x == 120 and z == -10:
                put('3023', x, -32, z, 'reddish brown')
            else:
                put('3069b', x, -32, z, 'reddish brown')
    put('3069bpcc', 40, -32, -70, 'light bluish gray')
    screen_mount = put('99207', 40, -32, -30, 'black')
    m.attach('3068bp7d', to=screen_mount.open[0], by=('hole', 0), orient=FRONT, color='black')
    # A red coffee cup beside the correspondence.
    cup_base = m.add('3024', pose=move(130, -40, -10), color='reddish brown')
    m.attach('3899', to=cup_base.stud[0], by=('tube', 0), color='red')

    # The office clock is squashed between furniture and roof.
    m.attach('4150p03', to=clock_mount.open[0], by=('hole', 0), orient=FRONT, color='white')

    # A short pendant: a connector plate, a shallow shade, a glowing bulb.
    inv = ID
    stem = m.attach('6141', to=lamp_roof.hole.near((-110, -96, 10)), by=('stud', 0), orient=inv, color='black')
    shade = m.attach('4740', to=stem.tube[0], by=('open', 0), orient=inv, color='dark green')
    m.attach('6141', to=shade.tube[0], by=('stud', 0), orient=inv, color='trans yellow')

    visitor, foot = employee(False, 75)
    m.attach(visitor, to=floor_stud(-170, -10), by=foot, orient=TURN)
    clerk, foot = employee(True, 65)
    m.attach(clerk, to=floor_stud(70, 50), by=foot, orient=ID)
    return m


if __name__ == '__main__':
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=25, el=10)
    view(model, 'overview.png', az=25, el=28)
