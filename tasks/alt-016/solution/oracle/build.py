"""Scarlet Sprint: tandem-seat speedboat and a three-buoy slalom lane."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    model = Assembly('Scarlet Sprint')
    placed = []

    def put(stem, x, z, y, color, angle=0):
        """Place a part by its native origin, authoring an exact stud join when available."""
        orient = spin(UP, angle)
        pose = move(x*20, y, z*20) @ orient
        for kind in ('hole', 'tube'):
            for i, hole in enumerate(connectors(stem, kind)):
                point = pose(hole.at)
                axis = pose.dir(hole.axis)
                for old in reversed(placed):
                    for typ in ('stud', 'open'):
                        for stud in old.connectors(typ):
                            if max(abs(a-b) for a,b in zip(point,stud.at)) < 1e-7 and max(abs(a-b) for a,b in zip(axis,stud.axis)) < 1e-7:
                                p = model.attach(stem, to=stud, by=(kind,i), orient=orient, color=color)
                                placed.append(p)
                                return p
        p = model.add(stem, pose=pose, color=color)
        placed.append(p)
        return p

    # Broad blue water patches support the hull and the buoy lane at one level.
    buoy_supports = {}
    for x in (-4, 0, 4):
        put('3031', x, 0, 0, 'blue')
        buoy_supports[x] = put('3020', x, 3, 0, 'medium azure')

    put('3020', -8, 0, 0, 'medium azure')
    for z in (-.5, .5):
        put('3710', 8, z, 0, 'blue')

    # Sixteen-stud keel, tied together with two longitudinal floor plates.
    for x in (-2, 2, 6):
        for z in (-1, 1):
            put('3001', x, z, -24, 'red')
    for z in (-1, 1):
        put('3003', -5, z, -24, 'red')
    put('3003', -7, 0, -32, 'red')
    motor_leg = put('2458', 9.5, 0, -24, 'dark bluish gray', 90)
    put('3034', -2, 0, -32, 'light bluish gray')
    put('3034', 6, 0, -32, 'light bluish gray')
    for z in (-1, 1):
        put('6215', -5, z, -56, 'white', 180)
        put('6215', 5, z, -56, 'white')

    for z in (-.5, .5):
        put('3040b', -7.5, z, -56, 'white', -90)

    # Flared white sides and narrow red gunwales surrounding the open cockpit.
    for x in (-1, 1):
        put('3660b', x, -1.5, -48, 'white')
        put('3660b', x, 1.5, -48, 'white', 180)
    for z in (-2.5, 2.5):
        put('3009', 0, z, -72, 'red')
        put('2431', 1, z, -80, 'light bluish gray')
        put('3069b', -2, z, -80, 'white')

    # Matching upholstered seats: two-stud cushions and upright backrests.
    for x in (-2, 2):
        put('3002', x+.5, 0, -56, 'black')
        put('3022', x, 0, -64, 'tan')
        put('3004', x+1.5, 0, -80, 'black', 90)

    # Compact seated driver in a life jacket and a white racing helmet.
    hips = put('3680', -2, 0, -72, 'blue')
    turntop = model.attach('3679', to=hips.hinge[0], by=('hinge',0), orient=ID, color='light bluish gray')
    placed.append(turntop)
    put('3003', -2, 0, -96, 'orange')
    for z in (-1.5, 1.5):
        put('3004', -2, z, -96, 'orange')
        put('3005', -2.5, z, -120, 'yellow')
    put('3710', -1.5, 0, -104, 'orange', 90)
    face = put('99206', -2.5, 0, -120, 'light bluish gray', -90)
    for conn in face.open:
        model.attach('98138p07', to=conn, by=('tube',0), color='white')
    put('30367c', -2, 0, -144, 'white')

    # Raked transparent windscreen on a low red dashboard.
    put('3001', -6, 0, -80, 'red')
    put('3039', -6.5, 0, -104, 'trans clear', -90)

    helm = put('47905', -4.5, -.5, -104, 'black', 90)
    model.attach('14769', to=helm.open[0], by=('hole',0), orient=spin((0,0,1),90), color='dark bluish gray')

    # Slim outboard power head, rounded lid, and exposed propeller.
    put('3023b', 9.5, 0, -40, 'dark azure', 90)
    for x in (9.5, 10.5):
        put('3004', x, 0, -64, 'black', 90)
    put('14769', 10, 0, -72, 'dark bluish gray')
    model.attach('55981', to=motor_leg.pin[0], by=('socket',0), color='black')

    # Three identical compact orange buoys, spaced in a straight line beside the boat.
    buoy = Assembly('Slalom buoy')
    float_part = buoy.add('33291', color='bright light orange')
    collar = buoy.attach('6141', to=float_part.open[0], by=('tube',0), color='red')
    buoy.attach('59900', to=collar.stud[0], by=('tube',0), color='trans orange')
    for center, base in buoy_supports.items():
        x = center - .5
        model.attach(buoy, to=base.stud.near((x*20, 0, 70)), by=float_part.tube[0], orient=ID)
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=215, el=30)
