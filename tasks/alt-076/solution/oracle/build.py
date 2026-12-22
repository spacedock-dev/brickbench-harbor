"""Penguin Slide — an icy chute, two penguins, and a fish supper."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, connectors
X=(1,0,0)
TURN=spin(UP,90)


def seat(a, stem, tint, xyz, support, orient=ID):
    """Attach at an explicitly planned stud-grid pose, without origin guesses."""
    desired=move(*xyz) @ orient
    supports=support if isinstance(support,(list,tuple)) else [support]
    for source in connectors(stem,'hole'):
        point=desired(source.at)
        for p in supports:
            for target in (*p.stud,*p.open):
                if max(abs(v-w) for v,w in zip(point,target.at))<1e-7:
                    return a.attach(stem,to=target,by=source,orient=orient,color=tint)
    raise ValueError(f'No exact support for {stem} at {xyz}')


def adult():
    a=Assembly('Summit penguin')
    feet=a.add('3710',color='orange',pose=move(0,0,-20))
    lower=seat(a,'3002','black',(0,-24,0),feet,TURN)
    body=seat(a,'3002','black',(0,-48,0),lower,TURN)
    bib=seat(a,'44728','white',(0,-56,-20),body)
    a.attach('3069b',to=bib.open[2],by=('hole',0),color='white')
    a.attach('3023b',to=bib.open[0],by=('hole',0),color='orange')
    heads=[]
    for i in (0,1):
        h=a.attach('47905',to=bib.stud[i],by=('hole',0),orient=ID,color='black')
        a.attach('98138p07',to=h.open[0],by=('tube',0),color='white')
        heads.append(h)
    for x in (-10,10):
        seat(a,'3040b','black',(x,-104,-20),heads)
    for x in (-10,10):
        h=seat(a,'47905','black',(x,-72,20),body)
        a.attach('3040b',to=h.open[1],by=('hole',1),orient=spin(X,-90) @ spin(UP,-90 if x<0 else 90),color='black')
    return a,feet.hole[1]


def chick():
    a=Assembly('Belly sliding chick')
    belly=a.add('3660b',color='white')
    body=seat(a,'3002','black',(0,-24,0),belly,TURN)
    face=seat(a,'44728','white',(0,-32,-20),body)
    for i in (0,1): a.attach('98138p07',to=face.open[i],by=('tube',0),color='white')
    a.attach('3023b',to=face.open[2],by=('hole',0),color='orange')
    seat(a,'3069b','white',(0,-40,-20),face)
    for x in (-20,20):
        seat(a,'85984','black',(x,-24,20),body)
    return a,belly.hole[0]


def fish():
    a=Assembly('Fish on the bank')
    bed=a.add('3710',color='tan',pose=TURN)
    # The raised curved shell bridges the two end plates.
    nose=seat(a,'3023b','tan',(0,-8,-40),bed,TURN)
    head=seat(a,'47905','red',(0,-32,-50),nose,TURN)
    for i in (0,1): a.attach('98138p0c',to=head.open[i],by=('tube',0),color='white')
    tail=seat(a,'3023b','tan',(0,-8,40),bed,TURN)
    for z in (-10,10):
        low=a.attach('6141',to=bed.stud.near((0,0,z)),by=('tube',0),orient=ID,color='red')
        a.attach('6141',to=low.stud[0],by=('tube',0),orient=ID,color='red' if z<0 else 'reddish brown')
    seat(a,'93273','yellow',(0,-8,0),[nose,tail])
    spacer=a.attach('6141',to=tail.stud.near((0,-8,50)),by=('tube',0),orient=ID,color='dark bluish gray')
    a.attach('3069b',to=spacer.stud[0],by=('hole',1),orient=ID,color='white')
    return a,bed.hole[0]


def chute():
    a=Assembly('Inclined ice chute')
    joint=a.add('60471',color='black',pose=spin(UP,180))
    spacer=seat(a,'2926','black',(0,-8,0),joint)
    slabs=[]
    for x in (-20,20):
        slabs.append(seat(a,'3034','light bluish gray',(x,-16,70),spacer,TURN))
    for z in (10,130):
        seat(a,'87079','light bluish gray',(0,-24,z),slabs)
    # Smooth blue shoulders follow the full incline.
    for x in (-30,30):
        shim=seat(a,'3023b','dark azure',(x,-24,70),slabs,TURN)
        rail=seat(a,'3460','medium azure',(x,-32,70),shim,TURN)
        for z in (30,110):
            seat(a,'93273','medium azure',(x,-32,z),rail)
    return a,joint.hinge[0],slabs


def build():
    s=Assembly('Penguin Slide')
    base=s.add('3029',pose=TURN,color='dark bluish gray')
    water=s.add('3031',pose=move(0,0,160),color='blue')
    left=s.add('3031',pose=move(-80,0,120),color='blue')
    right=s.add('3031',pose=move(80,0,120),color='blue')
    for x in (-10,10):
        seat(s,'3023b','dark azure',(x,-8,120),[base,water],TURN)
    shore={}
    for x in (-60,60):
        shore[x]=seat(s,'3020','medium azure',(x,-8,100),[base,left,right])
    # Three-brick core with an ice cliff in front.
    tower=base
    for n in range(3):
        tower=seat(s,'3001','light bluish gray',(0,-24*(n+1),-80),tower)
    cliffs=[]
    for x in (-30,-10,10,30):
        cliffs.append(seat(s,'60481a','white',(x,-48,-30),base,spin(UP,180)))
    # Snow fills the interval between the cliff and the summit core.
    for x in (-20,20):
        snow=seat(s,'3004','white',(x,-24,-50),base)
        seat(s,'3004','white',(x,-48,-50),snow)
        rear=seat(s,'2877','white',(x,-24,-110),base)
        rear=seat(s,'2877','white',(x,-48,-110),rear)
        for dx in (-10,10):
            seat(s,'3005','white',(x+dx,-72,-110),rear)
    summit=seat(s,'6215','white',(-20,-96,-80),tower,TURN)
    # Curved ends of the summit shelf soften the transition into the chute.
    summit2=seat(s,'6215','white',(20,-96,-80),tower,TURN)
    hinge=seat(s,'92582','black',(0,-56,-20),cliffs,TURN)
    ramp,mate,slabs=chute()
    angle=spin(X,-22.5)
    placed=s.attach(ramp,to=hinge.hinge[0],by=mate,orient=angle,color='white')
    penguin,foot=adult()
    s.attach(penguin,to=summit2.stud.near((10,-96,-70)),by=foot,orient=spin(UP,180),color='black')
    baby,mount=chick()
    # The chick is fastened through its white belly to the middle of the incline.
    s.attach(baby,to=placed.connector(slabs[1].stud[9]),by=mount,orient=angle @ spin(UP,180),color='black')
    bank=[]
    bankbase=seat(s,'3020','medium azure',(-80,-8,140),left)
    for z in (100,140):
        bank.append(seat(s,'6215','white',(-80,-32,z),[shore[-60],bankbase]))
    f,fin=fish()
    s.attach(f,to=bank[0].stud.near((-90,-24,90)),by=fin,orient=ID,color='tan')
    # Contrasting triangular pectoral fins complete the resting fish silhouette.
    side=seat(s,'3005','light bluish gray',(-110,-32,130),bankbase)
    seat(s,'54200','red',(-110,-32,130),side,spin(UP,-90))
    seat(s,'54200','red',(-70,-32,130),bank[1],spin(UP,90))
    # Rounded ice meets the blue pool at the foot of the chute.
    for x in (-30,-10,10,30):
        seat(s,'50950','medium azure',(x,-24,150),water,spin(UP,180))
    # Snow-covered floes break up the opposite edge of the pool.
    seat(s,'30367c','white',(80,-32,100),shore[60])
    seat(s,'30367c','white',(80,-24,140),right)
    return s

if __name__=='__main__':
    model=build()
    check(model)
    output_dir=Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model,output_dir / 'preview.png',az=215,el=30)
