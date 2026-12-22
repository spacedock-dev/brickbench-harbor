"""The Red Widow: a suspended steam engine carried by eight spider legs."""
from brickagent import Assembly, ID, UP, move, spin, check, measure, view
from brickagent.pose import Pose
import math
from pathlib import Path
import numpy as np


def beam_orientation(degrees):
    a = math.radians(degrees)
    z = np.array([math.cos(a), math.sin(a), 0.0])
    y = np.array([0.0, 0.0, 1.0])
    x = np.cross(y, z)
    return Pose(tuple(np.column_stack((x, y, z)).ravel()))


def spider_leg():
    leg = Assembly('jointed_black_leg')
    shoulder = leg.add('14418', pose=spin(UP, 180), color='black')
    block = leg.attach('3700', to=shoulder.open[0], by=('hole', 2), orient=ID, color='black')
    pin = leg.attach('2780', to=block.socket[0], by=('pin', 0), align=((1,0,0),(0,0,1)), color='black')
    thigh = leg.attach('40490', to=pin.pin[1], by=('socket', 0), orient=beam_orientation(-12), color='black')
    knee = leg.attach('2780', to=thigh.socket[-1], by=('pin', 0), align=((1,0,0),(0,0,-1)), color='black')
    shin = leg.attach('41239', to=knee.pin[1], by=('socket', 0), orient=beam_orientation(67), color='black')
    return leg, shoulder.ball[0]


def face():
    f = Assembly('pale_toothed_grin')
    disc = f.add('11213', color='light bluish gray')
    # In this frame +Z points toward the forehead.
    def stud(x,z):
        return disc.stud.near((x,0,z))
    for x,z in [(-10,50),(10,50),(-50,10),(50,10),(-50,-10),(50,-10),(-10,-50),(10,-50)]:
        f.attach('98138', to=stud(x,z), by=('tube',0), color='light bluish gray')
    for x in [-30,30]:
        eye=f.attach('4032a', to=stud(x,10), by=('hole',0 if x==-30 else 2), orient=ID, color='white')
        f.attach('98138', to=eye.stud[2 if x==-30 else 0], by=('tube',0), color='black')
        f.attach('54200', to=eye.stud[1 if x==-30 else 3], by=('hole',0), orient=spin(UP,90 if x==-30 else -90), color='black')

    # Raised teeth overfly smooth black tiles, leaving clearance under each tip.
    for x in [-30,-10,10,30]:
        f.attach('3070b',to=stud(x,-30),by=('hole',0),color='black')
        gum=f.attach('3024',to=stud(x,-10),by=('hole',0),color='black')
        fang=f.attach('49668',to=gum.stud[0],by=('hole',0),orient=ID,color='white')
        f.attach('98138',to=fang.stud[0],by=('tube',0),color='white')

    return f, disc.hole[3]


def build():
    train=Assembly('The_Red_Widow')
    chassis=train.add('92438',pose=spin(UP,90),color='black')
    # Scarlet running boards are narrower than the eight shoulder joints.
    for side in [-1,1]:
        for z in [-120,-40,40,120]:
            train.add('3710',pose=move(side*30,-8,z)@spin(UP,90),color='red')
    # Four paired ball mounts. Their angles produce an open, legible fan.
    leg, shoulder = spider_leg()
    for side in [-1,1]:
        for z,fan in [(-130,-38),(-50,-16),(50,15),(130,38)]:
            orient=ID if side==1 else spin(UP,180)
            hip=train.add('22890',pose=move(side*60,-8,z)@orient,color='black')
            yaw = fan if side==1 else 180-fan
            train.attach(leg,to=hip.ball[0],by=shoulder,orient=spin(UP,yaw),color='black')
    # Three red driving axles, suspended well above the rail heads.
    wheels={-1:[],1:[]}
    closing_contacts=[]
    for z in [-100,0,100]:
        holders=[]
        for x in [-30,30]:
            train.add('3004',pose=move(x,8,z)@spin(UP,90),color='black')
            train.add('3023',pose=move(x,32,z)@spin(UP,90),color='black')
            holders.append(train.add('3700',pose=move(x,40,z)@spin(UP,90),color='black'))
        axle=train.attach('3737',to=holders[0].socket[0],by=('axle',0),orient=ID,slide=30,color='black')
        closing_contacts.append((axle.axle[0],holders[1].socket[0]))
        for side in [-1,1]:
            wheel=train.attach('85489a',to=axle.axle[0],by=('cross',0),orient=spin(UP,90),slide=side*90,color='red')
            wheels[side].append(wheel)
    for side in [-1,1]:
        crank_pins=[]
        for wheel in wheels[side]:
            crank_pins.append(train.attach('2780',to=wheel.socket[0],by=('pin',0),align=((1,0,0),(side,0,0)),color='black'))
        rod=train.attach('32525',to=crank_pins[0].pin[1],by=('socket',0),orient=spin((0,0,1),90 if side==1 else -90),color='light bluish gray')
        closing_contacts.extend((rod.socket[index],pin.pin[1]) for index,pin in [(5,crank_pins[1]),(10,crank_pins[2])])
    # A SNOT saddle holds the rear of the horizontal, truly round boiler.
    train.add('3022',pose=move(0,-8,80),color='red')
    bracket=train.add('3956',pose=move(0,-16,80),color='red')
    rear=train.attach('18897',to=bracket.stud[0],by=('hole',8),orient=spin((1,0,0),90),color='red')
    closing_contacts.append((rear.hole[14],bracket.stud[1]))
    boiler=[rear]
    previous=rear
    for i in range(6):
        target=previous.stud.near(previous.pose((-30,0,-30)))
        if i in (1,4):
            previous=train.attach('11213',to=target,by=('hole',3),orient=spin((1,0,0),90),color='black')
            target=previous.stud.near(previous.pose((-30,0,-30)))
        previous=train.attach('18897',to=target,by=('hole',3),orient=spin((1,0,0),90),color='red')
        boiler.append(previous)
    facial, face_mount=face()
    train.attach(facial,to=boiler[-1].stud[0],by=face_mount,orient=spin((1,0,0),90))
    # Upper chimney is connected through a vertical pin in the boiler's top.
    p=train.attach('18651',to=boiler[4].socket[2],by=('pin',0),align=((1,0,0),(0,-1,0)),color='black')
    chimneybase=train.attach('6143',to=p.axle[0],by=('cross',0),orient=ID,color='black')
    chimney=train.attach('6143',to=chimneybase.stud[0],by=('hole',0),orient=ID,color='black')
    cap=train.attach('4032a',to=chimney.stud[0],by=('hole',0),orient=ID,color='black')
    train.attach('68547',to=cap.cross[0],by=('bar',0),orient=spin(UP,90),slide=-8,color='black')
    # A small brass steam dome sits behind the chimney.
    dp=train.attach('43093',to=boiler[1].socket[2],by=('pin',0),align=((1,0,0),(0,-1,0)),color='black')
    train.attach('30367b',to=dp.axle[0],by=('cross',0),orient=ID,slide=-4,color='pearl gold')
    # Red front beam and two round buffers.
    beam=train.add('3008',pose=move(0,-32,-150),color='red')
    for x in [-70,70]:
        buffer_holder=train.attach('87087',to=beam.stud.near((x,-32,-150)),by=('hole',0),orient=ID,color='red')
        buffer=train.attach('6141',to=buffer_holder.open[0],by=('tube',0),orient=spin((1,0,0),90),color='black')
        train.attach('98138',to=buffer.stud[0],by=('tube',0),orient=spin((1,0,0),90),color='light bluish gray')
    # Cab walls frame open windows instead of filling the rear with a solid block.
    for x in [-60,60]:
        train.add('3022',pose=move(x,-8,100),color='red')
        train.add('3023',pose=move(x,-8,150),color='red')
        for z in [100,140]:
            train.add('3003',pose=move(x,-32,z),color='red')
        for z in [90,150]:
            train.add('3004',pose=move(x,-56,z),color='red')
            train.add('3004',pose=move(x,-80,z),color='red')
        train.add('2456',pose=move(x,-104,120)@spin(UP,90),color='red')
    # Rear wall and a black roof with a slight overhang.
    for x in [-20,20]:
        for y in [-32,-56,-80]:
            train.add('3004',pose=move(x,y,150),color='red')
    roof=train.add('3036',pose=move(0,-112,120),color='black')
    for x in [-60,-20,20,60]:
        train.add('24309',pose=move(x,-136,90)@spin(UP,180),color='black')
        train.add('24309',pose=move(x,-136,150),color='black')
    # Place the complete spider on its eight equally low feet.
    scene=Assembly('Red_Widow_railway_scene')
    floor=measure(train)[1][1]
    placed_train=scene.add(train,pose=move(0,-floor,0))
    track=Assembly('short_railway_with_brown_sleepers')
    for z in [-150,-110,-70,-30,10,50,90,130]:
        track.add('4477',pose=move(0,0,z),color='reddish brown')
    for x in [-70,70]:
        track.add('3228c',pose=move(x,-16,0)@spin(UP,90),color='dark bluish gray')
    scene.add(track,pose=move(0,-8,0))
    scene.validation_contacts=tuple((placed_train.connector(a),placed_train.connector(b)) for a,b in closing_contacts)
    return scene


if __name__=='__main__':
    model=build()
    checked=check(model,contacts=model.validation_contacts)
    assert len(checked) <= 400, 'The scene exceeds the piece budget'
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=35,el=22)
