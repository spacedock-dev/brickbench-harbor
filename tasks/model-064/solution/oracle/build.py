"""Oversized grinning orange on a tiled kitchen counter."""
from math import sqrt
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, parts, check, view

X = (1, 0, 0)
FRONT = spin(X, 90)

class Grid:
    """Seat authored parts on an existing matching stud whenever possible."""
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}
    def remember(self, occurrence):
        for kind in ('stud', 'open'):
            for c in getattr(occurrence, kind):
                self.studs[tuple(round(v, 6) for v in c.at)] = c
        return occurrence
    def put(self, stem, x=0, y=0, z=0, color='orange', orient=ID):
        pose = move(x, y, z) @ orient
        for c in (*connectors(stem, 'hole'), *connectors(stem, 'tube')):
            p = pose(c.at)
            target = self.studs.get(tuple(round(v, 6) for v in p))
            if target is not None:
                return self.remember(self.a.attach(stem, to=target, by=c, orient=orient, color=color))
        return self.remember(self.a.add(stem, pose=pose, color=color))

BRICKS_2 = {2:'3003', 4:'3001', 6:'2456', 8:'3007', 10:'3006'}

def face():
    a = Assembly('The enormous grin')
    g = Grid(a)
    bases = []
    # Four curved quadrants give the peel a continuous rounded outline.
    for x,z,angle in ((60,60,90),(-60,60,180),(-60,-60,270),(60,-60,0)):
        bases.append(g.put('6003',x=x,z=z,orient=spin(UP,angle)))
    for x,z,angle in ((60,60,90),(-60,60,180),(-60,-60,270),(60,-60,0)):
        g.put('6003',x=x,y=-8,z=z,orient=spin(UP,angle))
    # Rolled edges soften the front-to-side transition.
    for x in (-20,20):
        g.put('15068',x=x,y=-8,z=100,orient=spin(UP,180))
        g.put('15068',x=x,y=-8,z=-100)
    for x,angle in ((-110,270),(110,90)):
        for z in (-30,-10,10,30):
            g.put('54200',x=x,y=-8,z=z,orient=spin(UP,angle))

    # A curved mouth rises at both corners, with a continuous rounded lower edge.
    mouth = [g.put('4477',y=-16,z=10,color='black')]
    mouth.append(g.put('30565',x=-60,y=-16,z=-40,color='black',orient=spin(UP,270)))
    mouth.append(g.put('30565',x=60,y=-16,z=-40,color='black'))
    mouth.append(g.put('3020',y=-16,z=-40,color='black',orient=spin(UP,90)))
    cells = sorted({(round(c.at[0]),round(c.at[2])) for p in mouth for c in p.stud})
    for x,z in cells:
        tooth = (z in (10,-10) and abs(x)<=70) or (z in (-50,-70) and abs(x)<=30) or (z==-50 and abs(x)==50)
        if tooth:
            # Dark supports leave gaps around each tooth's rounded end.
            g.put('3024',x=x,y=-24,z=z,color='black')
        else:
            boundary = z<0 and abs(x)>20 and ((abs(x)-20)**2+z*z)>3600
            g.put('98138' if boundary else '3070b',x=x,y=-24,z=z,color='black')
    for x in range(-70,71,20):
        g.put('1126',x=x,y=-32,z=0,color='white',orient=spin(UP,90))
    for x in (-30,-10,10,30):
        g.put('1126',x=x,y=-32,z=-60,color='white',orient=spin(UP,90))
    for x in (-50,50):
        g.put('98138',x=x,y=-32,z=-50,color='white')

    # Oval whites and layered hazel irises make the gaze recognizably humanlike.
    for cx in (-50,50):
        g.put('3021',x=cx,y=-16,z=60,color='white')
        for edge in (-20,20):
            g.put('1126',x=cx+edge,y=-24,z=60,color='white',orient=spin(UP,90))
        jumper = g.put('3794b',x=cx,y=-24,z=60,color='white',orient=spin(UP,90))
        iris = a.attach('18674',to=jumper.open[0],by=('tube',0),orient=ID,color='dark tan')
        a.attach('98138pz1',to=iris.open[0],by=('tube',0),orient=ID,color='black')
        # Slim orange eyelids, with no separate eyebrows or nose.
        for x in (cx-20,cx,cx+20):
            if abs(x)==30: continue
            g.put('54200',x=x,y=-8,z=90,orient=spin(UP,180))
    return a, bases[2].hole.near((-30,8,-90))


def rear_peel():
    a = Assembly('Rounded rear peel')
    g = Grid(a)
    bases = []
    for x,z,angle in ((40,40,90),(-40,40,180),(-40,-40,270),(40,-40,0)):
        bases.append(g.put('30565',x=x,z=z,orient=spin(UP,angle)))
    # Cross-bonding central skin joins the four curved quadrants.
    g.put('3031',y=-8)
    for x,z,angle in ((0,60,180),(0,-60,0),(-60,0,270),(60,0,90)):
        g.put('15068',x=x,z=z,orient=spin(UP,angle))
    return a,bases[0].hole.near((30,8,30))


def build():
    scene = Assembly('Orange you glad - kitchen counter')
    g = Grid(scene)
    # Thick, compact countertop slab, with a warm wooden fascia.
    g.put('91405', y=40, color='dark bluish gray')
    for z in range(-140, 141, 40):
        for x in (-80,80):
            g.put('3007', x=x,y=16,z=z,color='dark tan')
    g.put('91405', y=8, color='light bluish gray')
    # Pale tiled worktop. The hidden orange footprint keeps its mounting studs.
    for z in range(-140, 141, 40):
        for x in range(-140,141,40):
            hidden = abs(x)<=60 and -80<=z<=80
            if not hidden and z != 140:
                g.put('3068b',x=x,y=0,z=z,color='white' if ((x+z)//40)%4 else 'light bluish gray')

    for x in (-120,-40,40,120):
        g.put('2431',x=x,y=0,z=130,color='white')

    # Short subway-tile backsplash along the rear edge.
    for x in (-120,-40,40,120):
        g.put('3710',x=x,y=0,z=150,color='dark bluish gray')
        g.put('30414',x=x,y=-24,z=150,color='dark bluish gray')
        g.put('30414',x=x,y=-48,z=150,color='dark bluish gray')
        g.put('2431',x=x,y=-56,z=150,color='light bluish gray')
    # Staggered subway tiles with narrow gray grout lines.
    targets = [c for c in g.studs.values() if abs(c.at[2]-140)<1e-6 and c.axis[2]>.99]
    for row_y in sorted({round(c.at[1]) for c in targets}):
        row = sorted((c for c in targets if round(c.at[1])==row_y),key=lambda c:c.at[0])
        if row_y == -38:
            scene.attach('3070b',to=row.pop(0),by=('hole',0),orient=FRONT,color='white')
            end = row.pop()
            scene.attach('3070b',to=end,by=('hole',0),orient=FRONT,color='white')
        for c in row[::2]:
            scene.attach('3069b',to=c,by=('hole',0),orient=FRONT,color='white')

    # Low hidden orange mounting plates, flush with the worktop tiles.
    g.put('3032', y=0,z=0)
    g.put('3710', y=0,z=-70)
    for x in range(-70,71,20):
        for z in range(-70,71,20):
            occupied = (abs(x)<60 and abs(z)<40) or (abs(x)<40 and z==-70)
            if not occupied:
                g.put('3070b',x=x,y=0,z=z,color='white')

    # A rear hemispherical body. Each tier is a circular horizontal section.
    # The front is reserved for the wide SNOT face rather than buried by bricks.
    for level, diameter in enumerate((6,8,10,12,12,12,10,8,6)):
        radius = diameter/2
        y = -24*(level+1) - (8 if level >= 3 else 0) - (8 if level >= 6 else 0)
        for z in range(-40, 81, 40):
            if level >= 7 and z >= 0: continue
            zz = z/20
            if abs(zz)+0.6 > radius:
                continue
            width = 2*int(sqrt(max(0,radius*radius-zz*zz)))
            width = min(diameter, max(2,width))
            if width % 2: width-=1
            if width == 12:
                g.put('3006',y=y,z=z)
                for side in (-1,1):
                    holder = g.put('11211',x=side*110,y=y,z=z,orient=spin(UP,90 if side>0 else 270))
                    side_orient = spin((0,0,1),90 if side>0 else -90) @ spin(UP,90)
                    scene.attach('3023',to=holder.open[0],by=('hole',0),orient=side_orient,color='orange')
            elif level in (3,4,5) and z==80:
                g.put('3008',y=y,z=70)
                g.put('3004',x=-60,y=y,z=90)
                g.put('3004',x=60,y=y,z=90)
                back_holder = g.put('30414' if level==3 else '3010',y=y,z=90,orient=spin(UP,180))
                if level==3: rear_anchor = back_holder.open[0]
            else:
                g.put(BRICKS_2[width],y=y,z=z)
        if level == 2:
            g.put('3035',y=y-8,z=20,orient=spin(UP,90))
        if level == 5:
            g.put('2445',y=y-8,z=0)
            g.put('3832',y=y-8,z=-40)
            g.put('3832',y=y-8,z=40)
            g.put('3034',y=y-8,z=80)
    back, back_hole = rear_peel()
    scene.attach(back,to=rear_anchor,by=back_hole,orient=spin(X,-90))
    # Two quarter domes complete the curved crown behind the face.
    g.put('49612',x=10,y=-248,z=10,orient=spin(UP,90))
    g.put('49612',x=-10,y=-248,z=10,orient=spin(UP,180))
    cap = g.put('3794b',y=-256,z=10,color='orange')
    scene.attach('98138',to=cap.open[0],by=('tube',0),orient=ID,color='dark tan')
    # Small slopes roll the exposed tier edges into the round peel.
    for y,z,xs in ((-160,0,(110,)),(-160,-40,(90,)),(-160,40,(90,)),(-160,80,(70,)),(-184,0,(90,)),(-184,-40,(70,)),(-208,-40,(50,))):
        for xx in xs:
            for side in (-1,1):
                for zz in (z-10,z+10):
                    g.put('54200',x=side*xx,y=y,z=zz,orient=spin(UP,90 if side>0 else 270))
    for x in (-50,-30,-10,10,30,50):
        g.put('54200',x=x,y=-184,z=90,orient=spin(UP,180))
    # Central side-stud wall: six registered 40 LDU courses support all face rows.
    wall = []
    for y in range(-40,-241,-40):
        for x in (-20,20):
            wall.append(g.put('22885',x=x,y=y,z=-70))
    f, anchor = face()
    scene.attach(f,to=wall[0].open.near((-30,-30,-80)),by=anchor,orient=FRONT)
    return scene

if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=20, el=18)
