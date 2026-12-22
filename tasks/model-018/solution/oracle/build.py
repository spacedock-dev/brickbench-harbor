from pathlib import Path

from brickagent import Assembly, ID, UP, spin, check, view

RED='red'
DARK='dark bluish gray'
BLACK='black'

def leg():
    a=Assembly('walking_leg')
    socket=a.add('14418',color=DARK)
    # Red upper link, ending in a compact round mechanical ankle.
    link=a.attach('3710',to=socket.open[0],by=('hole',3),orient=ID,color=RED)
    a.attach('2412b',to=link.stud[1],by=('hole',0),orient=ID,color=BLACK)
    ankle=a.attach('3062b',to=link.hole[0],by=('open',0),orient=ID,color=DARK)
    ankle2=a.attach('3062b',to=ankle.tube[0],by=('open',0),orient=ID,color=DARK)
    foot=a.attach('3022',to=ankle2.tube[0],by=('stud',0),orient=ID,color=BLACK)
    # Toe armor on the unused half of the foot.
    a.attach('54200',to=foot.stud[2],by=('hole',0),orient=spin(UP,90),color=RED)
    a.attach('54200',to=foot.stud[3],by=('hole',0),orient=spin(UP,90),color=RED)
    cap=a.attach('3023',to=link.stud[3],by=('hole',0),orient=ID,color=RED)
    a.attach('3069b',to=cap.stud[0],by=('hole',0),orient=ID,color=RED)
    return a,socket.ball[0]

def huge_claw():
    a=Assembly('crusher_claw')
    arm=a.add('3020',color=DARK)
    socket=a.attach('14418',to=arm.stud[6],by=('hole',0),orient=ID,color=DARK)
    a.attach('15068',to=socket.open[0],by=('hole',2),orient=ID,color=RED)
    palm=a.attach('3958',to=arm.stud[0],by=('hole',32),orient=ID,color=RED)
    palm2=a.attach('3958',to=palm.stud[0],by=('hole',0),orient=ID,color=RED)
    for stem,z,idx in [('41770',-50,3),('41769',50,4)]:
        rot=spin(UP,-90)
        jaw=a.attach(stem,to=palm2.stud.near((-130,-16,z)),by=('hole',idx),orient=rot,color=RED)
        jaw2=a.attach(stem,to=jaw.stud[0],by=('hole',0 if stem=='41770' else 1),orient=rot,color=RED)
        a.attach('3069b',to=jaw2.stud[1],by=('hole',0),orient=ID,color=RED)
        hook=a.attach('3023',to=jaw2.stud[0],by=('hole',0 if z<0 else 1),orient=spin(UP,90),color=RED)
        for i,st in enumerate(hook.stud):
            a.attach('54200',to=st,by=('hole',0),orient=ID if z<0 else spin(UP,180),color='light bluish gray' if i==(1 if z<0 else 0) else RED)
    for z in [-40,0,40]:
        for x in [-80,-40]:
            a.attach('15068',to=palm2.stud.near((x-10,-16,z-10)),by=('hole',2),orient=ID,color=RED)
    for z in [-30,30]:
        a.attach('98138',to=palm2.stud.near((-110,-16,z)),by=('tube',0),color='light bluish gray')
    a.attach('2412b',to=arm.stud[2],by=('hole',0),orient=ID,color=BLACK)
    return a,socket.ball[0]

def small_claw():
    a=Assembly('sample_gripper')
    arm=a.add('3020',color=DARK)
    socket=a.attach('14418',to=arm.stud[6],by=('hole',0),orient=ID,color=DARK)
    a.attach('15068',to=socket.open[0],by=('hole',2),orient=ID,color=RED)
    palm=a.attach('3020',to=arm.stud[0],by=('hole',6),orient=ID,color=RED)
    bridge=a.attach('3020',to=palm.stud[0],by=('hole',2),orient=spin(UP,90),color=RED)
    # Narrow red fingers surrounding the captured angular stone.
    for z in [-30,30]:
        finger=a.attach('3710',to=bridge.stud.near((-110,-16,z)),by=('hole',3),orient=ID,color=RED)
        a.attach('3069b',to=finger.stud[1],by=('hole',0),orient=ID,color=RED)
        a.attach('54200',to=finger.stud[0],by=('hole',0),orient=spin(UP,90),color=RED)
    rockbase=a.attach('3022',to=bridge.stud.near((-110,-16,-10)),by=('hole',2),orient=ID,color='dark bluish gray')
    a.attach('3045',to=rockbase.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    return a,socket.ball[0]

def build():
    """Return the 136-piece Scarlet Crab salvage mech."""
    m=Assembly('SCARLET CRAB - seabed salvage mech')
    base=m.add('3033',color='dark red')
    # Six hip bearings, fanned into three clearly separated pairs.
    unit,end=leg()
    for side in [-1,1]:
        for z,fan in [(-40,-25),(0,0),(40,25)]:
            rot=ID if side==1 else spin(UP,180)
            h=m.attach('22890',to=base.stud.near((side*70,0,z-10)),by=('hole',0),orient=rot,color=DARK)
            orient=spin(UP,(180 if side==1 else 0)+side*fan)
            m.attach(unit,to=h.ball[0],by=end,orient=orient)
    # Main deck connects all hips and carries the rounded carapace.
    support=m.attach('3001',to=base.stud.near((-30,0,-30)),by=('hole',0),orient=spin(UP,90),color='dark red')
    m.attach('3001',to=base.stud.near((50,0,-30)),by=('hole',0),orient=spin(UP,90),color='dark red')
    deck=m.attach('3036',to=support.stud[0],by=('hole',13),orient=ID,color=RED)
    # Arm shoulders project in front of the body.
    for x,kind,angle in [(-70,huge_claw,50),(70,small_claw,130)]:
        h=m.attach('22890',to=deck.stud.near((x,-8,-50)),by=('hole',1),orient=spin(UP,-90),color=DARK)
        claw,end=kind()
        m.attach(claw,to=h.ball[0],by=end,orient=spin(UP,angle) @ spin((0,0,1),6 if x<0 else 0))
    # A genuine hinged six-stud bubble canopy, enclosing the pilot station.
    hinges=[]
    for x in [-10,30]:
        h=m.attach('30383',to=deck.stud.near((x,-32,-50)),by=('hole',0),orient=spin(UP,90),color=BLACK)
        hinges.append(h)
    canopy=m.attach('50747',to=hinges[0].hinge[0],by=('hinge',0),orient=spin((1,0,0),-90),color='trans light blue')
    pilot=m.attach('3022',to=deck.stud.near((-10,-32,30)),by=('hole',0),orient=ID,color=DARK)
    m.attach('3069b',to=pilot.stud[0],by=('hole',0),orient=ID,color='trans orange')
    # Two short stalks flanking the round cockpit, looking forward.
    for x in [-70,70]:
        pedestal=m.attach('3023',to=deck.stud.near((x,-32,-10)),by=('hole',1 if x<0 else 0),orient=ID,color=RED)
        stem=m.attach('3062b',to=pedestal.stud[0 if x<0 else 1],by=('tube',0),orient=ID,color=BLACK)
        collar=m.attach('6141',to=stem.open[0],by=('tube',0),orient=ID,color=RED)
        eye=m.attach('87087',to=collar.stud[0],by=('hole',0),orient=ID,color=RED)
        lensrim=m.attach('4740',to=eye.open[0],by=('tube',0),color=BLACK)
        lens=m.attach('14769',to=lensrim.open[0],by=('tube',0),color='trans yellow')
    # Sloped red lower shell wraps around the mechanical chassis.
    for x in [-40,0,40]:
        for z in [-50,50]:
            r=ID if z<0 else spin(UP,180)
            m.attach('3039',to=base.stud.near((x-10,0,z)),by=('hole',1 if z<0 else 3),orient=r,color=RED)
    for x in [-90,70]:
        m.attach('2412b',to=base.stud.near((x,0,50)),by=('hole',0),orient=ID,color=BLACK)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output_dir=Path(__file__).resolve().parent
    model.write(str(output_dir / 'model.mpd'))
    view(model,str(output_dir / 'preview.png'),az=25,el=28)
