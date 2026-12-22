"""The Golden Offering — a sculptural spirit display, built from LEGO parts."""
from pathlib import Path
from brickagent import (Assembly, ID, UP, move, spin, connectors, placement,
                        NoMate, check, view, parts)

X=(1,0,0)
FRONT=spin(X,90)

def seated(a, stem, pose, color='black'):
    """Attach at an authored grid position when a matching stud is available."""
    for hole in connectors(stem):
        if hole.type not in ('hole','tube','post'): continue
        hp=pose(hole.at)
        for p in reversed(a.children):
            if isinstance(p.what, Assembly): continue
            for typ in ('stud','open'):
                for stud in p.connectors(typ):
                    if sum((u-v)**2 for u,v in zip(hp,stud.at))<1e-8:
                        try:
                            fitted=placement(stud,hole,orient=pose)
                        except NoMate: continue
                        if sum((u-v)**2 for u,v in zip(fitted.t,pose.t))<1e-8:
                            return a.attach(stem,to=stud,by=hole,orient=pose,color=color)
    return a.add(stem,pose=pose,color=color)

def panel(name, height, width=4, tiles=True):
    a=Assembly(name)
    stem={(4,6):'3032',(4,2):'3020',(2,6):'3795',(2,2):'3022'}[(width,height)]
    backing=a.add(stem,pose=(ID if height==2 else spin(UP,90)),color='black')
    if tiles:
        remaining={(x,z) for x in range(-width*10+10,width*10,20)
                   for z in range(-height*10+10,height*10,20)}
        if name=='cloak_0_0': remaining-={(-30,50),(30,50)}
        for x in range(-width*10+20,width*10,40):
            for z in range(-height*10+20,height*10,40):
                cells={(x+dx,z+dz) for dx in [-10,10] for dz in [-10,10]}
                if cells<=remaining:
                    seated(a,'3068b',move(x,-8,z),'black')
                    remaining-=cells
        for x,z in sorted(remaining): seated(a,'3070b',move(x,-8,z),'black')
    return a,backing

def mask():
    a=Assembly('white_oval_mask')
    backing=a.add('3035',pose=spin(UP,90),color='black')
    # The corners turn in the native X/Z canvas before the whole mask is stood up.
    # corner round's solid corner is at (-10,+10), its round corner at (+30,-30).
    for angle,x,z in [(90,10,50),(180,-10,50),(270,-10,-50),(0,10,-50)]:
        seated(a,'27925',move(x,-8,z)@spin(UP,angle),'white')
    for x in [-20,20]:
        seated(a,'15573',move(x,-8,10),'white')
        seated(a,'98138',move(x,-16,10),'black')
    seated(a,'15573',move(0,-8,-30),'white')
    seated(a,'98138',move(0,-16,-30),'black')
    for z in [-30,-10,30]:
        for x in [-30,-10,10,30]:
            col='white'; stem='3070b'
            if abs(x)==30 and z in [-30,-10,30]: col='dark purple'
            if z==-30 and abs(x)==10: continue
            seated(a,stem,move(x,-8,z),col)
    for z,angle in [(50,180),(-50,0)]:
        seated(a,'1748',move(0,-8,z)@spin(UP,angle),'white')
    return a,backing.hole.near((-30,8,-10))

def spirit():
    a=Assembly('leaning_black_spirit')
    foot=a.add('44301',pose=move(10,0,0)@spin(UP,90),color='black')
    seated(a,'3022',move(0,-8,0))
    for i in range(3): seated(a,'3003',move(0,-32-24*i,0))
    corners={}
    for x,z,angle in [(10,-10,0),(-10,-10,-90),(-10,10,180),(10,10,90)]:
        corners[x,z]=seated(a,'26604',move(x,-104,z)@spin(UP,angle))
    # Stand the curved shell off its core by two plates. The shallow end is at the tail.
    shell_mounts=[(corners[-10,-10].open[1],FRONT),
                  (corners[10,10].open[1],spin(X,-90)@spin(UP,180)),
                  (corners[10,-10].open[1],spin((0,0,1),90)@spin(UP,90)),
                  (corners[-10,10].open[1],spin((0,0,1),-90)@spin(UP,-90))]
    for target,ori in shell_mounts:
        p=a.attach('3023',to=target,by=('hole',0),orient=ori,color='black')
        p=a.attach('3023',to=p.stud[0],by=('hole',0),orient=ori,color='black')
        a.attach('93606',to=p.stud[0],by=('hole',0),orient=ori,color='black')
    mounts=[]; side_mounts={}
    for i in range(11):
        y=-128-24*i
        if i in [2,7,9]:
            for z in [-10,10]:
                seated(a,'3004',move(0,y,z))
                for side in [-1,1]:
                    b=seated(a,'87087',move(side*30,y,z)@spin(UP,90*side))
                    side_mounts[i,side,z]=b
            mounts.append(None)
        else:
            stem='30414' if i in [0,5,10] else '3010'
            f=seated(a,stem,move(0,y,-10))
            b=seated(a,stem,move(0,y,10)@spin(UP,180))
            mounts.append((f,b))
    seated(a,'3020',move(0,-376,0))
    seated(a,'3020',move(0,-384,0))
    for x in [-20,20]: seated(a,'15068',move(x,-384,0),'black')
    for j,height in [(0,6),(5,6),(10,2)]:
        for side in [0,1]:
            unit,back=panel('cloak_%s_%s'%(j,side),height,tiles=(side==1 or j==0))
            orient=FRONT if side==0 else spin(X,-90)@spin(UP,180)
            ref=back.hole.near((-30,8,-height*10+10))
            a.attach(unit,to=mounts[j][side].open[0],by=ref,orient=orient,color='black')
    # Side panels hide the structural core and give the robe an uninterrupted skin.
    for side in [-1,1]:
        orient=spin((0,0,1),90*side)@spin(UP,90*side)
        for j,height in [(2,6),(7,2)]:
            unit,back=panel('side_%s_%s'%(side,j),height,2)
            a.attach(unit,to=side_mounts[j,side,-10].open[0],by=back.hole.near((-10*side,8,-height*10+10)),orient=orient,color='black')
        dome_ori=orient@spin(UP,180)
        target=side_mounts[9,side,10*side].open[0]
        p=a.attach('3023',to=target,by=('hole',0),orient=dome_ori,color='black')
        p=a.attach('3023',to=p.stud[0],by=('hole',0),orient=dome_ori,color='black')
        a.attach('93606',to=p.stud[0],by=('hole',0),orient=dome_ori,color='black')
        # A curved crown turns the silhouette inward above the mask.
    m,ref=mask()
    # Face is seated on the upper front panel, which supplies a regular 20 LDU grid.
    # Find the front middle panel definition and its outward stud at the face lower edge.
    face_canvas=next(p for p in a.children if isinstance(p.what,Assembly) and p.what.name=='cloak_5_0')
    backing=face_canvas.what.children[0]
    target=face_canvas.connector(backing.stud.near((-30,0,10)))
    a.attach(m,to=target,by=ref,orient=FRONT,color='white')
    palms=[]
    for side in [-1,1]:
        # Shoulder anchors through the panel at its two outer edges.
        arm_canvas=next(p for p in a.children if isinstance(p.what,Assembly) and p.what.name=='cloak_0_0')
        arm_back=arm_canvas.what.children[0]
        target=arm_canvas.connector(arm_back.stud.near((side*30,0,50)))
        anchor=a.attach('15573',to=target,by=('hole',2 if side<0 else 0),orient=FRONT,color='black')
        shoulder=a.attach('32828',to=anchor.open[0],by=('tube',0),orient=FRONT@spin(UP,180 if side<0 else 0),color='black')
        arm=a.attach('30377',to=shoulder.bar[0],by=('clip',0),orient=spin(X,-40),slide=-0.56905,color='black')
        elbow=a.attach('4697b',to=arm.clip[1],by=('bar',0),orient=spin(UP,90*side),color='black')
        fore=a.attach('30377',to=elbow.bar[1],by=('clip',0),orient=spin(X,-105),slide=-1.5,color='black')
        palm=a.attach('2540',to=fore.clip[1],by=('bar',1),orient=spin(UP,180),color='black')
        palms.append(palm)
    cup=a.attach('3032',to=palms[0].stud[0],by=('hole',7),orient=ID,color='black')
    # A central, two-tier mound rests across both cupped hands.
    for x in [-40,0,40]:
        for z in [-30,30]:
            # Two-stud jumpers center the irregular rocks across the palms.
            source=cup.stud.near((cup.pose.t[0]+x-10,cup.pose.t[1],cup.pose.t[2]+z))
            j=a.attach('15573',to=source,by=('hole',0),orient=ID,color='pearl gold')
            support=j.open[0]
            if z==30:
                column=a.attach('6141',to=support,by=('tube',0),color='pearl gold')
                support=column.stud[0]
            a.attach('35646',to=support,by=('tube',0),yaw=x+z,color='pearl gold')
    for x in [-20,20]:
        source=cup.stud.near((cup.pose.t[0]+x-10,cup.pose.t[1],cup.pose.t[2]-10))
        j=a.attach('15573',to=source,by=('hole',0),orient=ID,color='pearl gold')
        riser=a.attach('6141',to=j.open[0],by=('tube',0),color='pearl gold')
        a.attach('35646',to=riser.stud[0],by=('tube',0),yaw=x*2,color='pearl gold')
    for x in [-50,50]:
        c=cup.stud.near((cup.pose.t[0]+x,cup.pose.t[1],cup.pose.t[2]-10))
        a.attach('98138',to=c,by=('tube',0),color='pearl gold')
    return a,foot.hinge[0]

def build():
    a=Assembly('The_Golden_Offering')
    a.add('91405',color='dark bluish gray')
    # An inset floor and smooth border give the sculpture a finished display plinth.
    for x in [-60,60]:
        for z in [-60,60]: seated(a,'3958',move(x,-8,z),'dark tan')
    for z in [-140,140]:
        for x in [-120,-40,40,120]: seated(a,'87079',move(x,-8,z),'dark bluish gray')
    for x in [-140,140]:
        for z in [-80,0,80]: seated(a,'87079',move(x,-8,z)@spin(UP,90),'dark bluish gray')
    # Rear pedestal hides and braces the leaning hinge.
    seated(a,'3001',move(0,-32,60),'black')
    seated(a,'3020',move(0,-40,60),'black')
    h=seated(a,'44302',move(10,-48,60)@spin(UP,-90),'black')
    seated(a,'3068b',move(-20,-48,60),'black')
    seated(a,'3069b',move(30,-48,60)@spin(UP,90),'black')
    body,ref=spirit()
    a.attach(body,to=h.hinge[0],by=ref,orient=spin(X,10),color='black')
    # Actual faceted nugget pieces scatter out below the offered heap.
    for x,z,ang in [(-90,-70,10),(-50,-90,45),(-10,-70,5),(30,-90,80),(70,-50,120),(-70,-30,70),(10,-30,150),(50,-10,200),(-30,-10,25),(-10,-110,220),(90,-90,30)]:
        p=seated(a,'3024',move(x,-16,z),'dark tan')
        a.attach('35646',to=p.stud[0],by=('tube',0),yaw=ang,color='pearl gold')
    # Small coins brighten the spill, without competing with the golden rocks.
    for x,z in [(-90,-110),(50,-110),(90,-30),(-50,-50),(30,-50),(-110,-90)]:
        p=seated(a,'3024',move(x,-16,z),'dark tan')
        a.attach('98138',to=p.stud[0],by=('tube',0),color='pearl gold')
    # Tile the floor around each exposed anchor. Use larger tiles where the spill leaves room.
    occupied=set()
    for p in a.children:
        if isinstance(p.what,Assembly): continue
        if p.what in ('3024','3001'):
            for h in p.hole:
                if abs(h.at[1]+8)<1e-8: occupied.add((round(h.at[0]),round(h.at[2])))
    for x in [-100,-60,-20,20,60,100]:
        for z in [-100,-60,-20,20,60,100]:
            cells={(x+dx,z+dz) for dx in [-10,10] for dz in [-10,10]}
            if not (cells & occupied):
                seated(a,'3068b',move(x,-16,z),'dark tan')
            else:
                for px,pz in sorted(cells-occupied):
                    seated(a,'3070b',move(px,-16,pz),'dark tan')
    assert len(parts(a))<=400
    return a

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model, str(output/'preview.png'),az=25,el=18)
