"""The Crab King's sandcastle. All distances are in LDraw units."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

TURN = spin(UP, 90)


def castle():
    a = Assembly('sandcastle')
    roofs=[]
    for side,x in enumerate((-80,80)):
        foot=a.add('3001',pose=move(x,0,0),color='dark tan')
        band=a.attach('3001',to=foot.stud[0],by=('hole',0),orient=ID,color='tan')
        lo=[]
        for z in (-10,10):
            lo.append(a.attach('3010',to=band.stud.near((x-30,-24,z)),by=('hole',0),orient=ID,color='bright light yellow'))
        # Four narrow columns frame a scoop-like open tower window.
        columns=[]
        for dx in (-30,30):
            last=lo[0]
            for level in range(3):
                if (side==0 and dx==-30) or (side==1 and dx==30):
                    if level==2:
                        # A pair of single bricks uses the remaining nougat stock.
                        front=a.attach('3005',to=last.stud.near((x+dx,-72-level*24,-10)),by=('hole',0),orient=ID,color='medium nougat')
                        back=a.add('3005',pose=move(x+dx,-72-level*24,10),color='medium nougat')
                        last=front
                    else:
                        last=a.attach('3004',to=last.stud.near((x+dx,-72-level*24,-10)),by=('hole',0),orient=TURN,color='medium nougat')
                else:
                    if level==2:
                        front=a.attach('3005',to=last.stud.near((x+dx,-72-level*24,-10)),by=('hole',0),orient=ID,color='medium nougat')
                        a.add('3005',pose=move(x+dx,-72-level*24,10),color='medium nougat')
                        last=front
                    else:
                        last=a.attach('3004',to=last.stud.near((x+dx,-72-level*24,-10)),by=('hole',0),orient=TURN,color='medium nougat')
            columns.append(last)
        a.attach('60593',to=lo[0].stud[1],by=('hole',0),orient=ID,color='tan')
        roof=a.attach('3020',to=columns[0].stud[0],by=('hole',0),orient=ID,color='tan')
        roofs.append(roof)
        for dx in (-30,30):
            merlon=a.attach('3004',to=roof.stud.near((x+dx,-152,-10)),by=('hole',0),orient=TURN,color='tan')
        # Low central rounded merlons leave the characteristic notches.
        for dx in (-10,10):
            a.attach('6091',to=roof.stud.near((x+dx,-152,10)),by=('hole',1),orient=ID,color='tan')
    # The arch rests exactly on the inner front columns at the second course.
    supports=[]
    for x in (-80,80):
        base=a.add('3001',pose=move(x,0,-40),color='dark tan')
        support=a.attach('3010',to=base.stud[1],by=('hole',0),orient=ID,color='bright light yellow')
        supports.append(a.attach('30414',to=support.stud[0],by=('hole',0),orient=ID,color='tan'))
    arch=a.attach('15254',to=supports[0].stud[-1],by=('hole',0),orient=ID,color='light bluish gray')
    # Sand-colored top courses above the entrance.
    a.attach('3622',to=arch.stud[0],by=('hole',0),orient=ID,color='tan')
    a.attach('3622',to=arch.stud[3],by=('hole',0),orient=ID,color='tan')
    # A pennant clipped around a pole, with a triangular orange tip.
    pole=a.attach('3957b',to=merlon.stud[0],by=('tube',0),orient=ID,color='light bluish gray')
    clip=a.attach('61252',to=pole.bar[0],by=('clip',0),orient=spin((0,0,1),90) @ spin((1,0,0),90),slide=26,color='light bluish gray')
    pennant=a.attach('3710',to=clip.stud[0],by=('hole',0),orient=spin((1,0,0),90),color='orange')
    a.attach('54200',to=pennant.stud[-1],by=('hole',0),orient=spin((1,0,0),90),color='red')
    return a


def crab():
    a=Assembly('red crab with raised claw')
    feet=a.add('3009',pose=move(0,0,10),color='red')
    body=a.attach('3001',to=feet.stud[1],by=('hole',1),orient=ID,color='red')
    # A pair of mirrored wedges smooths the front of the shell.
    a.attach('85984',to=body.stud[0],by=('hole',0),orient=ID,color='red')
    a.attach('85984',to=body.stud[4],by=('hole',1),orient=spin(UP,180),color='red')
    # Small tapered toes sit on round foot pads in front of the shell.
    for x in (-30,30):
        pad=a.add('6141',pose=move(x,16,-30),color='red')
        a.attach('54200',to=pad.stud[0],by=('hole',0),orient=ID,color='red')
    caps=[]
    for x in (-20,20):
        caps.append(a.attach('30165',to=body.stud.near((x-10,-24,10)),by=('hole',0),orient=ID,color='red'))
    for cap,idx in zip(caps,(1,0)):
        stalk=a.attach('47905',to=cap.open[idx],by=('hole',0),orient=ID,color='black')
        a.attach('98138p07',to=stalk.open[0],by=('tube',0),color='white')
    # Opposing side studs turn the arches into open C-shaped pincers.
    for side in (-1,1):
        arm=a.attach('3004',to=feet.stud[0 if side<0 else -1],by=('hole',1 if side<0 else 0),orient=ID,color='red')
        arm=a.attach('3004',to=arm.stud[0],by=('hole',0),orient=ID,color='red')
        holder=a.attach('47905',to=arm.stud[0 if side<0 else 1],by=('hole',0),orient=TURN,color='red')
        a.attach('3659',to=holder.open[1 if side<0 else 0],by=('hole',0),orient=spin((0,0,1),-90 if side<0 else 90),color='red')
    return a


def bucket():
    a=Assembly('tipped blue bucket')
    base=a.add('3031',color='blue')
    for z in (-30,30):
        wall=a.attach('30414',to=base.stud.near((-30 if z<0 else 30,0,z)),by=('hole',0),orient=ID if z<0 else spin(UP,180),color='blue')
        for j in range(2):
            wall=a.attach('3710',to=wall.stud[0],by=('hole',0),orient=ID if z<0 else spin(UP,180),color='blue')
    for x in (-40,40):
        bottom=a.attach('3003',to=base.stud.near((x+10 if x<0 else x-10,0,-10)),by=('hole',2 if x<0 else 0),orient=ID,color='blue')
        upper=a.attach('3003',to=bottom.stud[0],by=('hole',0),orient=ID,color='blue')
        post=a.attach('3005',to=upper.stud.near((x+10 if x<0 else x-10,-48,-10)),by=('hole',0),orient=ID,color='light bluish gray')
        if x<0: handle_post=post
    a.attach('3010',to=handle_post.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    return a


def build():
    scene=Assembly('Crab King — sandcastle at the beach')
    scene.add(castle())
    # The pale beach plate has the same ground plane as the castle foundations.
    beach=scene.add('3032',pose=move(0,16,-80) @ TURN,color='yellow')
    scene.add(crab(),pose=move(0,-8,-80))
    # Low sand banks support the two outer pointed walking feet.
    for x in (-50,50):
        sand=scene.add('3023b',pose=move(x,16,-100) @ TURN,color='tan')
        sand=scene.attach('3023b',to=sand.stud[0],by=('hole',0),orient=TURN,color='tan')
        scene.attach('85984',to=sand.stud[1],by=('hole',1),orient=TURN,color='red')
    for dx in (-20,20):
        for dz in (-20,20):
            scene.add('3068b',pose=move(193+dx,16,-97+dz),color='dark tan')
    scene.add(bucket(),pose=move(210,-44,-80) @ spin(UP,45) @ spin((0,0,1),-90))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=15,el=20)
