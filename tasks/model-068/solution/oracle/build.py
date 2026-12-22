from brickagent import Assembly, ID, UP, move, spin, check, view
import math
from pathlib import Path

GREEN='green'
DARK='dark green'
LIME='lime'
IVORY='tan'

# The face is built flat in its own frame and mounted vertically with SNOT.
def make_head():
    h=Assembly('circular maw')
    boards=[]
    for a in (0,90,180,270):
        boards.append(h.add('6003',pose=spin(UP,a) @ move(60,0,-60),color=GREEN))
    ties=[h.add('3031',pose=move(0,8,0),color=DARK)]
    def stud(x,z):
        candidates=[c for p in boards for c in p.stud]
        return min(candidates,key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
    outer=[(-30,110),(10,110),(50,110),(90,70),(110,30),(110,-10),(110,-50),(70,-90),(30,-110),(-10,-110),(-50,-110),(-90,-70),(-110,-30),(-110,10),(-110,50),(-70,90)]
    for i,(x,z) in enumerate(outer):
        # Dishes make a softly scalloped lip; clips let every fang turn inward.
        r=stud(x,z)
        lift=h.attach('3062b',to=r,by=('tube',0),color=GREEN)
        r=lift.open[0]
        for k in range(2):
            lift=h.attach('85861',to=r,by=('tube',0),color=GREEN)
            r=lift.open[0]
        gum=h.attach('4740',to=r,by=('tube',0),color=GREEN)
        ang=math.degrees(math.atan2(x,-z))
        clip=h.attach('15712',to=gum.open[0],by=('hole',0),orient=spin(UP,ang),color=DARK)
        h.attach('53451',to=clip.clip[0],by=('bar',0),orient=spin(UP,ang),color=IVORY)
    inner=[(-10,70),(30,70),(50,50),(70,10),(70,-30),(50,-50),(10,-70),(-30,-70),(-50,-50),(-70,-10),(-70,30),(-50,50)]
    for i,(x,z) in enumerate(inner):
        r=stud(x,z)
        for k in range(3):
            riser=h.attach('85861',to=r,by=('tube',0),color=DARK)
            r=riser.open[0]
        ang=math.degrees(math.atan2(x,-z))+(5 if i%2 else -5)
        clip=h.attach('15712',to=riser.open[0],by=('hole',0),orient=spin(UP,ang),color=DARK)
        h.attach('53451',to=clip.clip[0],by=('bar',0),orient=spin(UP,ang),color=IVORY)
    third=[(-10,50),(10,50),(50,10),(50,-10),(10,-50),(-10,-50),(-50,-10),(-50,10)]
    for x,z in third:
        ang=0 if z==50 else 270 if x==50 else 180 if z==-50 else 90
        r=h.attach('85861',to=stud(x,z),by=('tube',0),color='black')
        tooth=h.attach('49668',to=r.open[0],by=('hole',0),orient=spin(UP,ang),color=IVORY)
        h.attach('3070b',to=tooth.stud[0],by=('hole',0),orient=spin(UP,ang),color='black')
    occupied=set(outer+inner+third)
    for p in boards:
        for c in p.stud:
            x,_,z=c.at
            if (x,z) not in occupied and x*x+z*z<110*110:
                h.attach('3070b',to=c,by=('hole',0),color='black')
    return h,ties[0].hole[0]

def build():
    m=Assembly('Bog Maw')
    base=m.add('41539',color=DARK)
    # Broad roots and a hidden, central root core carry the heavy maw.
    layers=[]
    for level in range(5):
        row=[]
        for z in (-20,20):
            row.append(m.add('3001',pose=move(0,-24*(level+1),z),color=GREEN))
        layers.append(row)
    cap=m.add('3032',pose=move(0,-128,0),color=DARK)
    mount=m.attach('30414',to=cap.stud.near((-30,-128,-30)),by=('hole',0),orient=ID,color=GREEN)
    head,anchor=make_head()
    face=m.attach(head,to=mount.open[0],by=anchor,orient=spin((1,0,0),90))
    # Eyestalks rise separately above the upper lip.
    for x,height in [(-30,7),(30,6)]:
        root=m.attach('3005',to=mount.stud.near((x,-128,-30)),by=('hole',0),color=GREEN)
        for i in range(height):
            root=m.attach('3062b',to=root.stud[0] if root.stud else root.open[0],by=('tube',0),color=GREEN)
        eyeholder=m.attach('87087',to=root.open[0],by=('hole',0),color=GREEN)
        eye=m.attach('4740',to=eyeholder.open[0],by=('tube',0),color=LIME)
        white=m.attach('4740',to=eye.open[0],by=('tube',0),color='white')
        m.attach('98138',to=white.open[0],by=('tube',0),color='black')
    # Thick fronds spread out and curl at their tips.
    for x,z,a in [(-50,-70,215),(50,-70,-35),(-70,10,180),(70,10,0)]:
        root=m.attach('3005',to=base.stud.near((x,0,z)),by=('hole',0),color=DARK)
        leaf=m.attach('6148',to=root.stud[0],by=('tube',0),orient=spin(UP,a),color=GREEN)
        m.attach('85861',to=leaf.open[1],by=('tube',0),color=LIME)
    # Two muscular root tentacles curl upward beneath the leaf canopy.
    rootbed=m.attach('3032',to=base.stud.near((-50,0,70)),by=('hole',0),orient=ID,color=DARK)
    for side in (-1,1):
        pad=m.attach('3023b',to=rootbed.stud.near((side*50,-8,130)),by=('hole',0),color=GREEN)
        joint=m.attach('22890',to=pad.stud[0],by=('hole',0),orient=spin(UP,0 if side==1 else 180),color=DARK)
        curlpose=spin(UP,90*side) @ spin((1,0,0),90)
        socket=m.attach('14418',to=joint.ball[0],by=('ball',0),orient=curlpose,color=GREEN)
        neck=m.attach('67361',to=socket.open[0],by=('hole',1),orient=curlpose,color=GREEN)
        m.attach('6148',to=neck.hole[0],by=('open',0),align=((1,0,0),(0,0,1)),color=GREEN)
    # Slender curls behind the eye stalks, carried on the rear shoulder.
    rear=m.attach('3010',to=cap.stud.near((-30,-128,30)),by=('hole',0),color=GREEN)
    # Convex rear shell closes the head and conceals the central support.
    domepost=m.attach('3005',to=rear.stud[1],by=('hole',0),color=GREEN)
    domeholder=m.attach('87087',to=domepost.stud[0],by=('hole',0),orient=spin(UP,180),color=GREEN)
    backstud=domeholder.open[0]
    for k in range(3):
        spacer=m.attach('6141',to=backstud,by=('tube',0),color=GREEN)
        backstud=spacer.stud[0]
    dome=m.attach('50990b',to=backstud,by=('tube',0),orient=spin((1,0,0),-90),color=GREEN)
    m.attach('14769',to=dome.stud[0],by=('hole',0),orient=spin((1,0,0),-90),color=DARK)
    for i,a in [(0,90),(3,-90)]:
        stalk=m.attach('3062b',to=rear.stud[i],by=('tube',0),color=DARK)
        for k in range(4):
            stalk=m.attach('3062b',to=stalk.open[0],by=('tube',0),color=DARK)
        m.attach('1997',to=stalk.open[0],by=('post',0),orient=spin(UP,a),color=GREEN)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(str(output / 'model.mpd'))
    view(model,str(output / 'preview.png'),az=5,el=12)
