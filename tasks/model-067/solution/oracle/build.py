"""A 283-piece shark tornado with a connected core and three posed sharks."""

from math import atan2, degrees
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'

def shark():
    s = Assembly('White-bellied reef shark')
    belly = s.add('3795', pose=spin(UP,90), color='white')
    fins=[]
    for stem,x,by in [('43722',-10,2),('43723',10,1)]:
        fins.append(s.attach(stem, to=belly.stud.near((x,0,10)), by=('hole',by), orient=ID, color=GRAY))
    eyes=[]
    for x,ang in [(-10,-90),(10,90)]:
        eye=s.attach('87087',to=fins[0 if x<0 else 1].stud.near((x,-8,-10)),by=('hole',0),orient=spin(UP,ang),color=GRAY)
        s.attach('98138',to=eye.open[0],by=('tube',0),color='black')
        eyes.append(eye)
    s.attach('3004',to=fins[0].stud.near((-10,-8,10)),by=('hole',0),orient=ID,color=GRAY)
    roof=s.attach('3020',to=eyes[0].stud[0],by=('hole',5),orient=spin(UP,90),color=GRAY)
    s.attach('15068',to=roof.stud.near((-10,-40,-50)),by=('hole',2),orient=ID,color=GRAY)
    jaw=s.attach('3022',to=belly.stud.near((-10,0,-50)),by=('hole',0),orient=ID,color='white')
    for x in [-10,10]:
        s.attach('54200',to=jaw.stud.near((x,-8,-50)),by=('hole',0),orient=ID,color='white')
    # Sleek rear body and a swept dorsal fin.
    s.attach('15068',to=fins[0].stud.near((-10,-8,30)),by=('hole',2),orient=ID,color=GRAY)
    j=s.attach('3794b',to=roof.stud.near((-10,-40,10)),by=('hole',0),orient=ID,color=GRAY)
    s.attach('3040b',to=j.open[0],by=('post',0),orient=ID,color=DARK)
    tailplate=s.attach('3023',to=belly.stud.near((-10,0,50)),by=('hole',0),orient=spin(UP,90),color=GRAY)
    tail=s.attach('87087',to=tailplate.stud.near((-10,-8,70)),by=('hole',0),orient=spin(UP,180),color=GRAY)
    s.attach('44661',to=tail.open[0],by=('post',0),orient=spin((1,0,0),-90),color=DARK)
    return s, belly.tube[2]


def seated(a, stem, support, pose, color):
    """Choose an actual high underside hole on the intended stud grid."""
    from brickagent import connectors
    for h in connectors(stem,'hole'):
        pos=pose(h.at)
        st=support.stud.near((pos[0],pos[1],pos[2]))
        if abs(st.at[0]-pos[0])<1e-6 and abs(st.at[2]-pos[2])<1e-6 and abs(st.at[1]-pos[1])<1e-6:
            return a.attach(stem,to=st,by=('hole',h.index),orient=pose,color=color)
    raise ValueError((stem,pose))

def funnel_band(size, number, bridge=False):
    a=Assembly(f'Spiraling wind band {number}')
    stem={2:'4032a',4:'60474',6:'11213',8:'74611'}[size]
    base=a.add(stem,color=DARK if number%4==0 else GRAY)
    if size==4:
        for x,z,ang in [(-30,0,0),(0,30,90),(30,0,180),(0,-30,270)]:
            seated(a,'11477',base,move(x,0,z)@spin(UP,ang),GRAY if number%3 else DARK)
    if size>=6:
        # Sweep the curved slopes tangentially around the eight-sided rim.
        if size==6:
            coords=[(-40,-40,180),(-40,0,0),(-40,40,0),(0,40,90),(40,40,0),(40,0,180),(40,-40,180),(0,-40,270)]
        else:
            coords=[(-60,-20,0),(-60,20,0),(-20,60,90),(20,60,90),(60,20,180),(60,-20,180),(20,-60,270),(-20,-60,270)]
        for k,(x,z,ang) in enumerate(coords):
            seated(a,'15068',base,move(x,0,z)@spin(UP,ang),DARK if (k+number)%5==0 else GRAY)
    core=a.attach('4032a',to=base.stud.near((-10,0,-10)),by=('hole',0),orient=ID,color=GRAY)
    top=a.attach('18674',to=core.stud[0],by=('hole',0),orient=ID,color=GRAY)
    bottom=base.tube.near((0,8,0))
    beam=None
    if bridge:
        bo=spin(UP,180 if number==11 else 0)
        beam=a.attach('3020' if number==3 else '3795',to=base.hole.near(bo((-10,8,-10))),by=('stud',4 if number==3 else 8),orient=bo,color=DARK)
        bottom=beam.tube[2 if number==3 else 4]
    return a,bottom,top.open[0],base,beam


def build():
    m=Assembly('SHARK STORM — ocean vortex')
    sea=m.add('91405',color='dark blue')
    wavecells=[(-120,-80),(-80,-120),(0,-120),(80,-120),(120,-80),(120,0),(120,80),(80,120),(0,120),(-80,120),(-120,80),(-120,0),(-40,-40),(40,-40),(40,40),(-40,40)]
    for n,(x,z) in enumerate(wavecells):
        angle=round(degrees(atan2(z,x))/90)*90
        wp=move(x,-8,z)@spin(UP,angle)
        p=seated(m,'3022',sea,wp,'blue' if n%2 else 'medium azure')
        for sx in [-10,10]:
            seated(m,'11477',p,wp@move(sx,0,0), 'white' if sx==-10 else 'trans light blue')
    for x,z in [(-130,-130),(130,130),(-130,130),(130,-130),(-70,70),(70,-70),(70,70),(-70,-70)]:
        p=m.attach('6141',to=sea.stud.near((x,0,z)),by=('tube',0),color='trans light blue')
        m.attach('6908',to=p.stud[0],by=('hole',0),color='white')
    # Foam wraps the thin touchdown point in a broken, circular wake.
    for x,z in [(-30,-10),(-30,10),(30,-10),(30,10),(-10,-30),(10,-30),(-10,30),(10,30)]:
        p=m.attach('6141',to=sea.stud.near((x,0,z)),by=('tube',0),color='trans light blue')
        m.attach('98138',to=p.stud[0],by=('tube',0),color='white')
    heart=seated(m,'18674',sea,move(0,-8,0),'trans light blue')
    shaft=m.attach('78258',to=heart.open[0],by=('post',1),orient=ID,color=DARK)
    tip=m.attach('98100',to=shaft.bar[0],by=('clip',0),orient=spin((1,0,0),180),slide=6,color=GRAY)
    axle=m.attach('32062',to=tip.cross[0],by=('axle',0),orient=spin((0,0,1),90),slide=-12.9375,color=DARK)
    point=m.attach('3941',to=axle.axle[0],by=('cross',0),orient=ID,slide=14,color=GRAY)
    j=m.attach('18674',to=point.stud[0],by=('hole',0),orient=ID,color=GRAY)
    top=j.open[0]
    rings=[]
    sizes=[2,2,4,4,4,4,6,6,6,6,6,8,8]
    for i,size in enumerate(sizes):
        band,bottom,t,b,beam=funnel_band(size,i,bridge=i in [3,7,11])
        occ=m.attach(band,to=top,by=bottom,orient=spin(UP,i*23),color=GRAY)
        top=occ.connector(t)
        rings.append((occ,b,beam,i*23+(180 if i==11 else 0)))
    sharkdef,bellyjoin=shark()
    for idx,roll,pitch in [(3,-25,5),(7,28,-25),(11,-30,20)]:
        occ,b,beam,ang=rings[idx]
        target=occ.connector(beam.stud[0])
        mount=m.attach('22890',to=target,by=('hole',0),orient=spin(UP,ang+180),color=DARK)
        animalori=spin(UP,ang)@spin((0,0,1),roll)@spin((1,0,0),pitch)
        arm=m.attach('14418',to=mount.ball[0],by=('ball',0),orient=animalori,color=DARK)
        j=m.attach('3794b',to=arm.open[0],by=('hole',0),orient=animalori,color=GRAY)
        m.attach(sharkdef,to=j.open[0],by=bellyjoin,orient=animalori@spin(UP,180 if idx==3 else 0),color=GRAY)
    cap=m.attach('74611',to=top,by=('tube',14),orient=ID,color=DARK)
    shelfpose=move(0,cap.stud[0].at[1]-8,0)
    shelf=seated(m,'92438',cap,shelfpose,DARK)
    sy=shelf.stud[0].at[1]
    # Two six-stud billows form the solid cloud cap, with smaller puffs at its ends.
    for cx in [-60,60]:
        quarters=[]
        for dx,dz,ang in [(10,-10,0),(10,10,90),(-10,10,180),(-10,-10,270)]:
            q=seated(m,'88293',shelf,move(cx+dx,sy-48,dz)@spin(UP,ang),GRAY)
            quarters.append(q)
        m.attach('30367a',to=quarters[0].stud[0],by=('hole',2),orient=ID,color=GRAY)
    for x in [-150,150]:
        for z in [-30,30]:
            seated(m,'49308',shelf,move(x,sy-32,z),DARK if x==-150 and z==30 else GRAY)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=30,el=15)
    view(model,output / 'back.png',az=210,el=20)
