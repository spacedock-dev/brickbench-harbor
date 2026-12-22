"""Snowbound suburban Christmas illumination display, built with native LEGO parts."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def light_unit():
    a = Assembly('white_christmas_lamp')
    foot = a.add('6141', color='dark green')
    a.attach('98138', to=foot.stud[0], by=('tube', 0), color='white')
    return a, foot.tube[0]


def winter_person(label, coat, trousers, hat, hat_color, child=False, father=False):
    a = Assembly(label)
    if child:
        hips = a.add('41879b', color=trousers)
        sole = hips.hole[0]
    else:
        hips = a.add('3815b', color=trousers)
        right = a.attach('3816c', to=hips.hinge[0], by=('hinge', 0), color=trousers)
        a.attach('3817c', to=hips.hinge[1], by=('hinge', 0), color=trousers)
        sole = right.hole[2]
    torso = a.attach('973p13' if father else '973pys', to=hips.fixed[0] if child else hips.fixed[1], by=('fixed', 0), color=coat)
    hands = []
    swings = (245, 115) if father else (195, 165)
    for arm, idx, angle in [('3818', 0, swings[0]), ('3819', 1, swings[1])]:
        limb = a.attach(arm, to=torso.hinge[idx], by=('hinge', 0), yaw=angle, color=coat)
        hands.append(a.attach('3820', to=limb.hinge[1], by=('hinge', 0), color='yellow'))
    head = a.attach('3626bp01', to=torso.pin[0], by=('socket', 0), color='yellow')
    a.attach(hat, to=head.open[0], by=('tube', 0), color=hat_color)
    if father:
        for i, hand in enumerate(hands):
            wire = a.attach('61975', to=hand.clip[0], by=('bar', 1), yaw=0 if i == 0 else 180, color='black')
            a.attach('85861', to=wire.post[0], by=('open', 0), color='dark bluish gray')
    return a, sole


class Grid:
    """Keep the real receiving stud for every upright grid position."""
    def __init__(self, model):
        self.model = model
        self.studs = {}
        self.local = {}

    @staticmethod
    def key(v):
        return tuple(round(t, 6) for t in v)

    def record(self, occ):
        for typ in ('stud', 'open'):
            for c in occ.connectors(typ):
                if self.key(c.axis) == (0.0, 1.0, 0.0):
                    self.studs[self.key(c.at)] = c
        return occ

    def put(self, stem, x, top, z, color, rot=ID, ground=False):
        pose = move(x * 20, top, z * 20) @ rot
        cs = self.local.setdefault(stem, connectors(stem))
        for c in cs:
            if c.kind == 'hole' and self.key(pose.dir(c.axis)) == (0.0, 1.0, 0.0):
                target = self.studs.get(self.key(pose(c.at)))
                if target is not None:
                    occ = self.model.attach(stem, to=target, by=(c.type, c.index), orient=rot, color=color)
                    assert all(abs(v-w) < 1e-6 for v,w in zip(occ.pose.t, pose.t))
                    return self.record(occ)
        if not ground:
            raise RuntimeError(f'No support for {stem} at {x}, {top}, {z}')
        return self.record(self.model.add(stem, pose=pose, color=color))

    def top(self, x, y, z):
        return self.studs[self.key((20*x, y, 20*z))]


def build():
    model = Assembly('A Very Bright Christmas')
    g = Grid(model)
    lamp, lamp_foot = light_unit()
    def glow(target):
        return model.attach(lamp, to=target, by=lamp_foot)

    # Six snow-covered display panels. The house, porch and snow plates knit them together.
    for z in (-8, 8):
        for x, stem, rotation in [(-12, '91405', ID), (4, '91405', ID), (16, '92438', spin(UP, 90))]:
            g.put(stem, x, 0, z, 'dark blue', rotation, ground=True)
            g.put(stem, x, -8, z, 'white', rotation)
    ground = -8

    # Wall courses: each front lamp is seated on a side-facing stud.
    xs = [i + .5 for i in range(-12, 12)]
    lower_windows = (-7, 7)
    upper_windows = (-7, 0, 7)
    for row in range(14):
        top = ground - 24*(row+1)
        window_centers = lower_windows if 2 <= row <= 4 else upper_windows if 9 <= row <= 11 else ()
        for x in xs:
            in_window = any(abs(x-c) < 2 for c in window_centers)
            in_door = 1 <= row <= 6 and abs(x) < 2
            if in_window or in_door:
                continue
            col = 'light bluish gray' if row == 0 else 'white' if row == 7 else 'tan'
            b = g.put('3005' if row == 0 or (row in (7,8) and abs(x)<4) else '87087', x, top, -2.5, col)
            if row != 0 and not (row in (7,8) and abs(x) < 4):
                glow(b.open[0])
        # Matching rear windows and lighting make this a complete display from every side.
        for x in xs:
            if row in (2,3,4,9,10,11) and any(abs(x-c)<2 for c in (-7,7)):
                continue
            b = g.put('3005' if row == 0 else '87087', x, top, 10.5,
                      'light bluish gray' if row == 0 else 'white' if row == 7 else 'tan', spin(UP,180))
            if row != 0:
                glow(b.open[0])
        # Side windows are aligned with the front windows on both stories.
        for side in (-11.5, 11.5):
            angle = -90 if side < 0 else 90
            for z in [i+.5 for i in range(-2, 10)]:
                if row in (2,3,4,9,10,11) and 3 <= z <= 6.5:
                    continue
                b = g.put('87087', side, top, z, 'white' if row == 7 else 'tan', spin(UP, angle))
                if row != 0:
                    glow(b.open[0])
        # Windows are added at their first occupied course, bridging their openings.
        if row in (2, 9):
            for cx in (lower_windows if row == 2 else upper_windows):
                win = g.put('3853', cx, top-48, -2.5, 'white')
                model.attach('3855b', to=win.hinge[6], by=('hinge',0), color='trans yellow', orient=ID)
            for side in (-11.5, 11.5):
                rot = spin(UP, -90 if side < 0 else 90)
                win = g.put('3853', side, top-48, 5, 'white', rot)
                model.attach('3855b', to=win.hinge[6], by=('hinge',0), orient=rot, color='trans yellow')
        if row in (2,9):
            for cx in (-7,7):
                rot = spin(UP,180)
                win = g.put('3853', cx, top-48, 10.5, 'white', rot)
                model.attach('3855b', to=win.hinge[6], by=('hinge',0), orient=rot, color='trans yellow')
        if row == 1:
            door = g.put('60596', 0, ground-168, -2.5, 'white')
            slab = model.attach('60616a', to=door.hinge[0], by=('hinge',0), orient=ID, color='dark red')
            model.attach('6141', to=slab.open[0], by=('tube',0), color='pearl gold')

    # Central stoop, snowy doorstep, and canopy with spiralling lights on each column.
    for z in (-3.5, -4.5, -5.5, -6.5, -7.5):
        g.put('3460', 0, -16, z, 'light bluish gray')
    for z in (-3.5, -4.5, -5.5, -6.5):
        g.put('3460', 0, -24, z, 'light bluish gray')
    for z in (-3.5, -4.5, -5.5, -6.5):
        g.put('3460', 0, -32, z, 'white')
    for side in (-3.5, 3.5):
        for r in range(6):
            b = g.put('4733', side, -56-24*r, -6.5, 'white')
            # Successive rows turn the cord around the four faces.
            for idx in (1+(r % 4), 1+((r+1) % 4)):
                glow(b.open[idx])
    g.put('3035', 0, -184, -5, 'dark blue')
    g.put('3035', 0, -192, -6, 'dark blue')
    g.put('3460', 0, -192, -3.5, 'dark blue')
    for z in (-3.5,-4.5,-5.5,-6.5,-7.5):
        for x in [i+.5 for i in range(-4,4)]:
            glow(g.top(x,-192,z))

    # Deep eaves and a terraced pitched roof, saturated with white bulbs.
    # The alternating seams and two-plate risers lock the roof into one connected shell.
    plate_ids = {2:'3022', 4:'3020', 6:'3795', 8:'3034'}
    def roof_layer(top, zlo, zhi, offset=False):
        lengths = [2,8,8,8] if offset else [8,8,8,2]
        for z in [zlo+.5+i for i in range(0,round(zhi-zlo)+1,2)]:
            cursor = -13
            for n in lengths:
                g.put(plate_ids[n], cursor+n/2, top, z, 'dark blue', ground=True)
                cursor += n
    roof_top = ground-336-8
    roof_layer(roof_top, -3.5, 11.5)
    for tier in range(8):
        lo, hi = -3.5+tier, 11.5-tier
        top = roof_top-16*tier
        if tier:
            roof_layer(top+8, lo, hi, True)
            roof_layer(top, lo, hi)
        for z in sorted(set((lo,hi))):
            for i in range(26):
                
                if not (tier == 7 and -12.5+i in (7.5,8.5)):
                    glow(g.top(-12.5+i, top, z))
    # A masonry chimney rises above the light field.
    for r in range(3):
        for z in (3.5,4.5):
            g.put('98283', 8, roof_top-16*7-24*(r+1), z, 'dark red')
    cap = g.put('3020', 8, roof_top-16*7-72-8, 4, 'white')
    for x in (7.5,8.5):
        g.put('3062b', x, roof_top-16*7-72-32, 4.5, 'black')

    # Low evergreen hedges. Irregular curved snow caps soften their outlines.
    for side in (-1,1):
        for n in range(4):
            x = side*(6+n*2)
            b = g.put('3003', x, ground-24, -6, 'dark green')
            g.put('3003', x, ground-48, -6, 'green')
            g.put('15068', x, ground-48, -6, 'white')
    # Wind-blown drifts on the lawn, retaining small glimpses of green turf.
    for x,z in [(-16,-10),(15,-10),(-15,8),(12,13),(-8,-12),(9,-13),(-17,1),(17,2),(-13,-14),(13,-14)]:
        p = g.put('3020', x, ground-8, z, 'white')
        for dx in (-1,1):
            g.put('15068', x+dx, ground-8, z, 'white')
    for x,z in [(-11,-11),(12,-11),(-16,5),(16,6)]:
        p = g.put('3022', x, ground-8, z, 'dark green')
        g.put('98138', x-.5, ground-16, z-.5, 'white')
        g.put('98138', x+.5, ground-16, z+.5, 'white')

    # Slate path through the snowy front yard.
    for z in (-8.5,-9.5,-10.5,-11.5,-12.5,-13.5):
        g.put('2431', 0, ground-8, z, 'dark bluish gray')

    # Father faces the viewer with a plug and coiled black cord in each hand.
    dad, dad_sole = winter_person('Dad_with_the_two_cord_ends', 'dark green', 'dark bluish gray', '3901', 'reddish brown', father=True)
    model.attach(dad, to=g.top(-3.5, ground, -11.5), by=dad_sole, orient=ID)
    # Family gathers to his right and turns toward the blazing facade.
    for label,x,z,coat,pants,hat,hcol,child in [
        ('Mother', 5.5,-11.5,'dark red','dark blue','12890','dark brown',False),
        ('Daughter', 8.5,-11.5,'medium azure','dark blue','10164','white',True),
        ('Son', 6.5,-14.5,'orange','dark bluish gray','90541','dark blue',True),
    ]:
        fig, sole = winter_person(label,coat,pants,hat,hcol,child)
        model.attach(fig, to=g.top(x,ground,z), by=sole, orient=spin(UP,180))
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model, destination / 'preview.png', az=25, el=23, width=1600, height=1200)
    view(model, destination / 'rear.png', az=205, el=25, width=1400, height=1100)
