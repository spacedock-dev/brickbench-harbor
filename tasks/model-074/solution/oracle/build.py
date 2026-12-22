from pathlib import Path
import math
import numpy as np

from brickagent import Pose, Assembly, ID, UP, move, spin, check, view

FRONT = spin((1,0,0),90)

def head():
    h=Assembly('tilted face and chestnut hair')
    neck=h.add('14704',pose=spin(UP,180),color='yellow')
    post=h.attach('87087',to=neck.open[0],by=('hole',0),orient=ID,color='yellow')
    # A round cylinder runs fore-and-aft; its front becomes the face.
    disk=h.attach('18897',to=post.open[0],by=('hole',14),orient=FRONT,color='yellow')
    rear=spin((1,0,0),-90)
    rear_pin=h.attach('4274',to=disk.socket[4],by=('pin',0),orient=spin(UP,90),seat='center',slide=-6,color='yellow')
    rear_pad=h.attach('87580',to=rear_pin.open[0],by=('hole',1),orient=rear,color='reddish brown')
    shell=h.attach('3960',to=rear_pad.open[0],by=('tube',0),orient=rear,color='reddish brown')
    h.attach('98138',to=shell.stud[0],by=('tube',0),orient=rear,color='reddish brown')
    disk2=h.attach('18897',to=disk.stud[0],by=('hole',3),orient=FRONT,color='yellow')
    face=h.attach('11213',to=disk2.stud[0],by=('hole',3),orient=FRONT,color='yellow')
    cx,cy,cz=face.pose.t
    def fs(x,z):return face.stud.near((cx+x,cy-z,cz))
    # Tiled cheek, chin and brow regions around inset eye sockets.
    def tile(stem,x,z,by=('hole',0),yaw=0,col='yellow'):
        return h.attach(stem,to=fs(x,z),by=by,orient=FRONT@spin(UP,yaw),color=col)
    # Smooth white eyes with round black pupils.
    for x in [-30,10]:
        eye=tile('18674',x,10,col='white')
        h.attach('98138',to=eye.open[0],by=('tube',0),orient=FRONT,color='black')
    # Projecting nose, swept hair, and a curved asymmetric grin.
    tile('35464',-10,-10,col='yellow')
    tile('15068',-10,50,by=('hole',2),yaw=90,col='reddish brown')
    tile('37352',10,50,col='reddish brown')
    mouth_base=tile('3024',30,-30)
    mouth=h.attach('15712',to=mouth_base.stud[0],by=('hole',0),orient=FRONT@spin(UP,135),color='yellow')
    h.attach('33085',to=mouth.clip[0],by=('bar',0),orient=FRONT@spin(UP,45)@spin((1,0,0),180),color='black')
    tile('3070b',10,-10)
    tile('3069b',-10,-50)
    for x,z in [(-50,-10),(-50,10),(50,-10),(50,10)]:
        tile('98138',x,z,by=('tube',0))
    for x,z in [(-30,-10),(-10,-30)]:
        tile('3070b',x,z)
    tile('3070b',-30,-30)
    # Hair and antennae grow upwards from a pinned crown piece.
    crown=h.attach('4274',to=disk.socket[2],by=('pin',0),orient=spin((0,0,1),-90),color='reddish brown')
    crown=h.attach('4032a',to=crown.open[0],by=('tube',0),orient=ID,color='reddish brown')
    cap=h.attach('3020',to=crown.stud[0],by=('hole',2),orient=ID,color='reddish brown')
    for index in [0,6]:
        root=h.attach('4589',to=cap.stud[index],by=('tube',0),orient=ID,color='black')
        stem=h.attach('87994',to=root.clip[0],by=('bar',0),orient=ID,slide=20,color='black')
        tip=h.attach('85861',to=stem.bar[0],by=('clip',0),orient=ID,slide=29,color='black')
        h.attach('98138',to=tip.open[0],by=('tube',0),orient=ID,color='black')
    h.attach('15068',to=cap.stud[2],by=('hole',2),orient=ID,color='reddish brown')
    return h,neck.ball[0]

def limb(upper=False, elbow_direction=None, short=False):
    unit=Assembly('sleeve' if upper else 'cuff and yellow mitten')
    joint=unit.add('14418',color='black')
    if upper:
        holder=unit.attach('3005',to=joint.open[0],by=('hole',0),orient=ID,color='yellow')
        brick=unit.attach('3005',to=joint.open[1],by=('hole',0),orient=ID,color='yellow')
        unit.attach('98138',to=brick.stud[0],by=('tube',0),orient=ID,color='yellow')
        dx,dy,dz=elbow_direction
        riser=unit.attach('6141',to=holder.stud[0],by=('tube',0),orient=ID,color='yellow')
        clip=unit.attach('15712',to=riser.stud[0],by=('hole',0),orient=spin(UP,math.degrees(math.atan2(dx,-dz))),color='yellow')
        elbow=unit.attach('22484',to=clip.clip[0],by=('bar',0),align=((0,0,1),elbow_direction),color='black')
        return unit,joint.ball[0],elbow.ball[0]
    strip=unit.attach('3710',to=joint.open[1],by=('hole',3),orient=ID,color='black')
    unit.attach('3069b' if short else '37352',to=strip.stud[2],by=('hole',0),orient=ID,color='yellow')
    dot=unit.attach('6141',to=strip.stud[1 if short else 0],by=('tube',0),orient=ID,color='yellow')
    palm=unit.attach('30367a',to=dot.stud[0],by=('tube',0),orient=ID,color='yellow')
    unit.attach('1748',to=palm.open[0],by=('hole',1),orient=spin(UP,90),color='yellow')
    return unit,joint.ball[0]

def directed_x(direction):
    u=np.array(direction,dtype=float);u/=np.linalg.norm(u)
    # Front-facing surface normal stays as close to the camera as the bend permits.
    v=np.array((0.,0.,1.));v-=u*np.dot(u,v);v/=np.linalg.norm(v)
    w=np.cross(u,v)
    return Pose(tuple(np.column_stack((u,v,w)).ravel()))

def build():
    """Return the complete connected 126-piece bee and its tiled display plinth."""
    m=Assembly('The Sideways Smile Bee')
    base=m.add('41539',color='black')
    for z in [-70,70]:
        m.attach('4162',to=base.stud.near((-70,0,z)),by=('hole',0),orient=ID,color='bright light orange')
    for x in [-70,70]:
        m.attach('6636',to=base.stud.near((x,0,-50)),by=('hole',0),orient=spin(UP,90),color='bright light orange')
    for z in [-50,50]:
        m.attach('6636',to=base.stud.near((-50,0,z)),by=('hole',0),orient=ID,color='black')
    m.attach('87079',to=base.stud.near((-10,0,-30)),by=('hole',1),orient=spin(UP,90),color='black')
    legs=[]
    for x in [-40,40]:
        shoe=m.add('3020',pose=move(x,-8,0)@spin(UP,90),color='black')
        m.attach('15068',to=shoe.stud.near((x-10,-8,-30)),by=('hole',2),orient=ID,color='black')
        leg=m.attach('3941',to=shoe.stud.near((x-10,-8,10)),by=('hole',0),orient=ID,color='yellow')
        leg=m.attach('3941',to=leg.stud[0],by=('hole',0),orient=ID,color='yellow')
        legs.append(leg)
    hem=m.attach('11213',to=legs[0].stud[0],by=('hole',2),orient=ID,color='black')
    quarters=[]
    for ang in [0,90,180,270]:
        ori=spin(UP,ang)
        xyz=ori((10,0,-50))
        quarters.append(m.attach('5152',to=hem.stud.near((xyz[0],-64,xyz[2])),by=('hole',0),orient=ori,color='black'))
    core=m.attach('3003',to=hem.stud.near((-10,-64,-10)),by=('hole',0),orient=ID,color='black')
    for row,col in enumerate(['yellow','black','yellow','black']):
        quarters=[m.attach('65617' if row==3 else '5152',to=q.stud[0],by=('hole',0),orient=q.pose,color=col) for q in quarters]
        core=m.attach('3003',to=core.stud[0],by=('hole',0),orient=ID,color=col)
    cover=m.attach('3031',to=core.stud[0],by=('hole',5),orient=ID,color='black')
    roof=m.attach('3020',to=cover.stud.near((10,cover.pose.t[1],10)),by=('hole',2),orient=spin(UP,90),color='black')
    backbeam=m.attach('3710',to=roof.stud.near((-10,-192,50)),by=('hole',1),orient=ID,color='black')
    shoulderbeam=m.attach('3795',to=roof.stud.near((-10,-192,-10)),by=('hole',4),orient=ID,color='black')
    collar=m.attach('3004',to=backbeam.stud[1],by=('hole',0),orient=ID,color='yellow')
    n=m.attach('14417',to=collar.stud[0],by=('hole',0),orient=ID,color='yellow')
    h,j=head()
    m.attach(h,to=n.ball[0],by=j,orient=spin((0,0,1),-12),color='yellow')
    # Two shoulders sit on the continuous striped body.
    for side in [-1,1]:
        holder=m.attach('87087',to=shoulderbeam.stud.near((side*50,-200,-10)),by=('hole',0),orient=ID,color='black')
        angle=-150 if side==1 else -60
        orientation=spin((0,0,1),angle)@FRONT
        clip=m.attach('15712',to=holder.open[0],by=('hole',0),orient=orientation@spin(UP,90),color='black')
        mount=m.attach('22484',to=clip.clip[0],by=('bar',0),align=((0,0,1),orientation.dir((1,0,0))),color='black')
        direction=(15,-35,0) if side==1 else (-30,75,0)
        fore_orientation=directed_x(direction)
        arm,shoulder,elbow=limb(upper=True,elbow_direction=orientation.inv.dir(fore_orientation.dir((1,0,0))))
        placed=m.attach(arm,to=mount.ball[0],by=shoulder,orient=orientation)
        fore,wrist=limb(short=side==-1)
        m.attach(fore,to=placed.connector(elbow),by=wrist,orient=fore_orientation)
    # Small transparent wings fold down behind the shoulders.
    for side in [-1,1]:
        mount=m.attach('22890',to=backbeam.stud.near((side*30,-200,50)),by=('hole',0),orient=spin(UP,90),color='black')
        wing=Assembly('folded wing left' if side==-1 else 'folded wing right')
        socket=wing.add('14704',color='black')
        wing.attach('54384' if side==-1 else '54383',to=socket.open[0 if side==-1 else 1],by=('hole',0 if side==-1 else 5),orient=ID,color='trans light blue')
        m.attach(wing,to=mount.ball[0],by=socket.ball[0],orient=spin((0,0,1),-side*35)@spin((1,0,0),-90)@spin(UP,side*12))
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, str(output / 'preview.png'), az=0, el=8)
    view(model, str(output / 'back.png'), az=210, el=20)
