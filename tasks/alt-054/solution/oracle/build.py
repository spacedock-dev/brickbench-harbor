"""Greenway Fuel: a compact service station built from the supplied inventory."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


class Builder:
    """Seat grid parts using their actual underside connectors."""
    def __init__(self, model):
        self.model = model
        self.studs = {}

    def remember(self, part):
        for typ in ('stud', 'open'):
            for c in part.connectors(typ):
                self.studs[tuple(round(v, 5) for v in c.at)] = c
        return part

    def put(self, stem, color, x, y, z, turn=0):
        orient = spin(UP, turn)
        pose = move(x * 20, y, z * 20) @ orient
        for hole in (*connectors(stem, 'hole'), *connectors(stem, 'tube')):
            target = self.studs.get(tuple(round(v, 5) for v in pose(hole.at)))
            if target is not None:
                return self.remember(self.model.attach(stem, to=target, by=hole, orient=orient, color=color))
        return self.remember(self.model.add(stem, pose=pose, color=color))


def car():
    a = Assembly('Blue hatchback')
    b = Builder(a)
    # Four-stud-wide body; the transverse wheel plates carry real wheel joints.
    axles = [b.put('2926', 'black', 0, 0, z) for z in (-2.5, 2.5)]
    for axle in axles:
        for end in range(2):
            rim = a.attach('6014b', to=axle.hinge[end], by=('hinge', 0), color='yellow')
            a.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')
    # Longitudinal plates bridge both axles.
    for x in (-1, 1):
        b.put('3795', 'reddish brown', x, -8, 0, 90)
    # Low blue nose and tail, with smooth curved shoulders.
    for x in (-1, 1):
        b.put('3001', 'blue', x, -32, 0, 90)
    front = b.put('30414', 'blue', 0, -32, -2.5)
    rear = b.put('30414', 'blue', 0, -32, 2.5, 180)
    # Headlamps on the front and red rear lamps, all seated on side studs.
    for i in (0, 3):
        a.attach('6141', to=front.open[i], by=('tube', 0), color='trans orange')
        a.attach('6141', to=rear.open[i], by=('tube', 0), color='red')
    a.attach('3069b', to=front.open[1], by=('hole', 0), color='white')
    # A pair of clear slopes forms the wide windshield.
    for x in (-1, 1):
        b.put('3039', 'trans clear', x, -56, -.5)
        b.put('3004', 'dark blue', x, -56, 1.5)
    # Side pillars and a flat roof leave open side windows.
    for x in (-1.5, 1.5):
        b.put('3005', 'light bluish gray', x, -56, .5)
    b.put('3031', 'blue', 0, -64, 1)
    for x in (-1, 1):
        b.put('3039', 'blue', x, -56, 2.5, 180)
    return a


def pump():
    a = Assembly('Fuel dispenser')
    b = Builder(a)
    base = b.put('3003', 'red', 0, 0, 0)
    b.put('2877', 'white', 0, -24, -.5)
    # Rear half contains a side mounting point for the black nozzle.
    b.put('3005', 'white', -.5, -24, .5)
    holder = b.put('4070', 'green', .5, -24, .5, 90)
    spacer = a.attach('6141', to=holder.open[0], by=('tube', 0), color='dark bluish gray')
    a.attach('3040b', to=spacer.stud[0], by=('hole', 1), color='black')
    face = b.put('44728', 'white', 0, -32, -.5)
    a.attach('3069b', to=face.open[0], by=('hole', 0), color='white')
    # A dark angled control panel sits below the white meter display.
    a.attach('85984', to=face.open[2], by=('hole', 0), color='black')
    b.put('3023b', 'tan', 0, -32, .5)
    b.put('30165', 'red', 0, -56, 0)
    return a, base.hole[0]


def build():
    scene = Assembly('Greenway Fuel Station')
    b = Builder(scene)
    b.put('91405', 'bright green', 0, 0, 0)
    # Gray apron and continuous wheel tracks flank the tiled center lane.
    b.put('3029', 'dark bluish gray', 2, -8, -5)
    for x in (-2, 4):
        b.put('3034', 'light bluish gray', x, -8, 2, 90)
    for x in (-2, 4):
        for z in (-2, 2):
            b.put('87079', 'light bluish gray', x, -16, z, 90)

    # The shop has an opening entrance, a transparent forecourt-facing wall,
    # a cream exterior, and a dark blue lower course.
    door = b.put('60596', 'black', -7, -144, 1.5)
    scene.attach('60623', to=door.hinge[0], by=('hinge', 0), yaw=-12, color='yellow')
    for level in range(6):
        tone = 'medium azure' if level == 0 else 'bright light yellow'
        b.put('3010', tone, -8.5, -24 * (level + 1), 4, 90)
        # Rear wall joins the two long sides.
        for x in (-8, -6):
            b.put('3004', 'dark blue' if level == 0 else ('tan' if level < 3 else 'bright light yellow'), x, -24 * (level + 1), 6.5)
    b.put('3010', 'bright light yellow', -5.5, -24, 4, 90)
    for z in (3, 5):
        b.put('87544', 'trans clear', -5.5, -96, z, 90)
    for y in (-120, -144):
        b.put('3010', 'bright light yellow', -5.5, y, 4, 90)
    # Shop counter visible through the glazing.
    b.put('3002', 'reddish brown', -7, -24, 4.5, 90)
    b.put('3022', 'tan', -7, -32, 4)
    b.put('3068b', 'lime', -7, -40, 4)
    b.put('3031', 'blue', -7, -152, 3)
    b.put('3031', 'blue', -7, -152, 7)

    # Two individual islands; pumps face the arriving driver.
    for x in (-4.5, 6.5):
        island = b.put('11212', 'dark bluish gray', x, -8, -1.5)
        unit, underside = pump()
        # Leftmost front hole is at (-10,24,-10) in the pump definition.
        pump_x = -4 if x < 0 else 6
        scene.attach(unit, to=island.stud.near((20 * (pump_x-.5), -8, -30)),
                     by=underside, orient=ID)
    # Two slender gray uprights support the canopy behind the pumps.
    # A transverse plate joins the shop roof to the canopy.
    for x in (-4.5, 6.5):
        for y in (-48, -96, -144):
            b.put('3245c', 'light bluish gray', x, y, 3, 90)
    b.put('3028', 'bright green', 1, -152, 0)
    b.put('3460', 'medium azure', -4, -160, 1.5)
    # Bold red edge band gives the canopy a consistent station identity.
    for x in (-2, 4):
        b.put('3009', 'red', x, -176, -2.5)
    for x in (-4, -2, 0, 2, 4, 6):
        b.put('3004', 'red', x, -176, 2.5)
    b.put('3004', 'white', 6.5, -176, -1, 90)
    b.put('3004', 'red', 6.5, -176, 1, 90)

    # A smooth two-tire stack beside the shop entrance rests on the apron.
    # These large service tires are separate from the hatchback's four tires.
    b.put('3032', 'yellow', -7, -8, -5)
    for x in (-8, -6):
        for z in (-6, -4):
            b.put('3068b', 'dark tan', x, -16, z)
    tire_pose = spin((1, 0, 0), 90)
    for y in (-33, -67):
        scene.add('58090', pose=move(-140, y, -100) @ tire_pose, color='black')
    # The four tires rest on the smooth gray track tiles at y=-16.
    scene.add(car(), pose=move(20, -46, -10))
    # Small landscaping patches complete the outer corners.
    for x, z in ((.5, 6.5), (6.5, 6.5)):
        b.put('4727', 'bright green', x, -24, z)
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=25, el=24)
