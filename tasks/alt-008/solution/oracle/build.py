"""The Red Banner Gate: a compact fortified crossing with a hinged drawbridge."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
import numpy as np
from pathlib import Path


def build():
    m = Assembly('The Red Banner Gate')
    top_studs = {}

    def register(p):
        for kind in ('stud', 'open'):
            for c in p.connectors(kind):
                if np.allclose(c.axis, (0, 1, 0)):
                    top_studs[tuple(round(v, 5) for v in c.at)] = c
        return p

    def put(stem, colour, x, z, y, turn=0):
        """Seat an upright part at an exact intended stud-grid position."""
        rot = spin(UP, turn)
        desired = move(20*x, y, 20*z) @ rot
        for c in connectors(stem, 'hole') + connectors(stem, 'tube'):
            key = tuple(round(v, 5) for v in desired(c.at))
            target = top_studs.get(key)
            if target is not None:
                p = m.attach(stem, to=target, by=c, orient=rot, color=colour)
                assert np.allclose(p.pose.matrix, desired.matrix)
                return register(p)
        raise ValueError(f'No support for {stem} at {(x,y,z)}')

    register(m.add('91405', color='bright green'))
    # A dark stone foundation and a continuous, four-stud-wide blue moat.
    put('3029', 'dark bluish gray', 0, -2, -8)
    for x in (-4, 0, 4):
        put('3031', 'blue', x, 2, -8)
    # The outer bank has a pale worn stone approach.
    for x in (-1, 1):
        put('3022', 'tan', x, 5, -8)
    for x in (-1, 1):
        put('3068b', 'dark tan', x, 6, -16)

    # Smooth stone banks frame the recessed water.
    for x,z,turn in ((-7,2,90),(7,2,90),(-4,5,0),(4,5,0)):
        put('3020', 'medium azure', x, z, -8, turn)
        put('87079', 'light bluish gray', x, z, -16, turn)

    # Matched lower towers: alternating sandstone masonry below gray stone.
    for x in (-4, 4):
        for z in (-1, -3):
            put('3001', 'dark tan', x, z, -32)
        for dx in (-1, 1):
            for z in (-1, -3):
                put('3003', 'medium nougat', x+dx, z, -56)
        put('90195', 'light bluish gray', x, -.5, -104)
        for dx in (-1.5, 1.5):
            put('3245c', 'light bluish gray', x+dx, -1, -104, 90)
        for y in (-80, -104):
            put('3001', 'light bluish gray', x, -3, y)

    # The arch's feet are integrated into the two inner tower corners.
    put('15254', 'light bluish gray', 0, -.5, -152)
    for x in (-4, 4):
        for y in (-128, -152):
            put('3622', 'tan', x + (-.5 if x<0 else .5), -.5, y)
            put('3010', 'light bluish gray', x, -3.5, y)
            for dx in (-1.5, 1.5):
                put('3004', 'light bluish gray', x+dx, -2, y, 90)

    # The walk above the gate ties the towers together in front and behind.
    for z in (-1, -3):
        put('3034', 'light bluish gray', 0, z, -160)
    for x in (4.5, 5.5):
        put('3710', 'tan', x, -2, -160, 90)
    for x in (0,):
        for z in (-.5, -3.5):
            put('3004', 'tan', x, z, -184)
    for x in (2.5, 5.5):
        for z in (-.5, -3.5):
            put('3005', 'light bluish gray', x, z, -184)

    for x in (-5.5, -4.5):
        put('3710', 'blue', x, -2, -160, 90)

    # The banner tower rises another three brick courses above its neighbour.
    loft = put('30044', 'reddish brown', -4, -.5, -224)
    m.attach('30046', to=loft.hinge[1], by=('hinge',0), orient=ID, color='black')
    cap = m.attach('3023b', to=loft.open[0], by=('post',0), orient=ID, color='dark azure')
    register(cap)
    for x in (-5.5, -2.5):
        for z in (-1, -3):
            put('3245c', 'light bluish gray', x, z, -208, 90)
    for y in (-184, -208, -232):
        put('3003', 'dark tan', -4, -3, y)
    for x in (-5.5, -2.5):
        for z in (-.5, -3.5):
            put('3005', 'medium nougat', x, z, -232)
    for x in (-5, -3):
        put('3020', 'tan', x, -2, -240, 90)
    for x in (-5.5, -2.5):
        for z in (-.5, -3.5):
            put('3005', 'dark red', x, z, -264)

    # Flag, mounted by a real clip around the mast; the cloth is a red 2x4.
    mast = put('3957b', 'light bluish gray', -4.5, -2.5, -248)
    clip_rotation = spin(UP, -90) @ spin((0,0,1), -90)
    clip = m.attach('61252', to=mast.bar[0], by=('clip',0),
                    orient=clip_rotation, slide=16, color='light bluish gray')
    m.attach('3001', to=clip.stud[0], by=('hole',1),
             orient=spin((1,0,0),-90), color='red')

    # Paired locking hinges support a four-stud-wide wooden bridge.
    # Each half is fixed to the stone sill through its own hinge.
    for x in (-1, 1):
        for y in (-16, -24):
            put('3023b', 'tan', x, -.5, y)
        fixed = put('60471', 'black', x, -.5, -32, 180)
        leaf = m.attach('92582', to=fixed.hinge[0], by=('hinge',0),
                        orient=spin(UP,-90), color='black')
        register(leaf)
        # Native hinge positions give a deck starting at the arch's sill.
        deck = m.attach('3795', to=leaf.stud[0], by=('hole',1),
                        orient=spin(UP,90), color='reddish brown')
        register(deck)

    # Iron bands join the two deck halves into one moving drawbridge.
    for z in (1.5, 6.5):
        put('2431', 'light bluish gray', 0, z, -40)
    for x,turn in ((-1.5,90),(1.5,-90)):
        put('15207', 'reddish brown', x, 4, -56, turn)

    # Bankside reeds and a low shrub soften the broad foundation.
    for x,z in ((-6.5,4.5), (6.5,4.5), (-6.5,-5.5)):
        put('4727', 'bright green', x, z, -24)
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=205, el=25)
    view(model, output / 'back.png', az=25, el=25)
