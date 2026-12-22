from brickagent import Assembly, ID, UP, move, spin, check, view
import math
from pathlib import Path

# X is the train's length, with the smiling end at negative X.
def stack(a, stem, x, y, z, color, rot=ID):
    return a.add(stem, pose=move(x,y,z) @ rot, color=color)

def square_wheel():
    w=Assembly('square_wheel')
    p=w.add('3031', color='black')
    # Smooth, square tyre, with a contrasting small round hub.
    for x in [-30,30]:
        for z in [-20,20]:
            stack(w,'3069b',x,-8,z,'black',spin(UP,90))
    for x in [-10,10]:
        for z in [-30,30]:
            stack(w,'3070b',x,-8,z,'black')
    h=w.attach('4032a',to=p.stud[5],by=('hole',0),orient=ID,color='pearl gold')
    w.attach('4150',to=h.stud[0],by=('hole',0),orient=ID,color='pearl gold')
    return w,p.tube[4]

def locomotive():
    a=Assembly('Bluebell_engine')
    deck=a.add('3027',color='red')
    # Three pairs of round driving wheels on real cross axles.
    wheel_pins={-72:[],72:[]}
    rod_contacts=[]
    for x in [-100,-20,100]:
        bearing=stack(a,'32064b',x,8,-10,'black')
        axle=a.attach('3707',to=bearing.cross[0],by=('axle',0),orient=spin(UP,90),color='black')
        for z in [-72,72]:
            wheel=a.attach('85489b',to=axle.axle[0],by=('cross',0),orient=ID,slide=-(z+10),color='red')
            pin=a.attach('4274',to=wheel.socket[0],by=('pin',0),orient=spin(UP,-90 if z<0 else 90),color='light bluish gray')
            wheel_pins[z].append(pin)
    for z,pins in wheel_pins.items():
        rod=a.attach('60479',to=pins[0].open[0],by=('hole',1),orient=spin((1,0,0),90 if z<0 else -90),color='pearl gold')
        rod_contacts.extend([(rod.hole[5],pins[1].open[0]),(rod.hole[11],pins[2].open[0])])
        for i in range(0,12,2):
            a.attach('3069b',to=rod.stud[i],by=('hole',0),orient=spin((1,0,0),90 if z<0 else -90),color='pearl gold')
    # Low black running boards outside the boiler.
    for z in [-50,50]:
        stack(a,'3460',-60,-8,z,'black')
        stack(a,'2431',-60,-16,z,'black')
        stack(a,'2431',20,-16,z,'black')
    # Front buffer beam and lamps.
    for z in [-50,50]:
        b=stack(a,'87087',-150,-24,z,'red',spin(UP,-90))
        a.attach('6141',to=b.open[0],by=('tube',0),color='pearl gold')
        stack(a,'3070b',-150,-32,z,'red')
    # A hidden vertical bearing supports the horizontal round boiler.
    stack(a,'3005',70,-24,-10,'blue')
    stack(a,'3005',70,-48,-10,'blue')
    support=stack(a,'87087',70,-72,-10,'blue',spin(UP,-90))
    # Round boiler: stacked cylinder courses, gold band, and circular face.
    # The boiler local +Y points towards the cab; its studs face the nose.
    R=spin((0,0,1),-90)
    boiler=a.attach('6222',to=support.open[0],by=('hole',3),orient=R,color='blue')
    cylinders=[boiler]
    # Repeated circular courses extend from the cab to the face.
    for stem,c,kind in [('6222','blue','open')]*5+[('60474','pearl gold','open'),('6222','blue','stud'),('6222','blue','open')]:
        boiler=a.attach(stem,to=getattr(boiler,kind)[3],by=('hole',3),orient=R,color=c)
        if stem=='6222': cylinders.append(boiler)
    # A small gold steam dome sits behind the tall chimney.
    dome_pin=a.attach('4274',to=cylinders[3].socket[3],by=('pin',0),orient=R,color='black')
    dome=a.attach('3062b',to=dome_pin.open[0],by=('tube',0),orient=ID,color='pearl gold')
    a.attach('98138',to=dome.open[0],by=('tube',0),orient=ID,color='pearl gold')
    face=a.attach('60474',to=boiler.open[3],by=('hole',3),orient=R,color='light bluish gray')
    # White eyes on the upper half and a printed friendly smile below.
    for i in [7,8]:
        a.attach('98138p07',to=face.stud[i],by=('tube',0),orient=R,color='white')
    a.attach('3069bp69',to=face.stud[3],by=('hole',2),orient=R @ spin(UP,-90),color='light bluish gray')
    # Chimney receives a vertical axle through the top radial hole.
    chimney_axle=a.attach('3704',to=boiler.socket[3],by=('axle',0),orient=spin((0,0,1),90),slide=-14,color='black')
    lower=a.attach('3941',to=chimney_axle.axle[0],by=('cross',0),orient=ID,slide=10,color='black')
    upper=a.attach('18674',to=lower.stud[0],by=('hole',0),orient=ID,color='black')
    neck=a.attach('3062b',to=upper.open[0],by=('tube',0),orient=ID,color='black')
    flare=a.attach('49309',to=neck.open[0],by=('tube',0),orient=ID,color='black')
    a.attach('15535',to=flare.open[0],by=('hole',0),orient=ID,color='black')
    # Cab: wide windows and a cream trim beneath a black overhanging roof.
    for z in [-50,50]:
        sill=stack(a,'3010',100,-24,z,'blue')
        win=a.attach('4033c01',to=sill.stud[0],by=('hole',0),orient=ID,color='blue')
        a.attach('3710',to=win.open[0],by=('hole',0),orient=ID,color='tan')
    for z in [-30,-10,10,30]:
        for level in [-24,-48,-72,-96]:
            stack(a,'3005',130,level,z,'blue')
        stack(a,'3024',130,-104,z,'tan')
    for z in [-50,50]: stack(a,'3710',100,-112,z,'tan')
    stack(a,'3710',130,-112,0,'tan',spin(UP,90))
    roof=stack(a,'3958',100,-120,0,'black')
    for x in [50,70,90,110,130,150]:
        for z in [-40,40]:
            stack(a,'3069b',x,-128,z,'black',spin(UP,90))
    for x in [60,100,140]:
        stack(a,'3068b',x,-128,0,'black')
    coupler=a.attach('22890',to=deck.hole.near((150,8,10)),by=('open',1),orient=ID,color='black')
    return a,coupler.ball[0],rod_contacts

def caboose():
    a=Assembly('Square_wheel_caboose')
    deck=a.add('3033',color='red')
    for x in [-60,60]:
        for z in [-50,50]:
            R=ID if z<0 else spin(UP,180)
            b=stack(a,'87087',x+10,8,z,'black',R)
            wheel,hub=square_wheel()
            a.attach(wheel,to=b.open[0],by=hub,orient=spin((1,0,0),90 if z<0 else -90),color='black')
    # Six-stud cabin, with end platforms and airy windows.
    for z in [-50,50]:
        bottom=stack(a,'3009',0,-24,z,'red')
        # window and solid end pillars occupy 2 + 2 + 2 studs.
        for x in [-40,40]:
            for y in [-48,-72,-96]: stack(a,'3004',x,y,z,'red')
        win=stack(a,'4035c01',0,-96,z,'red')
        stack(a,'3666',0,-104,z,'tan')
    for x in [-50,50]:
        for z in [-20,20]:
            for y in [-24,-48,-72,-96]:
                stack(a,'3004',x,y,z,'red',spin(UP,90))
        for z in [-30,-10,10,30]: stack(a,'3024',x,-104,z,'tan')
    # Overhanging roof and a small lookout cupola.
    stack(a,'3036',0,-112,0,'black')
    for x in [-60,-20,20,60]:
        for z in [-40,40]: stack(a,'3068b',x,-120,z,'black')
    for z in [-10,10]:
        stack(a,'3004',0,-136,z,'red')
        stack(a,'60592c01',0,-184,z,'red')
    for x in [-30,30]:
        for y in [-136,-160,-184]: stack(a,'3004',x,y,0,'red',spin(UP,90))
    stack(a,'3032',0,-192,0,'black')
    for x in [-40,0,40]:
        for z in [-20,20]: stack(a,'3068b',x,-200,z,'black')
    # Platform steps and short gold handrail posts.
    for x in [-90,90]:
        for z in [-30,30]:
            p=stack(a,'3062b',x,-24,z,'pearl gold')
            a.attach('98138',to=p.open[0],by=('tube',0),color='pearl gold')
        stack(a,'3069b',x,-8,0,'black',spin(UP,90))
    socket=stack(a,'14418',-80,8,10,'black',spin(UP,180))
    return a,socket.ball[0]

def build():
    train=Assembly('Bluebell_and_the_square_wheeled_caboose')
    loco,ball,contacts=locomotive()
    engine=train.add(loco)
    car,socket=caboose()
    drawbar=train.attach('14419',to=engine.connector(ball),by=('ball',1),orient=spin((0,0,1),math.degrees(math.asin(-2/60))) @ spin(UP,180),color='black')
    train.attach(car,to=drawbar.ball[0],by=socket,orient=ID)
    train.validation_contacts=[(engine.connector(left),engine.connector(right)) for left,right in contacts]
    return train

if __name__=='__main__':
    m=build()
    check(m,contacts=m.validation_contacts)
    out=Path(__file__).resolve().parent
    m.write(out/'model.mpd')
    view(m,out/'preview.png',az=225,el=20)
