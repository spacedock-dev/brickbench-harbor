"""Chomper Bloom: a spotted, potbellied carnivorous flower."""
from math import atan2, degrees
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, compatible, check, view, parts

FRONT = spin((1, 0, 0), 90)

def mount(a, stem, x=0, y=0, z=0, color='green', rot=ID):
    """Seat the requested pose through an exact stud connection."""
    pose = move(x,y,z) @ rot
    source = Assembly('source').add(stem, pose=pose)
    for typ in ('hole','tube','post'):
        for c in source.connectors(typ):
            for p in reversed(a.children):
                if isinstance(p.what, Assembly):
                    continue
                for target in (*p.stud, *p.open):
                    if compatible(target,c) and sum((u-v)**2 for u,v in zip(target.at,c.at))<1e-10:
                        placed = a.attach(stem, to=target, by=(typ,source.connectors(typ).index(c)), orient=rot, color=color)
                        if sum((u-v)**2 for u,v in zip(placed.pose.t,pose.t))>1e-8:
                            raise ValueError(('Unexpected seating', stem, pose, placed.pose))
                        return placed
    raise ValueError(('No support',stem,(x,y,z)))

def petal():
    a=Assembly('golden_petal')
    p=a.add('3565',color='yellow')
    return a,p.hole[0]

def flower_head():
    a=Assembly('spotted_flower_head')
    corners=[(60,60,90),(-60,60,180),(-60,-60,270),(60,-60,0)]
    backing=[]
    for x,z,angle in corners:
        backing.append(a.add('6003',pose=move(x,0,z) @ spin(UP,angle),color='yellow'))
    mount(a,'3035',0,-8,0,'red')
    mount(a,'3035',0,-16,0,'red',spin(UP,90))
    mount(a,'3001',0,-40,0,'red')
    unit,root=petal()
    for x,z in [(30,110),(90,90),(110,30),(110,-30),(90,-90),(30,-110),(-30,-110),(-90,-90),(-110,-30),(-110,30),(-90,90),(-30,110)]:
        target=min((c for p in backing for c in p.stud),key=lambda c:sum((u-v)**2 for u,v in zip(c.at,(x,0,z))))
        assert sum((u-v)**2 for u,v in zip(target.at,(x,0,z)))<1e-8,(x,z,target.at)
        raiser=a.attach('6141',to=target,by=('tube',0),orient=ID,color='yellow')
        a.attach(unit,to=raiser.stud[0],by=root,orient=spin(UP,degrees(atan2(x,-z))))
    for y in (-48,-56):
        for x,z,angle in corners:
            mount(a,'6003',x,y,z,'red',spin(UP,angle))
    # Circular lips enclose a deep round mouth, with twelve radial fangs.
    mount(a,'74611',0,-64,0,'black')
    mount(a,'7212',0,-72,0,'black')
    for angle in (0,90,180,270):
        lip=mount(a,'48092',0,-88,0,'green',spin(UP,angle))
        for c in lip.stud:
            x,_,z=c.at
            angle_to_centre=(-90 if x>0 else 90) if abs(x)>60 else ((0 if z>0 else 180) if abs(z)>60 else degrees(atan2(-x,z)))
            mount(a,'49668',x,-96,z,'white',spin(UP,angle_to_centre))
        mount(a,'27507',0,-104,0,'green',spin(UP,angle))
    # White spots in two sizes follow the exposed red crown.
    for x,z in [(-90,90),(90,90),(-90,-90),(90,-90)]:
        mount(a,'6141',x,-64,z,'red')
        mount(a,'14769',x,-72,z,'white')
    for x,z in [(-10,110),(30,110),(-110,30),(110,-10),(-30,-110),(10,-110),(-90,-30),(90,30)]:
        mount(a,'98138',x,-64,z,'white')
    # Tile the exposed red skin; the round spot mounts stay accessible.
    spotted={(-90,90),(90,90),(-90,-90),(90,-90),(-10,110),(30,110),(-110,30),(110,-10),(-30,-110),(10,-110),(-90,-30),(90,30)}
    for p in tuple(a.children):
        if p.what!='6003' or abs(p.pose.t[1]+56)>1e-8:
            continue
        for stud in p.stud:
            x,y,z=stud.at
            edge_dist=(max(abs(x)-10,0)**2+max(abs(z)-10,0)**2)**0.5
            fits_corner=(max(abs(x)+10-40,0)**2+max(abs(z)+10-40,0)**2)**0.5<=80+1e-8
            if edge_dist>=80-1e-8 and fits_corner and (x,z) not in spotted:
                a.attach('3070b',to=stud,by=('hole',0),orient=ID,color='red')
    back_hole=min((c for p in backing for c in p.hole),key=lambda c:sum((u-v)**2 for u,v in zip(c.at,(-10,8,10))))
    reverse=a.attach('52107',to=back_hole,by=('open',1),orient=FRONT,color='red')
    back_rot=spin((1,0,0),180)
    adapter=a.attach('3022',to=reverse.open[0],by=('hole',1),orient=back_rot,color='red')
    adapter=a.attach('3022',to=adapter.stud[0],by=('hole',0),orient=back_rot,color='red')
    dome=a.attach('50990b',to=adapter.stud[0],by=('hole',0),orient=back_rot,color='red')
    a.attach('14769',to=dome.stud[0],by=('hole',0),orient=spin((1,0,0),180),color='white')
    return a


def leaf_arm():
    a=Assembly('leaf_arm')
    joint=a.add('14418',pose=spin(UP,180),color='green')
    leaf=mount(a,'2518',0,-8,0,'green')
    for c in leaf.open:
        a.attach('98138',to=c,by=('tube',0),orient=ID,color='dark green')
    return a,joint.ball[0]

def build():
    a=Assembly('Chomper Bloom')
    # Two spreading roots, each ending in three woody toes.
    for x in (-40,40):
        a.add('3020',pose=move(x,-8,0) @ spin(UP,90),color='dark brown')
        mount(a,'27261',x,-16,-30,'dark brown')
        mount(a,'3941',x,-32,0,'olive green')
        mount(a,'3941',x,-56,0,'green')
    # The two trouser legs are unified by their hem and waistband.
    mount(a,'3032',0,-64,0,'red')
    trouser_faces={}
    trouser_sides={}
    for y in (-88,-112):
        for z,turn in [(-30,0),(30,180)]:
            trouser_faces[y,z]=[mount(a,'11211',x,y,z,'red',spin(UP,turn)) for x in (-40,0,40)]
        for z in (-10,10):
            mount(a,'3010',0,y,z,'red')
            for sign in (-1,1):
                trouser_sides[y,z,sign]=mount(a,'87087',sign*50,y,z,'red',spin(UP,sign*90))
    for z,face_rot in [(-30,FRONT),(30,spin((1,0,0),-90))]:
        for y,i in [(-112,0),(-88,1)]:
            for p in trouser_faces[y,z]:
                dot=a.attach('6141',to=p.open[i],by=('tube',0),orient=face_rot,color='red')
                a.attach('98138',to=dot.stud[0],by=('tube',0),orient=face_rot,color='white')
    for sign in (-1,1):
        for y,z in [(-112,10),(-88,-10)]:
            p=trouser_sides[y,z,sign]
            side_rot=spin((0,0,1),sign*90)
            dot=a.attach('6141',to=p.open[0],by=('tube',0),orient=side_rot,color='red')
            a.attach('98138',to=dot.stud[0],by=('tube',0),orient=side_rot,color='white')
    mount(a,'3032',0,-120,0,'dark green')
    # A round core, enclosed by two smooth, convex belly shells.
    mount(a,'6222',0,-144,0,'green')
    mount(a,'6222',0,-168,0,'green')
    mount(a,'3958',0,-176,0,'green')
    mount(a,'6222',0,-200,0,'green')
    mount(a,'3031',0,-208,0,'green')
    mount(a,'3031',0,-216,0,'green')
    mount(a,'22885',0,-216,-50,'green')
    mount(a,'22885',0,-216,50,'green',spin(UP,180))
    # Four large dome quarters make a pronounced, rounded potbelly.
    belly_quarters=[]
    for angle in (0,90,180,270):
        r=FRONT @ spin(UP,angle)
        x,dy,_=r((10,0,-10))
        belly_quarters.append(mount(a,'49612',x,-196+dy,-124,'green',r))
    mount(a,'3022',0,-196,68,'green',spin((1,0,0),-90))
    mount(a,'3022',0,-196,76,'green',spin((1,0,0),-90))
    mount(a,'3961',0,-196,84,'green',spin((1,0,0),-90))
    centre=a.attach('18674',to=belly_quarters[0].stud[0],by=('hole',2),orient=FRONT,color='green')
    a.attach('98138',to=centre.open[0],by=('tube',0),orient=FRONT,color='dark green')
    # Twelve curved side panels give the belly real volume in three dimensions.
    for sign in (-1,1):
        side_frame=spin((0,0,1),sign*90) @ spin(UP,sign*90)
        for z in (-40,0,40):
            mount(a,'22885',sign*50,-216,z,'green',spin(UP,sign*90))
            mount(a,'3022',sign*68,-196,z,'green',side_frame)
            mount(a,'3022',sign*76,-196,z,'green',side_frame)
            mount(a,'93606',sign*84,-236,z,'green',side_frame @ spin(UP,180))
            mount(a,'93606',sign*84,-156,z,'green',side_frame)
    mount(a,'3958',0,-224,0,'green')
    # A short thick stem carries the flower's hidden SNOT mount.
    for angle in (0,90,180,270):
        r=spin(UP,angle)
        x,_,z=r((10,0,-10))
        mount(a,'88293',x,-272,z,'green',r)
    mount(a,'3022',0,-280,0,'green')
    mount(a,'3034',0,-288,0,'green')
    arm,ball=leaf_arm()
    for x,turn,tilt in [(60,0,-12),(-60,180,12)]:
        joint=mount(a,'22890',x,-296,10,'green',spin(UP,turn))
        orient=spin((0,0,1),tilt) @ FRONT @ spin(UP,turn)
        a.attach(arm,to=joint.ball[0],by=ball,orient=orient)
    for y in (-312,-336,-360):
        mount(a,'3941',0,y,0,'green')
    mount(a,'3022',0,-368,0,'green')
    holder=mount(a,'11211',0,-392,-10,'green')
    head=flower_head()
    source=min((c for p in head.children if not isinstance(p.what,Assembly) for c in p.hole),key=lambda c:sum((u-v)**2 for u,v in zip(c.at,(-10,8,-90))))
    assert source.at==(-10.,8.,-90.),source.at
    a.attach(head,to=holder.open[0],by=source,orient=FRONT)
    assert len(parts(a)) <= 400
    return a

if __name__ == '__main__':
    model=build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=15, el=12)
