"""Rainbow Valley: an inventory-limited, connected LEGO landscape."""
from math import ceil, sqrt
from itertools import product
from collections import Counter
from brickagent import Assembly, ID, UP, move, spin, measure, connectors, check, view


class Landscape:
    """Place grid-aligned parts by their footprint, attaching whenever supported."""
    def __init__(self):
        self.model = Assembly('Rainbow Valley')
        self.studs = {}
        self.used = Counter()

    def put(self, stem, color, x, z, bottom=0, turn=0):
        rot = spin(UP, turn) if turn else ID
        corners = [rot(p) for p in product(*zip(*measure(stem)))]
        lo = [min(p[i] for p in corners) for i in range(3)]
        lo = [round(a) if abs(a-round(a)) < .002 else a for a in lo]
        hi = [max(p[i] for p in corners) for i in range(3)]
        pose = move(x*20-lo[0], -bottom*8-hi[1], z*20-lo[2]) @ rot
        child = None
        for h in connectors(stem, 'hole'):
            pt = pose(h.at)
            target = self.studs.get(tuple(round(a, 6) for a in pt))
            if target is not None:
                child = self.model.attach(stem, to=target, by=h, orient=rot, color=color)
                break
        if child is None:
            child = self.model.add(stem, pose=pose, color=color)
        for kind in ('stud', 'open'):
            for s in child.connectors(kind):
                self.studs[tuple(round(a, 6) for a in s.at)] = s
        self.used[stem, color] += 1
        return child


def build():
    p = Landscape()
    # A stepped outline gives the valley the feel of a small landscape vignette.
    p.put('91405', 'bright green', -8, -8, -1)
    p.put('3028', 'bright green', -14, -8, -1, 90)
    p.put('3029', 'dark bluish gray', 8, -8, -1, 90)
    p.put('3031', 'bright green', 12, -2, -1)
    # Ties across the foundation seams, hidden under the rocky escarpments.
    p.put('3034', 'light bluish gray', -17, -2, 0)
    p.put('3034', 'light bluish gray', 7, -2, 0)
    p.put('3022', 'tan', -9, -2, 0)
    p.put('3022', 'tan', 5, -2, 0)

    # Rock spines: tall faces and interlocked caps carry the arch.
    for side in (-1, 1):
        start = -16 if side == -1 else 4
        for dx in (0, 2, 8, 10):
            p.put('3004', 'light bluish gray', start+dx, -1, 1)
        for dx in (4, 6):
            p.put('3245c', 'light bluish gray', start+dx, -1, 1)
        for dx in (0, 8):
            p.put('3001', 'light bluish gray', start+dx, -2, 4)
        p.put('3010', 'light bluish gray', start+4, -2, 7)
        p.put('3010', 'light bluish gray', start+4, 0, 7)

    # Six concentric elliptical bands, sampled on a two-stud lattice.
    # Brick seams cross the bands as the arc rises, locking both banks together.
    palette = ['dark purple', 'blue', 'lime', 'bright light yellow', 'orange', 'red']
    radii = [4, 6, 8, 10, 12, 14, 16]
    rows = []
    for k in range(9):
        row = []
        for x in range(-15, 16, 2):
            heights = [ceil(.54*sqrt(r*r-x*x)) if abs(x)<r else 0 for r in radii]
            row.append(next((i for i in range(6) if heights[i]<=k<heights[i+1]), None))
        rows.append(row)
    for x in (-16, 14): p.put('3004', 'red', x, -1, 7)
    for x in (-14, 12): p.put('3004', 'orange', x, -1, 7)
    for x in (-8, 6): p.put('3002', 'blue', x, -3, 7, 90)
    p.put('60481a', 'dark purple', -6, -1, 7, 90)
    p.put('60481a', 'dark purple', 4, -1, 7, 270)
    p.put('60481a', 'red', -16, -1, 10, 270)
    p.put('60481a', 'red', 14, -1, 10, 90)
    smalls = Counter()
    for k, row in enumerate(rows):
        j = 0
        while j < 16:
            band = row[j]
            if band is None:
                j += 1
                continue
            first = j
            while j < 16 and row[j] == band:
                j += 1
            x, width = -16+first*2, (j-first)*2
            c, h = palette[band], 10+3*k
            if (band == 5 and k < 2) or (band == 0 and k == 0):
                continue
            if width == 2:
                n = smalls[band]
                smalls[band] += 1
                if band == 0:
                    if n<4: p.put('3003', c, x, -2, h)
                    else: p.put('3001', c, x, -4, h, 90)
                elif band == 1:
                    p.put('3003', c, x, -2, h)
                elif band == 2:
                    if n<4: p.put('3003', c, x, -2, h)
                    elif n<8: p.put('3002', c, x, -3, h, 90)
                    else:
                        p.put('3005', c, x, -1, h)
                        p.put('3005', c, x+1, -1, h)
                elif band == 3:
                    p.put('3004', c, x, -1, h)
                elif band == 4:
                    if n<4: p.put('3003', c, x, -2, h)
                    else: p.put('3004', c, x, -1, h)
                else:
                    p.put('3003', c, x, -2, h)
            else:
                if band in (0, 1, 2):
                    for dx in range(0, width, 4): p.put('3001', c, x+dx, -2, h)
                elif band == 3:
                    for dx in range(0, width, 4): p.put('3010', c, x+dx, -1, h)
                elif band == 4:
                    if width == 4: p.put('3010', c, x, -1, h)
                    else:
                        for dx in (0, 4): p.put('3001', c, x+dx, -2, h)
                        for dx in (8, 10): p.put('3004', c, x+dx, -1, h)
                else:
                    if width == 4: p.put('3001', c, x, -2, h)
                    else:
                        p.put('3009', c, x, -1, h)
                        p.put('3009', c, x+6, -1, h)

    # Exposed rock ledges and grassy shoulders at the base of each hill.
    for cx in (-10, 10):
        p.put('3001', 'dark bluish gray', cx-2, 0, 0)
        p.put('3676', 'dark bluish gray', cx-2, 0, 3)
        p.put('85080', 'light bluish gray', cx, 0, 3, 180)
        p.put('3020', 'tan', cx-2, 0, 6)
        p.put('11212', 'dark bluish gray', cx-2, 2, 0)
        p.put('14769', 'dark bluish gray', cx-1, 2, 1)
        p.put('3039', 'green', cx-2, 4, 1)
        p.put('3039', 'green', cx, 4, 1)
        if cx < 0: p.put('3040b', 'tan', cx-4, 0, 0, 270)
        if cx > 0: p.put('3040b', 'tan', cx+2, 0, 0, 90)

    # White cloud banks: narrow bases below, opposing rounded ends above,
    # and a dome for the central puff. Each cloud is seated on a hilltop.
    for cx in (-10, 10):
        p.put('3004', 'white', cx-2, 0, 10)
        p.put('3004', 'white', cx, 0, 10)
        p.put('6215', 'white', cx-3, 0, 13, 180)
        p.put('6215', 'white', cx, 0, 13)
        p.put('30367c', 'white', cx-1, 0, 16)

    # Faceted boulders and steep grassy patches soften the cliff faces.
    p.put('3676', 'dark bluish gray', -6, 0, 0)
    p.put('3676', 'dark bluish gray', 4, 0, 0, 180)
    for x in (-8, -7, 6, 7): p.put('60481a', 'dark green', x, 0, 0, 180)
    p.put('50950', 'tan', -14, 1, 0)
    p.put('50950', 'tan', 13, 1, 0)

    # A winding azure stream, with distinct light-blue ripples.
    p.put('3031', 'blue', -4, -8, 0)
    p.put('3031', 'blue', -3, -4, 0)
    p.put('3031', 'blue', -2, 0, 0)
    p.put('3020', 'medium azure', -1, 4, 0, 90)
    p.put('3020', 'medium azure', 1, 6, 0)
    p.put('3020', 'medium azure', -4, -7, 1)
    p.put('3020', 'medium azure', -3, -3, 1)
    p.put('3023b', 'dark azure', -1, 1, 1)
    p.put('3023b', 'dark azure', 0, 3, 1)
    p.put('3023b', 'dark azure', 2, 6, 1)
    p.put('3023b', 'dark azure', 2, 7, 1)
    p.put('3069b', 'white', -2, -6, 2)
    p.put('3069b', 'white', -1, -2, 2)
    p.put('3069b', 'white', 4, 7, 1)

    # Bark-textured trunk and a branching, rounded canopy on the near bank.
    for h in (0, 3, 6): p.put('30136', 'dark orange', 1, 4, h)
    p.put('3010', 'reddish brown', 0, 4, 9)
    p.put('3001', 'dark green', -1, 3, 12)
    p.put('3001', 'green', 1, 5, 12)
    p.put('3001', 'green', 0, 4, 15)
    p.put('3039', 'lime', -2, 3, 15, 270)
    p.put('3039', 'lime', 4, 5, 15, 90)
    p.put('3039', 'lime', 0, 4, 18, 180)
    p.put('3039', 'lime', 2, 4, 18, 180)

    # Flowers and small bank details give the landscape a finished foreground.
    for x, z, flower in [(-6.5, 5.5, 'dark pink'), (5.5, 6.5, 'bright light orange'), (-4.5, 2.5, 'bright light orange')]:
        leaf = p.put('4727', 'bright green', x, z, 0)
        p.model.attach('33291', to=leaf.open[0], by=('tube', 0), color=flower)
    p.put('3068b', 'dark tan', -7, 3, 0)
    p.put('3068b', 'dark tan', 3, 2, 0)
    p.put('3068b', 'dark tan', -6, -3, 0)
    p.put('3068b', 'dark tan', 3, -5, 0)
    # Present the detailed bank toward BrickAgent's default camera.
    display = Assembly('Rainbow Valley display')
    display.add(p.model, pose=spin(UP, 180))
    return display


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=350, el=25)
    view(model, 'back.png', az=210, el=25)
