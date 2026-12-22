"""Visitors from Vega: an octagonal lander with deployed boarding ramp."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view


def alien():
    a = Assembly('Vega visitor')
    # Opposite corners of the waist support a small, visible walking stride.
    left = a.add('3005', pose=move(-10, -24, -10), color='lime')
    a.add('3005', pose=move(10, -24, 10), color='lime')
    waist=a.attach('3003',to=left.stud[0],by=('hole',0),orient=ID,color='green')
    heads=[]
    for x in [-10,10]:
        h=a.attach('4070',to=waist.stud.near((x,-48,-10)),by=('hole',1),orient=ID,color='green')
        a.attach('98138p07',to=h.open[0],by=('tube',0),color='white')
        heads.append(h)
    a.attach('85984',to=heads[0].stud[0],by=('hole',0),orient=ID,color='green')
    for x,hole in [(-10,1),(10,0)]:
        a.attach('85984',to=waist.stud.near((x,-48,10)),by=('hole',hole),orient=ID,color='green')
    return a, left.hole[0]


def build():
    m=Assembly('Visitors from Vega')
    floor=m.add('3029',color='dark bluish gray')
    # Four wings complete the octagonal floor; transverse bricks bridge its seams.
    wings=[]
    for x in [-40,40]:
        for z in [-60,60]:
            wings.append(m.add('3020',pose=move(x,0,z),color='medium azure'))
    for x in [-40,40]:
        for z in [-40,40]:
            m.add('3001',pose=move(x,-24,z),color='light bluish gray')
    # Three compact landing struts, with dark blue pads.
    for support,x,z in [(floor,-80,-10),(floor,80,-10),(wings[1],0,70)]:
        target=support.hole.near((x-10,8,z))
        leg=m.attach('3245c',to=target,by=('stud',0),orient=ID,color='light bluish gray')
        m.attach('3023b',to=leg.hole[0],by=('stud',0),orient=ID,color='dark azure')
    # Lower flare: dark corners, azure radial panels.
    corners=[]
    for x,z,angle in [(70,-70,0),(70,70,90),(-70,70,180),(-70,-70,270)]:
        c=m.add('3676',pose=move(x,-24,z)@spin(UP,angle),color='dark bluish gray')
        corners.append(c)
    front=[]
    for z,angle in [(-70,0),(70,180)]:
        for x in [-20,20]:
            c=m.add('3660b',pose=move(x,-24,z)@spin(UP,angle),color='medium azure')
            if z<0: front.append(c)
        for x in [-50,50]:
            m.add('3665a',pose=move(x,-24,z)@spin(UP,angle),color='medium azure')
    for x,angle in [(90,90),(-90,270)]:
        for z in [-20,20]:
            m.add('3660b',pose=move(x,-24,z)@spin(UP,angle),color='white')
    # Curved panels complete the four shoulder gaps in the rim.
    for x,angle in [(90,270),(-90,90)]:
        for z in [-50,50]:
            m.add('3005',pose=move(x,-24,z),color='white')
            m.add('50950',pose=move(x,-48,z)@spin(UP,angle),color='medium azure')
    # Matching sloped top of the rim.
    for c in corners:
        m.attach('3045',to=c.stud[0],by=('hole',1),orient=c.pose,color='medium azure')
    for x,angle in [(90,90),(-90,270)]:
        for z in [-20,20]:
            m.add('3039',pose=move(x,-48,z)@spin(UP,angle),color='blue')
    for z,angle in [(70,180)]:
        for x in [-50,-30,-10,10,30,50]:
            m.add('3040b',pose=move(x,-48,z)@spin(UP,angle),color='medium azure')
    # Swept white shoulders turn the cabin into a tapered saucer dome.
    for x,angle in [(70,90),(-70,270)]:
        for z in [-10,10]:
            m.add('60481a',pose=move(x,-96,z)@spin(UP,angle),color='white')
        m.add('3069b',pose=move(x,-104,0)@spin(UP,90),color='white')
    # The cabin floor locks the two side walls together.
    for x in [-30,30]:
        m.add('3002',pose=move(x,-24,0),color='black')
    for x in [-40,40]:
        for y in [-48,-72]:
            m.add('3002',pose=move(x,y,10)@spin(UP,90),color='black')
    for y in [-48,-72]:
        for x in [-20,20]:
            m.add('2877',pose=move(x,y,50),color='white')
    for x,angle in [(-50,270),(50,90)]:
        m.add('90195',pose=move(x,-72,-40)@spin(UP,angle),color='light bluish gray')
    for x in [-50,50]:
        m.add('3005',pose=move(x,-48,-70),color='light bluish gray')
    arch=m.add('15254',pose=move(0,-96,-70),color='light bluish gray')
    # Curved white roof petals surround a clear observation bubble.
    for x,angle in [(20,0),(-20,180)]:
        for z in [0,40]:
            m.add('6215',pose=move(x,-96,z)@spin(UP,angle),color='white')
    roof=m.add('3031',pose=move(0,-104,-40),color='blue')
    # Flush roof panels and two circular cooling housings finish the crown.
    m.add('87079',pose=move(0,-104,40),color='light bluish gray')
    m.add('3069b',pose=move(0,-104,10),color='white')
    for x in [-20,20]:
        m.attach('14769',to=roof.stud.near((x-10,-104,-70)),by=('hole',0),orient=ID,color='dark bluish gray')
    dome=m.attach('30151b',to=roof.stud.near((-10,-104,-30)),by=('hole',0),orient=ID,color='trans clear')
    m.attach('59900',to=dome.open[0],by=('tube',0),color='trans orange')
    # Amber navigation lamps at the shoulders of the portal.
    for x in [-50,50]:
        m.attach('6141',to=arch.stud.near((x,-96,-70)),by=('tube',0),color='trans orange')
    # The ramp is a rigid reusable deck connected through a locking hinge.
    ramp=Assembly('Boarding ramp')
    base=ramp.add('30387',pose=spin(UP,90),color='yellow')
    decks=[]
    for x in [-10,30]:
        decks.append(ramp.add('3034',pose=move(x,-8,-40)@spin(UP,90),color='light bluish gray'))
    # Smooth tread panels leave a central pair of studs for the visitor.
    for z in [20,-100]:
        ramp.add('87079',pose=move(10,-16,z),color='light bluish gray')
    for x in [-20,40]:
        ramp.add('2431',pose=move(x,-16,-40)@spin(UP,90),color='light bluish gray')
    visitor,foot=alien()
    target=decks[0].stud.near((0,-8,-50))
    ramp.attach(visitor,to=target,by=foot,orient=ID)
    hinge=m.attach('60471',to=front[0].open.near((-10,-24,-90)),by=('hole',0),orient=ID,color='black')
    m.attach(ramp,to=hinge.hinge[0],by=base.hinge[0],orient=spin((1,0,0),36.86989764584402))
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    folder = Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model, folder / 'preview.png', az=30, el=22)
    view(model, folder / 'back.png', az=210, el=22)
