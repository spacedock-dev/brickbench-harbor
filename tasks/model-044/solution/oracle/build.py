"""Brick-built porcelain toilet creature, on a tiled bathroom display base."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, measure, check, view, compatible

WHITE = 'white'
SKIN = 'light nougat'
HAIR = 'dark brown'
FRONT = spin((1, 0, 0), 90)

class Builder:
    """Seat a planned grid placement on an existing exact connector."""
    def __init__(self, model):
        self.m = model
        self.studs = {}
    def put(self, stem, x, y, z, color=WHITE, orient=ID):
        pose = move(x, y, z) @ orient
        for c in connectors(stem):
            if c.type not in ('hole', 'tube', 'post'):
                continue
            pt = pose(c.at)
            key = tuple(round(v, 5) for v in pt)
            for target in self.studs.get(key, []):
                if compatible(target, c):
                    p = self.m.attach(stem, to=target, by=c, orient=orient, color=color)
                    assert max(abs(a-b) for a,b in zip(p.pose.t, pose.t)) < .001
                    self.register(p)
                    return p
        if self.m.children:
            raise ValueError(f'No support for {stem} at {x,y,z}')
        p = self.m.add(stem, pose=pose, color=color)
        self.register(p)
        return p
    def register(self, p):
        for typ in ('stud', 'open'):
            for c in p.connectors(typ):
                self.studs.setdefault(tuple(round(v,5) for v in c.at), []).append(c)
    def centered(self, stem, x, y, z, color=WHITE, angle=0):
        rot = spin(UP, angle)
        # Horizontal bounding center, including asymmetric corner origins.
        lo, hi = measure(stem)
        center = ((lo[0]+hi[0])/2, 0, (lo[2]+hi[2])/2)
        cx, _, cz = rot(center)
        return self.put(stem, x-cx, y, z-cz, color, rot)

def make_head():
    m = Assembly('Grinning human head')
    b = Builder(m)
    anchor = b.put('3031', 0, -8, 0, SKIN)  # 4 x 4 jaw base
    for z in (-20,20):
        b.put('3001',0,-32,z,SKIN)
    b.put('3032',0,-40,0,SKIN)  # cheeks widen to 6 studs
    face = {}
    # Six-stud face; the rear has interlocking conventional brickwork.
    for y in (-64,-88,-112,-136):
        if y == -64:
            face['mouth'] = b.put('30414',0,y,-30,SKIN)
            for x in (-50,50): b.put('3005',x,y,-30,SKIN)
        elif y == -88:
            face['cheeks'] = [b.put('87087',x,y,-30,SKIN) for x in (-50,50)]
            b.put('3010',0,y,-30,SKIN)
        elif y == -112:
            face['nose'] = b.put('11211',0,y,-30,SKIN)
            for x in (-40,40): b.put('3004',x,y,-30,SKIN)
        elif y == -136:
            face['eyes'] = [b.put('11211',x,y,-30,SKIN) for x in (-40,40)]
            b.put('3004',0,y,-30,SKIN)
        else:
            b.put('3009',0,y,-30,SKIN)
        if y == -112:
            face['ears'] = [b.put('87087',x,y,-10,SKIN,spin(UP,angle)) for x,angle in ((-50,270),(50,90))]
            b.put('3010',0,y,-10,SKIN)
        elif y == -136:
            for x in (-50,50): b.put('3005',x,y,-10,HAIR)
            b.put('3010',0,y,-10,SKIN)
        else:
            b.put('3009',0,y,-10,SKIN)
        b.put('2456',0,y,20,HAIR if y == -136 else SKIN)
    # An interlocked spacing course joins the fringe and back of the hair.
    b.put('3666',0,-144,-30,SKIN)
    b.put('3710',0,-144,-10,SKIN)
    for x in (-50,50): b.put('3024',x,-144,-10,HAIR)
    b.put('3795',0,-144,20,HAIR)
    brows = [b.put('11211',x,-168,-30,SKIN) for x in (-40,40)]
    b.put('3004',0,-168,-30,SKIN)
    for x in (-50,50): b.put('3005',x,-168,-10,HAIR)
    b.put('3010',0,-168,-10,SKIN)
    b.put('2456',0,-168,20,HAIR)
    # Curved teeth reveal the dark mouth along a broad smiling outline.
    mouth = m.attach('3020',to=face['mouth'].open[0],by=('hole',0),orient=FRONT,color='black')
    for x in (-30,-10,10,30):
        t = mouth.stud.near((x,-74,-48))
        m.attach('24246',to=t,by=('hole',0),orient=FRONT,color=WHITE)
    for x in (-30,-10,10,30):
        t = mouth.stud.near((x,-54,-48))
        if abs(x)==30:
            m.attach('25269',to=t,by=('hole',0),orient=FRONT @ spin(UP,270 if x<0 else 0),color=WHITE)
        else:
            m.attach('3070b',to=t,by=('hole',0),orient=FRONT,color=WHITE)
    # A curved, projecting human nose between the eyes.
    nose_mount = m.attach('3794b',to=face['nose'].open[0],by=('hole',0),orient=FRONT,color=SKIN)
    m.attach('11477',to=nose_mount.open[0],by=('hole',1),orient=FRONT,color=SKIN)
    for holder in face['cheeks']:
        m.attach('11477',to=holder.open[0],by=('hole',1),orient=FRONT,color=SKIN)
    for holder, angle, hole in zip(face['ears'],(-90,90),(0,2)):
        m.attach('37352',to=holder.open[0],by=('hole',hole),orient=spin((0,0,1),angle),color=SKIN)
    for holder, idx, hole in zip(face['eyes'], (0,1), (0,1)):
        eye = m.attach('3794b',to=holder.open[idx],by=('hole',hole),orient=FRONT,color=WHITE)
        m.attach('98138',to=eye.open[0],by=('tube',0),orient=FRONT,color='black')
    for holder, idx, hole in zip(brows, (0,1), (0,2)):
        m.attach('3069b',to=holder.open[idx],by=('hole',hole),orient=FRONT,color=HAIR)
    # A convex hair cap, supported under both ends of each curved slope.
    b.put('3032',0,-176,0,HAIR)
    b.put('3795',0,-184,0,HAIR)
    for x in (-50,-30,-10,10,30,50):
        b.put('11477',x,-176,-20,HAIR)
        b.put('11477',x,-176,20,HAIR,spin(UP,180))
    return m, anchor.hole.near((-10,0,-10))

def build():
    model = Assembly('The porcelain grinner')
    b = Builder(model)
    b.put('91405',0,0,0,'dark bluish gray')
    # Bathroom floor, with a calm two-tone tile pattern around the pedestal.
    for x in range(-140,141,40):
        for z in range(-140,141,40):
            if -20 <= x <= 20 and -80 <= z <= 100:
                continue
            b.put('3068b',x,-8,z,'light bluish gray' if ((x+140)//40+(z+140)//40)%2 == 0 else 'very light bluish gray')
    for z in (50,110): b.put('2431',0,-8,z,'light bluish gray')
    b.put('3032',0,-8,-20,WHITE,spin(UP,90))
    for y in (-32,-56):
        for z in (-60,-20,20): b.put('3001',0,y,z)
    # Cistern support integrated with the foot.
    for y in (-24,-48,-72,-96):
        b.put('3001',0,y,80)
    b.put('3958',0,-64,-20)
    # Inverted slopes flare the pedestal into a hollow eight-stud bowl.
    for x,angle in ((-50,270),(50,90)):
        for z in (-60,-20,20): b.put('3660',x,-88,z,WHITE,spin(UP,angle))
    for x in (-20,20):
        b.put('3660',x,-88,-70)
        b.put('3660',x,-88,30,WHITE,spin(UP,180))
    # Basin floor and blue water below the seat opening.
    b.put('3031',0,-72,-20)
    b.put('3003',0,-96,-20)
    b.put('3022',0,-104,-20,'medium azure')
    for x in (-30,30):
        for z in (-50,-30,-10,10): b.put('98138',x,-80,z,'trans light blue')
    for x in (-10,10):
        for z in (-50,10): b.put('98138',x,-80,z,'trans light blue')
    # Rounded four-corner bowl wall, with a four-by-four clear opening.
    for x in (-60,60): b.put('3001',x,-112,-20,WHITE,spin(UP,90))
    for z in (-80,40): b.put('3001',0,-112,z)
    corner_positions = ((-60,-80,270),(60,-80,0),(60,40,90),(-60,40,180))
    corners=[]
    for x,z,angle in corner_positions:
        corners.append(b.centered('3063b',x,-112,z,WHITE,angle))
    # A fine gray reveal under a smooth white porcelain seat.
    for x in (-60,60): b.put('3020',x,-120,-20,'light bluish gray',spin(UP,90))
    for z in (-80,40): b.put('3020',0,-120,z,'light bluish gray')
    for (x,z,angle), wall in zip(corner_positions, corners):
        # Small round bumpers support the curved corners of the seat.
        for stud in wall.stud:
            cap = model.attach('6141',to=stud,by=('tube',0),orient=ID,color='light bluish gray')
            b.register(cap)
        b.centered('27925',x,-128,z,WHITE,angle)
    for x in (-60,60): b.put('87079',x,-128,-20,WHITE,spin(UP,90))
    for z in (-80,40): b.put('87079',0,-128,z)
    # Tall porcelain cistern at the rear; flat chrome flush button on its front.
    b.put('3007',0,-120,80)
    for y in (-144,-168,-192,-216):
        if y == -192:
            flush = b.put('11211',-60,y,70)
            b.put('3009',20,y,70)
            b.put('3008',0,y,90)
            model.attach('3069b',to=flush.open[0],by=('hole',0),orient=FRONT,color='light bluish gray')
        else:
            b.put('3007',0,y,80)
    b.put('3020',-40,-224,80)
    b.put('3020',40,-224,80)
    for x in (-40,40): b.put('87079',x,-232,80)
    # A long cylindrical flesh-colored neck rises visibly from inside the bowl.
    neck = b.put('3941',0,-128,-20,SKIN)
    for y in range(-152,-321,-24): neck = b.put('3941',0,y,-20,SKIN)
    head, head_base = make_head()
    model.attach(head,to=neck.stud[0],by=head_base,orient=ID)
    return model

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=18, width=1200, height=1200)
