from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1,0,0),90)  # top face towards -Z

def build():
    m = Assembly('Captain One-Eye')
    # Boots: broad rounded toes and short, stout ankles.
    soles=[]
    for x in [-40,40]:
        sole=m.add('3021',pose=move(x,56,-30) @ spin(UP,90),color='black') # 2x3
        ankle=m.attach('3003',to=sole.stud.near((x-10,56,-30)),by=('hole',0),orient=ID,color='black')
        # Two sloped pieces form each toe.
        for xx in [x-10,x+10]:
            m.attach('54200',to=sole.stud.near((xx,56,-50)),by=('hole',0),orient=ID,color='black')
        soles.append(ankle)
    # Four smooth quarters form the lower capsule. The belt binds them together.
    lower=[]
    lower.append(m.attach('5152',to=soles[1].stud[3],by=('hole',1),orient=ID,color='yellow'))
    for a in [90,180,270]:
        lower.append(m.add('5152',pose=move(0,8,0) @ spin(UP,a),color='yellow'))
    # A solid curved brown belt; a bracket carries the separate gold buckle.
    buckle_mount=m.attach('99207',to=lower[0].stud[0],by=('hole',1),orient=ID,color='reddish brown')
    for x,z in [(-50,-10),(-50,10),(50,-10),(50,10),(-10,50),(10,50)]:
        m.add('6141',pose=move(x,0,z),color='yellow')
    belt=[]
    for a in [0,90,180,270]:
        belt.append(m.add('5152',pose=move(0,-24,0) @ spin(UP,a),color='reddish brown'))
    shoulder=m.attach('18897',to=belt[0].stud[0],by=('hole',14),orient=ID,color='yellow')
    upper=[]
    for a in [0,90,180,270]:
        r=spin(UP,a)
        pt=r((10,0,-50))
        upper.append(m.attach('5152',to=shoulder.open.near((pt[0],shoulder.open[0].at[1],pt[2])),by=('hole',0),orient=r,color='yellow'))
    strap=m.attach('18897',to=upper[0].stud[0],by=('hole',14),orient=ID,color='black')
    # The top uses four matching spherical quarters, leaving a 2x2 hat mount.
    top=strap
    domes=[]
    for a in [0,90,180,270]:
        r=spin(UP,a)
        # dome origin is the inner stud at the corner of its quadrant
        pt=r((10,0,-10))
        domes.append(m.attach('88293',to=top.stud.near((pt[0],top.stud[0].at[1],pt[2])),by=('hole',2),orient=r,color='yellow'))
    # Buckle on the continuous brown band.
    buckle=m.attach('87580',to=buckle_mount.open[0],by=('hole',1),orient=FRONT,color='pearl gold')
    m.attach('3070b',to=buckle.open[0],by=('hole',0),orient=FRONT,color='reddish brown')
    # One large eye: silver housing, white lens, brown iris and dark pupil.
    eye_axis=m.attach('32062',to=top.socket[1],by=('axle',0),orient=spin((0,1,0),90),slide=6,color='light bluish gray')
    goggle=m.attach('3960',to=eye_axis.axle[0],by=('cross',0),orient=FRONT,slide=-16,color='flat silver')
    m.attach('67095px1',to=goggle.stud[0],by=('hole',2),orient=FRONT @ spin(UP,-25),color='white')
    for i,orient in [(0,spin((0,1,0),180)),(2,spin((0,1,0),-90)),(3,ID)]:
        plug=m.attach('4274',to=top.socket[i],by=('pin',0),orient=orient,color='black')
        m.attach('98138',to=plug.open[0],by=('tube',0),color='flat silver')
    back_plug=m.attach('4274',to=shoulder.socket[2],by=('pin',0),orient=spin((0,1,0),-90),color='yellow')
    m.attach('98138',to=back_plug.open[0],by=('tube',0),color='yellow')
    # Stubby cylindrical yellow arms with black mittens.
    for side,sock in [(-1,0),(1,3)]:
        axle=m.attach('4519',to=shoulder.socket[sock],by=('axle',0),orient=ID,slide=-side*15,color='yellow')
        arm_orient=spin((0,0,1),side*90)
        arm=m.attach('3941',to=axle.axle[0],by=('cross',0),orient=arm_orient,slide=-side*10,color='yellow')
        glove=m.attach('3941',to=arm.stud[0],by=('hole',0),orient=arm_orient,color='black')
        cap=m.attach('18674',to=glove.stud[0],by=('hole',0),orient=arm_orient,color='black')
        if side==1:
            finger=m.attach('6141',to=cap.open[0],by=('tube',0),orient=arm_orient,color='black')
            finger2=m.attach('6141',to=finger.stud[0],by=('tube',0),orient=arm_orient,color='black')
            grip=m.attach('61252',to=finger2.stud[0],by=('hole',0),orient=arm_orient,color='black')
            blade=m.attach('43887',to=grip.clip[0],by=('bar',0),orient=spin(UP,90),color='flat silver')
            guard=m.attach('4740',to=blade.open[0],by=('tube',0),color='pearl gold')
            m.attach('98138',to=guard.open[0],by=('tube',0),color='pearl gold')
        else:
            m.attach('98138',to=cap.open[0],by=('tube',0),orient=arm_orient,color='black')
    # A broad bicorne crown and swept brim.
    hat, mount=pirate_hat()
    m.attach(hat,to=domes[0].stud[0],by=mount,orient=ID,color='black')
    return m

def pirate_hat():
    h=Assembly('Oversized bicorne')
    base=h.add('3035',color='black')
    for side in [-1,1]:
        h.add('3020',pose=move(side*100,0,0) @ spin(UP,90),color='black')
        for z in [-20,20]:
            h.add('3020',pose=move(side*60,-8,z),color='black')
        h.add('3710',pose=move(side*110,-8,0) @ spin(UP,90),color='black')
    h.add('3020',pose=move(0,-8,0) @ spin(UP,90),color='black')
    # Curving crown wings descend to the outer edges of the brim.
    for side in [-1,1]:
        for z in [-20,20]:
            h.add('93606',pose=move(side*80,-32,z) @ spin(UP,side*90),color='black')
    front=[]
    for y in [-32,-56]:
        front.append(h.add('30414',pose=move(0,y,-30),color='black'))
        h.add('3010',pose=move(0,y,-10),color='black')
        h.add('3001',pose=move(0,y,20),color='black')
    for x in [-20,20]:
        for z in [-20,20]:
            h.add('15068',pose=move(x,-56,z) @ (ID if z<0 else spin(UP,180)),color='black')
    clip=h.attach('15712',to=front[1].open[3],by=('hole',0),orient=FRONT,color='black')
    pole=h.attach('78258',to=clip.clip[0],by=('bar',0),orient=ID,slide=-4,color='black')
    h.attach('2335p30',to=pole.bar[0],by=('clip',0),orient=spin(UP,90),slide=6,color='black')
    for j,f in enumerate(front):
        for i in ([0,3] if j==0 else [0]):
            h.attach('3070b',to=f.open[i],by=('hole',0),orient=FRONT,color='black')
    return h,base.hole[17]

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=18)
