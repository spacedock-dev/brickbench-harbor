"""Kraken at the bow -- a brick-built pirate vignette.
Native LDraw coordinates: X/Z horizontal, negative Y up.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
import numpy as np

class Builder:
    def __init__(self):
        self.model = Assembly('Kraken at the bow')
        self.mounts = []
    def pose(self, stem, color, pose):
        # Seat an exact source underside on an existing stud, including SNOT faces.
        for hole in (*connectors(stem,'hole'), *connectors(stem,'tube')):
            p, axis = pose(hole.at), pose.dir(hole.axis)
            for stud in reversed(self.mounts):
                if np.linalg.norm(np.array(p)-stud.at)<1e-7 and np.linalg.norm(np.array(axis)-stud.axis)<1e-7:
                    obj=self.model.attach(stem,to=stud,by=(hole.type,hole.index),orient=type(pose)(pose.rot),color=color)
                    self.mounts.extend((*obj.stud,*obj.open))
                    return obj
        obj=self.model.add(stem,pose=pose,color=color)
        self.mounts.extend((*obj.stud,*obj.open))
        return obj
    def put(self, stem, color, x, z, y, angle=0):
        return self.pose(stem,color,move(20*x,y,20*z) @ spin(UP,angle))
    def attach(self, stem, color, to, by, orient=None, **kw):
        obj=self.model.attach(stem,color=color,to=to,by=by,orient=orient,**kw)
        self.mounts.extend((*obj.stud,*obj.open))
        return obj

def build():
    b=Builder()
    # Studded ocean: the hidden green support bricks sit beneath the hull.
    b.put('91405','bright green',0,0,0)
    water = {
      -7:[(4,'3001','dark azure'),(4,'3001','blue'),(4,'3001','medium azure'),(4,'3001','dark azure')],
      -5:[(4,'3001','blue'),(4,'3001','dark azure'),(4,'3001','blue'),(4,'3001','medium azure')],
      -3:[(4,'3001','blue')]+[(4,'3001','dark green')]*3,
      -1:[(4,'3001','dark azure')]+[(4,'3001','green')]*3,
       1:[(4,'3001','medium azure'),(4,'3001','blue'),(4,'3001','medium azure'),(4,'3001','blue')],
       3:[(4,'SKIP','dark green')]+[(3,'3002','blue')]*4,
       5:[(4,'SKIP','green')]+[(2,'3003','blue')]*4+[(2,'3003','medium azure')]*2,
       7:[(2,'3003','medium azure')]*2+[(1,'3004','dark blue')]*12,
    }
    for z,row in water.items():
        edge=-8
        for width,stem,col in row:
            if stem!='SKIP': b.put(stem,col,edge+width/2,z,-24,90 if width==1 else 0)
            edge+=width
    b.put('3031','blue',-6,4,-8)
    b.put('3031','blue',-7,4,-16)
    b.put('3031','blue',-6,4,-24)
    # Broad black keel and a stepped, flared wooden hull.
    b.put('3029','dark bluish gray',2,-2,-32)
    for z in (-3,-1):
        for x in (-2.5,.5,3.5,6.5): b.put('3002','black',x,z,-56)
    for x in (2,6): b.put('3001','dark tan',x,-2,-80)
    b.put('3003','dark tan',-2,-2,-80)
    b.put('3004','dark red',-.5,-2,-80,90)
    # Inverted slopes widen the gunwales from four to six studs.
    for x in (1,3):
        b.put('3660b','reddish brown' if x!=3 else 'tan',x,-3.5,-80)
        b.put('3660b','reddish brown' if x!=3 else 'tan',x,-.5,-80,180)
    # Narrow brown ends leave a chamfer at each of the four corners.
    for x in (5,7):
        b.put('3004','medium nougat',x,-3.5,-80)
        b.put('3004','medium nougat',x,-.5,-80)
    b.put('3676','dark bluish gray',-3.5,-3.5,-80,270)
    b.put('3676','dark bluish gray',-3.5,-.5,-80,180)
    b.put('3660b','reddish brown',-3.5,-2,-80,270)
    b.put('3069b','white',-4.5,-2,-88,90)
    b.put('3660b','reddish brown',-1,-.5,-80,180)
    def boat_put(stem,col,x,z,y,angle=0): return b.put(stem,col,x,z,y+8,angle)
    def boat_pose(stem,col,pose): return b.pose(stem,col,move(0,8,0) @ pose)
    for x in (-1,5): boat_put('3795','reddish brown',x,-4,-96)
    for x in (-2,2): boat_put('3020','tan',x,-2,-96)
    for x in (5,7): boat_put('3022','tan',x,-2,-96)
    for x in (-3,-1): boat_put('3068b','dark tan',x,0,-96)
    for z in (-.5,.5):
        boat_put('3710','tan',2,z,-96)
        for x in (5,7): boat_put('3023b','tan',x,z,-96)
    # Low rails, with a gap for the arm slithering across the deck.
    for z in (-4.5,.5):
        boat_put('3010','reddish brown',3,z,-120)
        boat_put('3004','dark red',6,z,-120)
    boat_put('15207','reddish brown',7.5,-2,-120,90)
    # Bow sprit projects past the cutwater.
    boat_put('3009','dark orange',-3,-3.5,-120)
    boat_put('3040b','reddish brown',-5.5,-3.5,-144,270)
    # Mast, built from paired logs with a round upper section.
    for level in range(8): boat_put('30136','dark orange',1,-.5,-120-24*level)
    for y in (-312,-336):
        for x in (.5,1.5): boat_put('3062b','dark orange',x,-.5,y)
    # SNOT mounts support the solid, billowing white sail.
    boat_put('30414','blue',1,-.5,-360,180)
    boat_put('3710','blue',1,-.5,-368)
    boat_put('3710','blue',1,-.5,-376)
    boat_put('30414','blue',1,-.5,-400,180)
    orient=spin((1,0,0),-90)
    for y in (-360,-400):
        boat_pose('6215','white',move(40,y,24) @ orient)
        boat_pose('6215','white',move(0,y,24) @ orient @ spin(UP,180))
    boat_put('3010','reddish brown',1,-.5,-424)
    boat_put('3062b','reddish brown',.5,-.5,-448)
    # Black pennant with a sloping tip.
    boat_put('3004','black',1,-.5,-472)
    boat_put('85984','black',2,-.5,-472)
    def pirate_put(stem,col,x,z,y,angle=0): return boat_put(stem,col,x+1,z,y,angle)
    # Pirate at the stern: boots, navy trousers, red coat, yellow head and tricorn.
    for x in (3.5,5.5): pirate_put('3004','black',x,-2,-120,90)
    for x in (3.5,5.5): pirate_put('3004','dark blue',x,-2,-144,90)
    pirate_put('2456','dark red',5,-2,-168)
    pirate_put('3001','red',5,-2,-192)
    left=pirate_put('47905','red',2.5,-1.5,-192)
    right=pirate_put('47905','red',7.5,-1.5,-192)
    # An arm lowered at the left side; the other bent up in front, holding the sword.
    # Forward-facing underside with local X pointing upward.
    raised=type(ID)((0,0,1,-1,0,0,0,-1,0))
    low=b.attach('3004','bright light yellow',left.open[1],('hole',0),orient=spin((1,0,0),-90))
    b.attach('3005','yellow',low.stud[0],('hole',0),orient=spin((1,0,0),-90))
    arm=b.attach('3004','bright light yellow',right.open[1],('hole',0),orient=raised)
    hand=b.attach('3005','yellow',arm.stud[1],('hole',0),orient=raised)
    cutlass=Assembly('Raised cutlass')
    guard=cutlass.add('3004',color='light bluish gray')
    cutlass.attach('2431',to=guard.stud[0],by=('hole',0),orient=spin(UP,-90),color='light bluish gray')
    b.model.attach(cutlass,to=hand.stud[0],by=guard.hole[0],orient=spin((1,0,0),-90))
    pirate_put('3001','yellow',5,-2,-216)
    face=pirate_put('30414','tan',5,-1.5,-240,180)
    pirate_put('3010','bright light yellow',5,-2.5,-240)
    b.attach('98138p07','white',face.open[2],('tube',0))
    b.attach('6141','dark bluish gray',face.open[0],('tube',0))
    b.attach('6141','reddish brown',face.open[1],('tube',0))
    pirate_put('3001','yellow',5,-2,-264)
    pirate_put('2456','black',5,-2,-288)
    for x in (2.5,7.5): pirate_put('3040b','black',x,-1.5,-312,180)
    pirate_put('3003','dark red',5,-2,-312)
    pirate_put('85984','black',5,-1.5,-312)
    # Octopus mantle. The printed eyes contrast with the warm pale underside.
    for z in (3,5): b.put('3001','dark purple',-6,z,-48)
    for x in (-7,-5):
        for z in (3,5): b.put('3003','dark purple',x,z,-72)
    for y in (-96,-120):
        for z in (3,5): b.put('3001','bright pink',-6,z,y)
    for x in (-7,-5): b.put('3003','bright pink',x,3,-144)
    for x in (-7,-5): b.put('3004','bright pink',x,4.5,-144)
    eyes=b.put('30414','tan',-6,5.5,-144,180)
    for i in (0,3): b.attach('98138p07','white',eyes.open[i],('tube',0))
    for i in (1,2): b.attach('6141','dark purple',eyes.open[i],('tube',0))
    b.put('3037','magenta',-6,3.5,-168)
    b.put('3037','magenta',-6,4.5,-168,180)
    for x in (-7,-5):
        for z in ((3.5,4.5) if x==-7 else (3.5,)): b.put('85984','dark purple',x,z,-168)
    # Arm 1 -- rises out of the water and slithers across the full deck.
    for y in (-48,-72): b.put('3003','bright pink',-3,3,y)
    b.put('3003','bright pink',-3,2,-96)
    b.put('3010','bright pink',-2.5,0,-120,90)
    b.put('3004','bright pink',-2.5,-2,-144,90)
    b.put('3039','magenta',-2.5,0,-144,270)
    b.put('3004','bright pink',-2.5,-3,-168,90)
    b.put('3040b','magenta',-2.5,-3.5,-192)
    # Arm 2 -- a rising diagonal, followed by a spiral surrounding the mast.
    b.put('3010','bright pink',-3,4.5,-192)
    b.put('3010','bright pink',-1.5,3,-216,90)
    b.put('3039','magenta',-4,4.5,-216)
    b.put('3004','bright pink',-1,1.5,-240)
    b.put('3010','bright pink',-.5,0,-264,90)
    b.put('3710','magenta',1,-1.5,-272)
    b.put('3039','magenta',-.5,0,-288,270)
    b.put('3004','bright pink',2.5,-1,-296,90)
    b.put('3040b','magenta',2.5,-.5,-320,180)
    # Six remaining arms fan out from the mantle, with raised curled ends.
    b.put('3003','bright pink',-6,7,-48)
    b.put('3004','bright pink',-5,7.5,-72)
    b.put('3040b','magenta',-4.5,7.5,-96,270)
    b.put('3004','bright pink',-7,7.5,-72)
    b.put('3040b','magenta',-7.5,7.5,-96,90)
    b.put('3003','dark pink',-9,3,-40)
    b.put('3039','magenta',-9,3.5,-64)
    b.put('3003','dark pink',-9,5,-40)
    b.put('3039','magenta',-9,5.5,-64,180)
    b.put('3003','dark pink',-6,1,-48)
    b.put('3039','magenta',-6,.5,-72)
    b.put('3003','dark pink',-3,5,-48)
    b.put('3039','magenta',-2.5,5,-72,90)
    b.put('3005','bright pink',-2.5,5.5,-96)
    b.put('3039','magenta',-2,5.5,-120)
    b.put('54200','dark pink',-2.5,5.5,-120)
    # Smooth ocean swells share a nested definition, with foam at the front.
    swell=Assembly('Ocean swell')
    crest=swell.add('93273',color='medium azure')
    for x,z in ((4.5,4),(7.5,4),(-.5,6),(-5.5,-6)):
        to=min(b.mounts,key=lambda c: np.linalg.norm(np.array(c.at)-np.array((20*x,-24,20*(z-1.5)))))
        b.model.attach(swell,to=to,by=crest.hole[2],orient=ID)
    for x,z in ((-.5,-6.5),(3.5,-6.5),(6.5,-6.5),(1.5,5.5)):
        b.put('50950','medium azure',x,z,-48)
    for x,z in ((4,6.5),(-3,7.5)):
        b.put('3069b','white',x,z,-32)
    return b.model

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=160, el=28)
