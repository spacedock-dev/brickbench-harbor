"""The Sleeping Pharaoh — hinged Egyptian sarcophagus and two canopic jars."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view


def build():
    scene = Assembly('The Sleeping Pharaoh')
    tomb = Assembly('Sandstone sarcophagus')
    tomb.add('3029', color='dark bluish gray')
    # Cantilevered floor ledges broaden the coffin to six studs.
    for z in (-40, 40):
        tomb.add('3034', pose=move(0,-8,z), color='light bluish gray')
    for z in (-50,50):
        for x in (-80,0,80):
            tomb.add('3010', pose=move(x,-32,z), color='bright light yellow')
    for x in (-110,110):
        tomb.add('3622', pose=move(x,-24,-10) @ spin(UP,90), color='tan')
        tomb.add('3005', pose=move(x,-24,30), color='yellow')
        tomb.add('2431', pose=move(x,-32,0) @ spin(UP,90), color='light bluish gray')
    # A lapis-blue rim, with the paired working hinges along the rear side.
    for x in (-80,0,80):
        tomb.add('3710', pose=move(x,-40,50), color='blue')
    tomb.add('3710', pose=move(0,-40,-50), color='blue')
    hinges=[]
    for x in (-70,70):
        holder=tomb.add('4081b',pose=move(x,-40,-50),color='blue')
        hinges.append(tomb.attach('3957b',to=holder.clip[0],by=('bar',0),orient=spin((0,0,1),90),color='blue'))
    for x in (-100,100):
        tomb.add('3023b',pose=move(x,-40,-50),color='tan')
    # Closed-eyed mummy, broad wrapped shoulders tapering into curved feet.
    mummy = Assembly('Sleeping bandaged mummy')
    mummy.add('6215',pose=move(-80,-24,0),color='white')
    mummy.add('3004',pose=move(-30,-24,0) @ spin(UP,90),color='white')
    mummy.add('6215',pose=move(0,-24,0),color='white')
    mummy.add('6215',pose=move(60,-24,0),color='white')
    for z in (-30,30):
        for x in (0,40):
            mummy.add('2877',pose=move(x,-24,z),color='white')
    for z in (-10,10):
        mummy.add('98138p0c',pose=move(-90,-32,z) @ spin(UP,90),color='white')
    for x in (-70,-10,10):
        mummy.add('3069b',pose=move(x,-32,0) @ spin(UP,90),color='white')
    for x in (-80,0):
        tomb.add('3022',pose=move(x,-8,0),color='tan')
    for x in (-30,70):
        tomb.add('3023b',pose=move(x,-8,0) @ spin(UP,90),color='tan')
    tomb.add(mummy,pose=move(0,-8,0))

    lid = Assembly('Pharaoh lid')
    # Three panels are tied underneath by two long rails.
    for x in (-80,0,80):
        lid.add('3031',pose=move(x,0,0),color='blue')
    rails=[]
    for x in (-60,60):
        rails.append(lid.add('3795',pose=move(x,8,0),color='reddish brown'))
    # Side-stud bricks turn the underside into a smooth stone lining.
    for x in (-90,-10,70):
        rail=rails[0] if x < 0 else rails[1]
        holder=lid.attach('47905',to=rail.hole.near((x,16,-10)),by=('open',0),
                          orient=spin((1,0,0),-90),color='black')
        lid.attach('87079',to=holder.open[1],by=('hole',3),
                   orient=spin((1,0,0),180),color='light bluish gray')
    lid_hinges=[]
    for x in (-50,50):
        p=lid.add('4081b',pose=move(x,8,-30),color='blue')
        lid_hinges.append(p)
    # Golden headdress and sculpted pharaoh relief on the outside face.
    for z in (-10,10):
        lid.add('3040b',pose=move(-90,-24,z) @ spin(UP,90),color='tan')
    for z in (-30,30):
        lid.add('3004',pose=move(-80,-24,z),color='dark blue')
    for z in (-10,10):
        lid.add('98138p07',pose=move(-90,-32,z) @ spin(UP,90),color='white')
    lid.add('3003',pose=move(-40,-24,0),color='yellow')
    lid.add('3001',pose=move(20,-24,0),color='yellow')
    lid.add('3003',pose=move(80,-24,0),color='yellow')
    for x in (0,40,80):
        lid.add('3068b',pose=move(x,-32,0),color='dark tan')
    placed_lid=tomb.attach(lid,to=hinges[0].bar[0],by=lid_hinges[0].clip[0],slide=20,
                           orient=spin((1,0,0),105))
    # Verify the second clip closes the loop on the other hinge rod.
    check(tomb, contacts=[(hinges[1].bar[0],
                          placed_lid.connector(lid_hinges[1].clip[0]))], stability=False)
    scene.add(tomb)
    for x in (30,110):
        jar=Assembly('Canopic jar '+str(x))
        plinth=jar.add('11212',color='dark bluish gray')
        body=jar.attach('3941',to=plinth.stud[0],by=('hole',0),orient=ID,color='dark purple')
        cap=jar.attach('30367c',to=body.stud[0],by=('hole',0),orient=ID,color='white')
        jar.attach('6141',to=cap.open[0],by=('tube',0),orient=ID,color='reddish brown')
        scene.add(jar,pose=move(x,0,110))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=215, el=40)
    view(model, output / 'lid_detail.png', az=35, el=55)
