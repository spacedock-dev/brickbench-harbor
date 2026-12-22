"""Bonewake: a four-armed pirate skeleton display sculpture."""
from pathlib import Path

from brickagent import Assembly, ID, UP, spin, check, view

WHITE = 'white'
BONE = 'tan'
BLACK = 'black'
FRONT = spin((1, 0, 0), 90)
BACK = spin((1, 0, 0), -90)


def on(m, stem, target, source=0, color=WHITE, orient=ID, **kw):
    return m.attach(stem, to=target, by=('hole', source), orient=orient, color=color, **kw)


def skull():
    m = Assembly('Oversized skull and gold-trimmed bicorne')
    floor = m.add('3032', color=WHITE)
    low=[]
    for x in (-40, 0, 40):
        low.append(on(m,'11211',floor.stud.near((x-10,0,-30))))
    middle=on(m,'3009',floor.stud.near((-50,0,-10)))
    rear=on(m,'3001',floor.stud.near((-30,0,10)))
    for x in (-50,50):
        on(m,'1748',floor.stud.near((x,0,10)),orient=spin(UP,90))
    # Two plate layers align the face panels with the twenty-LDU stud grid.
    cap=on(m,'3032',low[0].stud[0])
    cap=on(m,'3032',cap.stud[0])
    upper=[]
    for x in (-40,0,40):
        upper.append(on(m,'11211',cap.stud.near((x-10,-40,-30))))
    mid=on(m,'3009',cap.stud.near((-50,-40,-10)))
    # Rear studded mounts carry two rounded sections of the cranial shell.
    rear_mid=on(m,'3009',cap.stud.near((-50,-40,10)))
    rear_row=[]
    for x in (-40,0,40):
        rear_row.append(on(m,'11211',cap.stud.near((x+10,-40,30)),source=0,orient=spin(UP,180)))
    rear_mounts=[rear_row]
    facemount=upper[1]
    for tier in range(2):
        upper=[on(m,'3004',b.stud[0]) for b in upper]
        mid=on(m,'3009',mid.stud[0])
        rear_mid=on(m,'3009',rear_mid.stud[0])
        rear_row=[on(m,'11211' if tier==1 else '3004',b.stud[0],orient=spin(UP,180)) for b in rear_row]
        if tier==1:
            rear_mounts.append(rear_row)
    for row in rear_mounts:
        for b in row:
            on(m,'15068',b.open[1],source=2,orient=BACK)
    roof=on(m,'3035',upper[0].stud[0],source=4)
    # Two coplanar panels leave the jaw narrower than the cranium.
    jaw=on(m,'3795',low[1].open[1],source=6,orient=FRONT)
    face=on(m,'3035',facemount.open[1],source=16,orient=FRONT)
    def fs(x,z):
        panel=jaw if z < -20 else face
        return panel.stud.near((x,-z-64,-48))
    for x in (-40,40):
        on(m,'14769',fs(x-10,10),color=BLACK,orient=FRONT)
    # Nose cavity, cheekbones and broad two-row grin.
    for x,angle in [(-10,90),(10,-90)]:
        on(m,'54200',fs(x,-10),color=BLACK,orient=FRONT @ spin(UP,angle))
    for x,turn in [(-70,-90),(70,90)]:
        on(m,'11477',fs(x,-10),source=1,orient=FRONT @ spin(UP,turn))
    mouth=on(m,'3795',jaw.stud[0],color=BLACK,orient=FRONT)
    for i in range(6):
        for row in range(2):
            on(m,'24246',mouth.stud[2*i+row],orient=FRONT @ spin(UP,0 if row else 180),
               color='pearl gold' if (i==4 and row==1) else WHITE)
    # Raised, slightly angled brow bones give the grin a mischievous look.
    for x,tilt in [(-40,-12),(40,12)]:
        brow=on(m,'15573',fs(x-10,50),orient=FRONT)
        on(m,'3069b',brow.open[0],source=1,orient=FRONT @ spin(UP,tilt))
    on(m,'3069b',fs(-10,50),orient=FRONT)
    for x in (-70,70):
        on(m,'3070b',fs(x,50),orient=FRONT)
        for z in (10,30):
            orbit=on(m,'3024',fs(x,z),orient=FRONT)
            on(m,'54200',orbit.stud[0],orient=FRONT @ spin(UP,90 if x>0 else -90))
    # Small central bridge between sockets.
    on(m,'3069b',fs(-10,30),orient=FRONT)
    brim=on(m,'3029',roof.stud[0],source=8,color=BLACK)
    crownfront=on(m,'3009',brim.stud.near((-50,brim.stud[0].at[1],-10)),color=BLACK)
    crownrear=on(m,'2456',brim.stud.near((-50,brim.stud[0].at[1],10)),color=BLACK)
    frontmount=on(m,'11211',brim.stud.near((-10,brim.stud[0].at[1],-30)),color=BLACK)
    # Raised front brim: two tapered wings sweep up at the outer corners.
    panel=on(m,'3020',frontmount.open[0],source=2,orient=FRONT,color=BLACK)
    left=on(m,'54384',panel.stud[0],source=1,orient=FRONT @ spin(UP,90),color=BLACK)
    right=on(m,'54383',panel.stud[6],source=6,orient=FRONT @ spin(UP,-90),color=BLACK)
    on(m,'2431',left.stud[5],source=0,orient=FRONT,color='pearl gold')
    on(m,'2431',right.stud[5],source=0,orient=FRONT,color='pearl gold')
    badge=on(m,'3068bp9b',left.stud[0],orient=FRONT,color=WHITE)
    top=on(m,'3032',frontmount.stud[0],source=8,color=BLACK)
    for x in (-40,0,40):
        on(m,'15068',top.stud.near((x-10,top.stud[0].at[1],-10)),source=2,color=BLACK)
    for x in (-100,100):
        on(m,'15068',brim.stud.near((x-10,brim.stud[0].at[1],-10)),source=2,color=BLACK)
        on(m,'3069b',brim.stud.near((x-10,brim.stud[0].at[1],30)),color=BLACK)
    check(m, contacts=[(badge.hole[2],right.stud[3]),
                       (roof.hole[6],rear_mid.stud[0]),
                       (top.hole[3],crownrear.stud[1])], stability=False)
    return m, floor.hole[9]


def arm(m, shoulder, side, raised, weapon):
    upper_angle=(-110 if raised else -65)*side
    lower_angle=(-155 if raised else -100)*side
    u=spin((0,0,1),upper_angle)
    l=spin((0,0,1),lower_angle)
    bar=m.attach('87994',to=shoulder.clip[0],by=('bar',0),orient=FRONT,slide=20,color=WHITE)
    root=m.attach('11090',to=bar.bar[0],by=('clip',1),orient=u @ FRONT,slide=25,color=WHITE)
    humerus=m.attach('92691',to=root.clip[0],by=('bar',0),orient=u,slide=36,color=WHITE)
    end=m.attach('11090',to=humerus.bar[0],by=('clip',0),orient=u @ FRONT,slide=-36,color=WHITE)
    elbow=m.attach('48729b',to=end.clip[1],by=('bar',0),orient=l @ BACK,slide=-12,color=WHITE)
    radius=m.attach('92691',to=elbow.clip[0],by=('bar',0),orient=l,slide=-36,color=WHITE)
    wrist=m.attach('11090',to=radius.bar[0],by=('clip',0),orient=l @ BACK,slide=-36,color=WHITE)
    wangle=((-25 if raised else -65)*side) if weapon!='hook' else -15
    wp=spin((0,0,1),wangle)
    palm=m.attach('48729b',to=wrist.clip[1],by=('bar',0),orient=wp @ FRONT,slide=-12,color=WHITE)
    if weapon=='hook':
        grip=wp @ spin((0,0,1),-90)
        knuckles=m.attach('32828',to=palm.clip[0],by=('bar',0),orient=grip,color=WHITE)
        socket=on(m,'6541',knuckles.open[0],source=2,orient=grip @ spin(UP,-90))
        m.attach('32551',to=socket.socket[0],by=('axle',0),orient=wp,color='rust')
        m.attach('98138',to=socket.open[0],by=('tube',0),orient=grip,color=WHITE)
    else:
        stem={'sword':'24108','cutlass':'43887','rapier':'93550'}[weapon]
        m.attach(stem,to=palm.clip[0],by=('bar',0),orient=wp @ spin(UP,90),slide=-3 if weapon=='rapier' else 0,color='flat silver')


def build():
    m=Assembly('Bonewake — four-armed pirate of the bone reef')
    base=m.add('3033',color=WHITE)
    cap=on(m,'3031',base.stud.near((-30,0,-30)))
    # A ring of long bones and a second tier of shorter crossed bones.
    for x,z,angle in [(-70,0,0),(70,0,0),(0,-50,90),(0,50,90)]:
        clip=on(m,'15712',base.stud.near((x,0,z)),orient=spin(UP,angle))
        m.attach('92691',to=clip.clip[0],by=('bar',0),orient=spin(UP,angle) @ FRONT,color=WHITE)
    for x,z,angle in [(-50,-30,45),(50,-30,-45),(-50,30,-45),(50,30,45)]:
        support=on(m,'3005',base.stud.near((x,0,z)),color=BONE)
        if x==-50 and z==-30:
            perch=support
            for _ in range(3):
                perch=m.attach('6141',to=perch.stud[0],by=('tube',0),orient=ID,color=WHITE)
            on(m,'93066',perch.stud[0],orient=spin(UP,15))
        else:
            angle=90 if (x==50 and z==-30) else angle
            clip=on(m,'15712',support.stud[0],orient=spin(UP,angle))
            m.attach('92691' if (x==50 and z==-30) else '93160',to=clip.clip[0],by=('bar',0),orient=spin(UP,angle) @ FRONT,color=WHITE)
    for x in (-30,30):
        on(m,'11477',cap.stud.near((x,-8,-10)),source=1)
    # Vertebrae shift left and right on exact studs to form a continuous S curve.
    prev=cap
    px=0
    for x in (0,20,40,20,0):
        if x<px:
            vertebra=on(m,'3941',prev.stud[0],source=2)
        elif x>px:
            vertebra=on(m,'3941',prev.stud[2])
        else:
            vertebra=on(m,'3941',prev.stud.near((x-10,prev.stud[0].at[1],-10)))
        prev=on(m,'4032a',vertebra.stud[0],color=BONE)
        px=x
    for level in range(4):
        front=on(m,'11211',prev.stud[0])
        rear=on(m,'11211',prev.stud[1],source=1,orient=spin(UP,180))
        for idx,turn in [(1,90),(0,-90)]:
            on(m,'11477' if level<2 else '50950',rear.open[idx],source=1,orient=BACK @ spin(UP,turn))
        ribbase=on(m,'3710',front.open[0],source=1,orient=FRONT)
        for stud,turn in [(0,90),(3,-90)]:
            on(m,'11477' if level<2 else '50950',ribbase.stud[stud],source=1,orient=FRONT @ spin(UP,turn))
        sternum=on(m,'3023',ribbase.stud[1],orient=FRONT)
        on(m,'3069b',sternum.stud[0],orient=FRONT)
        if level in (0,3):
            beam=on(m,'4477',rear.stud[1],source=4)
            # Both shoulder clips sit outside the axial column.
            for side,weapon in [(-1,'sword' if level==3 else 'rapier'),(1,'cutlass' if level==3 else 'hook')]:
                shoulder=on(m,'15712',beam.stud[0 if side<0 else 9])
                arm(m,shoulder,side,level==3,weapon)
            frontplate=on(m,'3023',front.stud[0])
            prev=on(m,'3022',frontplate.stud[0])
        else:
            prev=on(m,'3022',front.stud[0])
    neck=on(m,'3941',prev.stud[0])
    head,foot=skull()
    m.attach(head,to=neck.stud[0],by=foot,orient=ID,color=WHITE)
    return m


if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model,out / 'preview.png',az=15,el=12)
