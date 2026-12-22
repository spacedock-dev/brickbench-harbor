"""The Pickle Cruiser: a brick-built burger convertible, with two cartoon riders."""
from brickagent import Assembly, ID, UP, Occurrence, connectors, compatible, move, spin, check, view, parts
from pathlib import Path
import numpy as np


class Grid:
    """Seat grid-built pieces by a real connector, retaining the authored joins."""
    def __init__(self, model):
        self.model = model
        self.studs = {}

    def register(self, p):
        for typ in ('stud', 'open'):
            for c in p.connectors(typ):
                self.studs.setdefault(tuple(round(v, 6) for v in c.at), []).append(c)
        return p

    def put(self, stem, x, y, z, color, rot=ID):
        pose = move(x, y, z) @ rot
        ghost = Occurrence(None, stem, pose)
        for h in ghost.connectors('hole') + ghost.connectors('tube'):
            key = tuple(round(v, 6) for v in h.at)
            for target in self.studs.get(key, []):
                source = connectors(stem)[h.native_index]
                if compatible(target, source) and np.dot(target.axis, h.axis) > .999:
                    return self.register(self.model.attach(stem, to=target, by=source, orient=rot, color=color))
        return self.register(self.model.add(stem, pose=pose, color=color))


def rounded_layer(g, y, col, brick=False):
    """16-stud footprint, with four genuine radius-four rounded corners."""
    corner = '2577' if brick else '30565'
    # Each corner has its inner circle center at (+/-80, +/-80).
    for angle in (0, 90, 180, 270):
        r = spin((0, 1, 0), angle)
        v = r.matrix[:3, :3] @ np.array((80, 0, -80) if brick else (120, 0, -120))
        g.put(corner, v[0], y, v[2], col, r)
    if brick:
        g.put('4204', 0, y, 0, col, spin(UP, 90))
        for x in (-120, 120):
            for z in (-60, -20, 20, 60):
                g.put('3001', x, y, z, col)
    else:
        g.put('92438', 0, y, 0, col, spin(UP, 90))
        for x in (-120, 120):
            g.put('3035', x, y, 0, col, spin(UP, 90))


def pickle_wheel():
    m = Assembly('pickle wheel')
    g = Grid(m)
    rim = g.put('18897', 0, 0, 0, 'dark green')
    g.put('11213', 0, -8, 0, 'green')
    g.put('60474', 0, -16, 0, 'lime')
    # Six cream-colored seeds ring a tiny green center, all real stud connections.
    for x, z, ang in [(-30,-10,0),(-10,-30,90),(10,-30,90),(30,10,0),(10,30,90),(-10,30,90)]:
        g.put('24246', x, -24, z, 'tan', spin(UP, ang))
    for x,z in [(-10,-10),(10,-10),(-10,10),(10,10)]:
        g.put('98138', x,-24,z,'yellowish green')
    return m, rim.socket[4]


def sponge():
    m = Assembly('yellow sponge driver')
    g = Grid(m)
    foot = g.put('3020', 0, 0, 0, 'reddish brown')
    # Seated trouser block, shirt collar, and rectangular yellow sponge body.
    g.put('3001', 0,-24,0,'reddish brown')
    g.put('3020', 0,-32,0,'white')
    front, rear = [], []
    for level in range(3):
        y = -56 - 24*level
        for x in (-20,20):
            front.append(g.put('11211',x,y,-10,'yellow'))
            rear.append(g.put('11211',x,y,10,'yellow',spin(UP,180)))
    g.put('3068b',-20,-112,0,'yellow')
    g.put('3068b',20,-112,0,'yellow')
    # Front is -Z. Eyes are printed round tiles; the pores are colored discs.
    bottom, middle, top = front[:2], front[2:4], front[4:6]
    for p, idx in [(top[0],1),(top[1],0)]:
        m.attach('98138p07',to=p.open[idx],by=('tube',0),color='white')
    for p, idx in [(top[0],0),(top[1],1),(middle[0],0),(middle[1],1)]:
        m.attach('98138',to=p.open[idx],by=('tube',0),color='bright light orange')
    face_rot = spin((1,0,0),90)
    stand = m.attach('3023',to=middle[0].open[1],by=('hole',0),orient=face_rot,color='yellow')
    mouth = m.attach('3022',to=stand.stud[0],by=('hole',1),orient=face_rot,color='black')
    bridge = m.attach('3794b',to=mouth.stud[1],by=('hole',0),orient=face_rot,color='yellow')
    nose = m.attach('6141',to=bridge.open[0],by=('tube',0),orient=face_rot,color='yellow')
    m.attach('98138',to=nose.stud[0],by=('tube',0),orient=face_rot,color='yellow')
    for idx in (0,2):
        m.attach('24246',to=mouth.stud[idx],by=('hole',0),orient=face_rot,color='white')
    for p,idx in [(bottom[0],0),(bottom[1],1)]:
        cuff=m.attach('6141',to=p.open[idx],by=('tube',0),color='white')
        m.attach('98138',to=cuff.stud[0],by=('tube',0),color='yellow')
    for i, p in enumerate(rear):
        m.attach('98138',to=p.open[i%2],by=('tube',0),color='bright light orange')
    return m, foot.hole[0]


def starfish():
    m = Assembly('pink starfish passenger')
    g = Grid(m)
    foot = g.put('3022',0,0,0,'lime')
    g.put('3003',0,-24,0,'lime')
    # Belly widens under the shoulders; a conical crown supplies the star's fifth point.
    for x in (-20,20):
        g.put('11211',x,-48,-10,'bright pink')
        g.put('3004',x,-48,10,'bright pink')
    for x in (-20,20):
        g.put('11211',x,-72,-10,'bright pink')
        g.put('3004',x,-72,10,'bright pink')
    face = g.put('11211',0,-96,-10,'bright pink')
    g.put('3004',0,-96,10,'bright pink')
    g.put('3942c',0,-144,0,'bright pink')
    g.put('98138',0,-152,0,'bright pink')
    for idx in (0,1):
        m.attach('98138p07',to=face.open[idx],by=('tube',0),color='white')
    # Flipper arms are pointed tapers, one at either side, raised above the cockpit rim.
    for x in (-30,30):
        arm = g.put('3040b',x,-96,-10,'bright pink')
        m.attach('98138',to=arm.stud[0],by=('tube',0),color='bright pink')
    # A small, warm smile and belly button contrast with the pale pink body.
    mid = [p for p in m.children if p.what == '11211'][2:4]
    belly_front = [p for p in m.children if p.what == '11211'][:2]
    navel_base = m.attach('3794b',to=belly_front[0].open[1],by=('hole',0),color='bright pink')
    m.attach('98138',to=navel_base.open[0],by=('tube',0),color='dark pink')
    mouth = m.attach('1126',to=mid[0].open[1],by=('hole',0),color='black')
    for p,idx in [(mid[0],0),(mid[1],1)]:
        m.attach('98138',to=p.open[idx],by=('tube',0),color='bright pink')
    return m, foot.hole[0]


def build():
    model=Assembly('The Pickle Cruiser')
    g=Grid(model)
    mounts=[]
    # Four short independent axles sit beneath the bun. They are hidden in the sandwich.
    for x in (-130,130):
        for z in (-80,80):
            bearing=g.put('32064b',x,8,z,'dark bluish gray',spin((0,1,0),90))
            mounts.append((bearing,x,z))
    rounded_layer(g,0,'dark tan')
    # Seam-spanning plates unite the curved sides and central sandwich core.
    for x in (-80,80):
        for z in (-40,40):
            g.put('3034',x,8,z,'dark bluish gray')
    rounded_layer(g,-24,'tan',True)
    rounded_layer(g,-48,'reddish brown',True)
    rounded_layer(g,-56,'yellow')
    # The lettuce has a wavy fringe instead of a straight band.
    for angle in (0,90,180,270):
        r=spin((0,1,0),angle)
        v=r.matrix[:3,:3]@np.array((120,0,-120))
        g.put('30565',v[0],-64,v[2],'green',r)
    g.put('3036',0,-64,-60,'green')
    g.put('3036',0,-64,60,'green')
    for x in (-100,100):
        g.put('3034',x,-64,0,'green',spin(UP,90))
    for x in (-130,130):
        g.put('3460',x,-64,0,'green',spin(UP,90))
    for z in (-130,130):
        g.put('3460',0,-64,z,'green')
    for x in (-160,160):
        for z in range(-70,71,20):
            leaf=g.put('35480',x,-64,z,'green')
            model.attach('54200',to=leaf.open[0 if x<0 else 1],by=('hole',0),orient=spin(UP,90 if x<0 else 270),color='green' if z%40==10 else 'bright green')
    for z in (-160,160):
        for x in range(-70,71,20):
            leaf=g.put('35480',x,-64,z,'green',spin(UP,90))
            model.attach('54200',to=leaf.open[0 if z<0 else 1],by=('hole',0),orient=ID if z<0 else spin(UP,180),color='green' if x%40==10 else 'bright green')

    # Four smooth dome corners surround the recessed cockpit.
    for angle in (0,90,180,270):
        r=spin((0,1,0),angle)
        v=r.matrix[:3,:3]@np.array((90,0,-90))
        dome=g.put('49612',v[0],-128,v[2],'tan',r)
        model.attach('24246',to=dome.stud[0],by=('hole',0),yaw=0,color='tan')
    # Curved straight portions meet the domes at their inner crest.
    for angle in (0,90,180,270):
        r=spin((0,1,0),angle)
        for offset in (-40,40):
            for yy in (-72,-80):
                v=r.matrix[:3,:3]@np.array((offset,0,-120))
                g.put('3031',v[0],yy,v[2],'tan',r)
            v=r.matrix[:3,:3]@np.array((offset,0,-90))
            curve=g.put('61487',v[0],-128,v[2],'tan',r)
            # Sesame seeds are small rounded white tiles on the inner crest.
            model.attach('24246',to=curve.stud[0],by=('hole',0),yaw=0,color='white')
            model.attach('3070b',to=curve.stud[1],by=('hole',0),color='tan')
            for i in (0,1):
                model.attach('3070b',to=curve.open[i],by=('hole',0),color='tan')
    # The gently raised hood gives the sesame seeds room to scatter across the bun.
    for yy in (-88,-112):
        g.put('3007',0,yy,-60,'tan')
    g.put('3034',0,-120,-60,'tan')
    g.put('3034',0,-128,-60,'tan')
    seeds = {(-50,-70),(-10,-50),(30,-70),(70,-50)}
    for x in range(-70,71,20):
        for z in (-70,-50):
            g.put('24246' if (x,z) in seeds else '3070b',x,-136,z,'white' if (x,z) in seeds else 'tan')
    # Black cockpit floor and contrasting seat bases.
    g.put('3036',0,-72,20,'black')
    for x in (-40,40):
        g.put('3020',x,-80,40,'dark red')
    # Steering column in front of the driver.
    column=g.put('30640',-40,-96,-20,'black')
    model.attach('30663',to=column.bar[0],by=('clip',0),color='black')
    driver, driver_mount=sponge()
    passenger, passenger_mount=starfish()
    # Both riders are firmly fixed to their side-by-side seats.
    target=g.studs[(-70.0,-80.0,30.0)][0]
    model.attach(driver,to=target,by=driver_mount,orient=ID)
    target=g.studs[(30.0,-80.0,30.0)][0]
    model.attach(passenger,to=target,by=passenger_mount,orient=ID)
    wheel,wheel_mount=pickle_wheel()
    for bearing,x,z in mounts:
        axle=model.attach('3705',to=bearing.cross[0],by=('axle',0),orient=ID,slide=(-16 if x>0 else 16),color='dark bluish gray')
        # Wheel's stud face points outward. The socket center is 13 LDU inward.
        wheel_orient=spin((0,0,1),90 if x>0 else -90)
        model.attach(wheel,to=axle.axle[0],by=wheel_mount,orient=wheel_orient,slide=(-25 if x>0 else 25))
    # A compact black bumper, two headlights, and rear lamps identify the front and back.
    foundation = next(p for p in model.children if p.what == '92438')
    for z in (-150,150):
        rot=ID if z<0 else spin(UP,180)
        face_rot=spin((1,0,0),90 if z<0 else -90)
        brackets=[]
        for x in (-40,40):
            ghost=Occurrence(None,'2436a',move(x,8,z)@rot)
            bracket=model.attach('2436a',to=foundation.hole.near(ghost.stud[0].at),by=('stud',0),orient=rot,color='black')
            brackets.append(bracket)
            outer=(0 if x<0 else 3) if z<0 else (3 if x<0 else 0)
            model.attach('3070b',to=bracket.open[outer],by=('hole',0),orient=face_rot,color='black')
        lamp_indices=(1,2) if z<0 else (2,1)
        for bracket,i in zip(brackets,lamp_indices):
            lamp=model.attach('6141',to=bracket.open[i],by=('tube',0),orient=face_rot,color='light bluish gray')
            model.attach('98138',to=lamp.stud[0],by=('tube',0),orient=face_rot,color='trans yellow' if z<0 else 'trans red')
        grille_indices=(2,0) if z<0 else (1,3)
        for bracket,i in zip(brackets,grille_indices):
            model.attach('2412b',to=bracket.open[i],by=('hole',0),orient=face_rot,color='dark bluish gray')
    return model


if __name__ == '__main__':
    model=build()
    assert len(parts(model)) <= 400
    check(model)
    out = Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model, out / 'preview.png', az=30, el=25)
