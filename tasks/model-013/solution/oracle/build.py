"""A connected, display-scale yellow submarine with a crew member and working hatch."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, connectors

YELLOW = 'yellow'

def build():
    m = Assembly('Yellow Submarine')
    turn = spin(UP, 90)
    # Eight broad, inverted curve ribs define the keel.
    for x in range(-140, 141, 40):
        rib = m.add('11301', pose=move(x,0,0) @ turn, color=YELLOW)
        # Fill the recessed central four studs to the level of the edge studs.
        m.add('3001', pose=move(x,0,0) @ turn, color=YELLOW)
    # Continuous bulkheads tie every rib together.
    for x in (-80,80):
        m.add('41539', pose=move(x,-8,0), color=YELLOW)
    # Two outer walls and the concealed longitudinal spine.
    side_mounts=[]
    for z in (-70,70):
        for x in range(-150,151,20):
            m.add('3005', pose=move(x,-32,z), color=YELLOW)
            m.add('3024', pose=move(x,-40,z), color=YELLOW)
            rot = ID if z<0 else spin(UP,180)
            stem = '87087' if x in (-110,-10,90) else '3005'
            b=m.add(stem,pose=move(x,-64,z) @ rot,color=YELLOW)
            if stem=='87087': side_mounts.append(b)
    for x in range(-140,141,40):
        for y in (-32,-56,-80):
            if y == -32 and abs(x)==140:
                for dx in (-10,10):
                    for z in (-30,-10,10,30):
                        if not (x+dx in (-150,150) and z==10):
                            m.add('3005',pose=move(x+dx,y,z),color=YELLOW)
            else:
                m.add('3001',pose=move(x,y,0) @ turn,color=YELLOW)
        m.add('3020',pose=move(x,-88,0) @ turn,color=YELLOW)
        m.add('11290',pose=move(x,-112,0) @ turn,color=YELLOW)
    m.add('3022',pose=move(0,-120,0),color=YELLOW)
    # Six red bevelled rims with glass faces.
    for b in side_mounts:
        pad=m.attach('6141',to=b.open[0],by=('tube',0),color=YELLOW)
        rim=m.attach('43898',to=pad.stud[0],by=('tube',0),color='red')
        m.attach('14769',to=rim.open[0],by=('tube',0),color='medium azure')
    # Bow and stern circular closures with domed shells.
    ends=[]
    for x,angle in ((-150,-90),(150,90)):
        b=m.add('87087',pose=move(x,-32,10) @ spin(UP,angle),color=YELLOW)
        ori=spin((0,0,1),90 if x>0 else -90)
        h=min(connectors('6177','hole'),key=lambda c:sum((a-b)**2 for a,b in zip(c.at, (10 if x>0 else -10,8,10))))
        cap=m.attach('6177',to=b.open[0],by=h,orient=ori,color=YELLOW)
        p=m.attach('4032a',to=cap.stud[0],by=('hole',0),orient=ori,color=YELLOW)
        p=m.attach('4032a',to=p.stud[0],by=('hole',0),color=YELLOW)
        dish=m.attach('3961',to=p.stud[0],by=('hole',0),color=YELLOW)
        ends.append(dish)
    # A broad circular coaming, with a working hinge on its back edge.
    deck=m.add('3958',pose=move(-80,-120,0),color=YELLOW)
    for y in (-144,-168):
        for angle in (0,90,180,270):
            m.add('5152',pose=move(-80,y,0) @ spin(UP,angle),color=YELLOW)
    # The crew member stands inside the hatch, with his upper body above its rim.
    fig=Assembly('Long-haired submariner')
    hips=fig.add('3815b',color='dark blue')
    left=fig.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='dark blue')
    fig.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='dark blue')
    torso=fig.attach('973p03',to=hips.fixed[1],by=('fixed',0),color='white')
    for arm,shoulder,angle in [('3818',0,230),('3819',1,230)]:
        a=fig.attach(arm,to=torso.hinge[shoulder],by=('hinge',0),yaw=angle,color='white')
        fig.attach('3820',to=a.hinge[1],by=('hinge',0),color='yellow')
    head=fig.attach('3626bpa5',to=torso.pin[0],by=('socket',0),yaw=0,color='yellow')
    fig.attach('40251',to=head.open[0],by=('tube',0),color='reddish brown')
    m.attach(fig,to=deck.stud.near((-90,-120,-10)),by=left.hole[2],orient=ID)
    hinge=m.add('3937',pose=move(-80,-192,50) @ spin(UP,180),color=YELLOW)
    lidunit=Assembly('Open hatch lid')
    lidhinge=lidunit.add('3938',color=YELLOW)
    lidplate=lidunit.add('3020',pose=move(0,-8,30) @ turn,color=YELLOW)
    lidpad=lidunit.add('4032a',pose=move(0,-16,50),color=YELLOW)
    lid=lidunit.attach('44375a',to=lidpad.stud[0],by=('hole',0),color=YELLOW)
    badge=lidunit.attach('18674',to=lid.open[0],by=('hole',0),color='red')
    lidunit.attach('14769',to=badge.open[0],by=('tube',0),color='dark bluish gray')
    m.attach(lidunit,to=hinge.hinge[0],by=lidhinge.hinge[0],yaw=-90)
    # Hollow-stud pipework with bar-and-clip elbows and red optical rims.
    for x,height in [(40,1),(80,2),(120,3)]:
        unit=Assembly('Bent periscope '+str(height))
        base=unit.add('3941',color='red')
        center=unit.attach('18674',to=base.stud[0],by=('hole',0),color=YELLOW)
        pipe=center
        for _ in range(height):
            pipe=unit.attach('3062b',to=pipe.open[0],by=('tube',0),color=YELLOW)
        bar=unit.attach('87994',to=pipe.clip[0],by=('bar',0),orient=ID,slide=22,color=YELLOW)
        elbow=unit.attach('11090',to=bar.bar[0],by=('clip',0),orient=spin((1,0,0),-90),slide=22,color=YELLOW)
        tip=unit.attach('87994',to=elbow.clip[1],by=('bar',0),orient=spin((1,0,0),-90),slide=-25,color=YELLOW)
        rim=unit.attach('85861',to=tip.bar[0],by=('clip',0),orient=spin((1,0,0),90),slide=-29,color='red')
        unit.attach('98138',to=rim.open[0],by=('tube',0),color='trans dark blue')
        m.add(unit,pose=move(x,-136,0) @ spin(UP,-90))
    # A projecting stern shaft and six-bladed screw, nearly the hull diameter.
    rear=ends[1]
    hub=m.attach('3941',to=rear.stud[0],by=('hole',0),color=YELLOW)
    shaft=m.attach('3705',to=hub.cross[0],by=('axle',0),orient=ID,slide=34,color='dark bluish gray')
    prop=m.attach('30078',to=shaft.axle[0],by=('socket',0),orient=spin((0,0,1),90),slide=-30,color='red')
    cap=m.attach('4032a',to=prop.stud[0],by=('hole',0),color=YELLOW)
    m.attach('30367a',to=cap.stud[0],by=('hole',0),color=YELLOW)
    # A flush sonar cover finishes the circular bow shell.
    m.attach('14769',to=ends[0].stud[0],by=('hole',0),color=YELLOW)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model,out / 'preview.png',az=35,el=23)
    view(model,out / 'back.png',az=210,el=25)
