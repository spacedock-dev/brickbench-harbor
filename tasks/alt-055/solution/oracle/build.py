"""Open-back precinct, barred holding cell, and a classic patrol car."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

class Builder:
    """Seat grid-laid pieces using the exact receiving stud connector."""
    def __init__(self, assembly):
        self.a = assembly
        self.surfaces = {}
    def register(self, p):
        for kind in ('stud', 'open'):
            for c in p.connectors(kind):
                if abs(c.axis[1] - 1) < 1e-7:
                    self.surfaces[tuple(round(v, 6) for v in c.at)] = c
        return p
    def lay(self, stem, color, x, z, bottom, turn=0):
        r = spin(UP, turn)
        holes = connectors(stem, 'hole')
        h = holes[0]
        # Native horizontal holes share the underside height.
        y = bottom - h.at[1]
        desired = move(x, y, z) @ r
        for i, h in enumerate(holes):
            point = desired(h.at)
            key = tuple(round(v, 6) for v in point)
            if key in self.surfaces:
                p = self.a.attach(stem, to=self.surfaces[key], by=('hole', i), orient=r, color=color)
                return self.register(p)
        raise ValueError(f'No support for {stem} at {x,z,bottom}')


def prisoner():
    a = Assembly('Orange-uniform prisoner')
    b = Builder(a)
    floor = b.register(a.add('3022', color='tan'))
    # Two distinct feet, an orange uniform, and raised yellow hands.
    for x in (-10, 10):
        b.lay('3004', 'orange', x, 0, 0, 90)
    for z in (-10, 10):
        b.lay('3023b', 'orange', 0, z, -24)
    b.lay('3001', 'orange', 0, 0, -32)
    for x in (-30, 30):
        b.lay('3005', 'yellow', x, 10, -56)
    b.lay('3003', 'yellow', 0, 0, -56)
    for x in (-10, 10):
        eye = b.lay('47905', 'black', x, 10, -80, 180)
        a.attach('98138p07', to=eye.open[0], by=('tube', 0), orient=spin((1,0,0), -90), color='white')
    b.lay('85984', 'black', 0, 10, -104)
    return a, floor.hole[0]


def patrol_car():
    a = Assembly('Black and white patrol car')
    b = Builder(a)
    # Axle plates keep the four real wheel assemblies coaxial.
    for z in (-50, 50):
        axle = b.register(a.add('2926', pose=move(0, -22.00000836, z), color='black'))
        for h in axle.hinge:
            rim = a.attach('6014b', to=h, by=('hinge', 0), color='yellow')
            a.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')
    b.lay('3034', 'light bluish gray', 0, 0, -22.00000836, 90)
    for x in (-20, 20):
        b.lay('2456', 'black', x, 0, -30.00000836, 90)
        # The curved white bonnet projects beyond the chassis.
        b.lay('6215', 'white', x, -40, -54.00000836, -90)
        b.lay('3039', 'trans clear', x, 10, -54.00000836)
        b.lay('6215', 'white', x, 40, -54.00000836, 90)
        b.lay('3002', 'black', x, 30, -78.00000836, 90)
    # Real SNOT headlamps, tail lamps, and full-width gray bumpers.
    for z, turn, lamp, screen_rotation in ((-70, 0, 'trans orange', 90), (70, 180, 'red', -90)):
        mount = b.lay('44728', 'white', 0, z, -30.00000836, turn)
        for i in (0, 1):
            a.attach('6141', to=mount.open[i], by=('tube', 0), orient=spin((1,0,0),screen_rotation), color=lamp)
        a.attach('2431', to=mount.open[2], by=('hole', 1), orient=spin((1,0,0),screen_rotation), color='light bluish gray')
    # A low, unmistakably blue emergency light on the black roof.
    b.lay('3710', 'blue', 0, 30, -102.00000836)
    b.lay('3941', 'trans clear', 0, 40, -110.00000836)
    cap = b.lay('3680', 'blue', 0, 40, -134.00000836)
    lid = a.attach('3679', to=cap.hinge[0], by=('hinge', 0), orient=ID, color='light bluish gray')
    a.attach('14769', to=lid.stud[0], by=('hole', 0), orient=ID, color='dark bluish gray')
    return a


def build():
    a = Assembly('Riverside Police Station')
    b = Builder(a)
    base = b.register(a.add('3028', pose=move(-40,0,-40), color='bright green'))
    b.register(a.add('3029', pose=move(-40,0,60), color='dark bluish gray'))
    # Smooth pavement between the public entrance and the patrol car.
    for z in (-40, 40):
        b.lay('87079', 'light bluish gray', 60, z, 0, 90)
    # Front facade: a cell window on the left and the public entrance on the right.
    b.lay('3001', 'light bluish gray', -100, -80, 0)
    win = b.lay('60598', 'white', -100, -80, -24)
    for bottom in (-96, -120):
        b.lay('3001', 'blue', -100, -80, bottom)
    entrance = b.lay('60599', 'white', -20, -80, 0)
    a.attach('60623', to=entrance.hinge[0], by=('hinge', 0), orient=ID, color='yellow')
    for x in (-150, 30):
        for bottom in (0, -48, -96):
            b.lay('3245c', 'light bluish gray', x, -80, bottom, 90)
    # Side walls step down around the open back to expose the play area.
    for x in (-150, 30):
        for bottom in (0, -24):
            b.lay('3010', 'light bluish gray', x, 0, bottom, 90)
            b.lay('3004', 'light bluish gray', x, 60, bottom, 90)
        b.lay('3245c', 'light bluish gray', x, 60, -48, 90)
        for bottom in (-96, -120, -144):
            b.lay('3004', 'dark blue', x, 60, bottom, 90)
    b.lay('15332', 'white', -150, 0, -48, 90)
    # The holding-cell partition has a matching barred upper panel.
    for bottom in (0, -24):
        for z in (-40, 0, 40):
            b.lay('3004', 'dark blue', -50, z, bottom, 90)
    b.lay('15332', 'white', -50, -20, -48, 90)
    gate = b.lay('60596', 'black', -100, 70, 0)
    a.attach('60621', to=gate.hinge[0], by=('hinge', 0), orient=spin(UP,20), color='light bluish gray')
    # Blue cornice wraps the facade and cell, leaving the roof and rear open.
    b.lay('3001', 'blue', -100, -80, -144)
    sign = b.lay('30414', 'blue', -20, -90, -144)
    b.lay('30414', 'blue', -100, 70, -144, 180)
    for x in (-150, 30):
        b.lay('3004', 'medium azure', x, -80, -144, 90)
        b.lay('3460', 'medium azure', x, 0, -168, 90)
    b.lay('3034', 'light bluish gray', -60, -80, -168)
    # Golden badge above the door, and a small blue communications antenna.
    badge = a.attach('98262', to=sign.open[1], by=('tube', 0), color='yellow')
    a.attach('6141', to=badge.stud[0], by=('tube', 0), color='dark bluish gray')
    antenna = b.lay('3005', 'light bluish gray', -150, -90, -168)
    a.attach('3957b', to=antenna.stud[0], by=('tube', 0), color='blue')
    # Prisoner on a small tan cell floor, facing the barred rear door.
    fig, anchor = prisoner()
    a.attach(fig, to=base.stud.near((-110,0,10)), by=anchor, orient=ID)
    # Long wooden desk with a screen, paperwork, and a chair in the office.
    for z in (-10, 50):
        for bottom in (0, -24):
            b.lay('3004', 'tan', -20, z, bottom)
    desk = b.lay('3795', 'reddish brown', -20, 20, -48, 90)
    b.lay('3023b', 'dark azure', -20, 10, -56)
    computer = b.lay('47905', 'black', -30, 10, -64, 180)
    a.attach('3068b', to=computer.open[0], by=('hole', 1), orient=spin((1,0,0),-90), color='lime')
    b.lay('3069b', 'white', -20, 30, -56)
    b.lay('3069b', 'white', -20, 50, -56)
    b.lay('3003', 'dark red', -20, 100, 0)
    for bottom in (-24, -48):
        b.lay('3004', 'dark red', -20, 110, bottom)
    a.add(patrol_car(), pose=move(160,0,0))
    return a

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=155, el=30)
    view(model, output / 'front.png', az=32, el=25)
