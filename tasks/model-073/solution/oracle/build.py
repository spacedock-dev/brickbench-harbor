"""The Pallid Weaver: an articulated, brick-built character sculpture."""
from pathlib import Path

from brickagent import Assembly, ID, UP, Pose, move, spin, check, view
import numpy as np

WHITE='white'; DARK='black'

def frame(direction):
    # Local -X follows the limb; keep the broad plate face looking upward.
    x=-np.array(direction,dtype=float); x/=np.linalg.norm(x)
    z=np.cross(x,[0,1,0]); z/=np.linalg.norm(z)
    y=np.cross(z,x)
    return Pose(tuple(np.column_stack((x,y,z)).ravel()))

def put(a, stem, x=0,y=0,z=0, color=WHITE, rot=ID):
    return a.add(stem,pose=move(x,y,z)@rot,color=color)

def foot():
    a=Assembly('pale claw foot')
    sock=a.add('14418',color=WHITE)
    pad=a.attach('3020',to=sock.open[1],by=('hole',6),orient=ID,color=WHITE)
    put(a,'3022',-40,0,10)
    put(a,'3022',-40,8,10)
    for i in [0,2,4,6]:
        a.attach('11477',to=pad.stud[i],by=('hole',1),orient=ID,color=WHITE)
    return a,sock.ball[0]

def segment(a, target, length, direction, roll=0):
    r=frame(direction)@spin((1,0,0),roll)
    socket=a.attach('14418',to=target,by=('ball',0),orient=r,color=DARK)
    stem={2:'3023',4:'3710',6:'3666',8:'3460'}[length]
    p=a.attach(stem,to=socket.open[1],by=('hole',length-1),orient=r,color=DARK)
    # The distal joint points beyond the end of the plate.
    b=a.attach('22890',to=p.stud[0],by=('hole',1),orient=r@spin(UP,180),color=DARK)
    # Tile the uninterrupted middle of the limb.
    if length==6:
        a.attach('2431',to=p.stud[2],by=('hole',0),orient=r,color=DARK)
    elif length==8:
        a.attach('6636',to=p.stud[2],by=('hole',0),orient=r,color=DARK)
    return b.ball[0]

def face():
    a=Assembly('human mask and swept hair')
    back=a.add('3958',color=WHITE)
    for x in [-50,50]:
        for z in [0,40]: put(a,'11477',x,0,z)
    for x in [-20,20]:
        socket=put(a,'18674',x,-8,0,color='light bluish gray')
        a.attach('98138',to=socket.open[0],by=('tube',0),color=DARK)
        put(a,'85984',x,0,-30,color=DARK,rot=spin(UP,180) if x<0 else ID)
    j=put(a,'15573',0,-8,30)
    a.attach('3040',to=j.open[0],by=('hole',1),orient=ID,color=WHITE)
    put(a,'1126',0,-32,50,color='red')
    for stem,x in [('43711',10),('43710',-10)]:
        put(a,stem,x,-24,50,rot=spin(UP,180))
    put(a,'6636',0,-8,-50)
    # Six SNOT roots turn the locks over the crown and sweep them backward.
    for x in [-50,-30,-10,10,30,50]:
        root=put(a,'87087',x,8,-50)
        outer=abs(x)==50
        a.attach('50950' if outer else '61678',to=root.open[0],by=('hole',1 if outer else 2),orient=spin((1,0,0),90)@spin(UP,180),color=WHITE)
    return a,back.hole.near((10,8,-10))

def abdomen():
    a=Assembly('rounded patterned abdomen')
    base=a.add('4032a',color=WHITE)
    rings=[put(a,'74611',0,y,0) for y in [-8,-16,-24]]
    post=rings[-1]
    for n in range(3):
        post=a.attach('3941',to=post.stud.near((-10,-24-24*n,-10)),by=('hole',0),orient=ID,color=WHITE)
    post=a.attach('4032a',to=post.stud[0],by=('hole',0),orient=ID,color=WHITE)
    cap=a.attach('98107',to=post.stud[0],by=('hole',0),orient=ID,color=WHITE)
    axle=a.attach('32062',to=base.cross[0],by=('axle',0),orient=spin((0,0,1),90),slide=3.5,seat='center',color=WHITE)
    a.attach('3960',to=axle.axle[0],by=('cross',0),orient=spin((1,0,0),180),slide=-17.5,seat='center',color=WHITE)
    # Four mirrored dark lobes make a symmetric dorsal marking.
    for i,angle in enumerate([0,180,0,180]):
        r=spin(UP,angle)
        left=i in (0,3)
        patch=a.attach('43723' if left else '43722',to=cap.stud[i],by=('hole',3 if left else 0),orient=r,color=DARK)
        a.attach('63864',to=patch.stud[0],by=('hole',0),orient=r@spin(UP,90),color=DARK)
    return a,rings[0].hole.near((-10,0,-50))

def build():
    """Return the complete connected creature (187 pieces)."""
    a=Assembly('THE PALLID WEAVER')
    # Broad low thorax, front along -Z.
    put(a,'3036',0,0,0,rot=spin(UP,90))
    mounts=[]
    for side in [-1,1]:
        for z in [-20,20,60]:
            r=spin(UP,90 if side==1 else -90)
            m=put(a,'14417',side*50,-8,z,rot=r,color=WHITE)
            mounts.append((m.ball[0],side,z))
    # White dorsal shell between the leg roots.
    for x in [-30,-10,10,30]:
        put(a,'50950',x,-24,-10,rot=spin(UP,180))
    # Neck and mask support.
    put(a,'3001',0,-24,-60)
    snot=put(a,'11211',0,-48,-70)
    head,join=face()
    a.attach(head,to=snot.open[0],by=join,orient=spin((1,0,0),90)@spin(UP,180),color=WHITE)
    # Abdomen shares the thorax rear studs.
    put(a,'3666',-10,-8,80,rot=spin(UP,90))
    put(a,'3666',10,-8,80,rot=spin(UP,90))
    riser=put(a,'3004',-10,-32,100,rot=spin(UP,90))
    put(a,'3004',10,-32,100,rot=spin(UP,90))
    belly,join=abdomen()
    a.attach(belly,to=riser.stud[1],by=join,orient=ID)
    put(a,'3068b',0,-16,40)
    put(a,'3069b',0,-16,70)
    for x in [-30,30]: put(a,'63864',x,-8,50,rot=spin(UP,90))
    # Six load-bearing legs, fanned in three distinct directions on each side.
    unit,foot_join=foot()
    for target,side,z in mounts:
        dz={-20:-.65,20:0,60:.65}[z]
        radial=np.array([side,0,dz],dtype=float); radial/=np.linalg.norm(radial)
        d=radial+np.array([0,-.14,0]); d/=np.linalg.norm(d)
        knee=segment(a,target,6,d)
        d2=radial*.26+np.array([0,.94,0]); d2/=np.linalg.norm(d2)
        ankle=segment(a,knee,8,d2)
        a.attach(unit,to=ankle,by=foot_join,orient=frame(radial))
    # The front pair bends down and inward, holding pale fists below the chin.
    for side in [-1,1]:
        root=put(a,'14417',side*50,-8,-60,rot=spin(UP,90 if side==1 else -90),color=WHITE)
        elbow=segment(a,root.ball[0],2,[side*.60,.80,-.1],roll=180)
        wrist=segment(a,elbow,2,[-side*.40,.9165,-.1],roll=180)
        r=ID if side==1 else spin(UP,180)
        palm=a.attach('14418',to=wrist,by=('ball',0),orient=r,color=WHITE)
        offset=a.attach('15573',to=palm.open[0],by=('hole',0),orient=r,color=WHITE)
        block=a.attach('3700',to=offset.open[0],by=('hole',3),orient=r,color=WHITE)
        a.attach('10126' if side==1 else '10127',to=block.socket[0],by=('pin',0),orient=ID,color=WHITE)
    return a

if __name__=='__main__':
    model=build()
    check(model)
    out_dir=Path(__file__).resolve().parent
    model.write(out_dir/'model.mpd')
    view(model,out_dir/'preview.png',az=30,el=23)
