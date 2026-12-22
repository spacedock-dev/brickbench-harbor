"""Lawn Patrol: a brick-built Plants vs. Zombies display.
All coordinates are native LDraw units, with -Y up.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1, 0, 0), 90)
RIGHT = spin((0, 0, 1), 90)


def p(a, stem, x=0, y=0, z=0, color='green', orient=ID):
    return a.add(stem, pose=move(x, y, z) @ orient, color=color)


def leaves(a):
    root=p(a,'3031',y=-8,color='dark green')
    # Leaves start at the outer stud row and curve away from the stalk.
    for x,z,ang in [(-30,-10,90),(30,10,270),(10,-30,180),(-10,30,0)]:
        a.attach('15068',to=root.stud.near((x,-8,z)),by=('hole',2),orient=spin(UP,ang),color='green')
    return root


def dome(a, support, color):
    # Four quarter-dome bricks form a six-stud hemisphere.
    for angle in (0,90,180,270):
        ori=spin(UP,angle)
        target=ori((10,0,-50))
        a.attach('88293',to=support.stud.near(target),by=('hole',0),orient=ori,color=color)


def sunflower_face():
    a=Assembly('Sunflower smiling golden crown')
    disc=p(a,'11213',color='yellow')
    # Twelve sculpted petals radiate from the circular backing.
    perimeter=[(-50,-10,90),(-50,10,90),(50,-10,270),(50,10,270),
               (-10,-50,180),(10,-50,180),(-10,50,0),(10,50,0),
               (-30,-30,135),(30,-30,225),(-30,30,45),(30,30,315)]
    for x,z,ang in perimeter:
        a.attach('11477', to=disc.stud.near((x,0,z)), by=('hole',1), orient=spin(UP,ang), color='yellow')
    hub=a.attach('4274',to=disc.socket[0],by=('pin',0),orient=spin((0,0,1),-90),color='tan')
    pad=a.attach('6141',to=hub.open[0],by=('tube',0),orient=ID,color='medium nougat')
    pad=a.attach('6141',to=pad.stud[0],by=('tube',0),orient=ID,color='medium nougat')
    face=a.attach('60474',to=pad.stud[0],by=('tube',4),orient=ID,color='medium nougat')
    # A compact smiling face framed by round seed-coloured tiles.
    for conn in face.stud:
        x,y,z=conn.at
        lx,lz=x-face.pose.t[0],z-face.pose.t[2]
        if abs(lx)==30 or abs(lz)==30:
            a.attach('98138',to=conn,by=('tube',0),orient=ID,color='medium nougat')
    for x in (-10,10):
        a.attach('98138p07',to=face.stud.near((x,0,10)),by=('tube',0),orient=ID,color='white')
    a.attach('1748',to=face.stud.near((-10,0,-10)),by=('hole',0),orient=ID,color='black')
    return a, disc.hole[4]


def sunflower():
    a=Assembly('Sunflower with spreading leaves')
    root=leaves(a)
    stalk=a.attach('3941',to=root.stud[5],by=('hole',0),orient=ID,color='green')
    for _ in range(3):
        stalk=a.attach('3941',to=stalk.stud[0],by=('hole',0),orient=ID,color='green')
    top=a.attach('3022',to=stalk.stud[0],by=('hole',0),orient=ID,color='green')
    holder=a.attach('87087',to=top.stud[0],by=('hole',0),orient=ID,color='green')
    crown,mount=sunflower_face()
    a.attach(crown,to=holder.open[0],by=mount,orient=FRONT)
    return a


def peashooter():
    a=Assembly('Peashooter with open snout')
    root=leaves(a)
    stalk=a.attach('3941',to=root.stud[5],by=('hole',0),orient=ID,color='green')
    for _ in range(2):
        stalk=a.attach('3941',to=stalk.stud[0],by=('hole',0),orient=ID,color='green')
    headbase=a.attach('3031',to=stalk.stud[0],by=('hole',5),orient=ID,color='bright green')
    for x in (-30,-10,10,30):
        for z in (-30,-10,10,30):
            if z==-30 and x in (-10,10):
                holder=a.attach('87087',to=headbase.stud.near((x,0,z)),by=('hole',0),orient=ID,color='bright green')
                pad=a.attach('6141',to=holder.open[0],by=('tube',0),orient=FRONT,color='bright green')
                for _ in range(2):pad=a.attach('6141',to=pad.stud[0],by=('tube',0),orient=FRONT,color='bright green')
                a.attach('4150p0a',to=pad.stud[0],by=('hole',5 if x<0 else 0),orient=FRONT,color='white')
            else:
                a.attach('3005',to=headbase.stud.near((x,0,z)),by=('hole',0),orient=ID,color='bright green')
    cap=p(a,'11213',y=-120,color='bright green')
    dome(a,cap,'bright green')
    # A downward bracket sits outside the head's right cheek.
    crown=p(a,'3710',x=20,y=-176,z=-10,color='bright green')
    bracket=a.attach('44728',to=crown.stud.near((50,0,-10)),by=('hole',0),orient=spin(UP,90),color='bright green')
    # Four open rings make the barrel a visibly hollow green tube.
    ring=a.attach('11833',to=bracket.open[2],by=('hole',0),orient=RIGHT,color='green')
    for _ in range(3):
        ring=a.attach('11833',to=ring.stud[0],by=('hole',0),orient=RIGHT,color='bright green')
    # Four macaroni tiles form a smooth circular lip around the open bore.
    for angle in (0,90,180,270):
        ori=spin(UP,angle)
        target=ring.pose(ori((10,0,-30)))
        a.attach('27925',to=ring.stud.near(target),by=('hole',0),orient=RIGHT@ori,color='bright green')
    return a


def walnut_face():
    a=Assembly('Wall-nut worried expression')
    disc=p(a,'11213',color='medium nougat')
    # Uneasy wide eyes and a downturned half-round mouth.
    occupied=set()
    for x in (-20,20):
        a.attach('4150p0a',to=disc.stud.near((x-10,0,10)),by=('hole',0),orient=ID,color='white')
        for xx in (x-10,x+10):
            for zz in (10,30):occupied.add((xx,zz))
    a.attach('1748',to=disc.stud.near((10,0,-10)),by=('hole',0),orient=spin(UP,180),color='dark brown')
    occupied.update([(-10,-10),(10,-10)])
    for conn in disc.stud:
        x,y,z=conn.at
        if (round(x),round(z)) not in occupied:
            a.attach('98138',to=conn,by=('tube',0),orient=ID,color='medium nougat')
    return a,disc.hole[9]


def walnut():
    a=Assembly('Wall-nut rounded shell')
    root=p(a,'11213',y=-8,color='medium nougat')
    lower=a.attach('6222',to=root.stud.near((-30,0,-10)),by=('hole',0),orient=ID,color='medium nougat')
    body=a.attach('6222',to=lower.open[0],by=('hole',0),orient=ID,color='medium nougat')
    body=a.attach('6222',to=body.open[0],by=('hole',0),orient=ID,color='medium nougat')
    lid=a.attach('11213',to=body.open[0],by=('hole',4),orient=ID,color='medium nougat')
    dome(a,lid,'medium nougat')
    p(a,'3005',x=-10,y=-32,z=-50,color='medium nougat')
    holder=p(a,'87087',x=-10,y=-56,z=-50,color='medium nougat')
    face,mount=walnut_face()
    a.attach(face,to=holder.open[0],by=mount,orient=FRONT)
    return a


def zombie(cone=False):
    a=Assembly('Conehead zombie' if cone else 'Shambling zombie')
    for x,z in [(-20,-30),(20,-10)]:
        foot=p(a,'3021',x=x,y=-8,z=z,color='dark brown',orient=spin(UP,90))
        a.attach('3021',to=foot.stud[0],by=('hole',0),orient=spin(UP,90),color='dark brown')
        for y in (-40,-64,-88):p(a,'3003',x=x,y=y,z=z+10,color='dark blue')
    waist=p(a,'3032',y=-96,color='dark blue')
    # Four stud rows close the jacket; SNOT bricks are integral to its front.
    for y in (-120,-144,-168):
        for z in (-30,-10,10,30):
            if z==-30:
                for x in (-30,-10,10,30):
                    h=p(a,'87087',x=x,y=y,z=z,color='white' if abs(x)==10 else 'reddish brown')
                    col=('red' if x==-10 else 'white') if abs(x)==10 else 'reddish brown'
                    if y in (-144,-168):
                        a.attach('3070b',to=h.open[0],by=('hole',0),orient=FRONT,color=col)
            else:p(a,'3010',y=y,z=z,color='reddish brown')
    shoulder=p(a,'3795',y=-176,color='reddish brown')
    for x in (-50,50):
        p(a,'3004',x=x,y=-200,color='reddish brown',orient=spin(UP,90))
        reach=p(a,'3710',x=x,y=-208,z=-20,color='reddish brown',orient=spin(UP,90))
        hx=x-10 if x<0 else x+10
        hand=p(a,'3022',x=hx,y=-216,z=-40,color='sand green')
        for xx in (hx-10,hx+10):
            a.attach('11477',to=hand.stud.near((xx,-216,-50)),by=('hole',1),orient=spin(UP,180),color='sand green')
    neck=p(a,'3003',y=-200,color='sand green')
    pivot=a.attach('18674',to=neck.stud[0],by=('hole',0),orient=ID,color='sand green')
    spacer=a.attach('6141',to=pivot.open[0],by=('tube',0),orient=ID,color='sand green')
    headunit=Assembly('Conehead expressive head' if cone else 'Zombie expressive head')
    base=p(headunit,'3031',color='sand green')
    for y in (-24,-48):
        for x in (-30,-10,10,30):
            for z in (-30,-10,10,30):
                h=p(headunit,'87087' if z==-30 else '3005',x=x,y=y,z=z,color='sand green')
                if z==-30 and y==-48 and x in (-30,10):
                    headunit.attach('4150p0a',to=h.open[0],by=('hole',0),orient=FRONT,color='white')
                if z==-30 and y==-24 and x==-10:
                    mouth=headunit.attach('3023',to=h.open[0],by=('hole',0),orient=FRONT,color='black')
                    headunit.attach('3070b',to=mouth.stud[0],by=('hole',0),orient=FRONT,color='white')
    cap=p(headunit,'3031',y=-56,color='sand green')
    if cone:
        brim=headunit.attach('3031',to=cap.stud[0],by=('hole',0),orient=ID,color='orange')
        hat=headunit.attach('3943b',to=brim.stud.near((-30,0,-10)),by=('hole',0),orient=ID,color='orange')
        tip=headunit.attach('3942c',to=hat.stud[0],by=('hole',0),orient=ID,color='orange')
        headunit.attach('98138',to=tip.open[0],by=('tube',0),orient=ID,color='orange')
    else:
        for x,z in [(-30,-10),(10,30),(30,10)]:
            headunit.attach('6141',to=cap.stud.near((x,-56,z)),by=('tube',0),orient=ID,color='dark bluish gray')
    a.attach(headunit,to=spacer.stud[0],by=base.tube[4],orient=spin(UP,45 if cone else 40))
    return a


def build():
    scene=Assembly('LAWN PATROL - defend the striped garden')
    # Three interlocked structural layers, including a one-brick soil cutaway.
    for x in range(0,48,4):
        for z in range(0,24,2):p(scene,'3001',x=20*(x+1.5),y=0,z=20*(z+.5),color='dark brown')
    for z in range(0,24,4):
        p(scene,'3710',x=0,y=-8,z=20*(z+1.5),color='dark tan',orient=spin(UP,90))
        for x in range(1,45,4):p(scene,'3031',x=20*(x+1.5),y=-8,z=20*(z+1.5),color='dark tan')
        p(scene,'3020',x=20*45.5,y=-8,z=20*(z+1.5),color='dark tan',orient=spin(UP,90))
        p(scene,'3710',x=20*47,y=-8,z=20*(z+1.5),color='dark tan',orient=spin(UP,90))
    # Alternate four-stud-wide mowing stripes across the length of the lawn.
    for x in range(0,48,2):
        for z in range(0,24,2):
            p(scene,'3022',x=20*(x+.5),y=-16,z=20*(z+.5),color='green' if z//4%2==0 else 'bright green')
    # A continuous tiled dark-green border frames the lawn.
    for x in range(0,48,2):
        for z in (0,23):p(scene,'3069b',x=20*(x+.5),y=-24,z=20*z,color='dark green')
    for z in range(1,23,2):
        for x in (0,47):p(scene,'3069b',x=20*x,y=-24,z=20*(z+.5),color='dark green',orient=spin(UP,90))
    flower=sunflower()
    shooter=peashooter()
    for definition,x,z,angle in [(flower,5.5,6.5,0),(flower,5.5,17.5,0),
                               (shooter,14.5,6.5,0),(shooter,14.5,17.5,0),
                               (walnut(),26.5,10.5,0),(zombie(False),36.5,6.5,-90),(zombie(True),41.5,17.5,-90)]:
        scene.add(definition,pose=move(20*x,-16,20*z)@spin(UP,angle))
    for x,z in [(20,6),(23,6),(30,6),(21,17),(27,17),(32,17)]:
        pea=p(scene,'4032a',x=20*(x+.5),y=-24,z=20*(z+.5),color='bright green')
        scene.attach('30367c',to=pea.stud[0],by=('hole',0),orient=ID,color='bright green')
    return scene


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=20,el=27,width=1800,height=1100)
    view(model,output / 'front.png',az=-20,el=23,width=1800,height=1100)
