from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view


def globe():
    """Return the globe and its lower locking-hinge connector."""
    g=Assembly('Earth - faceted continents')
    joint=g.add('60471', pose=move(-10,8,0) @ spin(UP,90), color='black')
    cap=g.attach('3004',to=joint.stud[0],by=('hole',0),orient=spin(UP,90),color='dark azure')
    bottom=g.attach('3031', to=cap.stud[0], by=('hole',9), orient=ID, color='blue')
    # Ocean and land slopes form the lower curved ring.
    for side, angle in enumerate((0,90,180,270)):
        r=spin(UP,angle)
        for j,x in enumerate((-20,20) if side%2==0 else (0,)):
            pos=tuple(a+b for a,b in zip(r((x,-48,-30)),(-20,0,0)))
            col=['medium azure','medium azure','lime','medium azure','lime','lime','medium azure','lime'][2*side+j]
            g.add('3660b',pose=move(*pos)@r,color=col)
    g.attach('3003',to=bottom.stud[5],by=('hole',0),orient=ID,color='blue')
    # Equator: staggered land masses rather than uniform colored stripes.
    for z in (-20,20):
        g.add('3001',pose=move(-20,-72,z),color='blue' if z==20 else 'green')
    for side,angle in enumerate((0,90,180,270)):
        r=spin(UP,angle)
        for j,x in enumerate((-20,20) if side%2==0 else (0,)):
            col=[['dark azure','dark green'],['dark azure','dark azure'],['dark green','dark azure'],['dark azure','dark green']][side][j]
            g.add('3004',pose=move(*tuple(a+b for a,b in zip(r((x,-72,-50)),(-20,0,0))))@r,color=col)
    # The upper slopes close the rounded, studded silhouette.
    for side,angle in enumerate((0,90,180,270)):
        r=spin(UP,angle)
        for j,x in enumerate((-20,20) if side%2==0 else (0,)):
            col=[['green','blue'],['blue','lime'],['lime','blue'],['blue','green']][side][j]
            g.add('3039',pose=move(*tuple(a+b for a,b in zip(r((x,-96,-30)),(-20,0,0))))@r,color=col)
    g.add('3003',pose=move(-20,-96,0),color='blue')
    # Recessed supports let the four curved strips seat at both ends.
    for x in (-30,-10,10,30):
        g.add('3023b',pose=move(x-20,-104,0)@spin(UP,90),color='dark azure')
        g.add('93273',pose=move(x-20,-96,0),color='medium azure')
    return g,joint.hinge[0]


def build():
    """Build the tilted Earth and three books from the supplied inventory."""
    m=Assembly('The World of Books')
    floor=m.add('3029',pose=move(20,0,0),color='dark bluish gray')
    for x,z in ((-80,40),(-40,0)):
        m.add('3034',pose=move(x,-8,z),color='light bluish gray')
    # Broad silver foot, with tall open yoke arms around the globe.
    for x in (-150,10):
        m.add('3010',pose=move(x,-32,40) @ spin(UP,90),color='light bluish gray')
        prev=None
        for i in range(3):
            if prev is None:
                prev=m.add('3245c',pose=move(x,-80,60) @ spin(UP,90),color='light bluish gray')
            else:
                prev=m.attach('3245c',to=prev.stud[0],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    shoulder_left=m.add('3010',pose=move(-120,-200,70),color='light bluish gray')
    shoulder_right=m.add('3010',pose=move(0,-200,70),color='light bluish gray')
    crown=m.attach('15254',to=shoulder_left.stud[2],by=('hole',0),orient=ID,color='light bluish gray')
    m.attach('2431',to=crown.stud[1],by=('hole',0),orient=ID,color='light bluish gray')
    pedestal=m.add('3001',pose=move(-80,-32,0),color='dark bluish gray')
    pedestal2=m.attach('3004',to=pedestal.stud[2],by=('hole',0),orient=ID,color='light bluish gray')
    m.attach('3004',to=pedestal.stud[3],by=('hole',0),orient=ID,color='light bluish gray')
    hinge=m.attach('92582',to=pedestal2.stud[0],by=('hole',0),orient=ID,color='black')
    earth,anchor=globe()
    m.attach(earth,to=hinge.hinge[0],by=anchor,orient=spin((0,0,1),22.5))
    # Three separately bound volumes, a larger brown atlas in the middle.
    blue=Assembly('Blue travel guide')
    bluebot=blue.add('3020',color='medium azure')
    page=blue.attach('3004',to=bluebot.stud[0],by=('hole',0),orient=ID,color='tan')
    blue.attach('3004',to=bluebot.stud[4],by=('hole',0),orient=ID,color='tan')
    blue.attach('3010',to=bluebot.stud[1],by=('hole',0),orient=ID,color='medium azure')
    top=blue.attach('3020',to=page.stud[0],by=('hole',0),orient=ID,color='medium azure')
    first=m.attach(blue,to=floor.stud.near((70,0,-10)),by=bluebot.hole[0],orient=ID)
    # Cream pages sit between thin brown atlas covers.
    brown=Assembly('Brown atlas')
    bot=brown.add('3795',color='reddish brown')
    page=brown.attach('3001',to=bot.stud[0],by=('hole',0),orient=ID,color='tan')
    for index in (8,9):
        brown.attach('3004',to=bot.stud[index],by=('hole',0),orient=ID,color='tan')
    browntop=brown.attach('3795',to=page.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    second=m.attach(brown,to=first.connector(top.stud[0]),by=bot.hole[2],orient=ID)
    red=Assembly('Red volume')
    redbot=red.add('3710',color='orange')
    red.add('3710',pose=move(0,0,20),color='orange')
    for x in (-20,20):
        red.add('2877',pose=move(x,-24,0),color='white')
    for x in (-20,20):
        red.add('3004',pose=move(x,-24,20),color='red')
    # Four smooth red wedges make a compact hardback cover.
    for z in (0,20):
        for x in (-20,20):
            red.add('85984',pose=move(x,-24,z)@(spin(UP,180) if x==20 else ID),color='red')
    m.attach(red,to=second.connector(browntop.stud[2]),by=redbot.hole[0],orient=ID)
    # Silver tiles finish the unused right-hand edge of the wide plinth.
    for z in (-30,30):
        m.attach('87079',to=floor.stud.near((70,0,z)),by=('hole',0 if z>0 else 1),orient=ID,color='light bluish gray')
    return m

if __name__=='__main__':
    model=build()
    crown = next(p for p in model.children if p.what == '15254')
    right_shoulder = next(p for p in model.children
                          if p.what == '3010' and p.pose.t == (0.0, -200.0, 70.0))
    check(model, contacts=[(crown.hole[1], right_shoulder.stud[1])])
    folder = Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model, folder / 'preview.png', az=25, el=20)
