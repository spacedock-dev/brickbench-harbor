"""Scoop Stop: a pastel ice-cream van and its brick-built customer."""
from pathlib import Path

from brickagent import (Assembly, ID, UP, move, spin, connectors,
                        compatible, check, view)

R90 = spin(UP, 90)
R180 = spin(UP, 180)


def seated(model, stem, color, x=0, y=0, z=0, orient=ID):
    """Place on an exact existing stud seat, recording the primary join."""
    pose = move(x, y, z) @ orient
    for source in connectors(stem):
        if source.kind not in ('hole', 'stud'):
            continue
        position = pose(source.at)
        axis = pose.dir(source.axis)
        for support in reversed(model.children):
            if not isinstance(support.what, str):
                continue
            for target in support.connectors():
                if target.kind not in ('hole', 'stud') or not compatible(target, source):
                    continue
                if max(abs(a-b) for a,b in zip(position,target.at)) > 1e-7:
                    continue
                if max(abs(a-b) for a,b in zip(axis,target.axis)) > 1e-7:
                    continue
                return model.attach(stem, to=target, by=(source.type,source.index),
                                    orient=orient, color=color)
    return model.add(stem, pose=pose, color=color)


def van():
    m = Assembly('Scoop Stop van')
    seated(m, '3029', 'dark bluish gray', orient=R90)
    # Narrow wheel mounts leave the four yellow hubs exposed.
    for z in (-70, 70):
        axle = seated(m, '2926', 'black', y=8, z=z)
        for c in axle.hinge:
            rim = m.attach('6014b', to=c, by=('hinge',0), color='yellow')
            m.attach('87697', to=rim.fixed[0], by=('fixed',0), color='black')
    # Two interlocking rings of bodywork; the cabin is in the front (-Z).
    for y, tone in ((-24,'medium azure'),(-48,'bright pink')):
        for x in (-30,30):
            for z in (-40,40):
                seated(m,'3010',tone,x,y,z,R90)
        if tone == 'medium azure':
            seated(m,'3001',tone,0,y,100)
        else:
            for x in (-30,30):
                seated(m,'3004',tone,x,y,100,R90)
            tail = seated(m,'99206','light bluish gray',0,-40,110,R180)
            for connection in tail.open:
                m.attach('6141',to=connection,by=('tube',0),color='red')
            seated(m,'3023b','dark azure',0,-48,110)
            for level in (-40,-48):
                seated(m,'3023b','dark azure',0,level,90)
        if tone == 'medium azure':
            grille = seated(m,'30414','blue',0,y,-110)
            seated(m,'3010','light bluish gray',0,y,-90)
            m.attach('2431',to=grille.open[0],by=('hole',0),color='light bluish gray')
        else:
            nose = seated(m,'30414','blue',0,y,-110)
            seated(m,'3010','bright light yellow',0,y,-90)
            for i in (0,3):
                m.attach('6141',to=nose.open[i],by=('tube',0),color='trans orange')
            m.attach('3069b',to=nose.open[1],by=('hole',0),color='white')
    # Tall clear windscreen and two open white cab windows.
    for x in (-20,20):
        seated(m,'87544','trans clear',x,-120,-110)
    for x in (-30,30):
        seated(m,'60592','white',x,-96,-60,R90)
        seated(m,'3004','white',x,-120,-60,R90)
        seated(m,'3245c','light bluish gray',x,-96,-20,R90)
        seated(m,'3004','white',x,-120,-20,R90)
    # The rear window and solid wall frame a generous open serving hatch.
    seated(m,'60598','white',0,-120,100)
    for y in (-72,-96,-120):
        seated(m,'3010','bright light yellow',-30,y,40,R90)
    # Counter cantilevers one stud beyond the serving side.
    seated(m,'3020','medium azure',40,-56,40,R90)
    seated(m,'87079','light bluish gray',40,-64,40,R90)
    # Roof panels tie together both long walls and the rear frame.
    for z in (-100,-60):
        seated(m,'3020','tan',0,-128,z)
    for x in (-20,20):
        seated(m,'3034','light bluish gray',x,-128,40,R90)
    for z in (-80,0,80):
        seated(m,'3031','blue',0,-136,z)
    # The curved cab roof echoes the van's turquoise lower body.
    for x in (-30,-10,10,30):
        seated(m,'50950','medium azure',x,-160,-90)
    # A striped awning, projecting over the serving counter.
    for z in (10,30,50,70):
        seated(m,'3023b','tan',40,-144,z)
        seated(m,'3040b','white' if z in (10,50) else 'magenta',
               50,-168,z,spin(UP,-90))
    # Giant roof sign: waffle-coloured stem, flared cone, and vanilla scoop.
    base = seated(m,'3062b','dark orange',10,-160,10)
    waist = m.attach('3022',to=base.open[0],by=('tube',0),orient=ID,color='tan')
    wy = waist.pose.t[1]
    for x, rot in ((0,spin(UP,-90)),(20,R90)):
        seated(m,'3660b','tan',x,wy-24,10,rot)
    # Inverted slopes round the underside of the giant vanilla scoop.
    for z, rot in ((0,ID),(20,R180)):
        for x in (-10,30):
            seated(m,'3660b','white',x,wy-48,z,rot)
    # Four curved bricks form a six-stud-wide rounded scoop.
    scoop_y = wy-72
    for x, rot in ((30,ID),(-10,R180)):
        for z in (-10,30):
            seated(m,'6215','white',x,scoop_y,z,rot)
    cap = seated(m,'30367c','white',10,scoop_y-24,10)
    m.attach('6141',to=cap.open[0],by=('tube',0),color='red')
    return m


def customer():
    f = Assembly('Happy customer')
    # Two shoes, blue trousers, orange shirt and hanging sleeves.
    for x in (-10,10):
        seated(f,'3004','black',x,14,0,R90)
        seated(f,'3004','dark blue',x,-10,0,R90)
    seated(f,'3003','orange',0,-34,0)
    seated(f,'3710','orange',0,-42,-10)
    seated(f,'3003','orange',0,-66,0)
    for x in (-30,30):
        seated(f,'3004','orange',x,-66,0,R90)
    seated(f,'3004','medium nougat',-30,-34,0,R90)
    seated(f,'3622','tan',30,-34,-30,R90)
    # The customer holds a smaller vanilla cone with chocolate topping.
    cone = seated(f,'59900','trans orange',30,-58,-50)
    scoop = f.attach('30367c',to=cone.open[0],by=('tube',0),orient=ID,color='white')
    f.attach('6141',to=scoop.open[0],by=('tube',0),color='reddish brown')
    # Wide, friendly face. Side studs keep its eyes flush and readable.
    seated(f,'3001','tan',0,-90,0)
    face = seated(f,'30414','tan',0,-114,-10)
    for x in (-20,20):
        seated(f,'3004','tan',x,-114,10)
    for i in (1,2):
        f.attach('98138p07',to=face.open[i],by=('tube',0),color='white')
    # Rounded log bricks give the fringe a wavy texture.
    for x in (-20,20):
        seated(f,'30136','dark orange',x,-138,-10)
    seated(f,'3010','reddish brown',0,-138,10)
    return f


def build():
    scene = Assembly('Scoop Stop - ice cream van')
    scene.add(van())
    scene.add(customer(),pose=move(125,0,35) @ spin(UP,-25))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=35, el=22)
