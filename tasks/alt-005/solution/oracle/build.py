"""The Court's Last Laugh — a balancing, brick-built jester."""
from pathlib import Path

from brickagent import Assembly, ID, UP, spin, check, view

X = (1, 0, 0)
Z = (0, 0, 1)
FRONT = spin(X, 90)


def arm(name, purple=False):
    unit=Assembly(name)
    plate=unit.add('3710', color='blue')
    if purple:
        for i in range(3):
            unit.attach('3005',to=plate.stud[i],by=('hole',0),color='medium lavender')
    else:
        unit.attach('3004',to=plate.stud[0],by=('hole',0),color='dark blue')
        unit.attach('3005',to=plate.stud[2],by=('hole',0),color='medium lavender')
    unit.attach('3003',to=plate.stud[3],by=('hole',0),color='yellow')
    return unit,plate.hole[0]


def raised_leg():
    unit=Assembly('Kicked blue leg and curled slipper')
    root=unit.add('92582',color='black')
    spacer=unit.attach('3004',to=root.hole[0],by=('stud',0),orient=spin(UP,90),color='dark blue')
    calf=unit.attach('3003',to=spacer.hole[0],by=('stud',0),orient=ID,color='blue')
    sole=unit.attach('3020',to=calf.hole[2],by=('stud',0),orient=ID,color='medium azure')
    brace=unit.attach('3023b',to=sole.stud[2],by=('hole',0),orient=spin(UP,90),color='dark azure')
    contacts=[]
    for i in [6,7]:
        toe=unit.attach('50950',to=sole.stud[i],by=('hole',1),orient=spin(UP,90),color='medium azure')
        contacts.append((toe.hole[0],brace.stud[i-6]))
    return unit,root.hinge[0],contacts


def hat_point(name,purple):
    unit=Assembly(name)
    root=unit.add('92582' if purple else '60471',pose=ID if purple else spin(UP,-90),color='black')
    spacer=unit.attach('3004',to=root.stud[0],by=('hole',0 if purple else 1),orient=spin(UP,90),color='dark blue')
    plate=unit.attach('3022',to=spacer.stud[0],by=('hole',0),orient=ID,color='tan')
    contacts=[]
    if purple:
        a=unit.attach('60481a',to=plate.stud[2],by=('hole',0),orient=spin(UP,90),color='dark purple')
        b=unit.attach('60481a',to=plate.stud[3],by=('hole',0),orient=spin(UP,90),color='dark purple')
        cap=unit.attach('3023b',to=a.stud[0],by=('hole',0),orient=spin(UP,90),color='dark azure')
        contacts.append((cap.hole[1],b.stud[0]))
        unit.attach('98262',to=cap.stud[0],by=('tube',0),orient=ID,color='yellow')
    else:
        point=unit.attach('3942c',to=plate.stud[0],by=('hole',0),orient=ID,color='blue')
        unit.attach('98262',to=point.open[0],by=('tube',0),orient=ID,color='yellow')
    return unit,root.hinge[0],contacts


def build():
    m=Assembly("The Court's Last Laugh")
    # The shallow stage anchors the character through a single curled shoe.
    base=m.add('3029',color='dark bluish gray')
    stage=[]
    for i in (0,16,32):
        stage.append(m.attach('3031',to=base.stud[i],by=('hole',0),orient=ID,color='blue'))
    for wing in [stage[0],stage[2]]:
        for idx in [0,2]:
            m.attach('87079',to=wing.stud[idx],by=('hole',0),orient=ID,color='light bluish gray')
    floor=stage[1]
    shoe_support=m.attach('3020',to=floor.stud[0],by=('hole',0),orient=ID,color='medium azure')
    shoe=m.attach('3020',to=shoe_support.stud[0],by=('hole',2),orient=ID,color='medium azure')
    brace=m.attach('3023b',to=shoe.stud[4],by=('hole',0),orient=spin(UP,90),color='dark azure')
    support_contacts=[]
    for i in [0,1]:
        toe=m.attach('50950',to=shoe.stud[i],by=('hole',1),orient=spin(UP,-90),color='medium azure')
        support_contacts.append((toe.hole[0],brace.stud[i]))
    leg=m.attach('3941',to=shoe.stud[6],by=('hole',0),orient=ID,color='dark purple')
    for _ in range(3):
        leg=m.attach('3941',to=leg.stud[0],by=('hole',0),orient=ID,color='dark purple')
    hips=m.attach('3001',to=leg.stud[0],by=('hole',0),orient=ID,color='blue')
    # Locking hinge allows the other shoe to remain clearly off the stage.
    extension=m.attach('3023b',to=hips.hole[6],by=('stud',0),orient=ID,color='dark azure')
    kick_mount=m.attach('60471',to=extension.hole[1],by=('stud',0),orient=spin(UP,90),color='black')
    kick, joint, kick_contacts=raised_leg()
    kicked=m.attach(kick,to=kick_mount.hinge[0],by=joint,orient=spin(Z,-67.5))
    support_contacts.extend((kicked.connector(a),kicked.connector(b)) for a,b in kick_contacts)
    # Split-colour tunic, with a contrasting woven belt.
    belt=m.attach('3710',to=hips.stud[0],by=('hole',0),orient=ID,color='magenta')
    belt_back=m.attach('3710',to=hips.stud[1],by=('hole',0),orient=ID,color='blue')
    left=m.attach('3003',to=belt.stud[0],by=('hole',0),orient=ID,color='dark purple')
    right=m.attach('3003',to=belt.stud[2],by=('hole',0),orient=ID,color='blue')
    for _ in range(2):
        left=m.attach('3003',to=left.stud[0],by=('hole',0),orient=ID,color='dark purple')
        right=m.attach('3003',to=right.stud[0],by=('hole',0),orient=ID,color='blue')
    shoulder=m.attach('30414',to=left.stud[0],by=('hole',0),orient=ID,color='blue')
    rear_left=m.attach('3004',to=left.stud[1],by=('hole',0),orient=ID,color='dark blue')
    rear_right=m.attach('3004',to=right.stud[1],by=('hole',0),orient=ID,color='dark blue')
    for idx,purple,angle in [(0,True,200),(3,False,-30)]:
        limb,grip=arm('Lavender balancing sleeve' if purple else 'Blue balancing sleeve',purple)
        m.attach(limb,to=shoulder.open[idx],by=grip,orient=spin(Z,angle)@FRONT)
    # White ruff flares out over the shoulders.
    collar_left=m.attach('6215',to=shoulder.stud[1],by=('hole',1),orient=spin(UP,180),color='white')
    collar_right=m.attach('6215',to=shoulder.stud[2],by=('hole',0),orient=ID,color='white')
    head_floor_left=m.attach('3020',to=collar_left.stud[3],by=('hole',1),orient=spin(UP,90),color='tan')
    head_floor_right=m.attach('3020',to=collar_right.stud[0],by=('hole',1),orient=spin(UP,90),color='tan')
    chin=m.attach('3001',to=head_floor_left.stud[1],by=('hole',0),orient=ID,color='yellow')
    rear_chin=m.attach('3001',to=head_floor_left.stud[5],by=('hole',0),orient=ID,color='yellow')
    support_contacts.extend([(chin.hole[4],head_floor_right.stud[1]),
                             (rear_chin.hole[4],head_floor_right.stud[5])])
    # A hollow head leaves clearance for the rear studs of the face holders.
    mouth=[]
    for idx in [2,4]:
        mouth.append(m.attach('47905',to=chin.stud[idx],by=('hole',0),orient=ID,color='black'))
    cheeks=[]
    for idx in [0,6]:
        cheeks.append(m.attach('4070',to=chin.stud[idx],by=('hole',1),orient=ID,color='green'))
    backs=[]
    for idx in [0,4]:
        backs.append(m.attach('3004',to=rear_chin.stud[idx],by=('hole',0),orient=ID,color='bright light yellow'))
    tooth_band=m.attach('3069b',to=mouth[0].open[0],by=('hole',0),orient=FRONT,color='white')
    support_contacts.append((tooth_band.hole[2],mouth[1].open[0]))
    for cheek in cheeks:
        lip=m.attach('6141',to=cheek.open[0],by=('tube',0),orient=FRONT,color='dark purple')
        m.attach('3069b',to=lip.stud[0],by=('hole',2),orient=spin(Z,90)@FRONT,color='white')
    for idx in [1,7]:
        m.attach('3005',to=chin.stud[idx],by=('hole',0),orient=ID,color='yellow')
    # The raised corners turn the white tooth band into a broad grin.
    paint=[]
    for i,cheek in enumerate(cheeks):
        paint.append(m.attach('3004',to=cheek.stud[0],by=('hole',i),orient=ID,color='bright light yellow'))
    rear_paint=[]
    for back in backs:
        rear_paint.append(m.attach('3004',to=back.stud[0],by=('hole',0),orient=ID,color='bright light yellow'))
    eyes=[]
    for target in [paint[0].stud[0],paint[1].stud[1]]:
        eyes.append(m.attach('47905',to=target,by=('hole',0),orient=ID,color='black'))
    nose=m.attach('47905',to=paint[0].stud[1],by=('hole',0),orient=ID,color='red')
    m.attach('6141',to=nose.open[0],by=('tube',0),orient=FRONT,color='red')
    m.attach('3005',to=paint[1].stud[0],by=('hole',0),orient=ID,color='yellow')
    rear_eyes=[]
    for back in rear_paint:
        rear_eyes.append(m.attach('3004',to=back.stud[0],by=('hole',0),orient=ID,color='bright light yellow'))
    for e,stem in zip(eyes,['98138p07','98138p0c']):
        m.attach(stem,to=e.open[0],by=('tube',0),orient=FRONT,color='white')
    forehead=m.attach('3032',to=eyes[0].stud[0],by=('hole',4),orient=ID,color='yellow')
    support_contacts.extend([(forehead.hole[6],rear_eyes[0].stud[0]),
                             (forehead.hole[16],eyes[1].stud[0])])
    brim=m.attach('3020',to=forehead.stud[4],by=('hole',0),orient=ID,color='medium azure')
    band=m.attach('30387',to=brim.stud[0],by=('hole',0),orient=ID,color='yellow')
    crown=m.attach('3001',to=band.stud[0],by=('hole',0),orient=ID,color='dark purple')
    m.attach('3039',to=crown.stud[1],by=('hole',0),orient=spin(UP,-90),color='magenta')
    m.attach('3039',to=crown.stud[6],by=('hole',0),orient=spin(UP,90),color='blue')
    rear_brim=m.attach('3710',to=forehead.stud[6],by=('hole',0),orient=ID,color='blue')
    m.attach('3710',to=forehead.stud[7],by=('hole',0),orient=ID,color='tan')
    rear_band=m.attach('3001',to=rear_brim.stud[0],by=('hole',0),orient=ID,color='dark purple')
    rear_crown=m.attach('3001',to=rear_band.stud[0],by=('hole',0),orient=ID,color='dark purple')
    m.attach('3039',to=rear_crown.stud[1],by=('hole',0),orient=spin(UP,-90),color='magenta')
    m.attach('3039',to=rear_crown.stud[6],by=('hole',0),orient=spin(UP,90),color='blue')
    for purple,j,angle in [(True,1,0),(False,0,45)]:
        point,hinge,point_contacts=hat_point('Purple cap point' if purple else 'Blue cap point',purple)
        orient=spin(Z,angle)
        placed_point=m.attach(point,to=band.hinge[j],by=hinge,orient=orient)
        support_contacts.extend((placed_point.connector(a),placed_point.connector(b))
                                for a,b in point_contacts)
    m.support_contacts=support_contacts
    return m

if __name__=='__main__':
    model=build()
    check(model,contacts=model.support_contacts)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=18)
