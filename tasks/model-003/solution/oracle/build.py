"""A compact brick-built blue knight with silver armor and purple bat wings."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1, 0, 0), 90)
BACK = spin((1, 0, 0), -90)


def build():
    m = Assembly('Azure Bat Knight')
    feet = []
    for x in (-40, 40):
        sole = m.add('3020', pose=move(x, 0, -20) @ spin(UP, 90), color='dark purple')
        heel = m.attach('3003', to=sole.stud.near((x-10, 0, -10)), by=('hole',0), orient=ID, color='dark blue')
        m.attach('15068', to=sole.stud.near((x-10, 0, -50)), by=('hole',2), orient=ID, color='blue')
        ankle = m.attach('3022', to=heel.stud[0], by=('hole',0), orient=ID, color='blue')
        feet.append(ankle)
    bridge = m.attach('3795', to=feet[0].stud.near((-50,-32,0)), by=('hole',0), orient=ID, color='blue')
    core = m.attach('3001', to=bridge.stud.near((-30,-40,0)), by=('hole',0), orient=ID, color='blue')
    for x in (-50,50):
        for z in (-10,10):
            m.attach('25269',to=bridge.stud.near((x,-40,z)),by=('hole',0),orient=ID,color='blue')
    # A plate course also carries the two shoulder balls.
    shoulders=[]
    for side in (-1,1):
        rot=ID if side==1 else spin(UP,180)
        shoulders.append(m.attach('22890', to=core.stud.near((side*30,-64,-10)), by=('hole',1), orient=rot, color='blue'))
    infill=m.attach('3710',to=core.stud.near((-30,-64,10)),by=('hole',0),orient=ID,color='blue')
    holders=[]
    for z in (-10,10):
        for x in (-20,20):
            rot=ID if z<0 else spin(UP,180)
            if z<0:
                anchor=shoulders[0 if x<0 else 1].open.near((x-10,-72,z))
            else:
                anchor=infill.stud.near((x+10,-72,z))
            p=m.attach('11211',to=anchor,by=('hole',0),orient=rot,color='blue')
            holders.append(p)
    roof=m.attach('3001',to=holders[0].stud[0],by=('hole',0),orient=ID,color='blue')
    crown=m.attach('3022',to=roof.stud.near((-10,-120,-10)),by=('hole',0),orient=ID,color='blue')
    crown=m.attach('3022',to=crown.stud[0],by=('hole',0),orient=ID,color='blue')
    m.attach('15068',to=crown.stud[0],by=('hole',2),orient=ID,color='blue')
    # Blue shell, front and rear, centered on the same vertical axis.
    fp=m.attach('3022',to=holders[0].open[1],by=('hole',0),orient=FRONT,color='blue')
    bp=m.attach('3022',to=holders[2].open[0],by=('hole',1),orient=BACK,color='blue')
    front=m.attach('44375b',to=fp.stud[0],by=('hole',0),orient=FRONT,color='blue')
    back=m.attach('44375b',to=bp.stud[0],by=('hole',0),orient=BACK,color='blue')
    mask=m.attach('60474',to=front.stud[0],by=('hole',3),orient=FRONT,color='flat silver')
    # The eye color is the eight-LDU edge of a plate, recessed under a silver brow.
    for x in (-20,20):
        inner=-10 if x<0 else 10
        support=m.attach('3023',to=mask.stud.near((inner,-126,-44)),by=('hole',1 if x<0 else 0),orient=FRONT,color='flat silver')
        brow=m.attach('99780',to=support.stud[0],by=('hole',0),orient=FRONT,color='flat silver')
        m.attach('11477',to=brow.stud[1 if x<0 else 0],by=('hole',1),orient=FRONT@spin(UP,90 if x<0 else 270),color='flat silver')
        outer=0 if x<0 else 1
        m.attach('3024',to=brow.open[1-outer],by=('hole',0),orient=FRONT@FRONT,color='flat silver')
        eye=m.attach('3024',to=brow.open[outer],by=('hole',0),orient=FRONT@FRONT,color='yellow')
        cheek=m.attach('11211',to=eye.stud[0],by=('hole',1 if x<0 else 0),orient=FRONT@FRONT@spin(UP,180),color='flat silver')
        m.attach('11477',to=cheek.open[0 if x<0 else 1],by=('hole',1),orient=FRONT@spin(UP,90 if x<0 else 270),color='flat silver')
    m.attach('3068b',to=mask.stud.near((-10,-66,-44)),by=('hole',0),orient=FRONT,color='flat silver')
    for x,angle in [(-30,180),(30,270)]:
        m.attach('25269',to=mask.stud.near((x,-86,-44)),by=('hole',0),orient=FRONT@spin(UP,angle),color='flat silver')
    # Wings attach to a broad harness on the rear dish.
    harness=m.attach('3020',to=back.stud[0],by=('hole',2),orient=BACK,color='dark purple')
    for side in (-1,1):
        clip=m.attach('15712',to=harness.stud.near((side*30,-106,44)),by=('hole',0),orient=BACK,color='dark purple')
        orient=FRONT if side==1 else spin(UP,180)@FRONT
        m.attach('6133',to=clip.clip[0],by=('bar',0),orient=orient,color='dark purple')
    m.attach('2431',to=harness.stud[1],by=('hole',0),orient=BACK,color='dark purple')
    m.attach('3069b',to=harness.stud[2],by=('hole',0),orient=BACK,color='dark purple')
    # Short articulated arms and silver gauntlets.
    for side, shoulder in zip((-1,1), shoulders):
        armrot=spin(UP,180) if side==1 else ID
        arm=m.attach('14418',to=shoulder.ball[0],by=('ball',0),orient=armrot,color='blue')
        glove=m.attach('3022',to=arm.open[0],by=('hole',0),orient=ID,color='flat silver')
        if side==-1:
            m.attach('15068',to=glove.stud[0],by=('hole',2),orient=ID,color='flat silver')
        else:
            m.attach('3069b',to=glove.stud[0],by=('hole',0),orient=spin(UP,90),color='flat silver')
        if side==1:
            grip=m.attach('60897',to=glove.stud[2],by=('hole',0),orient=ID,color='flat silver')
            m.attach('11439',to=grip.clip[0],by=('bar',0),orient=spin(UP,90),color='pearl gold')
    return m

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=15, el=15)
    view(model, output / 'back.png', az=210, el=20)
