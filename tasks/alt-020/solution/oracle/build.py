"""Harvest Hauler: a green tractor, articulated hay wagon and brick-built farmer."""
from math import asin, atan2, degrees, sqrt
from brickagent import Assembly, ID, UP, move, spin, check, view


def on(a, stem, support, x, z, color, rot=ID, underside=False):
    """Seat on the exact stud grid, selecting a matching connector by position."""
    from brickagent import connectors
    source_type, target_type = ('stud', 'hole') if underside else ('hole', 'stud')
    targets = list(getattr(support, target_type))
    if not underside:
        targets += list(support.open)
    for c in (*connectors(stem, source_type), *(connectors(stem,'tube') if not underside else ())):
        p = rot(c.at)
        for t in targets:
            if abs(x+p[0]-t.at[0]) < 1e-6 and abs(z+p[2]-t.at[2]) < 1e-6:
                return a.attach(stem, to=t, by=c, orient=rot, color=color)
    if underside:
        for c in connectors(stem, 'open'):
            p=rot(c.at)
            for t in targets:
                if abs(x+p[0]-t.at[0])<1e-6 and abs(z+p[2]-t.at[2])<1e-6:
                    return a.attach(stem,to=t,by=c,orient=rot,color=color)
    raise ValueError(f'No grid seat for {stem} at {x}, {z}')


def tractor():
    a=Assembly('Green field tractor')
    # Opposed pin bricks form a strong rear axle bearing block.
    rear=a.add('2458', pose=move(40,-24,-10), color='dark bluish gray')
    rear2=a.add('2458', pose=move(40,-24,10) @ spin(UP,180),color='dark bluish gray')
    for bearing, orient in [(rear,ID),(rear2,spin(UP,180))]:
        rim=a.attach('55981',to=bearing.pin[0],by=('socket',0),orient=orient,slide=11,color='black')
        a.attach('58090',to=rim.fixed[0],by=('fixed',0),orient=orient,color='black')
    chassis=on(a,'3034',rear,0,0,'light bluish gray')
    # The front axle is carried beneath a two-stud-wide engine block.
    mount=on(a,'3003',chassis,-60,0,'dark tan',underside=True)
    front=on(a,'2926',mount,-70,0,'black',rot=spin(UP,90),underside=True)
    for j in range(2):
        rim=a.attach('6014b',to=front.hinge[j],by=('hinge',0),color='yellow')
        a.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    on(a,'3004',chassis,-50,0,'dark green',rot=spin(UP,90))
    hood=on(a,'3003',chassis,-20,0,'green')
    upper=on(a,'3039',hood,-30,0,'green',rot=spin(UP,-90))
    on(a,'3004',hood,-10,0,'dark green',rot=spin(UP,90))
    # Vertical exhaust and contrasting orange hazard light.
    exhaust=on(a,'3005',upper,-30,10,'light bluish gray')
    exhaust=on(a,'3005',exhaust,-30,10,'light bluish gray')
    on(a,'6141',exhaust,-30,10,'dark bluish gray')
    on(a,'6141',upper,-30,-10,'trans orange')
    # Front radiator and lamps use a recessed headlight-brick mounting face.
    for z in (-10,10):
        light=on(a,'4070',chassis,-70,z,'green',rot=spin(UP,-90))
        a.attach('6141',to=light.open[0],by=('tube',0),color='trans orange')
    on(a,'2877',light,-70,0,'white',rot=spin(UP,-90))
    # Broad rear fenders clear the larger treaded tires.
    spacer=on(a,'3003',chassis,40,0,'green')
    rearbody=on(a,'3001',spacer,40,0,'green',rot=spin(UP,90))
    for z in (-50,50):
        f=on(a,'3021',rearbody,40,z,'green',rot=spin(UP,90))
        on(a,'2431',f,40,(-50 if z<0 else 50),'green')
    for z in (-10,10):
        on(a,'3040b',rearbody,70,z,'black',rot=spin(UP,-90))
    column=on(a,'3005',chassis,10,-10,'light bluish gray')
    steering=on(a,'47905',column,10,-10,'black')
    rim=on(a,'6141',steering,10,-10,'dark bluish gray')
    a.attach('14769',to=rim.stud[0],by=('tube',0),orient=ID,color='dark bluish gray')
    hitch=on(a,'60471',chassis,70,0,'black',rot=spin(UP,90),underside=True)
    return a,hitch.hinge[0]


def farmer():
    a=Assembly('Farmer in straw hat')
    boots=[]
    for x in (-10,10):
        boot=a.add('3004',pose=move(x,-24,0) @ spin(UP,90),color='black')
        leg=on(a,'3004',boot,x,0,'dark blue',rot=spin(UP,90))
        boots.append(leg)
    bib=on(a,'3003',boots[0],0,0,'blue')
    shoulder=on(a,'3001',bib,0,0,'blue')
    # Broad shoulders support the two arms beside a narrower overall bib.
    for x in (-30,30):
        sleeve=on(a,'3005',shoulder,x,-10,'white',underside=True)
        on(a,'3005',sleeve,x,-10,'medium nougat',underside=True)
    neck=on(a,'47905',shoulder,-10,-10,'black')
    face=a.attach('3022',to=neck.open[0],by=('hole',0),color='tan')
    ordered=sorted(face.stud,key=lambda c:(c.at[1],c.at[0]))
    for c in ordered[:2]:
        a.attach('98138p07',to=c,by=('tube',0),color='white')
    a.attach('3023b',to=ordered[2],by=('hole',0),color='tan',orient=face.pose)
    brim=on(a,'3020',neck,0,0,'tan')
    on(a,'3003',brim,0,0,'medium nougat')
    return a


def build():
    scene=Assembly('Harvest Hauler')
    t,join=tractor()
    # A slight realistic nose-up pitch puts unequal tires on the same ground.
    theta=atan2(19,110)-asin(13/sqrt(110**2+19**2))
    pitch=spin((0,0,1),degrees(theta))
    rear_y=pitch((40,-14,0))[1]
    placed=scene.add(t,pose=move(0,-38-rear_y,0) @ pitch)
    hitch=scene.attach('92582',to=placed.connector(join),by=('hinge',0),orient=ID,color='black')
    hx=hitch.pose.t[0]
    drawbar=on(scene,'3795',hitch,hx+40,0,'reddish brown',underside=True)
    bed=on(scene,'3029',drawbar,hx+200,0,'dark bluish gray')
    bx,_,bz=bed.pose.t
    # Two wheels only: the articulated tongue supports the front of the wagon.
    axle=on(scene,'2926',bed,bx+30,bz,'black',rot=spin(UP,90),underside=True)
    for j in range(2):
        rim=scene.attach('6014b',to=axle.hinge[j],by=('hinge',0),color='yellow')
        scene.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    # Low timber rails and endboards leave the cargo visible.
    for z in (bz-30,bz+30):
        for dx in (-60,60):
            on(scene,'3010',bed,bx+dx,z,'reddish brown')
        on(scene,'30136',bed,bx,z,'dark orange')
    for dx in (-110,110):
        on(scene,'15207',bed,bx+dx,bz,'reddish brown',rot=spin(UP,90))
    # Two rectangular straw bales with a third stacked across them.
    caps=[]
    for dx in (-40,40):
        bale_base=on(scene,'3001',bed,bx+dx,bz,'yellow')
        for zz in (bz-10,bz+10):
            straw=on(scene,'3010',bale_base,bx+dx,zz,'bright light yellow')
            if zz==bz-10:
                straw=on(scene,'30414',straw,bx+dx,zz,'tan')
                scene.attach('3068b',to=straw.open[1],by=('hole',1),color='dark tan')
            else:
                straw=on(scene,'3010',straw,bx+dx,zz,'bright light yellow')
        on(scene,'3068b',straw,bx+dx,bz,'dark tan')
        for xx in (-30,30):
            if dx==-40 and xx==-30:
                caps.append(None)
                continue
            caps.append(on(scene,'3023b',straw,bx+dx+xx,bz,'tan',rot=spin(UP,90)))
    for xx in (-20,20):
        for zz in (bz-10,bz+10):
            support=caps[1] if xx<0 else caps[2]
            straw=on(scene,'3004',support,bx+xx,zz,'bright light yellow')
            # The top bale bridges both lower bales.
            if xx==20 and zz==bz+10: top_support=straw
    on(scene,'3020',top_support,bx,bz,'tan')
    f=farmer()
    scene.add(f,pose=move(bx+80,0,-120))
    return scene


if __name__=='__main__':
    model=build()
    check(model)
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=-25,el=28)
    view(model,output/'back.png',az=155,el=28)
