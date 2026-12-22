"""Raptor at the clutch — a brick-built woodland vignette."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

Y90 = spin(UP, 90)
Y180 = spin(UP, 180)
Y270 = spin(UP, 270)

def build():
    m = Assembly('Raptor at the clutch')
    def put(stem, color, x, y, z, rot=ID):
        return m.add(stem, color=color, pose=move(x,y,z) @ rot)
    put('91405','bright green',0,0,0)
    # Broad toes, narrow ankles and swept-back haunches.
    for z in (-60,0):
        put('3021','green',-70,-8,z)
        put('85984','black',-60,-8,z-10)
        put('3040b','black',-70,-32,z+10,Y90)
        put('3004','dark green',-90,-32,z,Y90)
        put('3004','dark green',-90,-56,z,Y90)
        legz=z-10
        put('60481a','dark green',-70,-104,legz,Y270)
        put('60481a','dark green',-50,-104,legz,Y90)
    put('3001','lime',-60,-128,-40,Y90)
    for z in (-60,-20):
        put('3001','dark green',-60,-152,z)
        put('3039','green',-70,-176,z,Y270)
    # Long tapering counterbalance tail.
    put('3001','dark green',-100,-104,-40)
    put('3002','lime',-130,-128,-40)
    put('3004','dark green',-160,-152,-50)
    put('3039','lime',-110,-152,-40,Y270)
    put('4287c','green',-170,-176,-50,Y270)
    put('4287c','green',-230,-176,-50,Y270)
    put('2431','green',-220,-184,-50)
    # Chest overhang carries a pair of joints: a curved neck and lowered snout.
    put('3660b','lime',-50,-104,-40,Y90)
    put('3660b','lime',-30,-128,-40,Y90)
    put('3023b','tan',-10,-136,-40,Y90)
    root = put('92582','black',0,-144,-40)
    neck = Assembly('Bent neck')
    hp = neck.add('60471',color='black',pose=Y90)
    n = neck.attach('3004',to=hp.stud[0],by=('hole',0),orient=Y90,color='dark green')
    n2 = neck.attach('3004',to=n.stud[0],by=('hole',0),orient=Y90,color='dark green')
    upper=neck.attach('92582',to=n2.stud[0],by=('hole',0),orient=ID,color='black')
    head=Assembly('Watchful raptor head')
    hh=head.add('60471',color='black',pose=Y270)
    jaw=head.attach('3020',to=hh.stud[0],by=('hole',1),orient=ID,color='tan')
    crown=head.attach('3001',to=jaw.stud[0],by=('hole',0),orient=ID,color='dark green')
    eyes=[]
    for side,rot in ((-1,ID),(1,Y180)):
        eyeholder=head.attach('4070',to=crown.stud[0 if side==-1 else 1],by=('hole',1),orient=rot,color='green')
        head.attach('98138p07',to=eyeholder.open[0],by=('tube',0),color='white')
        eyes.append(eyeholder)
    head.attach('85984',to=eyes[0].stud[0],by=('hole',0),orient=Y90,color='green')
    head.attach('3004',to=crown.stud[2],by=('hole',0),orient=Y90,color='dark green')
    for i in (4,5):
        head.attach('3040b',to=crown.stud[i],by=('hole',1),orient=Y90,color='green')
    neck.attach(head,to=upper.hinge[0],by=hh.hinge[0],orient=spin((0,0,1),-67.5))
    m.attach(neck,to=root.hinge[0],by=hp.hinge[0],orient=spin((0,0,1),112.5))
    # Slim forearms end in small hooked hands.
    for z,rot in ((-70,ID),(-10,Y180)):
        shoulder=put('4070','green',-30,-176,z,rot)
        ar=spin((0,0,1),90) @ spin((1,0,0),90 if z< -40 else -90)
        joint=m.attach('6141',to=shoulder.open[0],by=('tube',0),color='dark bluish gray')
        arm=m.attach('3023b',to=joint.stud[0],by=('hole',0),color='tan',orient=ar)
        m.attach('85984',to=arm.stud[1],by=('hole',0),color='green',orient=ar @ Y90)
    # A shallow woven nest, with a gap in the rim toward the animal.
    for z in (-60,0): put('3795','reddish brown',80,-8,z)
    for z in (-90,30):
        for x in (40,80,120): put('30136','dark orange',x,-24,z)
    for x,rot in ((10,Y90),(150,Y270)):
        put('15207','reddish brown',x,-24,-40,rot)
    for x in (10,150): put('30136','dark orange',x,-24,20,Y90)
    # Three white eggs: two small domes and a larger rounded shell.
    for x,z in ((50,-50),(110,-50)):
        lower=put('3660b','white',x+10,-32,z)
        m.attach('30367c',to=lower.stud[0],by=('hole',1),color='white',orient=ID)
    # Opposed curved shells and a filled crown give the third egg an oval profile.
    put('3023b','orange',90,-16,0,Y90)
    put('3023b','orange',90,-24,0,Y90)
    core=put('47905','black',90,-48,-10,Y90)
    rightrot=spin((1,0,0),180) @ spin((0,0,1),90)
    leftrot=spin((0,0,1),-90)
    left=m.attach('6215',to=core.open[1],by=('tube',0),color='white',orient=leftrot)
    right=m.attach('6215',to=core.open[0],by=('tube',0),color='white',orient=rightrot)
    for i in (0,1):
        m.attach('3069b',to=left.stud[i],by=('hole',0),color='white',orient=leftrot)
    top=m.attach('3004',to=core.stud[0],by=('hole',1),color='white',orient=Y90)
    m.attach('3069b',to=top.stud[1],by=('hole',0),color='white',orient=Y90)
    # Shell panels conceal the internal core below the curved shoulders.
    for z,levels in ((-30,(-24,-48)),(10,(-48,-72))):
        for y in levels: put('3005','white',90,y,z)
    # Two staggered fronds make a low fern between the clutch and boulder.
    f=put('4727','bright green',-30,-24,-110)
    m.attach('4727',to=f.open[0],by=('tube',0),yaw=45,color='bright green')
    put('4727','bright green',-30,-24,-150)
    # Four chamfered corners and staggered rounded caps form one substantial rock.
    corners=((-130,-90,ID),(-130,-150,Y90),(-70,-150,Y180),(-70,-90,Y270))
    for x,z,r in corners: put('3676','dark bluish gray',x,-24,z,r)
    for z in (-140,-100): put('3001','light bluish gray',-100,-48,z)
    for x,z,r in corners: put('85080','light bluish gray',x,-72,z,r)
    put('11212','dark bluish gray',-90,-80,-130)
    put('14769','dark bluish gray',-100,-88,-140)
    put('14769','dark bluish gray',-80,-88,-100)
    put('2431','light bluish gray',-100,-80,-90)
    # Patches of exposed earth and small pebbles break up the woodland floor.
    for x,z in ((-120,40),(-80,80),(-20,100)):
        put('3068b','dark tan',x,-8,z)
    for x,z in ((-130,110),(-50,130),(-10,70)):
        put('6141','reddish brown',x,-8,z)
    return m

if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=30)
    view(model, output / 'back.png', az=210, el=30)
