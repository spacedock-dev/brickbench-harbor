"""Dumpster Inferno — a compact, physically connected LEGO vignette."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, measure, check, view


def seat(a, stem, support, xyz, by=0, rotation=ID, color='green', kind='hole'):
    """Seat a part on the closest stud/open stud of its supporting element."""
    studs = (*support.stud, *support.open)
    target = min(studs, key=lambda c: sum((v-w)**2 for v,w in zip(c.at,xyz)))
    return a.attach(stem, to=target, by=(kind,by), orient=rotation, color=color)


def lid():
    a = Assembly('ribbed green lid')
    plate = a.add('3033', color='green')
    bars=[]
    for x in (-60,60):
        bars.append(a.attach('48336', to=plate.hole.near((x-10,8,-50)), by=('stud',0), orient=ID, color='green'))
    # A tiled, ribbed top: five long pressed-metal ribs with a broad front grip.
    for x in (-80,-40,0,40,80):
        rib=seat(a,'3666',plate,(x,0,-50),rotation=spin(UP,90),color='green')
        seat(a,'6636',rib,rib.stud[0].at,rotation=spin(UP,90),color='green')
    for x in (-60,-20,20,60):
        for z in (-40,0,40):
            seat(a,'3069b',plate,(x,0,z-10),rotation=spin(UP,90),color='green')
    seat(a,'6636',plate,(90,0,-50),rotation=spin(UP,90),color='green')
    return a, bars[0].bar[0]


def paper():
    a=Assembly('crumpled white sheet')
    root=a.add('48336',color='white')
    p=seat(a,'3021',root,(-10,0,0),color='white')
    # Alternating facets suggest sharply folded, crumpled paper.
    for i,rot in [(0,0),(2,180),(5,90)]:
        a.attach('54200',to=p.stud[i],by=('hole',0),orient=spin(UP,rot),color='white')
    a.attach('3070b',to=p.stud[4],by=('hole',0),orient=ID,color='white')
    return a,root.bar[0]


def build():
    a=Assembly('Dumpster Inferno')
    base=a.add('3033',color='dark green')
    # Two narrow wheel carriers, four black rubber wheels.
    for x in (-70,70):
        spacer=a.attach('3710',to=base.hole.near((x,8,-30)),by=('stud',0),orient=spin(UP,90),color='black')
        spacer=a.attach('3710',to=spacer.hole[0],by=('stud',0),orient=spin(UP,90),color='black')
        carrier=a.attach('2926',to=spacer.hole[0],by=('open',0),orient=spin(UP,90),color='black')
        for h in carrier.hinge:
            wheel=a.attach('4624',to=h,by=('hinge',0),color='black')
            a.attach('3641',to=wheel.fixed[0],by=('fixed',0),color='black')
    # Six large thin-walled panels leave the bin genuinely hollow.
    panels=[]
    for z,angle in [(-50,180),(50,0)]:
        for x in (-40,40):
            rot=spin(UP,angle)
            # Pick the desired first local stud using the rotation itself.
            dx=30 if angle==180 else -30
            panels.append(seat(a,'4215b',base,(x+dx,0,z),rotation=rot))
    for x,angle in [(-90,90),(90,270)]:
        # Rotate the side panels so their first hole lands on the bottom grid.
        z=-30 if angle==90 else 30
        panels.append(seat(a,'4215b',base,(x,0,z),rotation=spin(UP,angle)))
    corners=[]
    for x in (-90,90):
        for z in (-50,50):
            p=seat(a,'3005',base,(x,0,z),color='dark green')
            p=seat(a,'87087',p,(x,-24,z),rotation=spin(UP,180 if z>0 else 0),color='dark green')
            a.attach('63864',to=p.open[0],by=('hole',1),orient=spin((1,0,0),-90 if z>0 else 90) @ spin(UP,90),color='dark green')
            p=seat(a,'3005',p,(x,-48,z),color='dark green')
            corners.append(p)
    # Rim ties the panels and corner columns together.
    rim=[]
    for z in (-50,50):
        support=next(p for p in corners if abs(p.stud[0].at[0]+90)<.1 and abs(p.stud[0].at[2]-z)<.1)
        rim.append(seat(a,'4477',support,(-90,-72,z),color='green'))
    for x,angle in [(-90,90),(90,270)]:
        support=panels[4 if x<0 else 5]
        rim.append(seat(a,'3710',support,(x,-72,-30 if angle==90 else 30),rotation=spin(UP,angle),color='green'))
    # Side lifting handles.
    for support,angle in [(rim[2],90),(rim[3],270)]:
        seat(a,'48336',support,support.stud[1].at,rotation=spin(UP,angle),color='dark green')
    # Rear hinge clips sit beneath a fully built, raised lid.
    mounts=[]
    for x in (-60,60):
        mounts.append(seat(a,'60470b',rim[0],(x-10,-80,-50),color='dark green'))
    cover,handle=lid()
    a.attach(cover,to=mounts[0].clip[0],by=handle,orient=spin((1,0,0),63),slide=-10)
    # Hidden red pedestals vary the bases of the tongues of fire.
    flames=[(-50,-10,2,'85959','red',-15),(-10,-10,3,'85959','orange',15),
            (30,-10,2,'85959','red',-20),(50,10,2,'69858','orange',0),
            (-60,30,2,'69858','orange',-10),(-30,30,3,'69858','yellow',10),
            (10,30,2,'85959','yellow',-15),(50,30,2,'69858','orange',15),
            (-30,-30,1,'69858','red',0),(10,-30,2,'69858','orange',20)]
    for x,z,height,stem,col,yaw in flames:
        # Snap to the bottom plate's odd stud grid.
        x=round((x+10)/20)*20-10
        p=seat(a,'3062b',base,(x,0,z),color='red',kind='tube')
        for level in range(1,height):
            p=a.attach('3062b',to=p.open[0],by=('tube',0),orient=ID,color='red')
        a.attach(stem,to=p.open[0],by=('post',0),orient=spin(UP,yaw),color=col)
    # An angled, folded white sheet sticks out of the near left corner.
    clip=seat(a,'60470b',rim[1],(-90,-80,50),rotation=spin(UP,180),color='green',by=1)
    sheet,bar=paper()
    a.attach(sheet,to=clip.clip[0],by=bar,orient=spin((1,0,0),35),slide=-10)
    # The familiar little refuse can is on its side next to the dumpster.
    floor=measure(a)[1][1]
    canrot=spin(UP,-25) @ spin((1,0,0),90)
    can=Assembly('overturned rubbish can')
    can.add('2439',pose=canrot,color='light bluish gray')
    low=measure(can)[1][1]
    a.add(can,pose=move(157,floor-low,35))
    return a

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=210, el=25)
