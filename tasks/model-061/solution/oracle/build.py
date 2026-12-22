"""Golden Grin — a six-petal flower on a small patch of earth."""
from math import sin, cos, atan2, acos, hypot, radians, degrees
from pathlib import Path

from brickagent import Assembly, ID, UP, spin, check, view


def flower_head():
    h = Assembly('Golden flower head')
    hub = h.add('11213', color='yellow')
    # Two stud swivels locate each convex petal on an exact sixfold circle.
    # The short outer link is hidden behind the petal and the white face.
    for angle, root in [(0,(50,10)), (60,(30,30)), (120,(-30,30)),
                        (180,(-50,-10)), (240,(-30,-30)), (300,(30,-30))]:
        theta=radians(angle)
        tip=(130*cos(theta),130*sin(theta))
        dx,dz=tip[0]-root[0],tip[1]-root[1]
        distance=hypot(dx,dz)
        phi=atan2(dz,dx)+acos((distance**2+80**2-20**2)/(2*distance*80))
        elbow=(root[0]+80*cos(phi),root[1]+80*sin(phi))
        psi=atan2(tip[1]-elbow[1],tip[0]-elbow[0])
        arm=h.attach('78329',to=hub.stud.near((root[0],0,root[1])),
                     by=('hole',0),orient=spin(UP,degrees(phi)),color='yellow')
        link=h.attach('3023',to=arm.stud[-1],by=('hole',0),
                      orient=spin(UP,degrees(psi)),color='yellow')
        stalk=h.attach('3062b',to=link.stud[-1],by=('tube',0),color='yellow',orient=ID)
        cap=h.attach('44375b',to=stalk.open[0],by=('tube',0),orient=ID,color='yellow')
        h.attach('14769',to=cap.stud[0],by=('hole',0),orient=ID,color='yellow')
    riser = h.attach('3003', to=hub.stud.near((-10,0,-10)), by=('hole',0), color='white')
    riser = h.attach('3003', to=riser.stud[0], by=('hole',0), color='white')
    riser = h.attach('3022', to=riser.stud[0], by=('hole',0), color='white')
    face = h.attach('74611', to=riser.stud[0], by=('hole',21), color='white', orient=ID)
    # Broad smile, made from two smooth quarter-circle tiles.
    h.attach('79393', to=face.stud.near((30,-64,-30)), by=('hole',1), orient=ID, color='black')
    h.attach('79393', to=face.stud.near((-30,-64,-30)), by=('hole',1),
             orient=spin(UP,270), color='black')
    for x in [-30,30]:
        h.attach('98138', to=face.stud.near((x,-64,30)), by=('tube',0), color='black')
    # White rim keeps a crisp circular outline.
    for ang in [0,90,180,270]:
        p=spin(UP,ang)
        # Connector 2 is at (50,-50); use its rotated location.
        r=radians(ang)
        x=50*cos(r)+50*sin(r)
        z=50*sin(r)-50*cos(r)
        h.attach('27507', to=face.stud.near((x,-64,z)), by=('hole',2), orient=p, color='white')
    # Smooth white inset inside the enormous U-shaped grin.
    h.attach('27925',to=face.stud.near((10,-64,-30)),by=('hole',0),orient=ID,color='white')
    h.attach('27925',to=face.stud.near((-30,-64,-10)),by=('hole',0),orient=spin(UP,270),color='white')
    h.attach('14769',to=face.stud.near((-10,-64,-10)),by=('hole',0),orient=ID,color='white')
    h.attach('3069b',to=face.stud.near((-10,-64,30)),by=('hole',0),orient=ID,color='white')
    for x in [-30,30]:
        h.attach('3070b',to=face.stud.near((x,-64,10)),by=('hole',0),orient=ID,color='white')
    return h, hub.hole[10]


def build():
    """Return the complete, connected 87-piece display model."""
    m=Assembly('Golden Grin')
    soil=m.add('74611', color='dark brown')
    top=m.attach('11213', to=soil.stud.near((-10,0,-10)), by=('hole',10), color='reddish brown')
    stem=m.attach('6143',to=top.stud.near((-10,-8,-10)),by=('hole',0),color='green')
    for _ in range(4):
        stem=m.attach('6143',to=stem.stud[0],by=('hole',0),color='green')
    # Pointed leaves: side studs put the foliage in the flower's face plane.
    leafmount=m.attach('87087',to=stem.stud[2],by=('hole',0),color='green')
    spacer=m.attach('3005',to=leafmount.open[0],by=('hole',0),orient=spin((1,0,0),90),color='green')
    leaf=m.attach('22391',to=spacer.stud[0],by=('hole',7),orient=spin((1,0,0),90)@spin(UP,130),color='green')
    m.attach('3069b',to=leaf.stud[0],by=('hole',0),orient=spin((1,0,0),90)@spin(UP,130),color='green')
    # Complete the 2x2 stem course around the side-stud brick.
    for i in [0,1,3]:
        m.attach('3005',to=stem.stud[i],by=('hole',0),color='green')
    stem=m.attach('6143',to=leafmount.stud[0],by=('hole',2),color='green')
    leafmount2=m.attach('87087',to=stem.stud[0],by=('hole',0),color='green')
    spacer=m.attach('3005',to=leafmount2.open[0],by=('hole',0),orient=spin((1,0,0),90),color='green')
    leaf=m.attach('22391',to=spacer.stud[0],by=('hole',4),orient=spin((1,0,0),90)@spin(UP,-130),color='green')
    m.attach('3069b',to=leaf.stud[0],by=('hole',0),orient=spin((1,0,0),90)@spin(UP,-130),color='green')
    for i in [1,2,3]:
        m.attach('3005',to=stem.stud[i],by=('hole',0),color='green')
    stem=m.attach('6143',to=leafmount2.stud[0],by=('hole',0),color='green')
    # A small forward bend is held by a classic 1x2 hinge.
    hinge=m.attach('3937',to=stem.stud[0],by=('hole',0),color='green')
    elbow=m.attach('3938',to=hinge.hinge[0],by=('hinge',0),orient=spin((1,0,0),12),color='green')
    upper=spin((1,0,0),12)
    stem=m.attach('6143',to=elbow.open[0],by=('hole',0),orient=upper,color='green')
    for _ in range(5):
        stem=m.attach('6143',to=stem.stud[0],by=('hole',0),orient=upper,color='green')
    mount=m.attach('22885',to=stem.stud[0],by=('hole',0),orient=upper,color='green')
    head, socket=flower_head()
    m.attach(head,to=mount.open[0],by=socket,orient=upper@spin((1,0,0),90))
    # Loose-looking earth texture is firmly studded to the patch.
    for x,z,c in [(-50,-10,'dark brown'),(50,10,'dark brown'),(-30,30,'dark tan'),(30,-30,'dark brown'),(-10,50,'dark brown'),(10,-50,'dark tan')]:
        m.attach('98138',to=top.stud.near((x,-8,z)),by=('tube',0),color=c)
    return m

if __name__ == '__main__':
    output=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=15,el=12)
