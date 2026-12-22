"""Rainbow Reef: a 267-piece LEGO display, built with real LDraw parts.

Run this file to validate, export model.mpd, and render preview.png.
The imported build() function returns the complete connected scene.
"""

from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure
B = 'blue'
W = 'light aqua'


def dolphin():
    """Sculpt the animal in a frame with its nose along negative X."""
    d = Assembly('Dolphin')
    keel = d.add('3020', pose=spin(UP, 90), color=B)
    front = d.attach('22885', to=keel.stud.near((-10, 0, -30)), by=('hole', 0), orient=ID, color=B)
    back = d.attach('22885', to=keel.stud.near((10, 0, 30)), by=('hole', 0), orient=spin(UP, 180), color=B)
    head = d.attach('22885', to=keel.stud.near((-10, 0, 10)), by=('hole', 0), orient=spin(UP, -90), color=B)
    rear = d.attach('22885', to=keel.stud.near((10, 0, -10)), by=('hole', 0), orient=spin(UP, 90), color=B)
    capbase = d.attach('3020', to=front.stud[0], by=('hole', 1), orient=spin(UP, 90), color=B)
    d.attach('78522', to=capbase.stud[1], by=('hole', 1), orient=spin(UP, 90), color=B)
    for z in [-20, 20]:
        for side in [-1, 1]:
            belly = d.attach(
                '32803',
                to=keel.hole.near((side * 10, 8, z + 10)),
                by=('open', 1 if side == -1 else 0),
                orient=spin(UP, -side * 90),
                color=W,
            )
            d.attach('3069b', to=belly.open[2], by=('hole', 0), orient=spin(UP, -side * 90), color=W)
    cone = d.attach('3942c', to=head.open[0], by=('hole', 3), orient=spin((0, 0, 1), -90), color=B)
    snout = d.attach('3062b', to=cone.open[0], by=('tube', 0), orient=spin((0, 0, 1), -90), color=B)
    d.attach('98138', to=snout.open[0], by=('tube', 0), color=B)
    d.attach('98138p07', to=front.open[0], by=('tube', 0), color='white')
    d.attach('98138p07', to=back.open[1], by=('tube', 0), color='white')
    d.attach('11477', to=front.open[1], by=('hole', 1), orient=spin((1, 0, 0), 90), color=B)
    tailcone = d.attach('3942c', to=rear.open[0], by=('hole', 0), orient=spin((0, 0, 1), 90), color=B)
    joint = d.attach(
        '3614a',
        to=tailcone.open[0],
        by=('tube', 0),
        orient=spin((1, 0, 0), 90) @ spin((0, 0, 1), 90),
        color=B,
    )
    tail = Assembly('Curving tail')
    socket = tail.add('14418', color=B)
    stem = tail.attach('3023', to=socket.open[0], by=('hole', 0), orient=ID, color=B)
    extension = tail.attach('3023', to=stem.stud[0], by=('hole', 1), orient=spin(UP, 90), color=B)
    fluke_joint = tail.attach('14417', to=extension.stud[0], by=('hole', 0), orient=ID, color=B)
    tail.attach('3070b', to=stem.stud[1], by=('hole', 0), orient=ID, color=B)
    tail.attach('3070b', to=extension.stud[1], by=('hole', 0), orient=ID, color=B)
    tail.attach('15068', to=fluke_joint.open[0], by=('hole', 2), orient=ID, color=B)
    flukes = Assembly('Two horizontal tail flukes')
    fluke_socket = flukes.add('14704', color=B)
    cross = flukes.attach('3710', to=fluke_socket.open[0], by=('hole', 1), orient=ID, color=B)
    left = flukes.attach('24299', to=cross.stud[0], by=('hole', 0), orient=ID, color=B)
    right = flukes.attach('24307', to=cross.stud[3], by=('hole', 0), orient=ID, color=B)
    flukes.attach('35787', to=left.stud[0], by=('hole', 0), orient=ID, color=B)
    flukes.attach('35787', to=right.stud[0], by=('hole', 0), orient=spin(UP, 90), color=B)
    tail.attach(
        flukes,
        to=fluke_joint.ball[0],
        by=fluke_socket.ball[0],
        orient=spin((1, 0, 0), -90) @ spin((0, 0, 1), 90) @ spin(UP, -90),
    )
    d.attach(tail, to=joint.ball[0], by=socket.ball[0], orient=spin((0, 0, 1), -115) @ spin((1, 0, 0), 90))
    bracket = d.attach('99207', to=back.open[0], by=('hole', 0), orient=spin((1, 0, 0), -90), color=B)
    d.attach('44661', to=bracket.open[0], by=('hole', 0), orient=spin(UP, -90), color=B)
    fpad = d.attach('3023', to=front.open[2], by=('hole', 0), orient=spin((1, 0, 0), 90), color=B)
    fb = d.attach('14417', to=fpad.stud[0], by=('hole', 0), orient=spin((1, 0, 0), 90), color=B)
    flipper = Assembly('Pectoral flipper')
    fs = flipper.add('14704', color=B)
    wing = flipper.attach('24299', to=fs.open[0], by=('hole', 0), orient=ID, color=B)
    flipper.attach('35787', to=wing.stud[0], by=('hole', 0), orient=ID, color=B)
    d.attach('3069b', to=fb.open[0], by=('hole', 0), orient=spin((1, 0, 0), 90), color=B)
    d.attach(flipper, to=fb.ball[0], by=fs.ball[0], orient=spin((0, 0, 1), 150) @ spin((1, 0, 0), 90))
    mountpad = d.attach('3023', to=back.open[3], by=('hole', 1), orient=spin((1, 0, 0), -90), color=B)
    mountpad2 = d.attach('3023', to=mountpad.stud[0], by=('hole', 0), orient=spin((1, 0, 0), -90), color=B)
    mount = d.attach('14704', to=mountpad2.stud[1], by=('hole', 1), orient=spin((1, 0, 0), -90), color=B)
    return (d, mount.ball[0])


def cloud(mount_index=1):
    """Four rounded puffs on a hidden rear rail."""
    c = Assembly('Soft white cloud')
    rail = c.add('78329', color='white')
    for i in [0, 2, 4]:
        puff = c.attach(
            '30367b',
            to=c.attach('6141', to=rail.stud[i], by=('tube', 0), orient=ID, color='white').stud[0],
            by=('tube', 0),
            orient=ID,
            color='white',
        )
        c.attach('6908', to=puff.open[0], by=('hole', 0), color='white')
    strap = c.attach('3623', to=rail.hole[2], by=('stud', 0), orient=spin(UP, 90), color='white')
    upper = c.attach(
        '30367b',
        to=c.attach('6141', to=strap.stud[-1], by=('tube', 0), orient=ID, color='white').stud[0],
        by=('tube', 0),
        orient=ID,
        color='white',
    )
    c.attach('6908', to=upper.open[0], by=('hole', 0), color='white')
    return (c, rail.hole[mount_index])


def wave():
    """A low crest with a long rising curve and a short rounded return."""
    w = Assembly('Gentle wave')
    foot = w.add('3795', color='dark turquoise')
    w.attach(
        '93606',
        to=foot.stud.near((10, 0, -10)),
        by=('hole', 4),
        orient=spin(UP, 90),
        color='medium azure',
    )
    riser = w.attach('3022', to=foot.stud.near((30, 0, -10)), by=('hole', 0), orient=ID, color='medium azure')
    w.attach('15068', to=riser.stud[1], by=('hole', 2), orient=spin(UP, -90), color='medium azure')
    return (w, foot.hole[0])


def build():
    """Return the full display, including water, rainbow, clouds, and spray."""
    m = Assembly('Rainbow Reef — Leaping Dolphin')
    sea = []
    for x in [-160, 0, 160]:
        rim = m.add('92438', pose=move(x, 8, 60) @ spin(UP, 90), color='dark blue')
        sea.append(m.attach(
            '92438',
            to=rim.stud[0],
            by=('hole', 0),
            orient=spin(UP, 90),
            color='dark turquoise',
        ))
    occupied = set()

    def stud(x, z):
        surface = min(sea, key=lambda p: abs(p.pose.matrix[0][3] - x))
        return surface.stud.near((x, 0, z))

    def mark(x0, x1, z0, z1):
        for x in range(-230, 231, 20):
            for z in range(-90, 211, 20):
                if x0 < x < x1 and z0 < z < z1:
                    occupied.add((x, z))
    # Ripple plates bridge the seams between the three sea sections.
    ripples = []
    for x in [-80, 80]:
        ripples.append(m.attach(
            '3034',
            to=stud(x - 70, -70),
            by=('hole', 0),
            orient=ID,
            color='dark turquoise',
        ))
        mark(x - 80, x + 80, -80, -40)
    # The clear column holds the dolphin by a ball joint at its leap angle.
    pillar = m.attach('2454b', to=stud(10, 50), by=('hole', 0), orient=ID, color='trans clear')
    top = m.attach('3004', to=pillar.open[0], by=('hole', 0), orient=ID, color='trans clear')
    ball = m.attach('22890', to=top.stud[0], by=('hole', 0), orient=spin(UP, -90), color='trans clear')
    mark(0, 40, 40, 60)
    animal, mount = dolphin()
    m.attach(animal, to=ball.ball[0], by=mount, orient=spin((0, 0, 1), 25))
    # Bows step upward and backward to reveal all seven color bands.
    bands = ['purple', 'dark blue', 'blue', 'green', 'yellow', 'orange', 'red']
    cloud_mounts = []
    for i, c in enumerate(bands):
        z = 50 + 20 * i
        h = 72 + 8 * i
        supports = []
        for x in [-110, 110]:
            receive = stud(x, z)
            remaining = h - 24
            for _ in range(remaining // 24):
                p = m.attach('3062b', to=receive, by=('tube', 0), orient=ID, color='trans clear')
                receive = p.open[0]
            for _ in range(remaining % 24 // 8):
                p = m.attach('85861', to=receive, by=('tube', 0), orient=ID, color='trans clear')
                receive = p.open[0]
            cap = m.attach(
                '87087' if i == 0 else '3005',
                to=receive,
                by=('hole', 0),
                orient=ID,
                color='white',
            )
            supports.append(cap)
            if i == 0:
                cloud_mounts.append(cap.open[0])
            mark(x - 10, x + 10, z - 10, z + 10)
        bow = m.attach('6184', to=supports[0].stud[0], by=('hole', 2), orient=ID, color=c)
    for i, target in enumerate(cloud_mounts):
        unit, mate = cloud(1 if i == 0 else 3)
        spacer = m.attach('6141', to=target, by=('tube', 0), color='white')
        m.attach(unit, to=spacer.stud[0], by=mate, orient=spin((1, 0, 0), 90))
    for x, z in [(0, 100), (-140, 0), (180, 20), (0, 160), (-180, 160), (180, 160)]:
        unit, mate = wave()
        m.attach(unit, to=stud(x - 50, z - 10), by=mate, orient=ID)
        mark(x - 60, x + 60, z - 20, z + 20)

    def top_stud(x, z):
        for ripple in ripples:
            bounds = measure(ripple)
            if bounds[0][0] < x < bounds[1][0] and bounds[0][2] < z < bounds[1][2]:
                return ripple.stud.near((x, -8, z))
        return stud(x, z)
    foam = m.attach('4032a', to=top_stud(90, -50), by=('hole', 0), orient=ID, color='white')
    for i in range(4):
        m.attach('98138', to=foam.stud[i], by=('tube', 0), color='white')
    jet = m.attach('85861', to=top_stud(170, -50), by=('tube', 0), orient=ID, color='white')
    mark(160, 180, -60, -40)
    m.attach('99249', to=jet.open[0], by=('post', 0), orient=ID, color='white')
    for x, z in [(70, -50), (110, -70), (150, -50), (150, -10), (70, -10)]:
        receive = stud(x, z)
        for ripple in ripples:
            bounds = measure(ripple)
            if bounds[0][0] < x < bounds[1][0] and bounds[0][2] < z < bounds[1][2]:
                receive = ripple.stud.near((x, -8, z))
        p = m.attach('98138', to=receive, by=('tube', 0), color='white')
        mark(x - 10, x + 10, z - 10, z + 10)
    # Fill the remaining water surface without covering structural studs.
    tiles = [('87079', 4, 2), ('3068b', 2, 2), ('3069b', 2, 1), ('3070b', 1, 1)]
    for z in range(-90, 211, 20):
        for x in range(-230, 231, 20):
            if (x, z) in occupied:
                continue
            for stem, nx, nz in tiles:
                cells = [(x + 20 * dx, z + 20 * dz) for dx in range(nx) for dz in range(nz)]
                if all((a <= 230 and b <= 210 and ((a, b) not in occupied) for a, b in cells)):
                    c = 'dark turquoise'
                    if z in [-90, -10, 130] and x // 20 % 5 == 0:
                        c = 'medium azure'
                    m.attach(stem, to=stud(x, z), by=('hole', 0), orient=ID, color=c)
                    occupied.update(cells)
                    break
    return m
if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=15, el=20)
