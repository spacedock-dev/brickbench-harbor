"""Hop Along: a smiling frog balancing on a red unicycle."""

from pathlib import Path

import numpy as np
from brickagent import Assembly, ID, UP, move, spin, check, view, parts, Pose

GREEN='bright green'
R=spin(UP,90)
F=spin((1,0,0),90)
BACK=spin((1,0,0),-90)


def _eye_pod():
    """Return a reusable round eye and its mounting hole."""
    unit=Assembly('Round frog eye')
    base=unit.add('3024',color=GREEN)
    top=base
    for _ in range(2):
        top=unit.attach('3024',to=top.stud[0],by=('hole',0),orient=ID,color=GREEN)
    stalk=unit.attach('47905',to=top.stud[0],by=('hole',0),orient=ID,color=GREEN)
    core=unit.attach('3941',to=stalk.open[0],by=('tube',0),orient=F,color=GREEN)
    cap=unit.attach('18674',to=core.stud[0],by=('hole',0),orient=F,color=GREEN)
    eye=unit.attach('43898',to=cap.open[0],by=('tube',0),orient=F,color=GREEN)
    white=unit.attach('4740',to=eye.open[0],by=('tube',0),orient=F,color='white')
    unit.attach('98138',to=white.open[0],by=('tube',0),orient=F,color='black')
    unit.attach('30602',to=stalk.open[1],by=('tube',0),orient=BACK,color=GREEN)
    unit.attach('98138',to=stalk.stud[0],by=('tube',0),orient=ID,color=GREEN)
    return unit,base.hole[0]


def build():
    """Return the complete, connected display model (under 400 pieces)."""
    m=Assembly('Hop Along - Frog on a Unicycle')
    def put(s,x,y,z,c=GREEN,r=ID):
        return m.add(s,pose=move(x,y,z)@r,color=c)
    base=put('41539',0,0,0,'dark bluish gray')
    # A smooth compact plinth, with the tyre landing on its centre.
    for x in (-60,-20,20,60):
        for z in (-60,-20,20,60):
            if x in (20,60) and z==60: continue
            put('3068b',x,-8,z,'light bluish gray')
    put('2431',40,-8,50,'light bluish gray')
    put('3070b',10,-8,70,'light bluish gray')
    put('3070b',70,-8,70,'light bluish gray')
    # Transparent rear brace, safely behind the tyre.
    brace=put('3004',40,-24,70,'trans clear')
    for _ in range(2):
        brace=m.attach('3004',to=brace.stud[0],by=('hole',0),orient=ID,color='trans clear')
    # Forks and transverse crown.
    right=put('3700',40,-72,0,'red',R)
    axle=m.attach('3706',to=right.socket[0],by=('axle',0),orient=ID,slide=-40,color='light bluish gray')
    m.attach('3700',to=axle.axle[0],by=('socket',0),orient=R,slide=40,color='red')
    rim=m.attach('56145',to=axle.axle[0],by=('cross',0),orient=R,slide=-10,color='red')
    m.attach('44309',to=rim.fixed[0],by=('fixed',0),orient=R,color='black')
    for x in (-40,40):
        put('3023',x,-80,0,'red',R)
        if x==40:
            put('78329',x,-88,30,'red',R)
        else:
            put('3023',x,-88,0,'red',R)
        put('3004',x,-112,0,'red',R)
        put('15573',x,-120,0,'red',R)
        put('3022',x,-128,0,'red')
    put('15573',40,-80,70,'trans clear')
    crown=put('3795',0,-136,0,'red')
    post=put('3941',0,-160,0,'red')
    saddle=put('3020',0,-168,0,'black')
    # Opposite crank arms, two compact black pedal blocks.
    crank_rot=spin((0,0,1),90)@R
    for side in (-1,1):
        crank=m.attach('32523',to=axle.axle[0],by=('socket',1),orient=crank_rot,slide=-60*side,color='red')
        end=crank.socket[2 if side==-1 else 0]
        pin=m.attach('2780',to=end,by=('pin',0),orient=ID if side==1 else spin(UP,180),color='black')
        pedal=m.attach('3700',to=pin.pin[1],by=('socket',0),orient=R,color='black')
        # Long feet and slender shins, with distinct three-toed tips.
        px=pedal.pose.t[0]; py=pedal.pose.t[1]
        foot=m.attach('3020',to=pedal.open[0],by=('hole',5 if side==1 else 4),orient=R,color=GREEN)
        # Attach raised heel at the rear of the foot.
        put('11477',px+20*side,py-8,0,GREEN)
        toe_rot=ID if side==1 else spin(UP,-90)
        toe=m.attach('32607',to=foot.stud.near((px,py-8,-50)),by=('tube',0),orient=toe_rot,color=GREEN)
        m.attach('98138',to=toe.open[0],by=('tube',0),orient=ID,color=GREEN)
        shin_y=py-8
        while shin_y-24 >= -160:
            put('3004',px,shin_y-24,0,GREEN,R)
            shin_y-=24
        while shin_y-8 >= -160:
            put('3023',px,shin_y-8,0,GREEN,R)
            shin_y-=8
    # Green haunches around the saddle.
    hip=put('3034',0,-176,0)
    for x in (-60,60):
        side=1 if x>0 else -1
        knee=put('4070',x-10*side,-200,-10)
        put('3005',x-10*side,-200,10)
        pad=m.attach('6141',to=knee.open[0],by=('tube',0),orient=F,color=GREEN)
        m.attach('15068',to=pad.stud[0],by=('hole',2 if side==1 else 3),orient=F@spin(UP,-90*side),color=GREEN)
        holder=put('11211',x+10*side,-200,0,GREEN,spin(UP,90*side))
        m.attach('15068',to=holder.open[0 if side==1 else 1],by=('hole',2 if side==1 else 3),orient=spin((0,0,1),90*side),color=GREEN)
        put('3068b',x,-208,0)
    body=put('3031',0,-184,0)
    shoulders={}
    for y in (-208,-232):
        if y==-232:
            put('3003',0,y,0)
            for side in (-1,1):
                shoulders[side]=put('11211',30*side,y,0,GREEN,spin(UP,90*side))
        else:
            put('3001',0,y,0)
        put('11211' if y==-208 else '3004',-20,y,-30)
        put('11211' if y==-208 else '3004',20,y,-30)
        for x in (-20,20):
            put('11211' if y==-208 else '3004',x,y,30,GREEN,spin(UP,180))
    # A smooth, convex belly bordered by green flanks.
    belly_mount=put('3710',0,-198,-48,GREEN,F)
    m.attach('24309',to=belly_mount.stud[1],by=('hole',3),orient=F,color='lime')
    for j in (0,3):
        m.attach('50950',to=belly_mount.stud[j],by=('hole',3),orient=F,color=GREEN)
    # Curved rear shell closes the torso all the way around.
    for x in (-20,20):
        put('24309',x,-198,64,GREEN,BACK)
    put('3031',0,-240,0)
    # A broad head, narrowing behind its smooth muzzle.
    head=put('3032',0,-248,0)
    for x in (-40,0,40):
        put('3003',x,-272,0)
        rear=put('11211',x,-272,30,GREEN,spin(UP,180))
        m.attach('24309',to=rear.open[0],by=('hole',5),orient=BACK,color=GREEN)
    face_supports={}
    for x in (-40,0,40):
        face_supports[x]=put('11211',x,-272,-30)
    head_cap=put('3032',0,-280,0)
    # An inverted arch gives the grin a continuous curved edge.
    upside=spin((0,0,1),180)
    lights=[]
    for side in (-1,1):
        lights.append(m.attach('4070',to=face_supports[40*side].open[1 if side==1 else 0],by=('hole',0),orient=upside,color=GREEN))
    mouth=m.attach('92950',to=lights[1].stud[0],by=('hole',0),orient=upside,color='black')
    for j in (0,5):
        m.attach('98138',to=mouth.stud[j],by=('tube',0),orient=upside,color=GREEN)
    for side,light in zip((-1,1),lights):
        spacer=m.attach('6141',to=light.open[0],by=('tube',0),orient=F,color=GREEN)
        m.attach('15068',to=spacer.stud[0],by=('hole',2 if side==1 else 3),orient=F@spin(UP,-90*side),color=GREEN)
    # Smooth upper lip and small nostrils.
    for x in (-20,20):
        lip=put('15573',x,-262,-48,GREEN,F)
        m.attach('98138',to=lip.open[0],by=('tube',0),orient=F,color='black')
    # Smooth forehead and rounded back of the crown.
    for x in (-20,20):
        put('3068b',x,-288,-20)
        put('15068',x,-280,20)
    # The eyes reuse one definition and seat on the forehead grid.
    eye_unit,eye_mount=_eye_pod()
    for x in (-50,50):
        put('3070b',x,-288,30,GREEN)
        m.attach(eye_unit,to=head_cap.stud.near((x,-280,10)),by=eye_mount,orient=ID)
    # Bent arms reach forward and slightly upward for balance.
    def arm_orientation(direction):
        u=np.array(direction,dtype=float); u/=np.linalg.norm(u)
        v=np.array((0.,1.,0.)); v-=u*np.dot(v,u); v/=np.linalg.norm(v)
        w=np.cross(u,v)
        return Pose(tuple(np.column_stack((u,v,w)).ravel()))
    for side in (-1,1):
        shoulder=shoulders[side]
        mount_rot=spin((0,0,1),90*side)@spin(UP,-90)
        target=shoulder.open[0]
        for _ in range(5):
            spacer=m.attach('3023',to=target,by=('hole',0 if side==-1 else 1),orient=mount_rot,color=GREEN)
            target=spacer.stud[0 if side==-1 else 1]
        mount=m.attach('22890',to=target,by=('hole',0 if side==-1 else 1),orient=mount_rot,color=GREEN)
        upper_rot=arm_orientation((-side*.65,-.5,.57))@spin((1,0,0), 120 if side==1 else 60)
        upper=m.attach('14419',to=mount.ball[0],by=('ball',1),orient=upper_rot,color=GREEN)
        m.attach('24201',to=upper.hole[0],by=('open',0),orient=upper_rot@spin(UP,-90),color=GREEN)
        m.attach('11477',to=upper.open[1],by=('hole',1),orient=upper_rot@spin(UP,90),color=GREEN)
        lower_rot=arm_orientation((-side*.3,.1,.95))@spin((1,0,0), 120 if side==1 else 60)
        lower=m.attach('14418',to=upper.ball[0],by=('ball',0),orient=lower_rot,color=GREEN)
        m.attach('24201',to=lower.hole[0],by=('open',0),orient=lower_rot@spin(UP,-90),color=GREEN)
        m.attach('98138',to=lower.open[1],by=('tube',0),orient=lower_rot,color=GREEN)
        palm=m.attach('32607',to=lower.open[0],by=('tube',0),orient=lower_rot@spin(UP,180),color=GREEN)
        m.attach('98138',to=palm.open[0],by=('tube',0),orient=lower_rot,color=GREEN)
    return m

if __name__=='__main__':
    output=Path(__file__).resolve().parent
    model=build()
    assert len(parts(model)) <= 400
    check(model)
    model.write(output/'model.mpd')
    view(model,str(output/'preview.png'),az=25,el=18)
    view(model,str(output/'front.png'),az=0,el=10)
    view(model,str(output/'back.png'),az=210,el=20)
