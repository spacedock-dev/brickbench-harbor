"""Emberfall: a hollow volcanic cone, branching lava and a blue lagoon."""
from collections import Counter
from brickagent import Assembly, ID, UP, spin, connectors, catalog, check, view


def build():
    m = Assembly('Emberfall Volcano')
    stock = catalog.stock()
    used = Counter()
    seats = {}

    def register(p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                xx, yy, zz = c.at
                seats[(round((xx+150)/20, 5), round((zz+150)/20, 5), round(yy, 5))] = c
        return p

    base = m.add('91405', color='bright green')
    used['91405', 'bright green'] += 1
    register(base)

    def put(stem, color, x, z, surface, angle=0, index=None):
        """Seat a part by the north-west bottom hole of its rotated footprint."""
        orient = spin(UP, angle)
        holes = connectors(stem, 'hole')
        if not holes:
            holes = connectors(stem, 'tube')
        if index is None:
            index = min(range(len(holes)), key=lambda i: (orient(holes[i].at)[2], orient(holes[i].at)[0]))
        source = holes[index]
        target = seats[(x, z, surface)]
        p = m.attach(stem, color=color, to=target, by=(source.type, source.index), orient=orient)
        used[stem, color] += 1
        return register(p)

    # Three connected plates define a quiet lagoon beneath the lava delta.
    for x in (2, 6, 10):
        put('3031', 'blue', x, 12, 0)

    # The molten pool lies two bricks below the open rim.
    for y in (0, -24):
        put('3001', 'red', 6, 4, y)
        put('3004', 'red', 6, 6, y)
        put('3004', 'red', 8, 6, y)
    put('3003', 'orange', 6, 4, -48)
    put('3003', 'orange', 8, 4, -48)
    put('3004', 'orange', 6, 6, -48)
    put('3004', 'orange', 8, 6, -48)

    # The rock shell is hollow; all five rings preserve the crater shaft.
    rects = {'3001': (4, 2), '3002': (3, 2), '3003': (2, 2),
             '3004': (2, 1), '3005': (1, 1), '3010': (4, 1),
             '3009': (6, 1), '2456': (6, 2), '30136': (2, 1)}
    palettes = [
        ['dark tan', 'medium nougat', 'tan', 'dark orange', 'reddish brown', 'dark green'],
        ['reddish brown', 'dark orange', 'dark tan', 'medium nougat', 'black', 'light bluish gray'],
        ['dark bluish gray', 'black', 'light bluish gray', 'reddish brown', 'dark tan'],
        ['black', 'dark bluish gray', 'light bluish gray', 'medium nougat'],
        ['dark bluish gray', 'black', 'light bluish gray', 'dark tan'],
    ]
    bounds = [(2,13,1,10), (3,12,2,9), (4,11,3,8), (5,10,3,7), (5,10,3,7)]
    for level, ((xmin,xmax,zmin,zmax), palette) in enumerate(zip(bounds,palettes)):
        cells = {(x,z) for x in range(xmin,xmax+1) for z in range(zmin,zmax+1)
                 if not (6 <= x <= 9 and 4 <= z <= 6)}
        if level < 3:
            for q in [(xmin,zmin),(xmax,zmin),(xmin,zmax),(xmax,zmax)]:
                cells.discard(q)
        # Replace exposed wall sections with rocky slopes, sitting on the
        # previous ring. Their toes extend over the lower terrace.
        patches = {
            1: [('3039','green',2,3,270, {(3,3),(3,4)}),
                ('3039','green',2,7,270, {(3,7),(3,8)}),
                ('3039','green',12,3,90, {(12,3),(12,4)}),
                ('3039','green',12,7,90, {(12,7),(12,8)}),
                ('3040b','tan',4,9,180,{(4,9)}),
                ('3040b','tan',11,9,180,{(11,9)}),
                ('3040b','reddish brown',5,9,180,{(5,9)}),
                ('3040b','reddish brown',10,9,180,{(10,9)}),
                ('3040b','green',5,1,0,{(5,2)}),
                ('3040b','green',6,1,0,{(6,2)}),
                ('3040b','green',9,1,0,{(9,2)}),
                ('3040b','green',10,1,0,{(10,2)})],
            2: [('3040b','medium nougat',3,4,270,{(4,4)}),
                ('3040b','medium nougat',3,7,270,{(4,7)}),
                ('3040b','tan',5,8,180,{(5,8)}),
                ('3040b','tan',10,8,180,{(10,8)})],
            3: [('3040b','black',4,4,270,{(5,4)}),
                ('3040b','black',4,6,270,{(5,6)}),
                ('3040b','black',10,4,90,{(10,4)}),
                ('3040b','black',10,6,90,{(10,6)})],
        }
        for stem,col,px,pz,angle,covered in patches.get(level,[]):
            put(stem,col,px,pz,-24*level,angle)
            cells -= covered
        if level == 4:
            corners = [(6,3,270,5,3), (9,3,0,9,3),
                       (5,6,180,5,6), (10,6,90,9,6)]
            for px,pz,angle,cx,cz in corners:
                put('85080','light bluish gray',px,pz,-96,angle)
                cells -= {(cx+dx,cz+dz) for dx in (0,1) for dz in (0,1)}
        # Orange path across the front lip spills into the high red chute.
        if level == 4:
            put('3004','orange',7,7,-96)
            cells -= {(7,7),(8,7)}
        while cells:
            x,z = min(cells, key=lambda q:(q[1],q[0]))
            choices=[]
            for stem,(w,h) in rects.items():
                for angle,ww,hh in [(0,w,h),(90,h,w)]:
                    region={(x+dx,z+dz) for dx in range(ww) for dz in range(hh)}
                    if not region <= cells: continue
                    for rank,col in enumerate(palette):
                        qty=stock.get(stem,{}).get(col,0)
                        if stem == '3004' and col == 'light bluish gray': qty -= 4
                        if qty is not None and used[stem,col]>=qty: continue
                        # Reserve charred parts for the summit and the boulder.
                        if level < 2 and col in ('black','dark bluish gray'): continue
                        score=ww*hh*100-rank*5 + (10 if angle==0 else 0)
                        choices.append((score,stem,col,angle,region))
            if not choices:
                raise RuntimeError(f'Cannot tile ring {level}, cell {(x,z)}, remaining {cells}')
            _,stem,col,angle,region=max(choices,key=lambda q:q[0])
            put(stem,col,x,z,-24*level,angle)
            cells -= region

    # The upper lava falls two bricks, widens, and divides around the rock.
    for x in (6,8):
        put('3004','orange',x,9,-48)
    for x in (7,8):
        put('60481a','red',x,8,-72,180)
    # Both branches flank the boulder and arrive at the lagoon together.
    for x in (6,9):
        put('60481a','red',x,10,-24,180)

    # A tall, irregular, cool gray boulder is the unmistakable flow divider.
    put('3004','dark red',7,11,0)
    put('3004','light bluish gray',7,10,-24)
    put('3004','light bluish gray',7,11,-24)
    put('3004','light bluish gray',7,10,-48,90)
    put('85984','black',7,10,-72,270)
    put('85984','black',8,10,-48,90)

    # Spread the flow into the water with red banks and orange hot centers.
    for x in (6,9):
        put('3023b','orange',x,12,-8,90)
        put('85984','red',x,12,-16,90)
    # Ripple crests and a pale line of steam at the lava-water contact.
    put('3666','medium azure',2,15,-8)
    put('3666','medium azure',8,15,-8)
    put('3023b','dark azure',3,12,-8)
    put('3023b','dark azure',11,13,-8)
    put('3023b','dark azure',3,14,-8)
    put('3023b','dark azure',11,14,-8)
    put('3069b','white',7,13,-8)
    put('3069b','white',4,13,-8)
    put('3069b','white',10,12,-8)

    # Glowing bubbles sit inside the cavity, leaving the crater visibly open.
    put('3003','trans red',7,5,-72)
    put('59900','trans orange',7,5,-96)
    put('59900','trans orange',8,6,-96)
    put('6141','trans orange',7,8,-120)
    put('6141','trans orange',8,8,-120)
    put('6141','trans orange',9,9,-72)
    # Low vegetation frames the island rather than obscuring its geology.
    for x,z in ((0,3),(15,5),(14,0)):
        put('4727','bright green',x,z,0)
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=210, el=38)
