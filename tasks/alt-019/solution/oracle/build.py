"""Bluebird regional airliner, airport boarding stairs, and brick-built traveler."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view, measure
import numpy as np

R90=spin(UP,90)
R180=spin(UP,180)

def put(a, stem, color, x,y,z, rot=ID):
    """Seat a planned grid location using an exact matching connector when available."""
    pose=move(x,y,z)@rot
    for source in connectors(stem):
        if source.type not in ('hole','tube','stud','open'): continue
        p=np.array(pose(source.at)); axis=np.array(pose.dir(source.axis))
        for old in a.children:
            if isinstance(old.what,Assembly): continue
            for target in old.connectors():
                if target.type not in ('hole','tube','stud','open'): continue
                if compatible(target,source) and np.linalg.norm(p-np.array(target.at))<1e-7 and np.linalg.norm(axis-np.array(target.axis))<1e-7:
                    try:
                        placed=a.attach(stem,to=target,by=(source.type,int(source.address.split('[')[1][:-1])),orient=rot,color=color)
                        if np.linalg.norm(np.array(placed.pose.t)-np.array(pose.t))>1e-7: raise ValueError('placement mismatch')
                        return placed
                    except Exception:
                        raise
    return a.add(stem,pose=pose,color=color)

def airplane():
    a=Assembly('Bluebird passenger airplane')
    # Four rolling wheels in two bogies, both connected to the reinforced belly.
    for x in (-170,30):
        axle=put(a,'2926','black',x,24,0,R90)
        for i in range(2):
            rim=a.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='yellow')
            a.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
        put(a,'3004','dark blue',x,0,0,R90)
        put(a,'3004','black',x,-24,0,R90)
    put(a,'3029','dark bluish gray',-60,-32,0)
    put(a,'3031','blue',100,-32,0)
    for z in (-20,20): put(a,'3020','medium azure',80,-24,z)
    # Low-mounted wings, a wide stepped chord and thin outer tips.
    for side in (-1,1):
        wing=put(a,'3034','light bluish gray',20,-24,side*100,R90)
        put(a,'3031','blue',40,-32,side*100)
        put(a,'3020','medium azure',-20,-40,side*60)
        put(a,'87079','light bluish gray',40,-40,side*100)
        put(a,'2431','light bluish gray',20,-32,side*150)
        # Engine pylon, cylindrical nacelle and dark circular intake.
        put(a,'3005','white',30,-16,side*90)
        holder=put(a,'47905','black',30,8,side*90,spin(UP,-90))
        front=spin((0,0,1),-90)
        c=a.attach('3941',to=holder.open[0],by=('tube',0),orient=front,color='dark purple')
        c2=a.attach('3941',to=c.stud[0],by=('hole',0),orient=front,color='dark purple')
        a.attach('14769',to=c2.stud[0],by=('hole',0),orient=front,color='dark bluish gray')
        a.attach('30367c',to=holder.open[1],by=('tube',0),orient=spin((0,0,1),90),color='white')
    for x in (-140,-60,20,100):
        for z in (-20,20): put(a,'3001','blue' if x<100 else 'medium azure',x,-56,z)
    for side in (-1,1):
        put(a,'3023b','tan',-180,-24,side*30)
        put(a,'3039','blue',-190,-48,side*20,spin(UP,-90))
    # Transparent cockpit and a rhythm of glazed cabin windows and white panels.
    for side in (-1,1):
        put(a,'3039','trans clear',-150,-80,side*20,spin(UP,-90))
        for x,s,c in [(-120,'3004','white'),(-80,'3065','trans clear'),(-40,'2877','white'),(0,'3004','white'),(40,'2877','white'),(100,'30414','blue')]:
            put(a,s,c,x,-80,side*30,ID if side==-1 else R180)
        put(a,'6215','white',-120,-104,side*20,R180)
        put(a,'6215','white',-60,-104,side*20,R180)
        put(a,'87079','light bluish gray',0,-88,side*20)
    put(a,'3001','light bluish gray',100,-80,0)
    for z in (-30,-10,10,30):
        put(a,'50950','medium azure',90,-104,z,spin(UP,-90))
    # A tapered rear body, high fin and symmetrical horizontal stabilizer.
    put(a,'3002','blue',170,-48,0)
    for z in (-10,10): put(a,'3710','blue',160,-24,z)
    # Tail span made from paired long, thin plates.
    put(a,'3460','medium azure',170,-56,0,R90)
    put(a,'3666','medium azure',190,-56,0,R90)
    put(a,'3004','dark blue',170,-80,0,R90)
    put(a,'60481a','white',170,-128,-10,spin(UP,-90))
    put(a,'60481a','white',170,-128,10,spin(UP,-90))
    put(a,'3069b','white',170,-136,0,R90)
    return a

def stairs():
    a=Assembly('Boarding staircase')
    put(a,'3795','reddish brown',0,46,0,R90)
    for z,n in [(-50,1),(-30,2),(-10,3),(10,4)]:
        if n==2:
            for x in (-20,20): put(a,'3004','orange',x,22,z)
        if n>=3:
            for x in (-20,20): put(a,'3245c','light bluish gray',x,-2,z)
        if n==4:
            for x in (-20,20): put(a,'3004','light bluish gray',x,-26,z)
        put(a,'3010','light bluish gray',0,46-24*n,z)
    for x in (-20,20): put(a,'3020','tan',x,-58,20,R90)
    for x in (-30,30): put(a,'15332','white',x,-106,20,R90)
    return a

def traveler():
    a=Assembly('Traveler with suitcase')
    for x in (-30,30): put(a,'3004','black',x,6,0,R90)
    put(a,'3001','red',0,-18,0)
    shoulders=[]
    for x in (-30,30): shoulders.append(put(a,'47905','black',x,-42,10,R90))
    put(a,'3010','orange',0,-42,-10)
    head=put(a,'30414','tan',0,-66,10)
    put(a,'3010','reddish brown',0,-90,10)
    for i in (1,2): a.attach('98138p07',to=head.open[i],by=('tube',0),orient=spin((1,0,0),90),color='white')
    # Outstretched hands; the left hand connects to the red upright case.
    left=a.attach('3005',to=shoulders[0].open[1],by=('hole',0),orient=spin((0,0,1),-90),color='medium nougat')
    right=a.attach('3005',to=shoulders[1].open[0],by=('hole',0),orient=spin((0,0,1),90),color='medium nougat')
    case=a.attach('3004',to=left.stud[0],by=('hole',1),orient=spin((0,0,1),-90),color='dark red')
    a.attach('3069b',to=case.stud[0],by=('hole',0),orient=spin((0,0,1),-90),color='white')
    return a

def build():
    scene=Assembly('Bluebird - ready for boarding')
    plane=airplane(); scene.add(plane)
    step=stairs(); scene.add(step,pose=move(-120,0,-100))
    scene.add(traveler(),pose=move(-110,24,-210)@spin(UP,-25))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=325,el=28)
