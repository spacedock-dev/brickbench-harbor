"""Canopy Cottage: an elevated woodland cabin with a wraparound deck."""
from pathlib import Path

from brickagent import Assembly, ID, UP, Pose, move, spin, connectors, check, view


class Builder:
    """Seat parts at authored grid positions through an existing stud whenever possible."""
    def __init__(self, model):
        self.model = model
        self.studs = {}

    @staticmethod
    def key(point, axis):
        return tuple(round(v, 5) for v in (*point, *axis))

    def register(self, occ):
        for kind in ('stud', 'open'):
            for c in getattr(occ, kind):
                self.studs[self.key(c.at, c.axis)] = c
        return occ

    def put(self, stem, col, x=0, y=0, z=0, rot=ID):
        pose = move(x, y, z) @ rot
        for kind in ('hole', 'tube'):
            for c in connectors(stem, kind):
                target = self.studs.get(self.key(pose(c.at), pose.dir(c.axis)))
                if target is not None:
                    occ = self.model.attach(stem, to=target, by=c, orient=rot, color=col)
                    if max(abs(a-b) for a,b in zip(occ.pose.t, pose.t)) > .001:
                        raise ValueError('Unexpected connector seat')
                    return self.register(occ)
        return self.register(self.model.add(stem, pose=pose, color=col))


def ladder():
    unit = Assembly('open_rung_ladder')
    b = Builder(unit)
    rails = [b.put('3460', 'medium azure', z=z) for z in (-30, 30)]
    unit.validation_contacts = []
    for x in (-70, -50, -10, 10, 50, 70):
        rung = b.put('3710', 'blue' if abs(x) != 70 else 'orange', x=x, y=-8, rot=spin(UP, 90))
        unit.validation_contacts.append((rung.hole[-1], rails[1].stud.near((x, 0, 30))))
    return unit, rails[0].hole[0], rails[1].hole[0]


def roof_bird():
    unit = Assembly('white_woodland_bird')
    b = Builder(unit)
    body = b.put('6215', 'white')
    head = b.put('47905', 'black', x=10, y=-24, z=-10)
    b.put('3069b', 'white', x=0, y=-32, z=-10)
    b.put('54200', 'red', x=-10, y=0, z=-10, rot=spin(UP, -90))
    for c in head.open:
        unit.attach('98138p07', to=c, by=('tube', 0), color='white')
    return unit, body.hole[0]


def build():
    model = Assembly('Canopy Cottage')
    b = Builder(model)
    b.put('91405', 'bright green')

    # A broad, rooted foot narrows to a continuous two-stud trunk.
    for z in (-20, 20):
        b.put('3002', 'reddish brown', x=10, y=-24, z=z)
        b.put('3002', 'reddish brown', x=10, y=-48, z=z)
    for level in range(3, 5):
        b.put('3003', 'medium nougat', y=-24*level)
    for z in (-30, 30):
        b.put('3010', 'reddish brown', y=-72, z=z)
        b.put('3010', 'reddish brown', y=-96, z=z)
    for x, rot in ((-10, spin(UP, -90)), (10, spin(UP, 90))):
        b.put('3660b', 'reddish brown', x=x, y=-120, rot=rot)

    for x in (-10, 30):
        b.put('3040b', 'reddish brown', x=x, y=-24, z=-50)

    # Cross-shaped deck: generous side balconies and timber front/rear terraces.
    b.put('3029', 'dark bluish gray', y=-128)
    for z in (-60, 60):
        b.put('3795', 'reddish brown', x=-20, y=-128, z=z)
        b.put('3022', 'tan', x=60, y=-128, z=z)
    for x in (-70,70):
        for z in (-40,40):
            b.put('3023b', 'dark azure', x=x, y=-136, z=z, rot=spin(UP,90))
    for x in (-110, 110):
        b.put('15332', 'white', x=x, y=-176, rot=spin(UP, 90))
        b.put('2431', 'light bluish gray', x=x, y=-184, rot=spin(UP, 90))
    for x in (-40, 40):
        b.put('15207', 'reddish brown', x=x, y=-152, z=70)
    for x in (-60, 60):
        b.put('3004', 'tan', x=x, y=-152, z=-70)
        b.put('3069b', 'white', x=x, y=-160, z=-70)

    # Front entrance flanked by white windows; rounded latticed side windows.
    for x in (-40, 40):
        b.put('3004', 'bright light yellow', x=x, y=-152, z=-30)
        b.put('60592', 'white', x=x, y=-200, z=-30)
    side_windows = {}
    for x in (-50, 50):
        b.put('3023b', 'orange', x=x, y=-136, rot=spin(UP,90))
        frame = b.put('30044', 'reddish brown', x=x, y=-200, rot=spin(UP,90))
        side_windows[x] = frame
        model.attach('30046', to=frame.hinge[0], by=('hinge',0), orient=spin(UP,90), color='black')
    # Rear timber wall, with crossed seams between courses.
    for y in (-152, -176):
        for x in (-30, 30):
            b.put('3622', 'tan', x=x, y=y, z=30)
    for x in (-40, 0, 40):
        b.put('3004', 'bright light yellow', x=x, y=-200, z=30)
    # Roof support rim; the entrance remains open beneath its lintel.
    for z in (-30, 30):
        b.put('3710', 'tan', x=-20, y=-208, z=z)
        b.put('3023b', 'tan', x=40, y=-208, z=z)
    for x in (-50, 50):
        header = model.attach('3023b', to=side_windows[x].open[0], by=('post',0), orient=spin(UP,90), color='tan')
        b.register(header)

    # The trunk rises inside the cabin and through a deliberate 2x2 roof aperture.
    for y in (-152, -176, -200):
        b.put('3003', 'medium nougat', y=y)
    b.put('3003', 'dark tan', y=-224)
    for y in (-248,-272,-296,-320):
        for z in (-10, 10):
            b.put('30136', 'dark orange', y=y, z=z)

    # Two overlapping courses form each pitch. Narrow slopes frame the trunk hole.
    for z, rot in ((-30, ID), (30, spin(UP, 180))):
        for x in (-40, 40):
            b.put('3037', 'magenta', x=x, y=-232, z=z, rot=rot)
    for z, rot in ((-10, ID), (10, spin(UP, 180))):
        for x in (-60, 60):
            b.put('3039', 'magenta', x=x, y=-256, z=z, rot=rot)
        for x in (-30, 30):
            b.put('3040b', 'magenta', x=x, y=-256, z=z, rot=rot)
    for x in (-50, 50):
        b.put('3021', 'green', x=x, y=-264)

    # Ladder is held at both top rails, with its feet at the baseplate level.
    for x in (-30, 30):
        b.put('6141', 'dark purple', x=x, y=-136, z=-70)
    for x in (-30, 30):
        b.put('6141', 'red', x=x, y=-144, z=-70)
    holders = [b.put('4070', 'green', x=x, y=-168, z=-70) for x in (-30, 30)]
    spacers = [model.attach('6141', to=h.open[0], by=('tube',0), color='dark bluish gray') for h in holders]
    b.put('2431', 'green', y=-8, z=-90)
    unit, rail_a, rail_b = ladder()
    upright = Pose((0,0,1, 1,0,0, 0,1,0))
    ladder_occ = model.attach(unit, to=spacers[0].stud[0], by=rail_a, orient=upright)
    model.validation_contacts = [(ladder_occ.connector(rail_b), spacers[1].stud[0])]
    model.validation_contacts.extend(
        (ladder_occ.connector(a), ladder_occ.connector(c))
        for a, c in unit.validation_contacts
    )

    for x, rot in ((-10,spin(UP,-90)), (10,spin(UP,90))):
        b.put('3660b', 'reddish brown', x=x, y=-344, rot=rot)
    # Three branching leaf masses turn about single round supports. Their
    # staggered outlines give the crown an organic silhouette from every side.
    b.put('3031', 'bright green', y=-352)
    b.put('3003', 'green', y=-376)
    b.put('3003', 'green', y=-400)
    for z,rot in ((-10,ID),(10,spin(UP,180))):
        b.put('85984','green',y=-400,z=z,rot=rot)
    for label, x, z, turn, index, leaf_color in (
        ('west_leaves', -30,-30, 20, 6, 'green'),
        ('east_leaves', 30,-30,25, 1, 'lime'),
        ('rear_leaves', 10,30, 90, 0, 'lime'),
    ):
        branch = b.put('6141','reddish brown',x=x,y=-360,z=z)
        foliage = Assembly(label)
        f = Builder(foliage)
        base = f.put('3001','dark green')
        for cx,rot in ((-10,spin(UP,-90)),(10,spin(UP,90))):
            f.put('3039',leaf_color,x=cx,y=-24,rot=rot)
        f.put('4727','bright green',x=10,y=-48,z=-10)
        model.attach(foliage,to=branch.stud[0],by=base.hole[index],orient=spin(UP,turn))

    # The roof bird is perched on the near side, clear of the living trunk.
    bird, foot = roof_bird()
    roof_stud = b.studs[b.key((-70,-264,-10), (0,1,0))]
    model.attach(bird, to=roof_stud, by=foot, orient=ID)

    # Woodland path, small pond, roots, rocks and flower patches.
    for x,z in ((-40,-140), (0,-140)):
        b.put('3068b', 'dark tan', x=x, y=-8, z=z)
    b.put('3020', 'medium azure', x=100, y=-8, z=100)
    # Round stems with small flower heads.
    for i,(x,z,col) in enumerate(((-110,-110,'bright light orange'), (110,-110,'dark pink'), (-110,90,'dark pink'))):
        b.put('3062b', 'reddish brown' if i<2 else 'dark orange', x=x, y=-24, z=z)
        b.put('33291', col, x=x, y=-32, z=z)
    for x,z in ((120,20),(-120,20)):
        b.put('14769', 'dark bluish gray', x=x, y=-8, z=z)
    return model


if __name__ == '__main__':
    model = build()
    check(model, contacts=model.validation_contacts)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=325, el=23)
    view(model, output / 'back.png', az=145, el=24)
