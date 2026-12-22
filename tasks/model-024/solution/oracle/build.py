"""Piglet's little ride-on locomotive, built with real LDraw parts."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

QUARTER = spin(UP, 90)
FORWARD = spin((1, 0, 0), 90)


def on_studs(model, stem, support, position, color, orient=ID, kind='stud'):
    """Seat a part at a desired origin using a matching grid connector."""
    desired = move(*position) @ orient
    source_kind = 'hole' if connectors(stem, 'hole') else 'tube'
    for hole in connectors(stem, source_kind):
        point = desired(hole.at)
        for stud in getattr(support, kind):
            if sum((a-b)**2 for a,b in zip(point, stud.at)) < 1e-8:
                return model.attach(stem, to=stud, by=(source_kind, hole.index), orient=orient, color=color)
    raise ValueError(f'No aligned stud for {stem} at {position}')


def locomotive():
    m = Assembly('Piglet ride-on locomotive')
    deck = m.add('3030', pose=QUARTER, color='red')

    # Two compact snap-wheel axles. Four wheels touch the smooth display base.
    for z in (-50, 50):
        axle = m.add('2926', pose=move(0, 8, z), color='black')
        for hinge in axle.hinge:
            m.attach('50254', to=hinge, by=('hinge', 0), color='black')

    # Upright bracket supports the circular boiler through four rear studs.
    saddle = on_studs(m, '3023', deck, (0, -8, 10), 'red')
    support = on_studs(m, '99207', saddle, (0, -16, 10), 'red')
    rear = m.attach('6222', to=support.open[0], by=('hole', 3), orient=FORWARD, color='red')
    band1 = m.attach('60474', to=rear.open[3], by=('hole', 3), orient=FORWARD, color='yellow')
    barrel = m.attach('6222', to=band1.stud[3], by=('hole', 3), orient=FORWARD, color='red')
    band2 = m.attach('60474', to=barrel.open[3], by=('hole', 3), orient=FORWARD, color='yellow')
    center = m.attach('18674', to=band2.stud[3], by=('hole', 0), orient=FORWARD, color='green')
    face = m.attach('3960', to=center.open[0], by=('tube', 0), orient=FORWARD, color='green')
    m.attach('98138', to=face.stud[0], by=('tube', 0), color='yellow')

    # The boiler's top Technic port accepts a half-pin with a stud outside.
    chimney_pin = m.attach('4274', to=barrel.socket[2], by=('pin', 0),
                           align=((1,0,0), UP), color='blue')
    stem = m.attach('3062b', to=chimney_pin.open[0], by=('tube', 0), orient=ID, color='blue')
    lip = m.attach('4032a', to=stem.open[0], by=('tube', 0), orient=ID, color='blue')
    m.attach('15535', to=lip.stud[0], by=('hole', 0), orient=ID, color='blue')

    # Yellow fittings cover the round boiler's side ports.
    for cylinder in (rear, barrel):
        for index, outward in ((0, -1), (3, 1)):
            port = cylinder.socket[index]
            fitting = m.attach('4274', to=port, by=('pin', 0),
                               align=((1,0,0), (outward,0,0)), color='yellow')
            m.attach('98138', to=fitting.open[0], by=('tube', 0), color='yellow')

    # Low cab walls leave the driver exposed; yellow edging echoes boiler bands.
    for x in (-30, 30):
        wall = on_studs(m, '3010', deck, (x, -24, 60), 'red', QUARTER)
        on_studs(m, '2431', wall, (x, -32, 60), 'yellow', QUARTER)
    back = on_studs(m, '3004', deck, (0, -24, 90), 'red')
    on_studs(m, '3069b', back, (0, -32, 90), 'yellow')
    on_studs(m, '3829c01', deck, (0, -8, 30), 'black', spin(UP, 180))

    # A brick-built seated body with a molded printed pig face and purple cap.
    cushion_base = on_studs(m, '3022', deck, (0, -8, 60), 'dark purple')
    chair = on_studs(m, '3003', cushion_base, (0, -32, 60), 'dark purple')
    paws = []
    for x, angle in ((-10, -90), (10, 90)):
        body = on_studs(m, '87087', chair, (x, -56, 50), 'bright pink', spin(UP, angle))
        paws.append(body.open[0])
    torso = on_studs(m, '3004', chair, (0, -56, 70), 'bright pink')
    shoulders = on_studs(m, '18674', torso, (0, -64, 60), 'bright pink')
    head = m.attach('67887p01', to=shoulders.open[0], by=('hole', 0), orient=ID, color='bright pink')
    cap_seat = m.attach('6141', to=head.open[0], by=('tube', 0), orient=ID, color='purple')
    m.attach('11303', to=cap_seat.stud[0], by=('tube', 0), orient=ID, color='purple')
    for connector in paws:
        m.attach('98138', to=connector, by=('tube', 0), color='bright pink')

    # Red front apron, with a little pair of yellow buffer lights.
    for x in (-30, 30):
        on_studs(m, '98138', deck, (x, -8, -90), 'yellow')
    return m


def build():
    model = Assembly('Piglet Express')
    model.add(locomotive())
    # Rail-free, tiled plinth: top is exactly at the four wheel tangencies.
    left = model.add('3029', pose=move(-40,39,0) @ QUARTER, color='dark bluish gray')
    right = model.add('3029', pose=move(40,39,0) @ QUARTER, color='dark bluish gray')
    for z in (-100, -60, -20, 20, 60, 100):
        on_studs(model, '87079', left, (0,31,z), 'light bluish gray')
        on_studs(model, '3068b', left, (-60,31,z), 'light bluish gray')
        on_studs(model, '3068b', right, (60,31,z), 'light bluish gray')
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model, Path(__file__).with_name('preview.png'), az=35, el=25)
