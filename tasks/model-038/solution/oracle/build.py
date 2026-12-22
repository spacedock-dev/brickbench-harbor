"""The Infernal Hotline — a brick-built display sculpture."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

FRONT = spin((1,0,0),90) # studs face toward -Z; local -Z points down

class Builder:
    def __init__(self, name):
        self.model=Assembly(name)
        self.studs={}
    def remember(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                key=tuple(round(v,6) for v in c.at)
                self.studs.setdefault(key,[]).append(c)
        return p
    def put(self, stem, x=0,y=0,z=0,c='black',r=ID):
        pose=move(x,y,z)@r
        for kind in ('hole','tube'):
            for h in connectors(stem,kind):
                pt=pose(h.at)
                key=tuple(round(v,6) for v in pt)
                for target in self.studs.get(key,[]):
                    if sum(a*b for a,b in zip(pose.dir(h.axis),target.axis))>.999:
                        return self.remember(self.model.attach(stem,to=target,by=(kind,h.index),orient=r,color=c))
        return self.remember(self.model.add(stem,pose=pose,color=c))
    def attach(self, stem, **kw):
        return self.remember(self.model.attach(stem,**kw))

def arm_link(short=False, cap_end=True, cap_socket=True):
    b=Builder('upper_arm' if short else 'forearm')
    socket=b.put('14418')
    if short:
        b.put('3020',-20,8,10)
        end=b.put('22890',-40,0,0,r=spin(UP,180))
    else:
        b.put('3795',-40,8,10)
        end=b.put('22890',-80,0,0,r=spin(UP,180))
        block=b.put('3004',-40,-16,0)
        b.attach('15068',to=block.stud[0],by=('hole',2),orient=spin(UP,90),color='black')
    # cap the mating plates, leaving the ball collar exposed
    if cap_socket: b.attach('3069b',to=socket.open[0],by=('hole',0),orient=ID,color='black')
    if cap_end: b.attach('3069b',to=end.open[0],by=('hole',0),orient=spin(UP,180),color='black')
    return b.model,socket.ball[0],end.ball[0]

def elbow_joint():
    b=Builder('offset_elbow')
    socket=b.put('14418')
    b.put('3023',0,-8,0)
    end=b.put('22890',0,-16,0)
    b.attach('3069b',to=end.open[0],by=('hole',0),orient=ID,color='black')
    return b.model,socket.ball[0],end.ball[0]

def receiver():
    b=Builder('telephone_receiver')
    grip=b.put('3020')
    b.put('3795',0,-8,0)
    for x in (-40,40):
        p=b.put('3003',x,-32,0,c='dark bluish gray')
        b.attach('15068',to=p.stud[0],by=('hole',2),orient=ID,color='black')
    return b.model,grip.hole[0]

def build():
    b=Builder('The Infernal Hotline')
    # Cross-layer plates lock the wide, low display plinth.
    for x in (-80,0,80):
        b.put('3030',x,8,0,c='dark bluish gray',r=spin(UP,90))
    for z in (-60,60): b.put('3030',0,0,z)
    b.put('3034',0,0,0)
    for x in (-110,110): b.put('4477',x,0,0,r=spin(UP,90))
    for x in (-100,100):
        for z in (-90,90): b.put('3069b',x,-8,z,c='dark bluish gray')
    for x in (-110,110):
        for z in (-60,-20,20,60): b.put('3069b',x,-8,z,c='dark bluish gray',r=spin(UP,90))
    # Inner robe: alternating brick directions lock the column.
    folds=[]
    for level in range(16):
        y=-24*(level+1)
        if level in (4,8,12):
            for zsign in (-1,1):
                r=ID if zsign==-1 else spin(UP,180)
                for x in (-20,20):
                    anchor=b.put('11211',x,y,zsign*30,r=r)
                    folds.append((anchor,zsign))
                b.put('3010',0,y,zsign*10)
        elif level%2:
            for x in (-20,20): b.put('3001',x,y,0,r=spin(UP,90))
        else:
            for z in (-20,20): b.put('3001',0,y,z)
    for anchor,zsign in folds:
        b.attach('61678',to=anchor.open[0],by=('hole',2),orient=FRONT if zsign==-1 else spin(UP,180)@FRONT,color='black')
    # Two stages of steep flaring cloth, separated into four folds.
    for sign in (-1,1):
        for z in (-20,20):
            for y,x in ((-72,70),(-144,50)):
                b.put('3684c',sign*x,y,z,r=spin(UP,90*sign))
        for y in (-24,-48,-72):
            b.put('3010',sign*50,y,0,r=spin(UP,90))
        b.put('2431',sign*50,-152,0,r=spin(UP,90))
    # Front and back robe folds, and uneven pointed hem tongues.
    for zsign in (-1,1):
        for x in (-20,20):
            b.put('3684c',x,-72,zsign*50,r=ID if zsign==-1 else spin(UP,180))
            b.put('3069b',x,-80,zsign*50)
        for x in (-50,-10,30,70):
            hem_y=-24
            if x in (-10,70):
                b.put('3005',x,-24,zsign*90)
                hem_y=-48
            holder=b.put('87087',x,hem_y,zsign*90,r=ID if zsign==-1 else spin(UP,180))
            b.attach('3040b',to=holder.open[0],by=('hole',1),orient=FRONT if zsign==-1 else spin(UP,180)@FRONT,color='black')
    # A shoulder yoke and narrow neck.
    yoke=b.put('3032',0,-392,0)
    for x in (-40,0,40): b.put('3003',x,-416,0)
    shoulders=[]
    for sign in (-1,1):
        r=ID if sign==1 else spin(UP,180)
        shoulders.append(b.put('22890',sign*40,-424,-10,r=r))
    neck=b.put('3003',0,-440,0)
    b.put('3032',0,-448,0)
    # six-stud-wide head; facial anchors occupy the front row.
    face={}
    for row in range(5):
        y=-472-24*row
        for x in (-40,0,40): b.put('3003',x,y,0)
        for x in (-40,0,40):
            face[row,x]=b.put('11211',x,y,-30)
        b.put('3010',0,y,30)
        for x in (-50,50): b.put('3005',x,y,30)
    # Angular lower cheeks and a green, sneering mouth.
    for x in (-40,40):
        b.attach('54200',to=face[0,x].open[0 if x<0 else 1],by=('hole',0),orient=FRONT,color='black')
    b.attach('2431',to=face[1,-40].open[1],by=('hole',0),orient=FRONT,color='green')
    for x in (-40,40):
        # upturned corners
        b.attach('54200',to=face[1,x].open[0 if x<0 else 1],by=('hole',0),orient=FRONT@spin(UP,90 if x<0 else -90),color='green')
    # Nose and inset hot eyes
    b.attach('15068',to=face[2,0].open[0],by=('hole',2),orient=FRONT,color='black')
    for x in (-40,40):
        eye=b.attach('3023',to=face[3,x].open[0],by=('hole',0),orient=FRONT,color='bright light yellow')
        b.attach('98138',to=eye.stud[0],by=('tube',0),orient=FRONT,color='black')
        b.attach('98138',to=eye.stud[1],by=('tube',0),orient=FRONT,color='bright light yellow')
    # actual branching flame silhouettes above each eye
    for x in (-40,40):
        flame_rot=spin((0,0,1), -60 if x<0 else 60)@FRONT
        eyebrow_base=b.attach('3024',to=face[4,x].open[0 if x<0 else 1],by=('hole',0),orient=FRONT,color='black')
        mount=b.attach('92280',to=eyebrow_base.stud[0],by=('hole',0 if x<0 else 1),orient=flame_rot,color='black')
        b.attach('6126a',to=mount.clip[0],by=('bar',0),orient=flame_rot,slide=-5,color='red')
    # One pentagonal tile gives the beard a crisp downward point.
    b.attach('22385',to=face[0,0].open[0],by=('hole',1),orient=FRONT,color='red')
    # crown ties head rows together
    crown=b.put('3032',0,-576,0)
    # Branching horns are sculpted from tapered tails and curved horn tips.
    for sign in (-1,1):
        root=b.put('3004',sign*40,-600,-10)
        trunk=b.put('87087',sign*50,-624,-10)
        stem=b.put('3062b',sign*50,-648,-10)
        cone=b.put('4589',sign*50,-672,-10)
        b.attach('40379',to=cone.open[0],by=('post',0),orient=spin(UP,-35*sign)@spin((1,0,0),90),color='black')
        b.attach('40379',to=trunk.open[0],by=('post',0),orient=spin((0,0,1),45*sign)@spin(UP,180),color='black')
        # Outer tine from a second forward-facing branch root
        branch=b.put('87087',sign*30,-624,-10)
        b.attach('13564',to=branch.open[0],by=('post',0),orient=spin((0,0,1),45*sign)@spin((0,1,0),-90),color='black')
    # Limbs use real ball joints. Shoulder-to-elbow and elbow-to-wrist are distinct links.
    for sign,shoulder in zip((-1,1),shoulders):
        link,socket,end=arm_link(short=True,cap_end=(sign==1),cap_socket=(sign==1))
        rot=spin((0,0,1), -65 if sign==-1 else -130)
        upper=b.model.attach(link,to=shoulder.ball[0],by=socket,orient=rot,color='black')
        fore,socket2,end2=arm_link(cap_end=(sign==-1),cap_socket=(sign==-1))
        # receiver arm folds tightly upward; free arm reaches outward and up
        rot2=spin((0,0,1), 110 if sign==-1 else 135)@spin((1,0,0),180)
        elbow_target=upper.connector(end)
        if sign==-1:
            elbow,elbow_socket,elbow_end=elbow_joint()
            joint=b.model.attach(elbow,to=elbow_target,by=elbow_socket,orient=rot,color='black')
            elbow_target=joint.connector(elbow_end)
        lower=b.model.attach(fore,to=elbow_target,by=socket2,orient=rot2,color='black')
        hand_rot=spin((0,0,1),20) if sign==-1 else spin(UP,180)
        hand=b.attach('14418',to=lower.connector(end2),by=('ball',0),orient=hand_rot,color='black')
        palm=b.attach('3020',to=hand.open[0],by=('hole',4),orient=hand_rot,color='black')
        if sign==-1:
            phone,anchor=receiver()
            holder=b.attach('87087',to=palm.stud[2],by=('hole',0),orient=hand_rot,color='black')
            phone_anchor=holder.open[0]
            for _ in range(4):
                buffer=b.attach('3024',to=phone_anchor,by=('hole',0),orient=FRONT,color='black')
                phone_anchor=buffer.stud[0]
            b.model.attach(phone,to=phone_anchor,by=anchor,orient=spin((0,0,1),90)@FRONT,color='black')
        else:
            for idx, curl in ((0,60),(2,-35),(4,-60)):
                knuckle=b.attach('3062b',to=palm.stud[idx],by=('tube',0),orient=ID,color='black')
                b.attach('13564',to=knuckle.open[0],by=('post',0),orient=spin((0,0,1),90)@spin((1,0,0),curl),color='white')
            thumb=b.attach('3062b',to=palm.stud[7],by=('tube',0),orient=ID,color='black')
            b.attach('64847',to=thumb.open[0],by=('post',0),orient=spin((0,0,1),90),color='white')
    return b.model

if __name__=='__main__':
    model=build()
    output_dir=Path(__file__).resolve().parent
    check(model)
    model.write(output_dir / 'model.mpd')
    view(model,output_dir / 'preview.png',az=15,el=12,width=1200,height=1500)
