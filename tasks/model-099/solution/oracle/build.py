"""Fern stalker: an articulated, brick-built velociraptor jungle vignette."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, parts, check, view
from pathlib import Path
import numpy as np

BROWN='reddish brown'
DARK='dark brown'

class Builder:
    """Place designed grid coordinates through exact stud connections."""
    def __init__(self, name):
        self.m=Assembly(name)
    def put(self, stem, x=0,y=0,z=0, color=BROWN, rot=ID, root=False):
        pose=move(x,y,z) @ rot
        if not root:
            for h in connectors(stem):
                if h.kind!='hole': continue
                p=pose(h.at); axis=pose.dir(h.axis)
                for old in reversed(self.m.children):
                    if not isinstance(old.what,str): continue
                    for t in (*old.stud,*old.open):
                        if compatible(t,h) and np.linalg.norm(np.array(t.at)-p)<1e-7 and np.linalg.norm(np.array(t.axis)-axis)<1e-7:
                            return self.m.attach(stem,to=t,by=h,orient=rot,color=color)
            raise ValueError(f'No support for {stem} at {(x,y,z)}')
        return self.m.add(stem,pose=pose,color=color)


def head():
    b=Builder('turned head and open jaws')
    # Six-stud lower jaw and compact rear cranium.
    jaw=b.put('3795',40,0,0,root=True) # 2x6
    b.put('3022',0,-8,0,DARK)
    b.put('3022',0,-16,0)
    for z in (-10,10): b.put('54200',50,0,z,'white',rot=spin(UP,90))
    for z in (-10,10): b.put('3070b',90,-8,z,DARK)
    b.put('3795',40,-24,0)
    # Eye sockets on both sides; reptilian yellow irises.
    for z,angle in ((-10,0),(10,180)):
        e=b.put('87087',-10,-48,z,rot=spin(UP,angle))
        b.m.attach('98138pa2',to=e.open[0],by=('tube',0),color='yellow')
    b.put('3004',10,-48,0,rot=spin(UP,90))
    # Sloping muzzle and a low curved brow.
    b.put('3004',30,-48,0,rot=spin(UP,90))
    b.put('3298',50,-48,0,rot=spin(UP,90))
    b.put('15068',20,-48,0,rot=spin(UP,90))
    for z in (-10,10): b.put('11477',-20,-40,z,rot=spin(UP,-90))
    return b.m, jaw.hole[0]


def build():
    b=Builder('FERN STALKER - Velociraptor')
    b.put('3857',color='black',root=True)
    for x in (-160,160):
        for z in (-80,80): b.put('92438',x,-8,z,'dark tan')
    # A thin, finished black frame.
    for x in range(-240,241,160):
        for z in (-150,150): b.put('4162',x,-16,z,'black')
    for x in (-310,310):
        for z in (-80,80): b.put('6636',x,-16,z,'black',rot=spin(UP,90))
        b.put('3069b',x,-16,0,'black',rot=spin(UP,90))

    # Digitigrade crouch: ankles behind the knees, muscular thighs folded back.
    for z in (-40,40):
        foot=b.put('3020',-40,-16,z,DARK)
        for zz in (z-10,z+10):
            if zz == z+(10 if z<0 else -10): continue
            b.put('49668',-10,-24,zz,'black',rot=spin(UP,90))
        b.put('3003',-60,-40,z)
        b.put('3660b',-50,-64,z,rot=spin(UP,90))
        b.put('3003',-60,-88,z)
        skin=b.put('11211',-60,-112,z+(-10 if z<0 else 10),rot=spin(UP,0 if z<0 else 180))
        b.put('3004',-60,-112,z+(10 if z<0 else -10))
        b.m.attach('15068',to=skin.open[0],by=('hole',2),orient=spin((1,0,0),90 if z<0 else -90) @ spin(UP,0 if z<0 else 180),color=BROWN)
        b.put('3039',-30,-88,z,rot=spin(UP,90))
        b.put('3069b',-30,-96,z,rot=spin(UP,90))
        # Raised sickle claw on the inner toe.
        c=b.put('32828',-10,-24,z+(10 if z<0 else -10),DARK,rot=spin(UP,90 if z<0 else -90))
        b.m.attach('53451',to=c.open[0],by=('post',0),orient=spin((1,0,0),90),color='black')
    b.put('3035',0,-120,0,'medium nougat')
    # Rounded torso, eight studs long, with dark dorsal markings.
    for z in (-30,30):
        for x in (-40,40):
            skin=b.put('30414',x,-144,z,rot=spin(UP,0 if z<0 else 180))
            b.m.attach('2431',to=skin.open[0],by=('hole',0),orient=spin((1,0,0),90 if z<0 else -90) @ spin(UP,0 if z<0 else 180),color=BROWN)
    for z in (-10,10):
        for x in (-40,40): b.put('3010',x,-144,z)
    for z in (-30,30):
        b.put('30414',0,-168,z,rot=spin(UP,0 if z<0 else 180))
    b.put('3001',0,-168,0)
    # Front/rear taper and smooth back.
    for z in (-20,20):
        b.put('3039',70,-168,z,rot=spin(UP,90))
    for x in (-40,0):
        b.put('15068',x,-168,-20,DARK,rot=spin(UP,180))
        b.put('15068',x,-168,20,DARK)
    # Side skin uses curved pieces perpendicular to the torso.
    for side in (-1,1):
        holder=next(p for p in b.m.children if p.what=='30414' and p.pose.t[2]==side*30 and p.pose.t[1]==-168)
        for idx in (0,2):
            b.m.attach('15068',to=holder.open[idx],by=('hole',2),orient=spin((1,0,0),-90 if side>0 else 90) @ spin(UP,180 if side>0 else 0),color=BROWN)
    # Neck rises and leans forward.
    b.put('3003',60,-192,0)
    turn=b.put('3680',60,-200,0,DARK)
    top=b.m.attach('3679',to=turn.hinge[0],by=('hinge',0),orient=spin(UP,65),color=BROWN)
    h,conn=head()
    b.m.attach(h,to=top.stud[0],by=conn,orient=spin(UP,65),color=BROWN)

    # Swept, narrowing tail built as three connected sections.
    tail=b.put('3034',-140,-152,0)
    b.put('41748',-80,-176,-10,rot=spin(UP,-90))
    b.put('41747',-80,-176,10,rot=spin(UP,-90))
    b.put('3068b',-80,-184,0)
    b.put('3068b',-200,-160,0)
    joint=b.m.attach('22890',to=tail.hole[0],by=('open',0),orient=spin(UP,180),color=DARK)
    distal=b.m.attach('14418',to=joint.ball[0],by=('ball',0),orient=spin(UP,-15) @ spin((0,0,1),6),color=BROWN)
    tip=b.m.attach('3666',to=distal.open[0],by=('hole',4),orient=spin(UP,-15) @ spin((0,0,1),6),color=BROWN)
    b.m.attach('61678',to=tip.stud[1],by=('hole',2),orient=spin(UP,-15) @ spin((0,0,1),6) @ spin(UP,-90),color=BROWN)

    # Two small reaching forelimbs with three distinct hooked fingers.
    for side in (-1,1):
        shoulder=b.put('14417',60,-176,side*30,rot=spin(UP,0 if side<0 else 180))
        orient=spin(UP,125 if side<0 else -125) @ spin((0,0,1),-18)
        arm=b.m.attach('14418',to=shoulder.ball[0],by=('ball',0),orient=orient,color=BROWN)
        hand_support=arm.open[0]
        if side>0:
            reach=b.m.attach('3023',to=hand_support,by=('hole',0),orient=orient @ spin(UP,180),color=BROWN)
            hand_support=reach.stud[1]
        fore=b.m.attach('60478',to=hand_support,by=('hole',0),orient=orient @ spin(UP,180),color=BROWN)
        hand=b.m.attach('11090',to=fore.bar[0],by=('clip',0),yaw=20,color=BROWN)
        b.m.attach('10187',to=hand.clip[1],by=('bar',0),flip=True,yaw=-90,color='black')

    # Fern crown: each arching frond grows from its own angled ball joint.
    fronds=[(90,90,0,55),(30,130,45,75),(10,90,90,55),(-30,110,130,65),
            (110,50,-45,68),(170,110,-20,25),(-110,130,100,20)]
    for i,(x,z,az,elev) in enumerate(fronds):
        root=b.put('4032a',x-10,-16,z-10,'olive green')
        b.m.attach('32607',to=root.stud[3],by=('tube',0),yaw=0,color='olive green')
        stem=b.m.attach('3062b',to=root.stud[0],by=('tube',0),color='dark green')
        if i==1:
            for _ in range(2): stem=b.m.attach('3062b',to=stem.open[0],by=('tube',0),color='dark green')
        mount=b.m.attach('22890',to=stem.open[0],by=('hole',0),orient=spin(UP,az),color='dark green')
        orientation=spin(UP,az+180) @ spin((0,0,1),elev)
        leaf_orientation=spin(UP,az) @ spin((0,0,1),-elev)
        sock=b.m.attach('14418',to=mount.ball[0],by=('ball',0),orient=orientation,color='dark green')
        leaf=b.m.attach('2518' if i<5 else '6148',to=sock.open[1],by=('tube',0),orient=leaf_orientation,color='green' if i%3 else 'dark green')
    # Moss islands and understory soften the display floor.
    for x in (-220,-140,220): b.put('60474',x,-16,0,'olive green')
    b.put('6064b',-220,-16,0,'dark green')
    for x,z in [(-150,10),(-130,-10)]: b.put('15279',x,-16,z,'dark green')
    # Small floor plants, leaf litter and rounded stones.
    for x,z in [(-230,-90),(-190,50),(230,-90),(250,90),(-130,-110)]:
        r=b.put('6141',x,-16,z,'olive green')
        r=b.m.attach('6141',to=r.stud[0],by=('tube',0),color='olive green')
        b.m.attach('2423',to=r.stud[0],by=('tube',1),yaw=(x+z)%360,color='dark green')
    for x,z in [(-270,110),(-210,130),(230,-10),(250,-110),(170,-110),(230,30)]:
        rock_y=-24 if (x,z) in ((230,-10),(230,30)) else -16
        b.put('3022',x-10,rock_y,z-10,'dark bluish gray')
        b.put('15068',x-10,rock_y,z-10,'light bluish gray')
    scene=Assembly('Fern Stalker')
    scene.add(b.m,pose=spin(UP,180))
    return scene

if __name__=='__main__':
    model=build()
    assert len(parts(model)) <= 400
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=30,el=20)
    view(model,output / 'back.png',az=210,el=25)
