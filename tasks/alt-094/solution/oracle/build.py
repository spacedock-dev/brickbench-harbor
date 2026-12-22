from brickagent import Assembly, ID, UP, move, spin, check, view

R90 = spin(UP,90)

def horse(visible_eye=0):
    h = Assembly('Chestnut horse')
    for z in (-50,50):
        f=h.add('3004',pose=move(0,-24,z),color='black')
        for stud in f.stud:
            h.attach('3005',to=stud,by=('hole',0),orient=ID,color='medium nougat')
    belly=h.add('3795',pose=move(0,-56,0)@R90,color='reddish brown')
    for z in (-30,30):
        h.add('3002',pose=move(0,-80,z)@R90,color='reddish brown')
    # Elevated neck and a sloping tan muzzle.
    neck=h.add('3003',pose=move(0,-104,-40),color='dark tan')
    n=h.attach('3004',to=neck.stud.near((-10,-104,-50)),by=('hole',0),orient=ID,color='medium nougat')
    head=h.attach('3622',to=n.stud[0],by=('hole',2),orient=R90,color='tan')
    # Black poll: both side studs carry the printed eyes.
    eye=h.attach('47905',to=head.stud[2],by=('hole',0),orient=R90,color='black')
    for i,c in enumerate(eye.open):
        pattern='98138p07' if i==visible_eye else '98138p0c'
        h.attach(pattern,to=c,by=('tube',0),color='white')
    h.attach('3040b',to=head.stud[0],by=('hole',0),orient=ID,color='tan')
    # A pointed ear and mane behind the eyes.
    h.attach('3040b',to=eye.stud[0],by=('hole',0),orient=ID,color='black')
    h.attach('85984',to=n.stud[1],by=('hole',0),orient=ID,color='black')
    # Tail slopes away from the rump.
    tail=h.add('3040b',pose=move(-10,-104,50)@spin(UP,180),color='reddish brown')
    # Collar under the shared transverse yoke.
    h.add('3004',pose=move(0,-104,10),color='dark red')
    return h

def build():
    m=Assembly('The turning post - two horse racing chariot')
    h=horse()
    m.add(horse(1).mirror('x',name='Chestnut horse left'),pose=move(-60,0,0))
    m.add(h,pose=move(60,0,0))

    # Single axle, with large wheels on the outward-facing pins.
    for x,angle in ((-50,-90),(50,90)):
        axle=m.add('2458',pose=move(x,-48,160)@spin(UP,angle),color='dark bluish gray')
        rim=m.attach('55981',to=axle.pin[0],by=('socket',0),color='black')
        m.attach('58090',to=rim.fixed[0],by=('fixed',0),color='black')
    floor=m.add('3032',pose=move(0,-56,160),color='yellow')
    # Central draw pole and its elevated yoke pedestal.
    pole=m.add('3034',pose=move(0,-48,80)@R90,color='light bluish gray')
    pad=m.add('3023b',pose=move(0,-56,10),color='tan')
    support=m.attach('3004',to=pad.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    cap=m.attach('3004',to=support.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    m.add('3034',pose=move(0,-112,20),color='light bluish gray')
    # Rounded U-shaped front, two courses tall.
    for y in (-80,-104):
        left=m.add('85080',pose=move(-50,y,150),color='light bluish gray')
        right=m.add('85080',pose=move(30,y,130)@R90,color='light bluish gray')
        m.add('3004',pose=move(0,y,130),color='bright light yellow')
    # Curved golden rim at the bow.
    m.add('6081',pose=move(0,-120,130),color='yellow')
    for x in (-50,50):
        m.add('6091',pose=move(x,-120,130),color='tan')
    # Rear side rails.
    for x in (-50,50):
        m.add('3004',pose=move(x,-80,180)@R90,color='dark red')
        m.add('3069b',pose=move(x,-88,180)@R90,color='white')
    # Driver: boots, legs, red tunic and crested helmet.
    for x in (-10,10):
        m.add('3004',pose=move(x,-80,160)@R90,color='dark blue')
        m.add('3004',pose=move(x,-104,160)@R90,color='dark blue')
    riser=m.add('3022',pose=move(0,-112,160),color='tan')
    torso=m.add('3001',pose=move(0,-136,160),color='red')
    # The black front of the helmet frames the driver's two eyes.
    for x in (-10,10):
        face=m.add('47905',pose=move(x,-160,150),color='black')
        m.attach('98138p07',to=face.open[0],by=('tube',0),color='white')
    helmet=m.attach('30367c',to=face.stud[0],by=('hole',2),orient=ID,color='white')
    plume=m.attach('6141',to=helmet.open[0],by=('tube',0),color='red')
    m.attach('54200',to=plume.stud[0],by=('hole',0),orient=ID,color='red')
    # Forward-reaching forearms and clip hands holding slender reins.
    for x,angle,slide in ((-30,-90,-28),(30,90,28)):
        arm=m.attach('3710',to=torso.stud.near((x,-136,150)),by=('hole',3),orient=R90,color='tan')
        hand=m.attach('4081b',to=arm.stud[0],by=('hole',0),orient=spin(UP,angle),color='blue')
        m.attach('3957b',to=hand.clip[0],by=('bar',0),orient=spin((1,0,0),90),slide=slide,color='blue')
        m.attach('85984',to=torso.stud.near((x,-136,170)),by=('hole',1 if x<0 else 0),orient=ID,color='red')
    # Short striped turning marker beside the near wheel.
    post=Assembly('Striped turning post')
    base=post.add('3022',pose=move(0,-8,0),color='tan')
    b=post.attach('3003',to=base.stud[0],by=('hole',0),orient=ID,color='dark red')
    b=post.attach('3003',to=b.stud[0],by=('hole',0),orient=ID,color='yellow')
    b=post.attach('3003',to=b.stud[0],by=('hole',0),orient=ID,color='dark red')
    post.attach('30367c',to=b.stud[0],by=('hole',0),orient=ID,color='white')
    m.add(post,pose=move(130,0,170))
    return m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=35,el=25)
