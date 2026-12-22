"""Leek Knight: a brick-built, defiant white duck. Native units are LDU."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view, parts
from pathlib import Path
import numpy as np

FRONT = spin((1,0,0), 90)

def put(a, stem, x, y, z, color='white', rot=ID, root=False):
    """Seat a part at a specified grid position using an exact stud connection."""
    pose = move(x,y,z) @ rot
    if root:
        return a.add(stem, pose=pose, color=color)
    for source in (*connectors(stem,'hole'), *connectors(stem,'tube'), *connectors(stem,'post')):
        p = np.array(pose(source.at))
        axis = np.array(pose.dir(source.axis))
        for child in reversed(a.children):
            if isinstance(child.what, Assembly):
                continue
            for target in (*child.stud, *child.open):
                if compatible(target,source) and np.linalg.norm(p-np.array(target.at)) < 1e-7 and np.linalg.norm(axis-np.array(target.axis)) < 1e-7:
                    return a.attach(stem,to=target,by=source,orient=rot,color=color)
    raise ValueError(f'No support for {stem} at {x,y,z}')


def body_and_head(a):
    base = put(a,'89523',0,0,0,'dark tan',root=True)
    a.attach('89523',to=base.hole[0],by=('stud',0),orient=ID,color='dark bluish gray')
    # Two broad, staggered webbed feet brace the little knight.
    for x,z in [(-40,-40),(40,0)]:
        foot=put(a,'3020',x,-8,z,'bright light orange',spin(UP,90))
        for dx in [-10,10]:
            put(a,'11477',x+dx,-8,z-20,'bright light orange')
        put(a,'6143',x,-32,z+20,'bright light orange')
        put(a,'3022',x,-40,z+20,'bright light orange')
    put(a,'3032',0,-48,0)
    put(a,'3001',0,-72,0)
    put(a,'3010',0,-72,-30)
    put(a,'3010',0,-72,30)
    for side in [-1,1]:
        holders={}
        for z in [-30,-10,10,30]:
            holders[z]=put(a,'87087',side*50,-72,z,rot=spin(UP,90*side))
        r=spin((0,0,1),90*side) @ spin(UP,-90 if side==1 else 90)
        for z in [-10,30]:
            a.attach('15068',to=holders[z].open[0],by=('hole',2 if side==1 else 3),orient=r,color='white')
    # SNOT front and side shoulders.
    put(a,'3001',0,-96,0)
    front=put(a,'30414',0,-96,-30)
    rear=put(a,'30414',0,-96,30,rot=spin(UP,180))
    for idx in [1,3]:
        a.attach('24309',to=rear.open[idx],by=('hole',2),orient=spin((1,0,0),-90),color='white')
    shoulders=[]
    for side in [-1,1]:
        r=spin(UP, 90*side)
        for z in [-30,-10,10]:
            h=put(a,'87087',side*50,-96,z,rot=r)
            if z==-10: shoulders.append(h)
        put(a,'3005',side*50,-96,30)
    for idx in [1,3]:
        a.attach('24309',to=front.open[idx],by=('hole',2),orient=FRONT @ spin(UP,180),color='white')
    top=put(a,'3032',0,-104,0)
    for x in [-50,50]:
        put(a,'11477',x,-104,-20)
        put(a,'11477',x,-104,20,rot=spin(UP,180))
    put(a,'3020',0,-112,40)
    for x in [-20,20]:
        put(a,'15068',x,-112,60)
    # Neck tapers below the generously sized head.
    put(a,'3003',0,-128,0)
    put(a,'3032',0,-136,0)
    # The flat lower bill projects ahead of the face.
    bill=put(a,'3031',0,-144,-60,'yellow')
    put(a,'3020',0,-152,-40,'yellow')
    for x in [-20,20]:
        put(a,'15068',x,-144,-80,'yellow')
    # Lower head: leave room for the bill at the center of the front row.
    put(a,'3001',0,-160,0)
    put(a,'3010',0,-160,30)
    for x in [-50,50]:
        put(a,'3004',x,-160,0,rot=spin(UP,90))
        put(a,'3005',x,-160,-30)
        put(a,'3005',x,-160,30)
    put(a,'3710',0,-160,-30)
    put(a,'3032',0,-168,0)
    # Eye row.
    put(a,'3001',0,-192,0)
    rear_head={}
    for x in [-50,-30,-10,10,30,50]:
        rear_head[x]=put(a,'26604' if abs(x)==50 else '87087',x,-192,30,rot=spin(UP,180 if x<50 else 90))
    for x in [-50,-10,30]:
        a.attach('93606',to=rear_head[x].open.near((x,-182,40)),by=('hole',5),orient=spin((1,0,0),-90),color='white')
    eyes=[]
    for x in [-50,-30,-10,10,30,50]:
        h=put(a,'87087' if abs(x)==30 else '3005',x,-192,-30)
        if abs(x)==30:
            spacer=a.attach('6141',to=h.open[0],by=('tube',0),orient=FRONT,color='white')
            eye=a.attach('18674',to=spacer.stud[0],by=('tube',0),orient=FRONT,color='white')
            a.attach('98138',to=eye.open[0],by=('tube',0),color='black')
            eyes.append(h)
    for side in [-1,1]:
        r=spin((0,0,1),90*side) @ spin(UP,-90 if side==1 else 90)
        for z in [-10,10]:
            h=put(a,'87087',side*50,-192,z,rot=spin(UP,90*side))
            if z==-10:
                a.attach('93606',to=h.open[0],by=('hole',5 if side==1 else 7),orient=r,color='white')
        a.attach('93606',to=rear_head[side*50].open.near((side*60,-182,30)),by=('hole',5 if side==1 else 7),orient=r,color='white')
    # Brow row: sharply descending toward the center of the face.
    put(a,'3001',0,-216,0)
    put(a,'3009',0,-216,30)
    for x in [-50,-30,-10,10,30,50]:
        h=put(a,'87087' if abs(x)==30 else '3005',x,-216,-30)
        if abs(x)==30:
            a.attach('3069b',to=h.open[0],by=('hole',1),orient=spin((0,0,1),(20 if x<0 else -20)) @ FRONT,color='black')
    for x in [-50,50]:
        put(a,'3004',x,-216,0,rot=spin(UP,90))
    # Rounded crown, smooth with six broad curved caps.
    for x in [-40,0,40]:
        put(a,'15068',x,-216,-20)
        put(a,'15068',x,-216,20,rot=spin(UP,180))
    return shoulders, base


def leaf_blade(label, shade):
    a=Assembly(label)
    p=put(a,'3460',0,0,0,shade,root=True)
    put(a,'6636',-20,-8,0,shade)
    put(a,'50950',70,-24,0,shade,spin(UP,-90))
    return a,p.hole[0]


def leek():
    a=Assembly('Leek lance')
    root=a.add('11211',pose=move(0,0,-10),color='green')
    put(a,'3004',0,0,10,'green',root=True)
    last=root
    # Long edible stalk: green through lime to the flat white cut end.
    for shade,count in [('green',5),('lime',4),('yellowish green',2),('white',4)]:
        for _ in range(count):
            last=a.attach('6143',to=last.stud[0],by=('hole',0),orient=ID,color=shade)
    a.attach('14769',to=last.stud[0],by=('hole',0),orient=ID,color='white')
    last=root
    for _ in range(5):
        last=a.attach('6143',to=last.hole[0],by=('stud',0),orient=ID,color='green')
    # A two-sided collar gives three separate ribbons of foliage solid roots.
    front=a.attach('11211',to=last.hole[0],by=('stud',0),orient=ID,color='dark green')
    back=a.attach('11211',to=last.hole[3],by=('stud',0),orient=spin(UP,180),color='dark green')
    fan=a.attach('3710',to=front.open[0],by=('hole',1),orient=FRONT,color='dark green')
    for i,angle in enumerate([10,-10]):
        unit,join=leaf_blade('Leek leaf '+str(i+1),'green' if i==0 else 'dark green')
        a.attach(unit,to=fan.stud[0 if i==0 else 3],by=join,orient=spin((0,0,1),angle) @ FRONT @ spin(UP,-90))
    unit,join=leaf_blade('Leek leaf 3','green')
    a.attach(unit,to=back.open[0],by=join,orient=spin((0,0,1),-4) @ spin((1,0,0),-90) @ spin(UP,90))
    return a,root.open[0]


def shield():
    a=Assembly('Round leaf shield')
    root=a.add('74611',color='dark green')
    # Four smooth quadrants form the broad leaf blade; its veins occupy the gaps.
    for angle in [0,90,180,270]:
        r=spin(UP,angle)
        x,_,z=r((40,0,-40))
        support=put(a,'18674',x,-8,z,'green')
        a.attach('79393',to=support.open[0],by=('hole',1),orient=r,color='green')
    for z in [-30,30]:
        put(a,'3794b',0,-8,z,'green')
    put(a,'6636',0,-16,0,'lime',spin(UP,90))
    for x,angle in [(-30,-30),(30,30)]:
        p=put(a,'3794b',x,-8,0,'green',spin(UP,90))
        p=a.attach('6141',to=p.open[0],by=('tube',0),orient=ID,color='lime')
        a.attach('3069b',to=p.stud[0],by=('hole',1),orient=spin(UP,angle),color='lime')
    a.attach('3023',to=root.hole.near((-10,8,-70)),by=('stud',0),orient=spin(UP,-90),color='green')
    return a,root.hole.near((-10,8,-10))


def arms_and_weapons(a, shoulders):
    wrists=[]
    for side,h in zip([-1,1],shoulders):
        side_pose=spin((0,0,1),90*side) @ spin(UP,-90)
        mount=a.attach('22890',to=h.open[0],by=('hole',0),orient=side_pose,color='white')
        wrist=a.attach('14418',to=mount.ball[0],by=('ball',0),orient=FRONT @ (spin(UP,180) if side==1 else ID),color='white')
        wrists.append(wrist)
    hand=a.attach('3020',to=wrists[0].open[0],by=('hole',6),orient=FRONT,color='white')
    unit,join=shield()
    a.attach(unit,to=hand.stud[2],by=join,orient=FRONT)
    # The lance is gripped from its side, leaving the rear stalk unobstructed.
    grip=a.attach('87087',to=wrists[1].open[0],by=('hole',0),orient=FRONT,color='white')
    palm=a.attach('3023',to=grip.open[0],by=('hole',0),orient=spin((1,0,0),180),color='white')
    for stud in palm.stud:
        a.attach('98138',to=stud,by=('tube',0),orient=spin((1,0,0),180),color='white')
    a.attach('11477',to=wrists[1].open[1],by=('hole',1),orient=FRONT,color='white')
    unit,join=leek()
    a.attach(unit,to=palm.hole[1],by=join,orient=FRONT)


def build():
    """Return the complete 179-piece, physically connected display model."""
    model=Assembly('The Leek Knight')
    shoulders,base=body_and_head(model)
    arms_and_weapons(model,shoulders)
    return model

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=40,el=22,width=1800,height=1100)
