"""Brick-built potato toy with the deliberately misplaced pink ear."""
from brickagent import Assembly, ID, UP, move, spin, connectors, measure, check, view, parts, compatible
import numpy as np

BROWN='reddish brown'
FACE=spin((1,0,0),90)

class Builder:
    def __init__(self, model):
        self.model=model
        self.studs={}
    @staticmethod
    def key(v): return tuple(round(float(x),6) for x in v)
    def put(self, stem, x=0, y=0, z=0, color=BROWN, rot=ID):
        pose=move(x,y,z) @ rot
        occ=None
        for kind in ('hole','tube','post'):
            for c in connectors(stem,kind):
                pt=pose(c.at)
                target=self.studs.get(self.key(pt))
                if target is not None and compatible(target,c) and np.linalg.norm(np.array(pose.dir(c.axis))-target.axis)<1e-6:
                    occ=self.model.attach(stem,to=target,by=(kind,c.index),orient=rot,color=color)
                    assert np.allclose(occ.pose.matrix,pose.matrix,atol=1e-8)
                    break
            if occ is not None: break
        if occ is None: occ=self.model.add(stem,pose=pose,color=color)
        for kind in ('stud','open'):
            for c in getattr(occ,kind): self.studs[self.key(c.at)]=c
        return occ
    def box(self, stem, xmin,zmin,y, color=BROWN,rot=ID):
        from itertools import product
        corners=np.array([rot(p) for p in product(*zip(*measure(stem)))])
        lo=corners.min(axis=0)
        return self.put(stem,xmin-lo[0],y,zmin-lo[2],color,rot)
    def rect(self, xmin,xmax,zmin,zmax,y,color=BROWN,plate=False):
        # Two-stud-wide courses, with long seams interrupted by the next layer.
        stems={1:'3023' if plate else '3004',2:'3022' if plate else '3003',3:'3021' if plate else '3002',4:'3020' if plate else '3001',6:'3795' if plate else '2456'}
        for zz in range(zmin,zmax,40):
            xx=xmin
            while xx<xmax:
                n=min(6,(xmax-xx)//20)
                if n==5:n=4
                self.box(stems[n],xx,zz,y,color)
                xx+=20*n
    def rounded(self,w,d,y,color=BROWN,front=None):
        a,b=w*10,d*10
        for sx,sz,angle in [(1,-1,0),(1,1,90),(-1,1,180),(-1,-1,270)]:
            self.box('5152',a-60 if sx>0 else -a,-b if sz<0 else b-60,y,color,spin(UP,angle))
        if front:
            self.rect(-a+60,a-60,-b+40,b,y,color)
            for xx in range(-a+60,a-60,40):
                cx=xx+20
                if front=='eyes': self.put('11211',cx,y,-b+10,color)
                else:
                    for dx in (-10,10):
                        self.put('87087' if cx+dx==-10 else '3005',cx+dx,y,-b+10,color)
                self.put('3004',cx,y,-b+30,color)
        else: self.rect(-a+60,a-60,-b,b,y,color)
        self.rect(-a,-a+60,-b+60,b-60,y,color)
        self.rect(a-60,a,-b+60,b-60,y,color)
    def brim(self,w,d,y):
        a,b=w*10,d*10
        for sx,sz,angle in [(1,-1,270),(1,1,0),(-1,1,90),(-1,-1,180)]:
            self.box('79491',a-40 if sx>0 else -a,-b if sz<0 else b-40,y,'black',spin(UP,angle))
        self.rect(-a+40,a-40,-b,b,y,'black',True)
        self.rect(-a,-a+40,-b+40,b-40,y,'black',True)
        self.rect(a-40,a,-b+40,b-40,y,'black',True)
    def taper(self,w,d,y,inverted=False,color=BROWN):
        # A one-brick shoulder changes the footprint by one stud on every side.
        a,b=w*10,d*10
        edge='3660b' if inverted else '3039'
        corner='3676' if inverted else '3045'
        for sx,sz,angle in [(1,-1,0),(1,1,90),(-1,1,180),(-1,-1,270)]:
            if not (inverted and w==10):
                self.box(corner,a-40 if sx>0 else -a,-b if sz<0 else b-40,y,color,spin(UP,angle))
        for xx in range(-a+40,a-40,40):
            self.box(edge,xx,-b,y,color)
            self.box(edge,xx,b-40,y,color,spin(UP,180))
        for zz in range(-b+40,b-40,40):
            self.box(edge,-a,zz,y,color,spin(UP,270))
            self.box(edge,a-40,zz,y,color,spin(UP,90))
        self.rect(-a+40,a-40,-b+40,b-40,y,color)

def build():
    m=Assembly('Spud — the mixed-up potato toy')
    b=Builder(m)
    # The broad shoes have curved toes, recessed heels and a smooth blue upper.
    for x in (-60,60):
        b.put('3032',x,0,-20,'blue',spin(UP,90))
        for zz,n in [(-70,2),(-50,1)]:
            for layer in range(n): b.put('3710',x,-8*(layer+1),zz,'blue')
        for dx in (-20,20):
            b.put('93606',x+dx,-24,-40,'blue',spin(UP,180))
        b.put('3001',x,-24,20,'blue')
        b.put('3020',x,-32,20,'blue')
        b.put('3068b',x+(-20 if x<0 else 20),-40,20,'blue')
        # The exposed inner half of the plate receives the body.
    # A crosswise foundation locks the two shoes together.
    b.rect(-60,60,-20,60,-56)
    b.taper(8,6,-80,True)
    b.taper(10,8,-104,True)
    for yy in (-128,-152,-176,-200,-224):
        b.rounded(10,8,yy,front={-224:'eyes',-176:'center',-152:'center',-128:'center'}.get(yy))
    # Smooth quarter domes round off the top of the potato.
    for sx,sz,angle in [(1,-1,0),(1,1,90),(-1,1,180),(-1,-1,270)]:
        b.box('65617',40 if sx>0 else -100,-80 if sz<0 else 20,-248,BROWN,spin(UP,angle))
    for xx in (-20,20):
        b.box('3039',xx-20,-80,-248)
        b.box('3039',xx-20,40,-248,rot=spin(UP,180))
    b.rect(-40,40,-40,40,-248)
    for sx,angle in [(-1,270),(1,90)]:
        b.box('50950',40 if sx>0 else -100,-20,-248,rot=spin(UP,angle))
    # Every facial feature plugs into exposed, outward-facing studs.
    mounts={}
    for o in m.children:
        if o.what in ('11211','87087'):
            mounts[(int(o.pose.t[0]),int(o.pose.t[1]))]=o
    for xx in (-40,40):
        holder=mounts[(xx//2,-224)]
        backing=m.attach('18674',to=holder.open[0 if xx<0 else 1],by=('hole',2 if xx<0 else 0),orient=FACE,color='white')
        backing=m.attach('18674',to=backing.open[0],by=('tube',0),orient=FACE,color='white')
        eye=m.attach('43898',to=backing.open[0],by=('tube',0),orient=FACE,color='white')
        m.attach('98138',to=eye.open[0],by=('tube',0),orient=FACE,color='black')
    nosebase=m.attach('18674',to=mounts[(-10,-176)].open[0],by=('hole',0),orient=FACE,color='orange')
    nose=m.attach('30367a',to=nosebase.open[0],by=('tube',0),orient=FACE,color='orange')
    m.attach('98138',to=nose.open[0],by=('tube',0),orient=FACE,color='orange')
    # The mustache curves down from its center toward both rounded tips.
    moustache=Assembly('Curled black mustache')
    mb=Builder(moustache)
    carrier=mb.put('3023',color='black')
    mb.put('1748',-20,-8,0,'black')
    mb.put('1748',20,-8,0,'black')
    m.attach(moustache,to=mounts[(-10,-152)].open[0],by=carrier.hole[0],orient=FACE)
    # A raised C-shaped helix surrounds the recessed pink concha.
    ear=Assembly('Pink ear in the mouth socket')
    eb=Builder(ear)
    carrier=eb.put('3021',0,0,0,'bright pink',spin(UP,90))
    for zz in (-20,20):
        eb.put('35480',0,-8,zz,'bright pink')
        eb.put('1126',0,-16,zz,'bright pink')
    eb.put('6141',-10,-8,0,'bright pink')
    eb.put('25269',-10,-16,0,'bright pink')
    eb.put('25269',10,-8,0,'dark pink')
    m.attach(ear,to=mounts[(-10,-128)].open[0],by=carrier.hole.near((-10,8,20)),orient=FACE @ spin(UP,-18))
    # A rounded brim and curved quarter-circle crown give the hat a finished silhouette.
    b.brim(8,6,-256)
    for sx,sz,angle in [(1,-1,270),(1,1,0),(-1,1,90),(-1,-1,180)]:
        b.box('30565',20 if sx>0 else -100,-80 if sz<0 else 0,-264,'black',spin(UP,angle))
    b.rect(-20,20,-80,80,-264,'black',True)
    for zz in (-70,70):
        for xx in (-20,20): b.put('3069b',xx,-272,zz,'black')
    for yy in (-288,-312):
        for angle in (0,90,180,270):
            b.put('5152',0,yy,0,'black',spin(UP,angle))
    for angle in (0,90,180,270):
        b.put('65617',0,-336,0,'black',spin(UP,angle))
    return m

if __name__=='__main__':
    model=build()
    from pathlib import Path
    output=Path(__file__).resolve().parent
    assert len(parts(model)) <= 400
    check(model)
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=20,el=15)
