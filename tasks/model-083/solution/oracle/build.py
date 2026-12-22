"""Captain Brinebelly — brick-built crocodile pirate display model."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view
import numpy as np

FRONT = spin((1,0,0),90)

class Builder:
    """Seat authored grid placements by their coincident native connectors."""
    def __init__(self, model):
        self.model=model
        self.studs=[]
    def put(self, stem, color, x=0, y=0, z=0, orient=ID):
        pose=move(x,y,z)@orient
        for kind in ('hole','tube'):
            for source in connectors(stem,kind):
                pt=np.array(pose(source.at))
                axis=np.array(pose.dir(source.axis))
                for target in reversed(self.studs):
                    if np.linalg.norm(pt-target.at)<1e-7 and np.linalg.norm(axis-target.axis)<1e-7 and compatible(target,source):
                        obj=self.model.attach(stem,to=target,by=(kind,source.index),orient=orient,color=color)
                        self.register(obj)
                        return obj
        obj=self.model.add(stem,pose=pose,color=color)
        self.register(obj)
        return obj
    def register(self,obj):
        for kind in ('stud','open'):
            self.studs.extend(getattr(obj,kind))
    def attach(self,stem,target,by,color,orient=ID):
        obj=self.model.attach(stem,to=target,by=by,orient=orient,color=color)
        self.register(obj)
        return obj

def build():
    model=Assembly('Captain Brinebelly')
    b=Builder(model)
    G='green'; D='dark green'; B='reddish brown'; W='tan'; K='black'
    # Wide, three-clawed feet, and squat ankles.
    for x in (-60,60):
        b.put('3032',D,x,0,-20,spin(UP,90))
        b.put('3001',G,x,-24,0)
        for dx in (-30,-10,10,30):
            b.put('3040b',G,x+dx,-24,-30)
        for dx in (-30,-10,10):
            b.put('49668',W,x+dx,-8,-70)
        b.put('3003',G,x,-48,0)
        b.put('3003',D,x,-72,0)
    # Bridge the legs; the brown coat has a staggered, ragged lower edge.
    b.put('3036',B,0,-80,0)
    # Solid, interlocked coat core, with open-front belly mounts.
    for y in (-104,-128,-152,-176,-200,-224):
        for z in (-20,20):
            for x in (-40,40):
                b.put('3001',B,x,y,z)
    # Weathered back: repairs interrupt the brown fabric rather than form stripes.
    for y in (-104,-128,-152,-176,-200,-224):
        for x in (-60,-20,20,60):
            if y==-128 and x in (-20,20):
                if x==-20:
                    tailmount=b.put('3701',B,0,y,50)
                continue
            if (x,y) in ((-20,-152),(20,-200)):
                patch=b.put('11211',B,x,y,50,spin(UP,180))
                b.attach('3069b',patch.open[0],('hole',2),'dark brown',FRONT@spin(UP,180)@spin((0,0,1),180))
            else:
                b.put('3004',B,x,y,50)
    # Front lower ledge carries four two-row SNOT bricks.
    for x in (-60,-20,20,60):
        b.put('3004',G,x,-104,-50)
    belly=[]
    for x in (-60,-20,20,60):
        if abs(x)==60:
            b.put('3004',G,x,-128,-50)
            b.put('3023',G,x,-136,-50)
            b.put('3023',G,x,-144,-50)
        else:
            b.put('3004',G,x,-128,-50)
            belly.append(b.put('22885',G,x,-168,-50))
    # Four quarter domes form a deep, round potbelly.
    quadrants=[]
    for yaw,x,y in ((0,10,-138),(90,10,-158),(180,-10,-158),(270,-10,-138)):
        quadrants.append(b.put('49612',G,x,y,-124,FRONT@spin(UP,yaw)))
    b.attach('4150',quadrants[3].stud[0],('hole',0),G,FRONT)
    # Upper breast and thick neck.
    for y in (-168,-192,-216):
        for x in (-60,-20,20,60):
            if not (y==-168 and abs(x)==20):
                b.put('3004',G,x,y,-50)
    b.put('3035',B,0,-240,0)
    b.put('3032',G,0,-248,-20)
    for x in (-40,0,40):
        b.put('3003',G,x,-272,0)
    # Brown side panels and flared coat hems.
    for side in (-1,1):
        for y in (-96,-120,-144,-168,-192,-216):
            for z in (-40,0,40):
                if z==-40 and y in (-144,-192,-216):
                    fitting=b.put('87087',B,side*90,y,-50)
                    b.put('3005',B,side*90,y,-30)
                    if y==-216:
                        b.attach('3040b',fitting.open[0],('hole',1),'dark brown',FRONT@spin(UP,side*90))
                    else:
                        b.attach('98138',fitting.open[0],('tube',0),'pearl gold',FRONT)
                else:
                    b.put('3004',B,side*90,y,z,spin(UP,90))
        b.put('3666',B,side*90,-224,0,spin(UP,90))
        # A shoulder plate binds the suspended arm to the coat.
        b.put('3020',B,side*100,-232,0)
        # The sleeve hangs from the shoulder and turns forward at the elbow.
        b.put('3003',B,side*120,-224,0)
        b.put('3003','dark brown',side*120,-200,0)
        b.put('3007',B,side*120,-176,-60,spin(UP,90))
        b.put('3022','dark brown',side*120,-184,-140)
        b.put('3003',G,side*120,-208,-160)
        b.put('3022',G,side*120,-216,-140)
    # Broad lower jaw, black mouth seam, long upper snout.
    b.put('3035',G,0,-280,-40)
    for x in (-60,-20,20,60):
        b.put('3003',G,x,-304,-20)
        b.put('3003',G,x,-304,-60)
        b.put('3039',G,x,-304,-90)
    b.put('3036',K,0,-312,-60)
    # Alternating ivory teeth and black gaps make the broad grin.
    for x in (-70,-30,10,50):
        t=b.put('87087',K,x,-336,-110)
        b.attach('54200',t.open[0],('hole',0),'white',FRONT@spin(UP,180))
    for x in (-50,-10,30,70):
        b.put('3005',K,x,-336,-110)
    # Snout roof / green cheeks behind the mouth.
    b.put('3036',G,0,-344,-80)
    b.put('3035',G,0,-344,20)
    for x in (-60,-20,20,60):
        if abs(x)==60:
            for dx in (-10,10):
                if dx==(-10 if x>0 else 10):
                    nose=b.put('87087',G,x+dx,-368,-130)
                    b.attach('98138',nose.open[0],('tube',0),K,FRONT)
                else:
                    b.put('3005',G,x+dx,-368,-130)
        else:
            b.put('15068',G,x,-344,-120)
        b.put('3003',G,x,-336,-20)
    # Raised head behind snout; one huge bloodshot eye, one narrowed eye.
    for x in (-40,0,40):
        b.put('3003',G,x,-368,0)
    eye=b.put('87087',G,-30,-392,-10)
    redrim=b.attach('4740',eye.open[0],('tube',0),'red',FRONT)
    eyeball=b.attach('4740',redrim.open[0],('tube',0),'white',FRONT)
    b.attach('98138',eyeball.open[0],('tube',0),K,FRONT)
    other=b.put('87087',G,30,-392,-10)
    b.attach('98138p0b',other.open[0],('tube',0),'white',FRONT)
    for x in (-50,-10,10,50):
        b.put('3005',G,x,-392,10)
    b.put('3034',G,0,-400,0)
    b.put('3034',K,0,-408,0)
    # Black, broad pirate hat: layered brim and a high flattened crown.
    b.put('3035',K,0,-416,0)
    for x in (-120,120):
        b.put('3032',K,x,-416,0,spin(UP,90))
    for x in (-60,60):
        b.put('3032',K,x,-424,0)
    for y in (-448,-472):
        for x in (-40,40):
            b.put('3001',K,x,y,0)
    for x in (-60,-20,20,60):
        b.put('3039',K,x,-496,-10)
        b.put('3039',K,x,-496,10,spin(UP,180))
    badge=b.put('87087',K,10,-472,-30)
    b.attach('3068bp9b',badge.open[0],('hole',0),'white',FRONT)
    # Smooth brim, crown and wide lateral wings.
    for x in (-60,60):
        for z in (-30,30):
            b.put('6636',K,x,-432,z)
    for side in (-1,1):
        for z in (-40,0,40):
            b.put('3068b',K,side*140,-424,z)
        for z in (-50,50):
            b.put('3069b',K,side*100,-424,z)
    for x in (-40,40):
        for z in (-10,10):
            b.put('2431',K,x,-504,z)
    # Blunderbuss rests across two palms; studded wood stock meets the belly.
    b.put('2445','dark brown',0,-224,-140)
    b.put('3034',B,80,-232,-140)
    b.put('3034',B,80,-240,-140)
    for x in (70,90,110,130):
        b.put('3005',B,x,-264,-150)
        b.put('3005',B,x,-264,-130)
    holder=b.put('4070',B,50,-264,-150,spin((0,1,0),-90))
    barrelorient=spin((0,0,1),90)
    barrel=b.attach('3941',holder.hole[0],('stud',2),'dark bluish gray',barrelorient)
    barrel=b.attach('3941',barrel.hole[0],('stud',0),'dark bluish gray',barrelorient)
    barrel=b.attach('4032a',barrel.hole[0],('stud',0),'pearl gold',barrelorient)
    barrel=b.attach('3941',barrel.hole[0],('stud',0),'dark bluish gray',barrelorient)
    barrel=b.attach('3941',barrel.hole[0],('stud',0),'dark bluish gray',barrelorient)
    barrel=b.attach('3941',barrel.hole[0],('stud',0),'dark bluish gray',barrelorient)
    cone=b.attach('272',barrel.tube[0],('stud',0),'dark bluish gray',barrelorient)
    b.attach('11833',cone.hole[0],('stud',0),'pearl gold',barrelorient)
    for z in (-150,-130):
        b.put('6636','dark brown',-60,-232,z)
    for x in (80,120):
        b.put('15068',B,x,-264,-140)
    for side in (-1,1):
        b.put('49668',G,side*130,-224,-150)
    # A cranked wooden butt rests against the bulging belly behind the fore-end.
    b.put('3020',B,20,-216,-160,spin(UP,90))
    b.put('3022',B,20,-208,-160)
    b.put('3003',B,20,-200,-160)
    # The curved, tapered tail hangs from a concealed Technic axle seat.
    model.attach('87846',to=tailmount.socket[1],by=('axle',0),flip=True,
                 slide=-16,orient=spin(UP,180),color=G)
    return model

if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=15, width=1400, height=1200)
