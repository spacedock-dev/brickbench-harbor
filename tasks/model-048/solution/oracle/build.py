"""A sculptural pink lava lamp built from curved LEGO elements."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, parts
from pathlib import Path
import numpy as np


def build():
    model = Assembly('Pink Lava Lamp')
    placed = []

    def seated(stem, xyz, color, turn=0):
        rotation = spin(UP, turn) if turn else ID
        expected = move(*xyz) @ rotation
        for subtype in ('hole', 'tube', 'post'):
            for src in connectors(stem, subtype):
                # Transform the source connector into the intended assembly frame.
                p = np.array(expected(src.at))
                for support in reversed(placed):
                    for target_type in ('stud', 'open'):
                        for dst in getattr(support, target_type):
                            if np.linalg.norm(p - np.array(dst.at)) < .01:
                                obj = model.attach(stem, to=dst, by=(subtype, src.index), orient=rotation, color=color)
                                placed.append(obj)
                                return obj
        raise ValueError(f'No seated support for {stem} at {xyz}')

    foot = model.add('74611', color='dark bluish gray')
    placed.append(foot)
    # Smooth conical metal housing; the two halves are tied together at both ends.
    for angle in (0, 180):
        seated('48310', (0, -144, 0), 'light bluish gray', angle)
    seated('60474', (0, -152, 0), 'dark bluish gray')
    seated('6222', (0, -176, 0), 'light bluish gray')
    for angle, z in ((0, -40), (180, 40)):
        seated('22888', (0, -184, z), 'light bluish gray', angle)

    # Two uninterrupted cylindrical sections, then a long tapered shoulder.
    for y in (-328, -472):
        for angle in (0, 90, 180, 270):
            seated('30562', (0, y, 0), 'trans clear', angle)
    for angle in (0, 180):
        seated('48310', (0, -616, 0), 'trans clear', angle)
    seated('60474', (0, -624, 0), 'dark bluish gray')
    seated('3943b', (0, -672, 0), 'light bluish gray')
    seated('14769', (0, -680, 0), 'light bluish gray')

    # The large pool of lava: four curved quadrants form a six-stud dome.
    # Each quadrant's origin is one stud inward from the center of the sphere.
    for angle in (0, 90, 180, 270):
        r = spin(UP, angle)
        x, _, z = r((10, 0, -10))
        seated('88293', (x, -232, z), 'dark pink', angle)
    # A rounded tongue rises from the pink pool.
    for y in (-240, -248):
        seated('6141', (-10, y, 10), 'dark pink')
    seated('30367c', (-10, -272, 10), 'dark pink')
    seated('98138', (-10, -280, 10), 'dark pink')

    # Eight-LDU clear shafts hold each floating drop; hollow round bricks
    # provide real bar connections at the foot and at the couplings.
    seated('3023', (20, -240, -10), 'trans clear')
    seated('3023', (-10, -240, -20), 'trans clear', 90)
    for x, z, count in ((30, -10, 1), (-10, -30, 2)):
        anchor = seated('3062b', (x, -264, z), 'trans clear')
        for i in range(count):
            shaft = model.attach('76289', to=anchor.clip[0], by=('bar', 0),
                                 orient=ID, slide=66 if i == 0 else 70, color='trans clear')
            placed.append(shaft)
            if i < count-1:
                anchor = model.attach('3062b', to=shaft.bar[0], by=('clip', 0),
                                      orient=ID, slide=70, color='trans clear')
                placed.append(anchor)
        if count == 1:
            drop = model.attach('24947', to=shaft.bar[0], by=('clip', 4),
                                orient=ID, slide=66, color='dark pink')
            placed.append(drop)
            y = drop.pose.t[1]
            seated('3941', (x, y-24, z), 'dark pink')
            seated('30367c', (x, y-48, z), 'dark pink')
            seated('98138', (x, y-56, z), 'dark pink')
        else:
            tip = model.attach('3062b', to=shaft.bar[0], by=('clip', 0),
                               orient=ID, slide=66, color='trans clear')
            placed.append(tip)
            y = tip.pose.t[1]
            seated('3023', (x, y-8, -20), 'trans clear', 90)
            y -= 8
            z = -10
            seated('24947', (x, y-32, z), 'dark pink')
            seated('30367c', (x, y-56, z), 'dark pink')
            seated('98138', (x, y-64, z), 'dark pink')
    return model


if __name__ == '__main__':
    lamp = build()
    check(lamp)
    output = Path(__file__).resolve().parent
    assert len(parts(lamp)) <= 400
    lamp.write(output / 'model.mpd')
    view(lamp, output / 'preview.png', az=30, el=12, width=1100, height=1400)
