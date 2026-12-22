"""Sphinx of the Golden Horizon — a brick-built Egyptian monument scene."""
from pathlib import Path

from brickagent import Assembly, Occurrence, ID, move, spin, check, view

RY = lambda a: spin((0,1,0), a)

class Builder:
    """Seat a planned grid position on a real connector whenever possible."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.items = []
    def put(self, stem, color, x=0, y=0, z=0, rot=ID):
        pose = move(x,y,z) @ rot
        probe = Occurrence(None, stem, pose)
        for kind in ('hole','tube'):
            for hole in probe.connectors(kind):
                for old in reversed(self.items):
                    for sk in ('stud','open'):
                        for stud in old.connectors(sk):
                            if sum((a-b)**2 for a,b in zip(hole.at,stud.at)) < 1e-12 and sum((a-b)**2 for a,b in zip(hole.axis,stud.axis)) < 1e-12:
                                item=self.model.attach(stem, to=stud, by=(kind, int(hole.address.split('[')[1][:-1])), orient=rot, color=color)
                                self.items.append(item)
                                return item
        item=self.model.add(stem, color=color, pose=pose)
        self.items.append(item)
        return item

def sphinx():
    b=Builder('Sphinx — reclining guardian')
    p=b.put
    p('3029','dark bluish gray',rot=RY(90))
    # Long separated forelegs; curved toe caps soften the tips.
    for x in (-30,30):
        p('3622','tan',x,-24,-90,RY(90))
        p('3004','tan',x,-24,-40,RY(90))
        p('50950','tan',x,-48,-90)
        p('3023b','tan',x,-32,-40,RY(90))
    # Low, muscular body, with broader shoulders and folded rear haunches.
    for z in (0,40,80):
        p('3003','medium nougat',0,-24,z)
    p('3003','medium nougat',0,-24,-40)
    for x in (-40,40):
        p('3001','tan',x,-24,20,RY(90))
        if x < 0:
            p('3660b','tan',x,-24,70,RY(180))
        else:
            p('3004','medium nougat',40,-24,70)
            p('3022','tan',40,-8,100)
            tail_lower=p('4070','green',50,-32,90,RY(-90))
        p('3010','bright light yellow',x-10,-48,20,RY(90))
        p('3010','bright light yellow',x+10,-48,20,RY(90))
        p('3004','medium nougat',x-10,-48,80,RY(90))
        if x < 0:
            p('3004','medium nougat',x+10,-48,80,RY(90))
        else:
            tail_root=p('4070','green',50,-48,70,RY(-90))
    for z in (0,40,80):
        p('3003','yellow',0,-48,z)
    for x,ang in ((-30,90),(30,-90)):
        p('6081','yellow',x,-80,40,RY(ang))
    p('3003','yellow',0,-72,20)
    for z in (50,70):
        p('3004','bright light yellow',0,-72,z)
    p('6081','yellow',0,-64,90,RY(180))
    # Broad chest supports the upright human head.
    for x in (-30,30):
        p('3622','tan',x,-56,-50)
    chin=[]
    for x in (-10,10):
        chin.append(p('47905','black',x,-80,-50))
    for x in (-40,40):
        for z in (-50,-30):
            p('3004','bright light yellow',x,-80,z)
    # Face and the striped nemes cloth.
    p('3010','reddish brown',0,-104,-50)
    eyes=p('30414','tan',0,-128,-50)
    p('3010','reddish brown',0,-104,-30)
    back_cloth=p('30414','blue',0,-128,-30,RY(180))
    for x in (-50,50):
        p('3004','dark blue',x,-104,-40,RY(90))
        for z in (-50,-30):
            p('3005','yellow',x,-128,z)
    for x in (-30,30):
        p('3002','blue',x,-152,-40)
    p('3037','yellow',0,-176,-30)
    for x in (-50,50):
        p('93273','yellow',x,-144,-40)
    # The cloth continues down the back of the head and neck.
    rear=spin((1,0,0),-90)
    b.model.attach('3031',to=back_cloth.open[3],by=('hole',2),orient=rear,color='blue')
    b.model.attach('3004',to=chin[0].open[1],by=('hole',0),orient=rear,color='dark blue')
    # A front-facing plate provides a regular grid for the carved face.
    front=spin((1,0,0),90)
    face=b.model.attach('3020',to=eyes.open[0],by=('hole',1),orient=front,color='tan')
    for i in (1,7):
        b.model.attach('3040b',to=face.stud[i],by=('hole',1),orient=front,color='tan')
    eye_band=b.model.attach('3023b',to=face.stud[3],by=('hole',0),orient=front,color='tan')
    for stud in eye_band.stud:
        spacer=b.model.attach('6141',to=stud,by=('tube',0),orient=front,color='reddish brown')
        b.model.attach('98138p0c',to=spacer.stud[0],by=('tube',0),orient=front,color='white')
    # Raised nose and ceremonial blue beard.
    nose=b.model.attach('3004',to=face.stud[2],by=('hole',0),orient=front,color='tan')
    b.model.attach('3023b',to=nose.stud[0],by=('hole',0),orient=front,color='tan')
    b.model.attach('3004',to=chin[0].open[0],by=('hole',0),orient=front,color='dark blue')
    # A compact curled tail, built sideways against the right haunch.
    t=b.put('4070','green',50,-56,90,RY(-90))
    tailrot=spin((0,0,1),90)
    b.model.attach('6091',to=t.open[0],by=('hole',1),orient=tailrot,color='tan')
    b.model.attach('6091',to=tail_root.open[0],by=('hole',1),orient=tailrot @ RY(90),color='tan')
    tail_tip=b.model.attach('6091',to=tail_lower.open[0],by=('hole',1),orient=tailrot,color='tan')
    b.model.attach('6141',to=tail_tip.stud[0],by=('tube',0),orient=tailrot,color='reddish brown')
    return b.model

def pyramid():
    b=Builder('Pyramid — stepped limestone courses')
    p=b.put
    # Eight-stud foundation; all bottom faces share the scene's ground.
    for x in (-40,40):
        for z in (-60,60):
            p('3001','dark tan',x,-16,z)
    for x in (-60,60):
        for z in (-20,20):
            p('3003','dark tan',x,-16,z)
    # The next ring is bonded across the foundation seams.
    for z in (-50,50):
        p('3010','bright light yellow',0,-40,z)
    for x in (-50,50):
        p('3010','bright light yellow',x,-40,0,RY(90))
        for z in (-50,50):
            p('3005','medium nougat',x,-40,z)
    for x in (-20,20):
        for z in (-20,20):
            p('3003','medium nougat',x,-64,z)
    for z, angle in ((-10,0),(10,180)):
        p('3037','yellow',0,-88,z,RY(angle))
    for x, angle in ((-10,90),(10,-90)):
        for z in (-10,10):
            p('3040b','tan' if x < 0 else 'medium nougat',x,-112,z,RY(angle))
    return b.model

def obelisk():
    b=Builder('Obelisk — offering marker')
    p=b.put
    p('11212','dark bluish gray')
    p('3005','medium nougat',0,-24,0)
    for y in (-48,-72,-96):
        tip=p('3005','medium nougat',0,y,0)
    b.model.attach('59900',to=tip.stud[0],by=('tube',0),color='trans orange')
    return b.model

def build():
    scene=Assembly('Sphinx of the Golden Horizon')
    scene.add(sphinx())
    scene.add(pyramid(),pose=move(-80,0,230))
    scene.add(obelisk(),pose=move(0,0,-210))
    return scene

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=55, el=24)
