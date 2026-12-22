"""Station 07: an open-backed, two-storey firehouse with a ladder engine."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure

R90 = spin(UP, 90)

def put(a, stem, col, x, y, z, rot=ID):
    return a.add(stem, color=col, pose=move(x, y, z) @ rot)


def fire_engine():
    a = Assembly('red ladder engine')
    # A four-stud chassis, two wheel-bearing crossmembers, and four fitted tyres.
    for z in (-50, 50):
        axle = put(a, '2926', 'black', 0, 0, z)
        for i in range(2):
            rim = a.attach('6014b', to=axle.hinge[i], by=('hinge', 0), color='yellow')
            a.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')
    for z in (-60, -20, 20):
        put(a, '3001', 'red', 0, -24, z)
    put(a, '3004', 'red', 0, -24, 50)
    bumper_mounts = []
    for x in (-30, 30):
        bumper_mounts.append(put(a, '47905', 'black', x, -24, 70))
    put(a, '2877', 'white', 0, -24, 70)
    a.attach('2431', to=bumper_mounts[0].open[1], by=('hole', 0),
             color='light bluish gray', orient=spin((1,0,0), -90))
    for z in (-40, 40):
        put(a, '3031', 'blue', 0, -32, z)
    for z in (-60, -20, 20):
        put(a, '3001', 'red', 0, -56, z)
    put(a, '3004', 'red', 0, -56, 50)
    for x in (-20, 20):
        # The cab's clear windscreen sits above the grille and headlights.
        put(a, '3065', 'trans clear', x, -80, 70)
        put(a, '3004', 'red', x, -80, -70)
    put(a, '2877', 'white', 0, -56, 70)
    for x in (-30, 30):
        lamp = put(a, '47905', 'red', x, -56, 70)
        a.attach('33291', to=lamp.open[1], by=('tube', 0), color='bright light orange')
    for x in (-30, 30):
        put(a, '3009', 'red', x, -80, 0, R90)
    for x in (-20, 20):
        put(a, '3034', 'light bluish gray', x, -88, 0, R90)
    # Brick-built ladder: two uninterrupted rails and four regularly spaced rungs.
    for x in (-30, 30):
        put(a, '3460', 'medium azure', x, -96, 0, R90)
    for z in (-70, -30, 10, 50):
        put(a, '2431' if z == 50 else '3710', 'light bluish gray' if z == 50 else 'blue', 0, -104, z)
    for x in (-10, 10):
        put(a, '6141', 'trans orange', x, -96, 70)
    return a


def build():
    a = Assembly('Station 07')
    base = put(a, '91405', 'bright green', 0, 0, 0)
    # Smooth parallel tyre tracks seat on the base and continue into the bay.
    for x in (-100, 20):
        for z in (-40, 40):
            put(a, '87079', 'light bluish gray', x, -8, z, R90)

    # Ground-floor masonry and door. The rear remains completely open.
    for x, z in ((-130, -20), (-130, -100), (130, -100)):
        for y in (-48, -96):
            put(a, '3245c', 'light bluish gray', x, y, z, R90)
    for y in (-48, -96):
        put(a, '60592', 'white', -130, y, -60, R90)
    for y in (-120, -144):
        put(a, '3010', 'bright light yellow', -130, y, -40, R90)
        put(a, '3004', 'bright light yellow', -130, y, -100, R90)
        put(a, '3004', 'bright light yellow', 130, y, -100, R90)
    for y in (-72, -144):
        put(a, '60593', 'tan', 130, y, -60, R90)
    for y in range(-24, -145, -24):
        put(a, '3004', 'medium nougat', 50, y, -20, R90)
    door = put(a, '60599', 'white', 100, -144, 0)
    a.attach('60623', to=door.hinge[0], by=('hinge', 0), color='yellow', orient=ID)

    # Extra clearance allows the roof ladder to pass beneath the lintel.
    put(a, '3010', 'light bluish gray', -130, -168, -40, R90)
    for x, z in ((-130, -100), (130, -100), (130, -60)):
        put(a, '3004', 'light bluish gray', x, -168, z, R90)
    put(a, '3004', 'medium nougat', 50, -168, -20, R90)
    put(a, '3001', 'red', 100, -168, 0)

    # Load-bearing lintel; a continuous upper floor ties both sides together.
    for x in (-80, 40):
        put(a, '2456', 'black', x, -192, 0)
    for z in (-10, 10):
        put(a, '3004', 'black', 120, -192, z)
    for x in (-130, 130):
        put(a, '3010', 'reddish brown', x, -192, -80, R90)
    put(a, '3028', 'bright green', -20, -200, -60)
    put(a, '3795', 'reddish brown', 120, -200, -60, R90)

    # Broad sill, two white bay windows, and a red window above the entry.
    for x in range(-120, 121, 40):
        put(a, '3003', 'medium nougat', x, -224, -20)
    for x in (-80, 0):
        put(a, '60598', 'white', x, -296, -20)
    put(a, '60598', 'red', 100, -296, -20)
    for x in (-130, 50):
        for y in (-248, -272, -296):
            put(a, '3004', 'dark blue', x, y, -20, R90)

    # Upper side walls frame the sleeping room without closing its back.
    for x in (-130, 130):
        for y in (-224, -248, -272, -296):
            put(a, '3010', 'light bluish gray' if y == -224 else 'bright light yellow', x, y, -80, R90)
    # A red arched cornice adds the characteristic firehouse silhouette.
    for x in (-100, -20, 60):
        put(a, '3659', 'red', x, -320, -10)
    put(a, '3004', 'red', 120, -320, -10)
    for x in (-130, 130):
        put(a, '3009', 'dark orange', x, -320, -80, R90)
    # Flat front roof, open rear roof for the dollhouse view of the bed.
    roof = put(a, '3029', 'dark bluish gray', -20, -328, -20)
    put(a, '3795', 'reddish brown', 120, -328, -60, R90)

    # Sleeping quarters: timber bedstead, red duvet and smooth white pillow.
    put(a, '3002', 'reddish brown', -80, -224, -70, R90)
    for x in (-90, -70):
        put(a, '3062b', 'reddish brown', x, -224, -110)
    put(a, '3001', 'red', -80, -248, -80, R90)
    for z in (-110, -90):
        put(a, '3069b', 'white', -80, -256, z)
    # A low wooden footboard and a small bedside table.
    put(a, '15207', 'reddish brown', -80, -272, -50)
    put(a, '3003', 'dark tan', -20, -224, -80)
    put(a, '3068b', 'dark tan', -20, -232, -80)
    lamp = put(a, '30151b', 'trans clear', -20, -272, -80)
    a.attach('30367c', to=lamp.open[0], by=('tube', 0), color='white')

    # Beacon and radio aerial on the roof.
    put(a, '3941', 'trans orange', 80, -352, -20)
    put(a, '30367c', 'white', 80, -376, -20)
    a.attach('3957b', to=roof.stud.near((-110, -328, -30)), color='light bluish gray')

    # Fire badge above the yellow entry door: a red shield and orange flame.
    badge = put(a, '44728', 'white', 100, -200, 10, spin(UP, 180))
    for i in (0, 1):
        flame_base = a.attach('6141', to=badge.open[i], by=('tube', 0), color='red')
        if i == 0:
            a.attach('59900', to=flame_base.stud[0], by=('tube', 0), color='trans orange')
    for i in (2, 3):
        a.attach('54200', to=badge.open[i], by=('hole', 0), color='red')
    # Two small flowering plants frame the forecourt.
    for x, z in ((-130, 110), (130, 110)):
        plant = a.attach('4727', to=base.stud.near((x, 0, z)), by=('tube', 0), color='bright green')
        a.attach('33291', to=plant.open[0], by=('tube', 0), color='dark pink')

    # Engine is half inside the front plane. Tyres rest on the smooth tracks.
    engine = fire_engine()
    floor = -8
    low = measure(engine)[1][1]
    a.add(engine, pose=move(-40, floor-low, 0))
    return a


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=210, el=24)
    view(model, output / 'back.png', az=30, el=24)
