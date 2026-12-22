from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

X=(1,0,0)

def bird():
    """Build the curved reservoir, glass neck, head, and upright top hat."""
    b=Assembly('Dipping bird')
    deck=b.add('3031',pose=move(0,8,10),color='blue')
    bearings=[]
    for x in [-10,10]:
        bearings.append(b.add('3710',pose=move(x,16,-10)@spin(UP,90),color='blue'))
    pivot=b.attach('60471',to=bearings[0].stud.near((-10,16,-40)),by=('hole',0),orient=ID,color='black')
    # Studs face outward on the two sides of the reservoir.
    for x,ang in [(30,90),(-30,270)]:
        wall=b.add('30414',pose=move(x,16,10)@spin(UP,ang),color='blue')
        if x>0:
            spacer=b.attach('3710',to=wall.open[0],by=('hole',0),orient=spin(UP,ang)@spin(X,90),color='blue')
            for conn in spacer.stud:
                b.attach('93273',to=conn,by=('hole',1),orient=spin(UP,ang)@spin(X,90),color='medium azure')
        else:
            for conn in wall.open:
                b.attach('50950',to=conn,by=('hole',3),orient=spin(UP,ang)@spin(X,90),color='medium azure')
    b.add('3004',pose=move(0,16,40),color='medium azure')
    # cap four corners at the neck end, with slopes directed inward
    for x,z,ang in [(-10,0,270),(10,0,0),(10,20,90),(-10,20,180)]:
        b.add('3045',pose=move(x,-16,z)@spin(UP,ang),color='medium azure')
    # lower taper, two slopes along each edge
    for x,z,ang in [(-20,0,0),(20,0,0),(-20,20,180),(20,20,180)]:
        b.add('3660b',pose=move(x,40,z)@spin(UP,ang),color='medium azure')
    # A compact blue finish at the rear of the reservoir.
    b.add('3003',pose=move(0,64,10),color='blue')
    collar=b.add('3941',pose=move(0,-40,10),color='trans clear')
    neck=b.attach('3941',to=collar.stud[0],by=('hole',0),orient=ID,color='trans clear')
    b.attach('3003',to=neck.stud[0],by=('hole',0),orient=ID,color='red')
    fronts=[]
    b.add('3004',pose=move(0,-112,0),color='red')
    for x in [-10,10]:
        fronts.append(b.add('47905',pose=move(x,-136,0),color='red'))
    eyeholder=b.add('47905',pose=move(-10,-112,20)@spin(UP,90),color='black')
    for side in eyeholder.open:
        b.attach('98138p07',to=side,by=('tube',0),color='white')
    b.add('30165',pose=move(0,-160,10),color='red')
    for p in fronts:
        b.attach('60481a',to=p.open[0],by=('hole',0),orient=spin(X,90),color='red')
    # The hat sits upright over the eyes while the long neck leans into the cup.
    hat_mount=b.attach('3004',to=fronts[0].open[1],by=('hole',0),orient=spin(X,-90),color='red')
    hat_band=b.attach('3004',to=hat_mount.stud[0],by=('hole',0),orient=spin(X,-90)@spin(UP,90),color='black')
    brim=b.attach('87081',to=hat_band.stud[0],by=('hole',3),orient=spin(X,-90),color='black')
    hat_rot=spin(X,-90)@spin(UP,90)
    crown=b.attach('3002',to=brim.stud[7],by=('hole',0),orient=hat_rot,color='black')
    b.attach('3002',to=crown.stud[0],by=('hole',0),orient=hat_rot,color='black')
    return b,pivot.hinge[0]


def build() -> Assembly:
    """Return the complete, connected drinking-bird display."""
    m=Assembly('The thirsty bird')
    m.add('3029',pose=spin(UP,90),color='dark bluish gray')
    # Paired red shoes extend forward together beneath the drinking vessel.
    for x in [-40,40]:
        for z in [-60,20]:
            m.add('3001',pose=move(x,-24,z)@spin(UP,90),color='red')
        m.add('85984',pose=move(x,0,-110),color='red')
    # Two slender pillars and a crosspiece carry the tilt joint.
    for x in [-30,30]:
        m.add('3245c',pose=move(x,-72,20)@spin(UP,90),color='light bluish gray')
    cross=m.add('3010',pose=move(0,-96,10),color='light bluish gray')
    joint=m.attach('92582',to=cross.stud[1],by=('hole',1),orient=spin(UP,90),color='black')
    unit,hinge=bird()
    m.attach(unit,to=joint.hinge[0],by=hinge,orient=spin(X,100))
    # The open cup has transparent faces and a blue water-colored floor.
    cup=Assembly('Water cup')
    cup.add('3031',color='blue')
    for x in [-30,30]:
        cup.add('3010',pose=move(x,-24,0)@spin(UP,90),color='light bluish gray')
        cup.add('3245c',pose=move(x,-72,0)@spin(UP,90),color='light bluish gray')
    for z,ang in [(-30,0),(30,180)]:
        cup.add('87544',pose=move(0,-72,z)@spin(UP,ang),color='trans clear')
    m.add(cup,pose=move(0,-32,-120))
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(str(output / 'model.mpd'))
    view(model,str(output / 'preview.png'),az=65,el=22)
