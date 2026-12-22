"""The Thinker: a dark bronze brick sculpture on a hewn stone block."""
import numpy as np
from brickagent import Assembly, ID, UP, Pose, move, spin, check, view, parts

BRONZE = 'dark brown'
STONE = 'dark bluish gray'
UPPER_ROLL=FORE_ROLL=FREE_ROLL=FREE_HAND_ROLL=0
FIST_ROLL=180
FORE_TARGET=(0,-287,-152)

def put(a, p, x=0, y=0, z=0, c=BRONZE, r=ID):
    return a.add(p, pose=move(x,y,z) @ r, color=c)

def aim(direction, normal=(0,0,-1)):
    # A limb runs from its socket down local -X; local -Y is its sculpted face.
    x = -np.array(direction,dtype=float); x /= np.linalg.norm(x)
    y = -np.array(normal,dtype=float); y -= x * np.dot(x,y); y /= np.linalg.norm(y)
    z = np.cross(x,y)
    return Pose(tuple(np.column_stack((x,y,z)).ravel()))

def limb(label, length=180, elbow_offset=False):
    a = Assembly(label)
    socket = put(a,'14418')
    n = int((length-20)/20)
    plate = {4:'3710',5:'78329',6:'3666',8:'3460'}[n]
    center = 30-length/2
    put(a,plate,center,-8,0)
    put(a,plate,center,-16,0)
    if elbow_offset:
        tip=put(a,'3023',60-length,0,0)
        for y in [-24,-32,-40]:
            put(a,'3023',60-length,y,0)
        joint=put(a,'22890',60-length,-48,0)
    else:
        tip=put(a,'22890',60-length,0,0,r=spin(UP,180))
        joint=tip
    for x in range(int(80-length), 1, 40):
        if elbow_offset and x<120-length:
            continue
        put(a,'11477',x,-16,0,r=spin(UP,90))
    return a,socket.ball[0],joint.ball[0]

def fist():
    a=Assembly('supporting fist')
    socket=put(a,'14418')
    put(a,'3022',0,-8,10)
    fingers=put(a,'11211',0,-32,0)
    put(a,'3005',-10,-32,20)
    thumb=put(a,'87087',10,-32,20,r=spin(UP,90))
    a.attach('98138',to=thumb.open[0],by=('tube',0),orient=spin((0,0,1),90),color=BRONZE)
    put(a,'15068',0,-32,10)
    a.attach('2412b',to=fingers.open[0],by=('hole',0),orient=spin((1,0,0),90),color=BRONZE)
    return a,socket.ball[0]

def head():
    a=Assembly('bowed head')
    hinge=put(a,'3938')
    put(a,'3022',0,-8,10)
    # Compact skull with cheek, brow and nose relief on front-facing studs.
    face=[]
    for x in [-10,10]:
        lower=put(a,'87087',x,-32,0)
        upper=put(a,'87087',x,-56,0)
        face.append((lower,upper))
        turn=-90 if x<0 else 90
        cheek=put(a,'87087',x,-32,20,r=spin(UP,turn))
        ear=put(a,'87087',x,-56,20,r=spin(UP,turn))
        side=spin((0,0,1),-90 if x<0 else 90)
        a.attach('11477',to=cheek.open[0],by=('hole',1),orient=side @ spin(UP,180),color=BRONZE)
        a.attach('98138',to=ear.open[0],by=('tube',0),orient=side,color=BRONZE)
        a.attach('25269',to=lower.open[0],by=('hole',0),orient=spin((1,0,0),90),color=BRONZE)
    put(a,'3022',0,-64,10)
    for x in [-10,10]:
        put(a,'11477',x,-64,10,r=spin(UP,180))
    bridge=a.attach('15573',to=face[0][1].open[0],by=('hole',0),orient=spin((1,0,0),90),color=BRONZE)
    a.attach('54200',to=bridge.open[0],by=('hole',0),orient=spin((1,0,0),90),color=BRONZE)
    return a,hinge.hinge[0]

def torso():
    a=Assembly('leaning torso')
    root=put(a,'3938')
    put(a,'3020',0,-8,10)
    put(a,'3010',0,-32,0)
    lower_back=put(a,'30414',0,-32,20,r=spin(UP,180))
    for i in [0,2]:
        a.attach('93606',to=lower_back.open[i],by=('hole',4),orient=spin((1,0,0),-90) @ spin(UP,180),color=BRONZE)
    put(a,'3001',0,-56,10)
    put(a,'3795',0,-64,10)
    # Chest and back use side studs for a sculpted outer shell.
    for x in [-40,0,40]:
        front=put(a,'11211',x,-88,0)
        back=put(a,'11211',x,-88,20,r=spin(UP,180))
        a.attach('15068' if x==0 else '3069b',to=front.open[0],by=('hole',2 if x==0 else 0),orient=spin((1,0,0),90),color=BRONZE)

    for x in [-40,0,40]:
        put(a,'3004',x,-112,0)
        put(a,'3004',x,-112,20)
    put(a,'3795',0,-120,10)
    shoulders=[]
    for x in [-40,40]:
        support=put(a,'11211',x,-144,0)
        put(a,'3004',x,-144,20)
        # Reversed shoulder ball points along the arm, leaving its socket clear.
        d=np.array((-0.65,0.76,0));d/=np.linalg.norm(d)
        y=np.array((0,0,1));z=np.cross(d,y)
        orient=Pose(tuple(np.column_stack((d,y,z)).ravel()))
        target=support.open[0 if x<0 else 1]
        for _ in range(4):
            spacer=a.attach('3023',to=target,by=('hole',0),orient=spin((1,0,0),90),color=BRONZE)
            target=spacer.stud[0]
        ball=a.attach('22890',to=target,by=('hole',1),orient=orient,color=BRONZE)
        shoulders.append(ball.ball[0])
        a.attach('15068',to=ball.open[0],by=('hole',2),orient=Pose(ball.pose.rot),color=BRONZE)
        put(a,'15068',x,-144,10)
    put(a,'3003',0,-144,10)
    neck=put(a,'3937',0,-168,0)
    h,conn=head()
    a.attach(h,to=neck.hinge[0],by=conn,orient=spin((1,0,0),18),color=BRONZE)
    return a,root.hinge[0],shoulders

def build():
    m=Assembly('THE THINKER - bronze study')
    # Two interleaved courses tie the exhibition plinth together.
    for x in [-80,80]:
        for z in [-120,0,120]:
            put(m,'3036',x,8,z,'black')
    for z in [-140,-100,-60,-20,20,60,100,140]:
        put(m,'3034',-80,0,z,'black')
        put(m,'3034',80,0,z,'black')
    for x in [-140,-100,-60,-20,20,60,100,140]:
        for z in [-140,-100,-60,-20,20,60,100,140]:
            if abs(x)<80 and -140<=z<=100:
                continue
            put(m,'3068b',x,-8,z,'black')
    for z in [-170,170]:
        for x in [-80,80]:
            put(m,'4162',x,0,z,'black')
    put(m,'4162',0,-8,-150,'black')
    put(m,'87079',0,-8,-100,'black',r=spin(UP,90))
    put(m,'3068b',0,-8,-40,'black')
    # Hewn stone seat, 8 studs wide and 6 deep, with layered fractured faces.
    for layer in range(5):
        y=-24*(layer+1)
        for z in [0,40,80]:
            for x in [-30,30]:
                if z==0:
                    put(m,'3622',x,y,10,STONE)
                    holder=put(m,'11211',x-10 if x<0 else x+10,y,-10,STONE)
                    one=put(m,'87087',-10 if x<0 else 10,y,-10,STONE)
                    if layer>0:
                        m.attach('85984' if layer%2 else '3069b',to=holder.open[0],by=('hole',0),orient=spin((1,0,0),90),color=STONE)
                        m.attach('54200',to=one.open[0],by=('hole',0),orient=spin((1,0,0),90),color='light bluish gray' if layer==2 else STONE)
                elif z==80:
                    put(m,'3622',x,y,70,STONE)
                    holder=put(m,'11211',x-10 if x<0 else x+10,y,90,STONE,r=spin(UP,180))
                    one=put(m,'87087',-10 if x<0 else 10,y,90,STONE,r=spin(UP,180))
                    if layer>0:
                        m.attach('85984' if layer%2 else '3069b',to=holder.open[1],by=('hole',0),orient=spin((1,0,0),-90),color=STONE)
                        m.attach('54200',to=one.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='light bluish gray' if layer==3 else STONE)
                else:
                    put(m,'3002',x,y,z,STONE)
            for x,turn in [(-70,-90),(70,90)]:
                wall=put(m,'11211',x,y,z,STONE,r=spin(UP,turn))
                if layer==0:
                    continue
                facing=spin((0,0,1),-90 if x<0 else 90)
                if (layer+int(z/40))%3==0:
                    m.attach('85984',to=wall.open[0],by=('hole',0),orient=facing @ spin(UP,90),color=STONE)
                elif (layer+int(z/40))%3==1:
                    m.attach('3069b',to=wall.open[0],by=('hole',0),orient=facing @ spin(UP,90),color='light bluish gray')
                else:
                    m.attach('54200',to=wall.open[0],by=('hole',0),orient=facing,color=STONE)
    # Scattered chips and exposed grain, anchored to the seat.
    for x,z,p,r in [(-70,90,'3040b',180),(70,90,'3040b',180),]:
        put(m,p,x,-144,z,STONE,r=spin(UP,r))
    for x in [-50,-30,30,50]:
        put(m,'3070b',x,-128,90,STONE)
    # Seated pelvis and thighs extend beyond the front of the block.
    put(m,'3001',0,-144,20)
    put(m,'3034',0,-152,0)
    put(m,'3001',0,-144,60)
    put(m,'3020',0,-152,40)
    for x in [-60,60]:
        put(m,'15068',x,-152,0)
    for side in [-1,1]:
        x=side*50
        # Bare foot with distinct toe tips, a rising instep and heel.
        put(m,'3021',x,-8,-120)
        put(m,'3021',x,-8,-80)
        for tx in [x-20,x,x+20]:
            put(m,'98138',tx,-16,-130)
        put(m,'15068',x-side*10,-8,-100)
        put(m,'11477',x+side*20,-8,-100)
        # Ankles and the two bent shins.
        for y,z in [(-32,-60),(-56,-80),(-80,-80),(-104,-80)]:
            if y in [-56,-104]:
                holder=put(m,'11211',x-side*10,y,z-10)
                put(m,'3004',x-side*10,y,z+10)
                m.attach('15068',to=holder.open[0],by=('hole',2),orient=spin((1,0,0),90),color=BRONZE)
            else:
                put(m,'3003',x-side*10,y,z)
        put(m,'3021',x,-112,-80)
        put(m,'3021',x,-120,-80)
        # Three-wide horizontal thighs, tied to both knee and pelvis.
        for tx in [x-20,x,x+20]:
            knee=put(m,'87087',tx,-144,-70)
            put(m,'3622',tx,-144,-30,r=spin(UP,90))
            m.attach('98138',to=knee.open[0],by=('tube',0),orient=spin((1,0,0),90),color=BRONZE)
            put(m,'50950',tx,-168,-50,r=spin(UP,180))
    # Concealed torso hinge under the abdomen creates the forward hunch.
    pelvis=put(m,'3937',0,-176,30)
    t,conn,shoulders=torso()
    body=m.attach(t,to=pelvis.hinge[0],by=conn,orient=spin((1,0,0),32),color=BRONZE)
    # The right upper arm crosses the chest to the opposite (left) knee.
    upper, socket, elbow=limb('crossed upper arm',180,elbow_offset=True)
    shoulder=body.connector(shoulders[1])
    direction=np.array((-50,-160,-94))-np.array(shoulder.at)
    arm=m.attach(upper,to=shoulder,by=socket,orient=aim(direction) @ spin((1,0,0),UPPER_ROLL),color=BRONZE)
    elbow_at=arm.connector(elbow)
    fore,socket,wrist=limb('raised forearm',100)
    direction=np.array(FORE_TARGET)-np.array(elbow_at.at)
    lower=m.attach(fore,to=elbow_at,by=socket,orient=aim(direction,normal=(0,0,-1)) @ spin((1,0,0),FORE_ROLL),color=BRONZE)
    hand,grip=fist()
    m.attach(hand,to=lower.connector(wrist),by=grip,orient=aim(direction) @ spin((1,0,0),FIST_ROLL),color=BRONZE)
    # The free hand rests beside a knee.
    upper,socket,elbow=limb('relaxed upper arm',100)
    shoulder=body.connector(shoulders[0])
    direction=np.array((-85,-185,-60))-np.array(shoulder.at)
    arm=m.attach(upper,to=shoulder,by=socket,orient=aim(direction) @ spin((1,0,0),FREE_ROLL),color=BRONZE)
    hand,grip=fist()
    m.attach(hand,to=arm.connector(elbow),by=grip,orient=aim(direction) @ spin((1,0,0),FREE_HAND_ROLL),color=BRONZE)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=30,el=18)
