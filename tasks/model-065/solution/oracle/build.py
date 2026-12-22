"""Lemon Scream — a brick-built display sculpture with articulated raised arms."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view
import numpy as np
from pathlib import Path

YELLOW = 'yellow'
DARK = 'dark bluish gray'
FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)


def seated(model, stem, xyz, color, supports, orient=ID):
    """Seat a part at a designed grid position, recording an exact stud join."""
    pose = move(*xyz) @ orient
    for source in connectors(stem, 'hole'):
        point = pose(source.at)
        for support in supports:
            for kind in ('stud', 'open'):
                for target in getattr(support, kind):
                    if np.linalg.norm(np.array(point)-target.at) < 1e-7 and compatible(target, source):
                        return model.attach(stem, to=target, by=(source.type, source.index), orient=orient, color=color)
    raise ValueError(f'No seated join for {stem} at {xyz}')


def backed(model, stem, xyz, color, supports, orient=ID):
    """Plug front-facing studs into the underside to finish the rear shell."""
    pose=move(*xyz) @ orient
    for source in connectors(stem):
        if source.kind != 'stud': continue
        point=pose(source.at)
        for support in supports:
            for target in support.hole:
                if np.linalg.norm(np.array(point)-target.at)<1e-7 and compatible(target,source):
                    return model.attach(stem,to=target,by=(source.type,source.index),orient=orient,color=color)
    raise ValueError(f'No rear join for {stem} at {xyz}')


def lemon_head():
    head = Assembly('Faceted lemon and cavernous scream')
    core = head.add('3035', pose=TURN, color=YELLOW)  # four wide, eight tall
    # Four wedge plates make the swelling sides narrow toward the two poles.
    wings=[]
    for stem, x, z, angle in [('41769',40,40,180), ('41770',-40,40,180),
                              ('41770',40,-40,0), ('41769',-40,-40,0)]:
        wings.append(seated(head,stem,(x,-8,z),YELLOW,[core],spin(UP,angle)))
    top = seated(head,'22391',(0,-32,70),YELLOW,wings,spin(UP,180))
    bottom = seated(head,'22391',(0,-32,-70),YELLOW,wings)
    # Recessed mouth: a continuous tall black aperture with semicircular ends.
    seated(head,'87079',(0,-8,0),'black',[core],TURN)
    seated(head,'1748',(0,-8,50),'black',[core],spin(UP,180))
    seated(head,'1748',(0,-8,-50),'dark red',[core])
    # Raised smooth yellow cheeks form a lip around the opening.
    for x in (-30,30):
        for z in (-40,0):
            seated(head,'3069b',(x,-16,z),YELLOW,wings,TURN)
        seated(head,'3070b',(x,-16,30),YELLOW,wings)
        # Small printed eyes, set beside the nose in yellow sockets.
        socket = seated(head,'3024',(x,-16,50),YELLOW,wings)
        head.attach('98138p07',to=socket.stud[0],by=('tube',0),color='white')
    # Cover the four pole studs; the upper ones carry the long pointed nose.
    nose = seated(head,'3942c',(0,-80,80),YELLOW,[top])
    tip = head.attach('4589',to=nose.open[0],by=('tube',0),orient=ID,color=YELLOW)
    head.attach('24482',to=tip.open[0],by=('post',0),orient=ID,color=YELLOW)
    for x in (-10,10):
        seated(head,'3070b',(x,-40,-70),YELLOW,[bottom])
    # Inverted curved slopes round the rear shell toward both lemon poles.
    rear=[]
    for x in (-30,-10,10,30):
        central = abs(x)==10
        rear.append(backed(head,'13547',(x,8,30 if central else 10),YELLOW,[core],spin(UP,180)))
        rear.append(backed(head,'13547',(x,8,10 if central else -10),YELLOW,[core]))
    backed(head,'11203',(0,24,20),YELLOW,rear)
    return head, core.hole.near((-10,8,-70))


def raised_arm():
    arm=Assembly('Raised sleeve and curling yellow fingers')
    socket=arm.add('14418',color=DARK)
    column=arm.attach('3005',to=socket.open[0],by=('hole',0),orient=ID,color=DARK)
    for _ in range(5):
        column=arm.attach('3005',to=column.stud[0],by=('hole',0),orient=ID,color=DARK)
    cuff=arm.attach('3024',to=column.stud[0],by=('hole',0),color='black')
    wrist=arm.attach('3005',to=cuff.stud[0],by=('hole',0),color=YELLOW)
    palm=arm.attach('61252',to=wrist.stud[0],by=('hole',0),orient=ID,color=YELLOW)
    arm.attach('3070b',to=palm.stud[0],by=('hole',0),color=YELLOW)
    arm.attach('33085',to=palm.clip[0],by=('bar',0),orient=spin((1,0,0),-90),color=YELLOW)
    arm.attach('3070b',to=socket.open[1],by=('hole',0),color=DARK)
    return arm,socket.ball[0]


def build():
    model=Assembly('LEMON SCREAM')
    # A low, tiled black display plinth.
    base=model.add('3036',pose=move(-80,0,0),color='black')
    right=model.add('3036',pose=move(80,0,0),color='black')
    deck=seated(model,'3036',(-80,-8,0),'black',[base])
    deck2=seated(model,'3036',(80,-8,0),'black',[right])
    # A plate across the seam makes the plinth one rigid unit.
    bridge=seated(model,'3020',(0,-16,40),'black',[deck,deck2])
    # Boots: a flat sole, a rounded projecting toe and tall black shafts.
    legs=[]
    for x in (-30,30):
        sole=seated(model,'3623',(x,-16,-10),'black',[deck,deck2],TURN)
        shaft=seated(model,'3004',(x,-40,0),'black',[sole],TURN)
        seated(model,'11477',(x,-16,-40),'black',[sole],spin(UP,180))
        shaft=model.attach('3004',to=shaft.stud[0],by=('hole',0),orient=TURN,color='black')
        for _ in range(5):
            shaft=model.attach('3004',to=shaft.stud[0],by=('hole',0),orient=TURN,color=DARK)
        legs.append(shaft)
    pelvis=seated(model,'3001',(0,-208,0),DARK,legs)
    belt=model.attach('3020',to=pelvis.stud[0],by=('hole',0),orient=ID,color='green')
    buckle=seated(model,'99780',(0,-224,-10),'green',[belt])
    seated(model,'2412b',(0,-226,-32),'light bluish gray',[buckle],FRONT)
    belt_top=[buckle,seated(model,'3710',(0,-224,10),'green',[belt])]
    for x in (-30,30):
        belt_top.append(seated(model,'3024',(x,-224,-10),'green',[belt]))
    torso=seated(model,'3001',(0,-248,0),DARK,belt_top)
    for _ in range(2):
        torso=model.attach('3001',to=torso.stud[0],by=('hole',0),orient=ID,color=DARK)
    shoulder_plate=model.attach('3020',to=torso.stud[0],by=('hole',0),orient=ID,color=DARK)
    shoulders=[]
    for x,angle in [(-20,180),(20,0)]:
        shoulders.append(seated(model,'22890',(x,-312,-10),DARK,[shoulder_plate],spin(UP,angle)))
    seated(model,'2431',(0,-320,-10),DARK,shoulders)
    # Slim neck rises behind the hanging pointed chin.
    neck=seated(model,'3004',(0,-328,10),DARK,[shoulder_plate])
    neck=model.attach('3004',to=neck.stud[0],by=('hole',0),color=YELLOW,orient=ID)
    neck=model.attach('11211',to=neck.stud[0],by=('hole',0),color=YELLOW,orient=ID)
    head, mounting=lemon_head()
    spacer=model.attach('3023',to=neck.open[0],by=('hole',0),orient=FRONT,color=YELLOW)
    model.attach(head,to=spacer.stud[0],by=mounting,orient=FRONT)
    for i,shoulder in enumerate(shoulders):
        arm,joint=raised_arm()
        orientation = spin((0,0,1), -20 if i==0 else 20) @ spin(UP,0 if i==0 else 180)
        model.attach(arm,to=shoulder.ball[0],by=joint,orient=orientation)
    # Smooth the unused display surface; keep the sculpture's mounting studs.
    for x in (-140,-100,-60,-20,20,60,100,140):
        for z in (-40,0,40):
            if x in (-20,20): continue
            seated(model,'3068b',(x,-16,z),'black',[deck,deck2])
    for x in (-10,10):
        for z in (-50,-30,-10,10):
            seated(model,'3070b',(x,-16,z),'black',[deck,deck2])
    for z in (30,50):
        seated(model,'2431',(0,-24,z),'black',[bridge])
    for x in (-30,30):
        seated(model,'3070b',(x,-16,-50),'black',[deck,deck2])
    return model


if __name__ == '__main__':
    sculpture=build()
    check(sculpture)
    output=Path(__file__).resolve().parent
    sculpture.write(output / 'model.mpd')
    view(sculpture,output / 'preview.png',az=25,el=12,width=1200,height=1400)
    view(sculpture,output / 'back.png',az=205,el=16,width=1000,height=1400)
