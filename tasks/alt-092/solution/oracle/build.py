"""Roman gate sentry, made exclusively from the supplied LEGO inventory."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view
FRONT = spin((1,0,0),-90)
BACK = spin((1,0,0),90)


def build():
    """Return the complete, connected Roman soldier and stone gateway scene."""
    m=Assembly('Roman gate sentry')
    ground=m.add('91405',color='bright green')
    paving=m.attach('3029',to=ground.stud.near((-110,0,10)),by=('hole',0),orient=ID,color='dark bluish gray')
    footing=m.attach('3034',to=ground.stud.near((-130,0,-70)),by=('hole',0),orient=ID,color='light bluish gray')
    m.attach('3020',to=ground.stud.near((70,0,-70)),by=('hole',0),orient=ID,color='tan')
    def put(stem,x,y,z,c,r=ID):
        return m.add(stem,pose=move(x,y,z)@r,color=c)

    # Low masonry wall, stepped jambs, open arch and smooth stone coping.
    for x in (-20,100):
        put('3245c',x,-56,-70,'light bluish gray')
        put('3004',x,-80,-70,'light bluish gray')
    for h in range(3):
        put('3010',-80,-32-24*h,-70,'light bluish gray')
    put('3001',-80,-104,-80,'dark bluish gray')
    put('3001',-80,-128,-80,'light bluish gray')
    arch=put('15254',40,-128,-70,'light bluish gray')
    cap=m.attach('3034',to=arch.stud[0],by=('hole',1),orient=ID,color='light bluish gray')
    for i in (0,8):
        m.attach('87079',to=cap.stud[i],by=('hole',0),orient=ID,color='light bluish gray')
    put('87079',-80,-136,-80,'light bluish gray')

    # The figure's two legs stay separated under its red tunic.
    for x in (-90,-30):
        for y,c in [(-32,'black'),(-56,'medium nougat'),(-80,'medium nougat')]:
            put('3004',x,y,40,c,spin(UP,90))
    tunic=put('3001',-60,-104,40,'red')
    belt=m.attach('3020',to=tunic.stud[0],by=('hole',0),orient=ID,color='tan')
    chest=m.attach('3001',to=belt.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    neck=put('30414',-60,-160,30,'tan')
    # Shoulder armour bridges from the breastplate onto bare arms.
    put('3004',-100,-160,50,'light bluish gray')
    put('3010',-20,-160,50,'light bluish gray')
    for x in (-110,-10):
        put('3005',x,-136,50,'medium nougat')
    shieldhand=put('47905',-110,-112,50,'black')

    # A thin red cloak is built sideways behind the figure and descends in panels.
    cape=m.attach('3001',to=neck.open[0],by=('hole',0),orient=BACK,color='red')
    # Separate courses extend vertically, and a backing brick ties them together.
    cx,cy,cz=cape.pose.t
    put('3001',cx,cy+40,cz,'red',BACK)
    put('3001',cx,cy+80,cz,'red',BACK)
    m.attach('3001',to=cape.stud[0],by=('hole',1),orient=BACK,color='red')
    # A second backing strip closes the lower panel seam.
    put('3001',cx,cy+60,cz-24,'red',BACK)

    # Friendly face framed by the helmet.
    put('3001',-60,-184,40,'tan')
    face=put('30414',-60,-208,50,'tan',spin(UP,180))
    for i in (1,2):
        m.attach('98138p07',to=face.open[i],by=('tube',0),orient=FRONT,color='white')
    put('3004',-80,-208,30,'tan')
    put('3004',-40,-208,30,'tan')
    put('3001',-60,-232,20,'light bluish gray')
    put('3001',-60,-232,60,'light bluish gray')
    # Four curved corners form the dome of the helmet.
    for x,z,a in [(-50,30,0),(-50,50,90),(-70,50,180),(-70,30,270)]:
        put('85080',x,-256,z,'light bluish gray',spin(UP,a))
    # The scarlet crest runs from brow to nape.
    put('3009',-70,-280,40,'red',spin(UP,90))
    put('3004',-70,-304,40,'red',spin(UP,90))
    # Curved red ends crown the plume, with noses directed outwards.
    put('6091',-70,-312,10,'red')
    put('6091',-70,-312,70,'red',spin(UP,180))

    # Six-stud high rectangular shield, its studs facing the front.
    shield=m.attach('2456',to=shieldhand.open[1],by=('hole',4),orient=FRONT@spin(UP,90),color='dark red')
    m.attach('14769',to=shield.stud[5],by=('hole',0),orient=FRONT,color='dark bluish gray')
    for i in (1,11):
        m.attach('85984',to=shield.stud[i],by=('hole',0),orient=FRONT,color='red')
    # Raised right fist grips the actual round bar of the upright pilum.
    raisedhand=put('47905',10,-184,50,'black')
    grip=m.attach('61252',to=raisedhand.open[1],by=('hole',0),orient=FRONT@spin(UP,90),color='light bluish gray')
    tip=m.attach('3957b',to=grip.clip[0],by=('bar',0),orient=ID,slide=30,color='light bluish gray')
    shaft=tip
    for i,c in enumerate(['reddish brown','dark orange','dark orange','dark orange','reddish brown']):
        shaft=m.attach('3062b',to=shaft.tube[0],by=('open',0),orient=ID,color=c)

    # Paving through the doorway and restrained plants at the wall ends.
    for x,z,y in [(20,40,-16),(60,40,-16),(20,-20,-8),(60,-20,-8)]:
        put('3068b',x,y,z,'dark tan')
    for x,z in [(-130,-110),(130,-110),(130,110)]:
        m.attach('4727',to=ground.stud.near((x,0,z)),by=('tube',0),orient=ID,color='bright green')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=155, el=23)
    view(model, output / 'back.png', az=25, el=24)
