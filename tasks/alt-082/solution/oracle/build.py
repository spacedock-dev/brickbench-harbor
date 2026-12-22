"""Castaway Cove -- a brick-built pirate shipwreck on a sandy shore."""
from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, check, view


def mast():
    m = Assembly('Leaning mast and ragged sail')
    foot = m.add('60471', color='black')
    current = m.attach('3062b', to=foot.stud[0], by=('tube',0), color='reddish brown')
    current = m.attach('3062b', to=current.open[0], by=('tube',0), color='reddish brown')
    yard = m.attach('2456', to=current.open[0], by=('hole',5), color='black', orient=ID)
    # A forward row of white planks makes a torn, slatted sail.
    a = m.attach('2877', to=yard.stud[2], by=('hole',0), color='white', orient=ID)
    b = m.attach('2877', to=yard.stud[6], by=('hole',0), color='white', orient=ID)
    a2=m.attach('2877', to=a.stud[0], by=('hole',0), color='white', orient=ID)
    m.attach('2877', to=b.stud[0], by=('hole',0), color='white', orient=ID)
    m.attach('15332', to=a2.stud[0], by=('hole',0), color='white', orient=ID)
    # The mast continues behind the sail.
    current = m.attach('3062b', to=yard.stud[5], by=('tube',0), color='dark orange', orient=ID)
    for _ in range(3):
        current=m.attach('3062b', to=current.open[0], by=('tube',0), color='dark orange', orient=ID)
    cap=m.attach('47905', to=current.open[0], by=('hole',0), color='black', orient=ID)
    flag=m.attach('3002', to=cap.open[1], by=('hole',3), orient=spin((1,0,0),-90), color='black')
    m.attach('98138p07', to=flag.stud[0], by=('tube',0), color='white')
    m.attach('98138p07', to=flag.stud[2], by=('tube',0), color='white')
    m.attach('3069b', to=flag.stud[1], by=('hole',0), color='white', orient=spin((1,0,0),-90))
    return m, foot.hinge[0]


def hull(label, bow=False):
    h=Assembly(label)
    # Two separated decks have real exposed cross-sections at the break.
    f1=h.add('3002', pose=at(x=-1.5,z=-1), color='reddish brown')
    h.add('3002', pose=at(x=-1.5,z=1), color='reddish brown')
    for z in (-1,1):
        h.add('3003', pose=at(x=1,z=z), color='medium nougat')
    deck=h.add('3795', pose=at(y=-1), color='reddish brown')
    h.add('3010', pose=at(x=-1,y=-3,z=-1.5), color='reddish brown')
    for x in (-2,0):
        h.add('30136', pose=at(x=x,y=-3,z=1.5), color='dark orange')
    for z in (-1.5,1.5):
        stump=h.add('3005', pose=at(x=1.5,y=-3,z=z), color='medium nougat')
        if z<0:
            h.attach('3040b', to=stump.stud[0], by=('hole',1), orient=spin(UP,90), color='reddish brown')
    h.add('3004', pose=at(x=2,y=-4,z=.5), color='medium nougat')
    if bow:
        prow=h.add('3660b', pose=at(x=-3.5)@spin(UP,-90), color='reddish brown')
        h.attach('3004', to=prow.open[0], by=('hole',0), orient=spin(UP,90), color='black')
    else:
        # A surviving arched stern cabin and dark lattice window.
        win=h.add('30044', pose=at(x=-2.5,y=-9,z=0)@spin(UP,90), color='reddish brown')
        h.attach('30046', to=win.hinge[0], by=('hinge',0), color='black')
        mount=h.attach('92582', to=deck.stud[5], by=('hole',0), orient=spin(UP,-90), color='black')
        unit,joint=mast()
        h.attach(unit, to=mount.hinge[0], by=joint, orient=spin((1,0,0),50))
    return h, f1.hole[0]


def chest():
    c=Assembly('Open treasure chest')
    floor=c.add('3020', pose=at(z=-1), color='tan')
    c.add('3020', pose=at(z=1), color='tan')
    for z,angle in ((-1.5,0),(1.5,180)):
        c.add('15207', pose=at(y=-3,z=z)@spin(UP,angle), color='reddish brown')
    c.add('3004', pose=at(x=-1.5,y=-3)@spin(UP,90), color='medium nougat')
    c.add('30136',pose=at(x=1.5,y=-3)@spin(UP,90),color='dark orange')
    mount=c.add('92582',pose=at(x=1,y=-4),color='black')
    # The metal-backed wood lid is built in its own flat frame, then opened.
    lid=Assembly('Wooden treasure chest lid')
    hinge=lid.add('60471',color='black')
    panel=lid.attach('11212',to=hinge.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    for x in (-.5,1.5):
        lid.add('3010',pose=at(x=x,y=-4,z=1.5)@spin(UP,90),color='reddish brown')
    for z in (.5,2.5):
        lid.add('3004',pose=at(x=.5,y=-4,z=z)@spin(UP,90),color='medium nougat')
    c.attach(lid,to=mount.hinge[0],by=hinge.hinge[0],orient=spin((0,0,1),65)@spin(UP,90))
    for z in (-.5,.5):
        gem=c.add('6141',pose=at(x=-.5,y=-1,z=z),color='trans orange')
        if z<0:
            c.attach('59900',to=gem.stud[0],by=('tube',0),color='trans orange')
        else:
            gold=c.attach('3005',to=gem.stud[0],by=('hole',0),color='yellow')
            c.attach('33291',to=gold.stud[0],by=('tube',0),color='bright light orange')
    return c, floor.hole[0]


def crab():
    c=Assembly('Red shore crab')
    front=c.add('3710',color='orange')
    rear=c.add('3710',pose=at(z=-1),color='orange')
    body=c.attach('30165',to=front.stud[1],by=('hole',1),color='red',orient=ID)
    for index,source in ((0,1),(3,0)):
        c.attach('85984',to=rear.stud[index],by=('hole',source),color='red',orient=ID)
        arm=c.attach('3004',to=front.stud[index],by=('hole',0),orient=spin(UP,90),color='red')
        claw=c.attach('3004',to=arm.stud[1],by=('hole',source),orient=ID,color='red')
        c.attach('54200',to=claw.stud[index//3],by=('hole',0),color='red',orient=spin(UP,180))
        c.attach('85984',to=claw.stud[1-index//3],by=('hole',0),color='red',orient=spin(UP,90))
    for stud in body.open:
        eye=c.attach('6141',to=stud,by=('tube',0),color='red',orient=ID)
        c.attach('98138p07',to=eye.stud[0],by=('tube',0),color='white',orient=ID)
    return c,front.hole[0]


def build():
    scene=Assembly('Castaway Cove — the broken pirate ship')
    base=scene.add('91405',color='bright green')
    # Surface bricks interlock with a single sturdy foundation.
    def ground(stem,x,z,col,rot=0):
        return scene.add(stem,pose=at(x=x,y=-3,z=z)@spin(UP,rot),color=col)
    for x in (-6,-2,2,6):
        ground('3001',x,-6,'yellow')
        ground('3001',x,-4,'dark tan')
    for x in (-6,-2): ground('3001',x,-2,'tan')
    for x in (1,3,5,7): ground('3003',x,-2,'dark tan')
    for z in (-.5,.5):
        for x in (-6,-2,2,6):ground('3010',x,z,'bright light yellow')
    for x in (-6.5,-3.5,-.5,2.5):ground('3622',x,1.5,'tan')
    for x in (5,7,-7,-5):ground('3004',x,1.5 if x>0 else 2.5,'tan')
    for x in (-3,-1,1,3,5,7):ground('3004',x,2.5,'bright light yellow')
    for x in (-7,-5,-3,-1):ground('3004',x,3.5,'medium azure')
    for x in (1,3,5,7):ground('3004',x,3.5,'dark azure')
    for x in (-6,-2,2,6):
        ground('3001',x,5,'medium azure')
        ground('3001',x,7,'blue')
    # Back edge: a low band of tropical greenery.
    for x in (-7,-5,-3,-1,1,3,5,7):ground('3004',x,-7.5,'dark green')
    stern,_=hull('Broken stern with leaning mast')
    # Both halves seat on the same beach grid, with a staggered break.
    scene.add(stern,pose=at(x=-5,y=-6,z=-1))
    bow,_=hull('Broken bow',bow=True)
    scene.add(bow,pose=at(x=4,y=-6,z=-2)@spin(UP,180))
    box,_=chest()
    scene.add(box,pose=at(y=-4,z=2))
    animal,_=crab()
    scene.add(animal,pose=at(x=5,y=-4,z=3.5))
    # Shore foam, washed-up stones and small seaweed clusters.
    for x in (-5,-3):
        scene.add('3069b',pose=at(x=x,y=-4,z=3.5),color='white')
    for x in (-6,0):
        scene.add('3068b',pose=at(x=x,y=-4,z=-4),color='dark tan')
    for x,z in ((-5,7.5),(-5,5.5),(0,5.5),(5,7.5)):
        scene.add('93273',pose=at(x=x,y=-3,z=z)@spin(UP,90),color='medium azure')
    for x in (-6.5,-3.5,7.5):
        scene.add('4727',pose=at(x=x,y=-6,z=-7.5),color='bright green')
    for x in (-.5,3.5):
        scene.add('50950',pose=at(x=x,y=-6,z=-6.5)@spin(UP,90),color='tan')
    scene.add('30136',pose=at(x=0,y=-6,z=-5.5),color='dark orange')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=155,el=35)
    view(model,output/'rear.png',az=25,el=35)
