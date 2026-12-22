from pathlib import Path
from math import asin, degrees

import numpy as np
from brickagent import Assembly, ID, UP, move, spin, connectors, view

R90 = spin(UP,90)
R180 = spin(UP,180)
RM90 = spin(UP,-90)

def put(a, stem, color, x, y, z, rot=ID):
    return a.add(stem, color=color, pose=move(x,y,z) @ rot)

def atop(a, stem, color, support, x, z, rot=ID, hole=0, kind='hole'):
    c = connectors(stem,kind)[hole]
    q = np.asarray(rot.matrix)[:3,:3] @ np.array(c.at)
    target = (support.stud if len(support.stud) else support.open).near((x+q[0],0,z+q[2]))
    if abs(target.at[0]-x-q[0])>1e-6 or abs(target.at[2]-z-q[2])>1e-6:
        raise ValueError((stem,(x,z),target.at,q))
    return a.attach(stem,to=target,by=(kind,hole),orient=rot,color=color)

def carriage():
    a=Assembly('Royal carriage')
    axle=[]
    for x in (-70,90):
        p=put(a,'2926','black',x,0,0,R90)
        axle.append(p)
        for i in (0,1):
            w=a.attach('6014b',to=p.hinge[i],by=('hinge',0),color='yellow')
            a.attach('87697',to=w.fixed[0],by=('fixed',0),color='black')
    deck=atop(a,'3029','dark bluish gray',axle[0],0,0,hole=8)
    # Purple end walls with a pale yellow waistline.
    wall=[]
    for x in (-20,100):
        b=atop(a,'3001','dark purple',deck,x,0,R90)
        t=atop(a,'3010','bright light yellow',b,x-10,0,R90)
        t2=atop(a,'3010','bright light yellow',b,x+10,0,R90)
        wall.append((t,t2))
    # Slender pillars leave the royal passenger fully visible.
    post=[]
    for x,waist in zip((-20,100),wall):
        p=atop(a,'3245c','light bluish gray',waist[0],x,-30)
        p=atop(a,'3004','dark red',p,x,-30)
        post.append(p)
        window=atop(a,'60593','tan',waist[0],x,30)
        post.append(window)
    # A white balustrade closes the far side without hiding the passenger.
    atop(a,'15332','white',deck,40,30)
    # Long eaves bridge the columns; the barrel roof remains open on both sides.
    eaves={}
    for x in (0,80):
        for z in (-30,30):
            support=post[(0 if x==0 else 2)+(0 if z<0 else 1)]
            eaves[x,z]=atop(a,'3010','bright light yellow',support,x,z,hole=(0 if x==0 else 3))
    roofs=[]
    for x in (0,80):
        for z,r in ((-10,ID),(10,R180)):
            e=eaves[x,-30 if z<0 else 30]
            roofs.append(atop(a,'6081','yellow',e,x,z,r,hole=4))
    for x,roof in zip((0,80),(roofs[0],roofs[2])):
        b=atop(a,'3020','tan',roof,x,0,hole=0)
        atop(a,'87079','light bluish gray',b,x,0)
    # Lamp pair at the front of the passenger compartment.
    for z in (-30,30):
        b=atop(a,'3005','dark red',deck,-50,z)
        p=atop(a,'6141','trans orange',b,-50,z,kind='tube')
        atop(a,'59900','trans orange',p,-50,z,kind='tube')
    # Royal throne and its seated occupant, turned toward the open side.
    seat=atop(a,'3003','dark purple',deck,40,0)
    lap=atop(a,'3039','magenta',seat,40,10)
    # A pale collar sits above the sloping seated robe.
    bodice=atop(a,'3022','tan',lap,40,20)
    eyes=[]
    for x in (30,50):
        eye=atop(a,'47905','black',bodice,x,10)
        a.attach('98138p07',to=eye.open[0],by=('tube',0),color='white')
        eyes.append(eye)
    a.attach('3004',to=eyes[0].open[1],by=('hole',0),orient=spin((1,0,0),-90),color='medium nougat')
    crown=eyes[0]
    # The yellow petals make a crenellated crown, topped with a ruby.
    flower=atop(a,'98262','yellow',crown,30,10,kind='tube')
    atop(a,'6141','red',flower,30,10,kind='tube')
    # Small hands, visible on either side of the lap.
    for x in (10,70):
        arm=atop(a,'3005','medium nougat',deck,x,-10)
        atop(a,'3005','medium nougat',arm,x,-10)
    # An articulated drawbar seats on the front tow pedestal.
    tow=atop(a,'3245c','light bluish gray',deck,-110,0,R90)
    tow=atop(a,'3004','dark bluish gray',tow,-110,0,R90)
    tow=atop(a,'60471','black',tow,-110,0,RM90)
    return a, tow.hinge[0]

def horse():
    a=Assembly('Chestnut horse and harness')
    legs=[]
    for x,xc in ((-280,-270),(-180,-190)):
        for z in (-10,10):
            h=put(a,'3004','black',xc,6,z)
            leg=atop(a,'3005','light bluish gray',h,x,z)
            leg=atop(a,'3005','medium nougat',leg,x,z)
            legs.append(leg)
    bodies=[]
    for x,leg in ((-260,legs[0]),(-200,legs[2])):
        bodies.append(atop(a,'3002','reddish brown',leg,x,0,hole=(0 if x==-260 else 4)))
    back=atop(a,'3795','reddish brown',bodies[0],-230,0)
    neck=atop(a,'3660b','reddish brown',back,-280,0,RM90)
    headplate=atop(a,'3710','orange',neck,-290,-10,hole=2)
    muzzle=atop(a,'3040b','reddish brown',headplate,-300,-10,RM90,hole=1)
    eye=atop(a,'47905','black',headplate,-280,-10)
    for i in (0,1):
        a.attach('98138p07',to=eye.open[i],by=('tube',0),color='white')
    earplate=atop(a,'3023b','tan',eye,-280,0,R90)
    for z in (-10,10):
        atop(a,'3062b','reddish brown',earplate,-280,z,kind='tube')
    atop(a,'3040b','black',headplate,-260,-10,R90,hole=1)
    # A broad harness strap links the two long wooden shafts.
    strap=atop(a,'3795','reddish brown',back,-190,0,R90,hole=4)
    for z in (-30,30):
        atop(a,'3710','tan',strap,-150,z)
    tow=atop(a,'60471','black',strap,-180,0,R90)
    # Saddle blanket and polished saddle.
    saddle=atop(a,'3003','dark red',back,-230,0)
    atop(a,'3068b','dark tan',saddle,-230,0)
    return a, tow.hinge[0]

def drawbar():
    unit=Assembly('Articulated drawbar')
    left=put(unit,'92582','black',-20,0,0,R180)
    right=put(unit,'92582','black',20,0,0)
    atop(unit,'3023b','tan',left,0,-10)
    atop(unit,'3023b','tan',left,0,10)
    return unit,left.hinge[0],right.hinge[0]

def build():
    m=Assembly('The Crowned Traveller')
    c, pin = carriage()
    pc=m.add(c)
    link, rear, front=drawbar()
    pl=m.attach(link,to=pc.connector(pin),by=front,orient=spin((0,0,1),degrees(asin(2/60))))
    h, hitch=horse()
    m.attach(h,to=pl.connector(rear),by=hitch,orient=ID)
    return m

if __name__=='__main__':
    model=build()
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd', check=True)
    view(model,output / 'preview.png',az=35,el=20)
    view(model,output / 'back.png',az=215,el=22)
