"""Purple anemone and its clownfish: a connected reef display built in LDraw."""
from math import atan2, degrees
from brickagent import Assembly, ID, UP, move, spin, check, view, connectors


def fish():
    """Build along local -Y; return the hidden mounting clip with the fish."""
    f = Assembly('clownfish')
    tail = f.add('4733', color='orange')
    # Paired triangular tiles form a flared tail on both faces.
    for face in (2, 3):
        orientation = spin((1, 0, 0), 90 if face == 2 else -90)
        panel = f.attach('3023', to=tail.open[face], by=('post', 0),
                         orient=orientation, color='orange')
        for k in (0, 1):
            f.attach('35787', to=panel.stud[k], by=('hole', 2),
                     orient=orientation @ spin(UP, 180*k), color='orange')
    rear = f.attach('4032a', to=tail.open[0], by=('tube', 0), color='white')
    body = f.attach('3941', to=rear.stud[0], by=('hole', 0), orient=ID, color='orange')
    band = f.attach('4032a', to=body.stud[0], by=('hole', 0), orient=ID, color='white')
    band = f.attach('4032a', to=band.stud[0], by=('hole', 0), orient=ID, color='white')
    mid = f.attach('17485', to=band.stud[0], by=('hole', 1),
                   orient=spin(UP, 90), color='orange')
    pin = f.attach('4274', to=mid.socket[0], by=('pin', 0),
                   align=((1, 0, 0), (0, 0, 1)), seat='center', slide=-9, color='orange')
    # The opposite half pin closes the unused end of the fin socket.
    f.attach('4274', to=mid.socket[0], by=('pin', 0),
             align=((1, 0, 0), (0, 0, -1)), seat='center', slide=9, color='orange')
    fin = f.attach('24299', to=pin.open[0], by=('post', 0),
                   orient=spin((1, 0, 0), -90), color='orange')
    for stud in fin.stud:
        f.attach('98138', to=stud, by=('tube', 0), color='orange')
    band = f.attach('4032a', to=mid.open[1], by=('hole', 0), orient=ID, color='white')
    for i in range(4):
        # Local x=-10 becomes the upper half of the swimming fish.
        head = f.attach('87087' if i < 2 else '3005', to=band.stud[i], by=('hole', 0),
                        orient=spin(UP, 0 if i % 2 == 0 else 180), color='orange')
        if i < 2:
            f.attach('98138p07', to=head.open[0], by=('tube', 0), color='white')
        if i == 0:
            first = head
    nose = f.attach('30367c', to=first.stud[0], by=('hole', 0), orient=ID, color='orange')
    f.attach('98138', to=nose.open[0], by=('tube', 0), color='orange')
    return f, tail.clip[4]


def nearest_stud(occurrences, xyz):
    cs=[c for o in occurrences for c in o.stud]
    c=min(cs,key=lambda c: sum((a-b)**2 for a,b in zip(c.at,xyz)))
    assert sum((a-b)**2 for a,b in zip(c.at,xyz)) < 1e-10, (xyz,c.at)
    return c


def build():
    """Return the complete 137-piece, physically connected reef scene."""
    m=Assembly('Anemone - A Safe Harbor')
    # Low coral limestone, with rounded ledges and scattered pebbles.
    rock=[]
    for angle in (0,90,180,270):
        rock.append(m.add('6003',pose=spin(UP,angle) @ move(60,0,-60),color='dark tan'))
    # Hidden underside plates stitch the four stone quadrants together.
    m.add('41539',pose=move(0,8,0),color='dark tan')
    for sign in (1,-1):
        rock.append(m.add('22888',pose=move(sign*160,0,0) @ spin(UP,90 if sign==1 else 270),color='tan'))
        for z in (-40,40):
            m.add('3020',pose=move(sign*120,8,z),color='dark tan')
    for sign in (1,-1):
        for z in (-10,10):
            m.attach('11477',to=nearest_stud(rock,(sign*150,0,z)),by=('hole',1),orient=spin(UP,90 if sign==1 else -90),color='medium lavender')
        for z in (-40,40):
            slab=m.attach('3022',to=nearest_stud(rock,(sign*150,0,z-10)),by=('hole',0 if sign==1 else 2),orient=ID,color='dark tan')
            m.attach('15068',to=slab.stud[0],by=('hole',2),orient=ID,color='tan' if z<0 else 'light bluish gray')
        for x,z,c in [(130,-70,'tan'),(130,70,'tan'),(190,-10,'light bluish gray'),(190,10,'dark tan'),(130,-50,'light bluish gray'),(130,50,'tan')]:
            p=m.attach('6141',to=nearest_stud(rock,(sign*x,0,z)),by=('tube',0),color=c)
            m.attach('98138',to=p.stud[0],by=('tube',0),color=c)
    # Four curved quadrants give the anemone a soft fleshy basal disc.
    body=[]
    for angle in (0,90,180,270):
        # hole[6] is the middle anchor, leaving the finished origin at the centre.
        rotated=spin(UP,angle)
        # The footprint remains on the native stud grid after a quarter turn.
        x, _, z = rotated((50, 0, -50))
        body.append(m.attach('87559',to=nearest_stud(rock,(x,0,z)),by=('hole',6),orient=rotated,color='medium lavender'))
    # The circular crown is supported on all four body quadrants.
    crown_index=next(i for i,c in enumerate(connectors('74611','hole')) if c.at == (50.0,8.0,-50.0))
    crown=m.attach('74611',to=body[0].stud[1],by=('hole',crown_index),orient=ID,color='medium lavender')
    # Long outward-curving, bulb-tipped tentacles around the outer crown.
    for x,z in [(0,-60),(40,-40),(60,0),(40,40),(0,60),(-40,40),(-60,0),(-40,-40)]:
        pad=m.attach('87580',to=crown.stud.near((x-10,-56,z-10)),by=('hole',0),orient=ID,color='medium lavender')
        yaw=-180 if (x,z)==(60,0) else degrees(atan2(-x,z))
        t=m.attach('67361',to=pad.open[0],by=('tube',0),orient=spin(UP,yaw),color='bright pink')
        pin=m.attach('4274',to=t.socket[0],by=('pin',0),flip=True,seat='+end',color='bright pink')
        m.attach('6908',to=pin.open[0],by=('hole',0),color='bright pink')
    # Shorter tentacles pack the inner disc; their curves also point outwards.
    for x,z in [(-10,-30),(10,-30),(-30,-10),(30,10),(-10,30),(10,30)]:
        r=m.attach('3062b',to=crown.stud.near((x,-56,z)),by=('tube',0),color='bright pink')
        r=m.attach('3062b',to=r.open[0],by=('tube',0),color='bright pink')
        yaw=degrees(atan2(x,-z))
        m.attach('33085',to=r.open[0],by=('post',0),orient=spin(UP,yaw) @ spin((0,0,1),90),color='bright pink')
    # Curled inner filaments fill the spaces between the larger fingers.
    for x,z,yaw in [(-10,-10,0),(10,-10,270),(10,10,315)]:
        root=m.attach('3062b',to=crown.stud.near((x,-56,z)),by=('tube',0),color='bright pink')
        m.attach('1997',to=root.open[0],by=('post',0),orient=spin(UP,yaw),color='bright pink')
    # A transparent stud-and-bar support is hidden among the tentacles.
    support=m.attach('3062b',to=crown.stud.near((-30,-56,10)),by=('tube',0),color='trans clear')
    support=m.attach('3062b',to=support.open[0],by=('tube',0),color='trans clear')
    rod=m.attach('30374',to=support.open[0],by=('post',0),orient=spin((1,0,0),180),color='trans clear')
    f, fish_mount=fish()
    # Its tail-stalk clip makes a real connection to the support bar.
    m.attach(f,to=rod.bar[0],by=fish_mount,orient=spin((0,0,1),90),slide=-35)
    return m


if __name__=='__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=30,el=22)
    view(model,'back.png',az=210,el=25)
