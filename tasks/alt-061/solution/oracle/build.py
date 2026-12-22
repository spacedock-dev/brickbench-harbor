"""A sunflower and its small visitor, built only from the supplied inventory."""
from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, check, view


def flower():
    f = Assembly('Sunflower - layered petals and seed head')
    core = f.add('3032', color='yellow')
    strips = []
    for z in (-40, 40):
        strips.append(f.attach('3795', to=core.stud.near((-50, 0, -30 if z < 0 else 30)),
                               by=('hole', 1 if z < 0 else 0), orient=ID, color='reddish brown'))
    for x, z, angle in [(50,10,0),(-50,-10,180),(-10,50,90),(10,-50,270)]:
        target = min((s for p in [core]+strips for s in p.stud),
                     key=lambda s: (s.at[0]-x)**2+(s.at[2]-z)**2)
        f.attach('3037', to=target, by=('hole',1), orient=spin(UP,angle), color='yellow')
    for x,z,angle in [(50,50,45),(-50,50,135),(-50,-50,225),(50,-50,315)]:
        spacer = f.attach('3005', to=strips[0 if z<0 else 1].stud.near((x,-8,z)), color='yellow')
        f.attach('6081', to=spacer.stud[0], by=('hole',4), orient=spin(UP,angle), color='yellow')
    # Shorter, paler petals seat on the underside of the backing plate.
    for x,z,angle in [(50,30,0),(30,30,90),(-30,30,90),(-50,30,180),
                      (-50,-30,180),(-30,-30,270),(30,-30,270),(50,-30,0)]:
        f.attach('3004',to=core.hole.near((x,8,z)),by=('stud',0),orient=spin(UP,angle),color='bright light yellow')
    supports=[]
    for x in (-20,20):
        for z in (-20,20):
            supports.append(f.attach('3003',to=strips[0 if z<0 else 1].stud.near((x-10,-8,z+(-10 if z<0 else 10))),
                                     by=('hole',0 if z<0 else 1),orient=ID,color='yellow'))
    lower_carriers=[]
    for z in (-20,20):
        lower_carriers.append(f.attach('3001',to=supports[0 if z<0 else 1].stud.near((-30,-32,z-10)),
                                       by=('hole',0),orient=ID,color='yellow'))
    middle=f.attach('3001',to=lower_carriers[0].stud.near((-30,-56,-10)),by=('hole',0),orient=ID,color='yellow')
    face=[]
    for x in (-30,30):
        for z in (-20,20):
            face.append(f.attach('3002',to=middle.stud.near((x,-80,-10 if z<0 else 10)),by=('hole',3 if z<0 else 2),orient=ID,color='reddish brown'))
    for x in (-20,20):
        for z,angle in [(-30,0),(30,180)]:
            f.attach('3660b',to=lower_carriers[0 if z<0 else 1].stud.near((x-10,-56,z)),
                     by=('hole',0 if angle==0 else 1),orient=spin(UP,angle),color='reddish brown')
    for p in (face[0],face[3]):
        f.attach('6141',to=p.stud.near((p.stud[2].at[0],-104,10)),color='reddish brown')
    return f,core.hole[9],core.hole[13]


def leaf(left=True):
    f=Assembly('Lower leaf' if left else 'Upper leaf')
    root=f.add('3021',color='green')
    # Root is at the origin; body extends toward the tip.
    if left:
        plate=f.attach('3031',to=root.stud.near((-20,0,-10)),by=('hole',13),orient=ID,color='bright green')
        main=[]
        for z in (-20,20):
            main.append(f.attach('3001',to=plate.stud.near((-60, -8,z-10)),by=('hole',0),orient=ID,color='green'))
        tip=f.attach('3039',to=plate.stud.near((-80,-8,10)),by=('hole',1),orient=spin(UP,270),color='green')
    else:
        plates=[]
        for z in (-20,20):
            plates.append(f.attach('3020',to=root.stud.near((20,0,-10 if z<0 else 10)),
                                   by=('hole',1 if z<0 else 0),orient=ID,color='tan'))
        main=[]
        for z,p in zip((-20,20),plates):
            main.append(f.attach('3001',to=p.stud.near((20,-8,z-10)),by=('hole',2),orient=ID,color='green'))
        tip=f.attach('3039',to=plates[0].stud.near((80,-8,-10)),by=('hole',1),orient=spin(UP,90),color='green')
    f.attach('2431',to=main[0].stud[0 if left else 1],by=('hole',0),orient=ID,color='green')
    for z in ([30] if left else [-30,30]):
        p=main[0 if z<0 else 1]
        f.attach('85984',to=p.stud.near((-60 if left else 40,-32,z)),by=('hole',1 if left else 0),
                 orient=spin(UP,180 if left else 0),color='green')
    return f,root.hole[4 if left else 0],main,tip


def snail():
    s=Assembly('Snail - head toward the stem')
    rear=s.add('3022',color='tan')
    front=s.add('3023b',pose=at(x=2,z=-0.5),color='tan')
    s.add('3023b',pose=at(x=2,z=0.5),color='tan')
    # The shell is carried on a stud facing the viewer.
    shell_support=s.attach('3005',to=rear.stud[2],color='medium nougat')
    holder=s.attach('47905',to=shell_support.stud[0],by=('hole',0),orient=ID,color='black')
    shell=Assembly('Round snail shell with a curved whorl')
    backing=shell.add('87081',color='black')
    for x,z,angle in [(-10,-30,0),(10,30,180)]:
        shell.attach('50950',to=backing.stud.near((x,0,z)),by=('hole',1),orient=spin(UP,angle),color='tan')
    # An offset round stud marks the centre of the shell's whorl.
    swirl=shell.attach('3062b',to=backing.stud.near((-30,0,10)),by=('tube',0),color='dark orange')
    shell.attach('6141',to=swirl.open[0],by=('tube',0),color='reddish brown')
    s.attach(shell,to=holder.open[0],by=backing.hole[3],orient=spin((1,0,0),90))
    # Two upright feelers with eyes looking inward, along +X.
    neck=s.attach('3004',to=front.stud[1],by=('hole',0),orient=spin(UP,90),color='medium nougat')
    for target in neck.stud:
        eye=s.attach('47905',to=target,by=('hole',0),orient=spin(UP,90),color='black')
        s.attach('98138p07',to=eye.open[0],by=('tube',0),color='white')
    return s,rear.hole[2]


def build():
    m=Assembly('Sunflower with a snail')
    base=m.add('3029',color='dark bluish gray')
    blocks=[]
    for x in (-40,40):
        for z in (-20,20):
            blocks.append(m.attach('3001',to=base.stud.near((x-30,0,z-10)),by=('hole',0),orient=ID,color='dark tan'))
    grass=m.attach('3028',to=blocks[0].stud[0],by=('hole',13),orient=ID,color='bright green')
    stem=m.attach('3003',to=grass.stud.near((-10,-32,-10)),by=('hole',0),orient=ID,color='green')
    tops=list(stem.stud)
    for level in range(1,14):
        target=lambda x,z: min(tops,key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
        if level in (4,8):
            unit,root,main,tip=leaf(left=level==4)
            placed=m.attach(unit,to=target(-10 if level==4 else 10,-10),by=root,orient=ID)
            if level==4:
                visitor,foot=snail()
                m.attach(visitor,to=placed.connector(main[0].stud.near((-60,-32,-10))),by=foot,orient=ID)
            root_part=unit.children[0]
            stem=m.attach('3003',to=placed.connector(root_part.stud[4 if level==4 else 0]),
                          by=('hole',0 if level==4 else 2),orient=ID,color='lime')
            tops=list(stem.stud)
        elif level in (1,2,3):
            stem=m.attach('3003',to=target(-10,-10),by=('hole',0),orient=ID,color='green')
            tops=list(stem.stud)
        elif level in (5,6,7,9,10,11):
            bars=[m.attach('3004',to=target(-10,z),by=('hole',0),orient=ID,color='dark green' if level<10 else 'bright green') for z in (-10,10)]
            tops=[c for bar in bars for c in bar.stud]
        else:
            stem=m.attach('3003',to=target(-10,-10),by=('hole',0),orient=ID,color='lime')
            tops=list(stem.stud)
    mounts=[]
    for target in tops:
        mounts.append(m.attach('4070',to=target,by=('hole',1),orient=ID,color='green'))
    collar=m.attach('6141',to=mounts[0].open[0],by=('tube',0),color='dark purple')
    brace=m.attach('6141',to=mounts[2].open[0],by=('tube',0),color='dark purple')
    head,join,second_join=flower()
    bloom=m.attach(head,to=collar.stud[0],by=join,orient=spin((1,0,0),90))
    m.validation_contacts=[(brace.stud[0],bloom.connector(second_join))]
    # Small garden details around the broad display foot.
    for x,z in [(-90,-30),(90,30),(-90,30)]:
        plant=m.attach('4727',to=grass.stud.near((x,-32,z)),by=('tube',0),color='bright green')
        m.attach('33291',to=plant.open[0],by=('tube',0),color='dark pink')
    return m


if __name__ == '__main__':
    model=build()
    check(model, contacts=model.validation_contacts)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,str(output / 'preview.png'),az=20,el=15)
    view(model,str(output / 'front.png'),az=-10,el=12)
    view(model,str(output / 'back.png'),az=210,el=25)
