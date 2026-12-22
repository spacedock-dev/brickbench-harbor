"""Corner Stop: a compact convenience store with a lift-off roof."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, measure, check, view, parts


def build():
    m = Assembly('Corner Stop convenience store')
    tops = {}

    def register(p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                if tuple(round(v, 6) for v in c.axis) == (0., 1., 0.):
                    tops[tuple(round(v, 6) for v in c.at)] = c
        return p

    def put(stem, x, z, bottom, col, turn=0):
        """Place by the lower-left footprint stud, seated on a real connector."""
        r = spin(UP, turn) if turn else ID
        holes = [c for c in connectors(stem, 'hole') if tuple(c.axis) == (0., 1., 0.)]
        if not holes:
            holes = [c for c in connectors(stem, 'tube') if tuple(c.axis) == (0., 1., 0.)]
        coords = [r(c.at) for c in holes]
        minx = min(v[0] for v in coords)
        minz = min(v[2] for v in coords)
        # The source's first bottom connector gives a reproducible, exact seating point.
        c = holes[0]
        q = r(c.at)
        target = (round(x*20 + q[0]-minx, 6), round(bottom, 6), round(z*20 + q[2]-minz, 6))
        for candidate, point in zip(holes, coords):
            key = (round(x*20 + point[0]-minx,6), round(bottom,6), round(z*20 + point[2]-minz,6))
            if key in tops:
                c, target = candidate, key
                break
        if target in tops:
            p = m.attach(stem, to=tops[target], by=(c.type, c.index), orient=r, color=col)
        else:
            # Only foundation plates may start without a supporting connector.
            if bottom != 8:
                raise ValueError(f'Unsupported {stem}: {target}')
            p = m.add(stem, pose=move(x*20-minx, bottom-q[1], z*20-minz) @ r, color=col)
        return register(p)

    # Two interlocked plate courses make a stiff 32 x 24 display base.
    for x in (0,16):
        put('91405', x,0,8,'dark bluish gray')
        put('3027', x,16,8,'dark bluish gray')
        put('4282', x,22,8,'dark bluish gray') # 2 x 16
    for z in range(0,24,4):
        for x in range(0,32,8):
            put('3035',x,z,0,'light bluish gray') # 4 x 8

    # Pavement: a short six-stud-wide sidewalk with a contrasting curb.
    reserved = {(2,3),(3,3),(2,4),(3,4), (28,3),(29,3),(28,4),(29,4)}
    for x in range(32):
        put('3070b',x,0,-8,'dark bluish gray')
    for x in range(0,32,2):
        put('3069b',x,1,-8,'light bluish gray')
    for z in (2,4):
        for x in range(0,32,2):
            # Leave inset anchoring points for the two pavement accessories.
            if any((xx,zz) in reserved for xx in (x,x+1) for zz in (z,z+1)):
                for xx in (x,x+1):
                    for zz in (z,z+1):
                        if (xx,zz) not in reserved:
                            put('3070b',xx,zz,-8,'light bluish gray')
            else:
                put('3068b',x,z,-8,'light bluish gray')
    # Tiled apron along the other three edges.
    for x in (0,31):
        for z in range(6,24): put('3070b',x,z,-8,'dark bluish gray')
    for z in (22,23):
        for x in range(1,31): put('3070b',x,z,-8,'dark bluish gray')

    # Shop floor, with studs left beneath all counters and shelving.
    furniture = set()
    for x in range(3,29):
        for z in (18,19): furniture.add((x,z))
    for x in range(4,10):
        for z in range(10,14): furniture.add((x,z))
    for x in range(21,27):
        for z in range(10,14): furniture.add((x,z))
    for z in range(7,21):
        for x in range(2,30):
            if (x,z) not in furniture:
                put('3070b',x,z,-8,'white' if (x//2+z//2)%2 == 0 else 'light bluish gray')

    # Seven tan courses. Alternate bonds on the side and rear walls.
    for course in range(7):
        bottom = -8-course*24
        for x in range(1,31):
            if x in (1,2,11,20,29,30):
                put('3005',x,6,bottom,'tan')
            elif course == 0 and (3 <= x <= 10 or 21 <= x <= 28):
                put('3005',x,6,bottom,'tan')
        for x in (1,30):
            z = 7
            if course % 2:
                put('3005',x,z,bottom,'tan'); z += 1
            while z+1 <= 20:
                put('98283' if course in (0,2,4) else '3004',x,z,bottom,'tan',90)
                z += 2
            if z <= 20: put('3005',x,z,bottom,'tan')
        x = 1
        if course % 2:
            put('3005',x,21,bottom,'tan'); x += 1
        while x+1 <= 30:
            put('98283' if course in (0,2,4) else '3004',x,21,bottom,'tan'); x += 2
        if x <= 30: put('3005',x,21,bottom,'tan')

    # Four integrated blue-glazed shop windows, framed in white.
    for x in (3,7,21,25):
        put('6160c01',x,6,-32,'white')
    # Paired glass entry doors, with their hinges at the outside edges.
    left = put('60596',12,6,-8,'white')
    right = put('60596',16,6,-8,'white')
    d1 = m.attach('60616a',to=left.hinge[0],by=('hinge',0),orient=ID,color='trans clear')
    d2 = m.attach('60616a',to=right.hinge[1],by=('hinge',0),orient=spin(UP,180),color='trans clear')
    for door in (d1,d2):
        # A small silver knob on the outward face.
        handle = door.open[0] if door is d1 else door.open[1]
        m.attach('98138',to=handle,by=('tube',0),color='light bluish gray')
    for x in (12,16): put('3010',x,6,-152,'tan')

    # Full lintel and thin white separator, then two bold colored bands.
    for bottom,stem,col in [(-176,'3004','tan'),(-200,'3023','white'),(-208,'3004','green'),(-232,'3004','orange')]:
        for x in range(1,31,2): put('3022' if col == 'white' else stem,x,5 if col == 'white' else 6,bottom,col)
        for x in (1,30):
            for z in range(7,21,2):
                put(stem,x,z,bottom,col if z == 7 else ('white' if col == 'white' else 'tan'),90)
        for x in range(1,31,2): put(stem,x,21,bottom,'white' if col == 'white' else 'tan')

    # A slightly projecting canopy repeats both bands in a crisp two-stud fascia.
    sign_mount = None
    for x in range(1,31,2):
        put('3004',x,5,-208,'green')
        p = put('11211' if x in (13,17) else '3004',x,5,-232,'orange')
        if x == 13: sign_mount = p
    # Silver lettering on green tiles, centered on a white rectangular badge.
    badge = Assembly('MINIMART sign')
    backing = badge.add('3034',color='white')
    for i, letter in enumerate('minimart'):
        jumper = badge.attach('3794b',to=backing.stud[2*i],by=('hole',0),orient=spin(UP,90),color='white')
        badge.attach('3070bpt'+letter,to=jumper.open[0],by=('hole',0),orient=ID,color='dark green')
    m.attach(badge,to=sign_mount.open[0],by=backing.hole[3],orient=spin((1,0,0),90))

    # Back-wall shelving, stocked in three rows with colorful jars and packages.
    for start in (3,9,15,21,27):
        width = 2 if start == 27 else 4
        for x in (start,start+width-1):
            put('3005',x,19,-8,'white')
        shelfstem = '3020' if width == 4 else '3022'
        for level in (-32,-88):
            # Supports on the rear edge and shelves extending toward the aisle.
            put(shelfstem,start,18,level,'white')
            for x in range(start,start+width):
                put('3005',x,18,level-8,('orange','bright light blue','red','yellow','green')[x%5])
                put('3070b',x,18,level-32,'white')
            for x in (start,start+width-1):
                put('3005',x,19,level-8,'white')
                if level == -32: put('3005',x,19,-64,'white')

    # Checkout counter, magazine pile and register.
    for x in range(4,10,2):
        for z in (10,12):
            put('3003',x,z,-8,'dark green')
            put('3003',x,z,-32,'dark green')
            put('3022',x,z,-56,'white')
    put('3039p13',4,11,-64,'light bluish gray')
    put('3068bpt3',8,10,-64,'white')
    for x in range(6,8):
        for z in range(10,14): put('3070b',x,z,-64,'white')
    for x,z in ((4,10),(5,10),(4,13),(5,13),(8,12),(9,12),(8,13),(9,13)):
        put('3070b',x,z,-64,'white')

    # Low island of packaged food, visible through the right glazing.
    for x in (21,23,25):
        for z in (10,12):
            put('3003',x,z,-8,'tan')
            put('3022',x,z,-32,'white')
            put('3068bp79' if x == 21 else '3068bp25',x,z,-40,'white')

    # Two pavement accessories: lidded waste bin and a newspaper dispenser.
    put('6143',2,3,-8,'dark green')
    put('6143',2,3,-32,'dark green')
    put('4150',2,3,-56,'dark bluish gray')
    put('3003',28,3,-8,'orange')
    dispenser = put('11211',28,3,-32,'orange')
    put('3004',28,4,-32,'orange')
    put('3022',28,3,-56,'orange')
    put('3068b',28,3,-64,'orange')
    m.attach('3068bpt3',to=dispenser.open[0],by=('hole',0),orient=spin((1,0,0),90),color='white')

    # Roof slab supported by all four walls; crosswise panels close the box.
    for x in (0,16):
        put('91405',x,5,-256,'dark bluish gray')
        put('4282',x,21,-256,'dark bluish gray')
    # Smooth tan coping around the flat dark-gray roof.
    for z in (5,22):
        for x in range(0,32,4): put('2431',x,z,-264,'tan')
    for x in (0,31):
        for z in range(6,22,2): put('3069b',x,z,-264,'tan',90)
    # Smooth roof field, keeping exposed studs under the HVAC and a utility vent.
    roof_reserved = {(x,z) for x in range(19,27) for z in range(13,17)} | {(6,17),(7,17),(6,18),(7,18)}
    for z in range(6,22):
        for x in range(1,31):
            if (x,z) not in roof_reserved:
                put('3070b',x,z,-264,'dark bluish gray')

    # Boxy rooftop air-conditioning plant with two fan caps and louvered sides.
    for x in (19,23): put('3031',x,13,-264,'black')
    for course in range(2):
        bottom=-272-course*24
        for x in range(19,27,2):
            put('2877',x,13,bottom,'light bluish gray')
            put('2877',x,16,bottom,'light bluish gray')
        for z in (14,15):
            for x in range(19,27,2): put('3004',x,z,bottom,'light bluish gray')
    for x in (19,23): put('3031',x,13,-320,'light bluish gray')
    for x in (20,24): put('4150psc',x,14,-328,'black')
    for x in range(19,27,2):
        put('2412b',x,13,-328,'dark bluish gray')
        put('2412b',x,16,-328,'dark bluish gray')
    for x in (19,22,23,26):
        for z in (14,15): put('3070b',x,z,-328,'light bluish gray')
    # Small secondary extractor cap.
    put('6143',6,17,-264,'light bluish gray')
    put('4150p01',6,17,-288,'dark bluish gray')
    return m


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=30,el=28,width=1600,height=1000)
