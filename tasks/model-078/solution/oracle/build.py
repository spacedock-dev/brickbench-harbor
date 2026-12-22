"""A round, well-fed gray rabbit, built with exact LEGO connections."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, parts, check, view

GRAY = 'light bluish gray'
WHITE = 'white'
FRONT = spin((1, 0, 0), 90)


class Builder:
    """Seat grid parts by their actual underside connectors, never their bounds."""
    def __init__(self, model):
        self.model = model
        self.studs = {}

    @staticmethod
    def key(pt, axis):
        return tuple(round(n, 7) for n in (*pt, *axis))

    def remember(self, p):
        for typ in ('stud', 'open'):
            for c in p.connectors(typ):
                self.studs[self.key(c.at, c.axis)] = c
        return p

    def put(self, stem, x=0, h=0, z=0, rot=ID, color=GRAY, ground=False, cantilever=False):
        pose = move(x, -h, z) @ rot
        for c in (*connectors(stem, 'hole'), *connectors(stem, 'tube'), *connectors(stem, 'post')):
            target = self.studs.get(self.key(pose(c.at), pose.dir(c.axis)))
            if target is not None and compatible(target, c):
                p = self.model.attach(stem, to=target, by=c, orient=rot, color=color)
                assert max(abs(a-b) for a,b in zip(p.pose.t, pose.t)) < 1e-6
                return self.remember(p)
        if not (ground or cantilever):
            raise ValueError(f'No support for {stem} at {x}, {h}, {z}')
        return self.remember(self.model.add(stem, pose=pose, color=color))

    def brick_rect(self, xmin, xmax, zmin, zmax, bottom, color=GRAY, cross=False):
        """Fill a stud-grid rectangle with common long bricks."""
        nx, nz = round((xmax-xmin)/20), round((zmax-zmin)/20)
        if cross:
            # Fill rotated; alternated courses lock the rows together.
            for i in range(0, nx, 2):
                w = min(2, nx-i)
                lengths = {1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'} if w == 1 else {1:'3004',2:'3003',3:'3002',4:'3001',6:'2456',8:'3007',10:'3006'}
                remaining = nz; start = zmin
                while remaining:
                    n = max(k for k in lengths if k <= remaining)
                    self.put(lengths[n], xmin+(i+w/2)*20, bottom+24, start+n*10, ID if w==2 and n==1 else spin(UP,90), color, cantilever=True)
                    start += n*20; remaining -= n
        else:
            for j in range(0, nz, 2):
                d = min(2, nz-j)
                lengths = {1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'} if d == 1 else {1:'3004',2:'3003',3:'3002',4:'3001',6:'2456',8:'3007',10:'3006'}
                remaining = nx; start = xmin
                while remaining:
                    n = max(k for k in lengths if k <= remaining)
                    self.put(lengths[n], start+n*10, bottom+24, zmin+(j+d/2)*20, spin(UP,90) if d==2 and n==1 else ID, color, cantilever=True)
                    start += n*20; remaining -= n


def belly(shade=WHITE, tail=False):
    """A broad domed oval with curved quarters and a tiled center."""
    m = Assembly('rounded gray back' if tail else 'white drooping belly')
    b = Builder(m)
    for x in (-80,0,80):
        b.put('3030',x=x,h=0,rot=spin(UP,90),color=shade,ground=True)
    for z in (-70,70):
        b.put('3460',h=8,z=z,color=shade)
    for x in (-90,90):
        b.put('3666',x=x,h=8,rot=spin(UP,90),color=shade)
        for z in (-70,70):
            b.put('3024',x=x,h=8,z=z,color=shade)
    # Staggered plates join the entire backing into one rigid panel.
    for h in (8,16):
        b.put('3036',h=h,color=shade)
    for x in (-40,40):
        for z in (-40,0,40):
            if tail and x == -40 and z == 40:
                b.put('3068b',x=-60,h=24,z=40,color=shade)
                seat = b.put('3022',x=-20,h=24,z=40,color=shade)
                tuft = m.attach('30367a',to=seat.stud[0],by=('hole',0),orient=ID,color=WHITE)
                m.attach('98138',to=tuft.open[0],by=('tube',0),color=WHITE)
            else:
                b.put('87079',x=x,h=24,z=z,color=shade)
    for x,z,a in [(80,-60,0),(80,60,90),(-80,60,180),(-80,-60,270)]:
        r = spin(UP,a)
        dx,_,dz = r((10,0,-10))
        b.put('76797',x=x+dx,h=24,z=z+dz,rot=r,color=shade)
    for x in (-60,-20,20,60):
        b.put('24309',x=x,h=24,z=90,rot=spin(UP,180),color=shade)
        b.put('24309',x=x,h=24,z=-90,color=shade)
    for z in (-40,0,40):
        b.put('24309',x=-110,h=24,z=z,rot=spin(UP,270),color=shade)
        b.put('24309',x=110,h=24,z=z,rot=spin(UP,90),color=shade)
    return m, m.children[1].hole.near((10 if tail else -10,8,10 if tail else -10))


def hanging_arm():
    m = Assembly('loose gray arm')
    b = Builder(m)
    base = b.put('3034',rot=spin(UP,90),ground=True)
    b.put('3020',h=8,rot=spin(UP,90))
    b.put('3022',h=16)
    # The high ends meet in the center; the thin ends taper towards wrist and shoulder.
    b.put('93606',h=24,z=-40)
    b.put('93606',h=24,z=40,rot=spin(UP,180))
    return m, base.hole.near((10,8,50))


def long_ear(right=False):
    m = Assembly('right long ear' if right else 'left long ear')
    b = Builder(m)
    base = b.put('14418',rot=spin(UP,90),ground=True)
    b.put('15573',h=8,rot=spin(UP,90))
    b.put('3022',h=16)
    b.put('3069b',h=24,z=10)
    for h in (56,96,136):
        brick = b.put('22885',h=h,z=-10)
        for row in (0,2):
            jumper = m.attach('15573',to=brick.open[row],by=('hole',0),orient=FRONT,color=GRAY)
            b.remember(jumper)
    # A narrow pink lining leaves a clean gray border down both sides.
    pink_rot = FRONT @ spin(UP,90)
    b.put('2431',h=76,z=-36,rot=pink_rot,color='light pink')
    for h in (26,126):
        b.put('24246',h=h,z=-36,rot=FRONT @ spin(UP,180 if h>50 else 0),color='light pink')
    b.put('37352',h=160,z=-10)
    return m, base.ball[0]


def face(m):
    lower = next(p for p in m.children if p.what == '30414' and p.pose.t[2] < 0)
    panel = m.attach('3031',to=lower.open[1],by=('hole',6),orient=FRONT,color=GRAY)
    # Plate 4x4 gives a regular 20-LDU face grid on the front.
    def stud(x,h):
        return panel.stud.near((x,-h,-68))
    for x in (-30,30):
        m.attach('98138p07',to=stud(x,370),by=('tube',0),orient=FRONT,color=WHITE)
        m.attach('37352',to=stud(x,350),by=('hole',2 if x<0 else 0),orient=FRONT,color=WHITE)
    nose_base = m.attach('15573',to=stud(-10,350),by=('hole',0),orient=FRONT,color=GRAY)
    m.attach('24246',to=nose_base.open[0],by=('hole',0),orient=FRONT @ spin(UP,180),color='light pink')
    # A printed curved smile sits immediately above two individual buck teeth.
    mouth = m.attach('3022',to=stud(-10,330),by=('hole',1),orient=FRONT,color='black')
    upper = mouth.stud.near((-10,-330,-76))
    m.attach('3069bp69',to=upper,by=('hole',0),orient=FRONT,color=GRAY)
    for x in (-10,10):
        tooth = m.attach('6141',to=mouth.stud.near((x,-310,-76)),by=('tube',0),orient=FRONT,color=WHITE)
        m.attach('24246',to=tooth.stud[0],by=('hole',0),orient=FRONT,color=WHITE)
    m.attach('3069b',to=stud(-10,370),by=('hole',0),orient=FRONT,color=GRAY)
    for x in (-30,30):
        m.attach('3069b',to=stud(x,310),by=('hole',0),orient=FRONT @ spin(UP,90),color=GRAY)


def build():
    m = Assembly('Bramble the very round rabbit')
    b = Builder(m)
    # Two broad feet and their short, sturdy legs.
    for x in (-100,100):
        b.put('3032',x=x,h=8,z=-40,rot=spin(UP,90),ground=True)
        b.put('3031',x=x,h=16,z=-20)
        b.put('3020',x=x,h=16,z=-80)
        for dx in (-20,20):
            b.put('93606',x=x+dx,h=40,z=-60)
        for dx in (-30,30):
            b.put('3069b',x=x+dx,h=24,z=0,rot=spin(UP,90))
        b.put('3003',x=x,h=40,z=0)
        b.put('3003',x=x,h=64,z=0)
        b.put('3022',x=x,h=72,z=0)
    # Lower haunches: a chamfered footprint followed by an expanding curved ring.
    b.brick_rect(-140,140,-40,40,72)
    b.brick_rect(-120,120,-60,-40,72)
    b.brick_rect(-120,120,40,60,72)
    b.brick_rect(-120,120,-40,40,96,cross=True)
    for x in (-130,130):
        for z in (-20,20):
            b.put('3660',x=x,h=120,z=z,rot=spin(UP,90 if x>0 else 270))
    for z in (-50,50):
        for x in (-100,-60,-20,20,60,100):
            b.put('3660',x=x,h=120,z=z,rot=ID if z<0 else spin(UP,180))
    # Wide middle of the body; interleaved courses make one rigid core.
    for bottom in (120,144,168,192):
        if bottom == 192:
            b.brick_rect(-140,140,-40,40,bottom,cross=True)
            for x in (-150,150):
                for z in (-30,-10,10,30):
                    if z == -10:
                        b.put('87087',x=x,h=216,z=z,rot=spin(UP,90 if x>0 else 270))
                    else:
                        b.put('3005',x=x,h=216,z=z)
        else:
            b.brick_rect(-160,160,-40,40,bottom,cross=bottom==144)
        # The center front course reserves one side-stud brick for the belly.
        if bottom == 144:
            b.brick_rect(-120,-20,-80,-40,bottom)
            b.brick_rect(20,120,-80,-40,bottom)
            b.put('11211',h=168,z=-70)
            b.put('3004',h=168,z=-50)
        else:
            b.brick_rect(-120,120,-80,-40,bottom)
        if bottom == 144:
            b.brick_rect(-120,120,40,60,bottom)
            b.brick_rect(-120,-20,60,80,bottom)
            b.brick_rect(20,120,60,80,bottom)
            b.put('11211',h=168,z=70,rot=spin(UP,180))
        else:
            b.brick_rect(-120,120,40,80,bottom)
    # Three sloping rings narrow the torso into rounded shoulders.
    for bottom,w,d in [(216,12,4),(240,10,2),(264,8,2)]:
        b.brick_rect(-w*10,w*10,-d*10,d*10,bottom,cross=True)
        for x in (-w*10-10,w*10+10):
            for z in range(-d*10+20,d*10,40):
                b.put('3039',x=x,h=bottom+24,z=z,rot=spin(UP,90 if x>0 else 270))
        for z in (-d*10-10,d*10+10):
            for x in range(-w*10+20,w*10,40):
                b.put('3039',x=x,h=bottom+24,z=z,rot=ID if z<0 else spin(UP,180))
    for x in (-80,80):
        b.put('15068',x=x,h=288,rot=spin(UP,90 if x>0 else 270))
    for x in (-70,70):
        b.put('49307',x=x,h=288,z=-30)
    for x in (-70,-50,-30,-10,10,30,50,70):
        b.put('49307',x=x,h=288,z=30)
    # Fit the heavy low oval to the front of the torso.
    panel, mount = belly()
    holder = next(p for p in m.children if p.what == '11211' and p.pose.t[2] < 0)
    m.attach(panel,to=holder.open[0],by=mount,orient=FRONT,color=WHITE)
    # Rounded arms hanging beside the immense torso.
    arm, arm_mount = hanging_arm()
    for holder in [p for p in m.children if p.what == '87087']:
        right = holder.pose.t[0] > 0
        orientation = spin(UP,90 if right else 270) @ FRONT
        m.attach(arm,to=holder.open[0],by=arm_mount,orient=orientation)
    rear, rear_mount = belly(GRAY,tail=True)
    rear_holder = next(p for p in m.children if p.what == '11211' and p.pose.t[2] > 0)
    rear_copy = m.attach(rear,to=rear_holder.open[0],by=rear_mount,orient=spin((1,0,0),-90))
    # Close the rear shoulder gap underneath the curved back.
    for slot,x in enumerate((-80,0,80)):
        reference = rear.children[slot].hole.near((x+30,8,-90))
        filler = m.attach('30414',to=rear_copy.connector(reference),by=('open',0),orient=spin(UP,180),color=GRAY)
        b.remember(filler)
        b.put('2431',x=x,h=276,z=70)

    # Small head set forward on the shoulders. The upper row carries the eyes.
    b.brick_rect(-60,60,-60,20,288,cross=True)
    b.brick_rect(-60,60,-60,20,312,cross=True)
    b.brick_rect(-60,60,-40,20,336,cross=True)
    b.put('30414',h=360,z=-50)
    for x in (-50,50):
        b.put('87087',x=x,h=360,z=-50)
    # Smooth forehead, with two sockets behind it for ears that gently fan out.
    b.put('3666',h=368,z=-30)
    for x in (-40,0,40):
        b.put('15068',x=x,h=360,z=-40)
    for x in (-40,40):
        b.put('3023',x=x,h=368,z=10)
        b.put('3004',x=x,h=392,z=10)
        joint = b.put('14417',x=x,h=400,z=10)
        m.attach('3069b',to=joint.open[0],by=('hole',0),orient=ID,color=GRAY)
        ear, socket = long_ear(right=x>0)
        m.attach(ear,to=joint.ball[0],by=socket,orient=spin((0,0,1),10 if x>0 else -10))
    b.put('3069b',h=368,z=10)
    # Face details mounted on the front: lively eyes, pink nose, smile, two teeth.
    face(m)
    return m

if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=18)
