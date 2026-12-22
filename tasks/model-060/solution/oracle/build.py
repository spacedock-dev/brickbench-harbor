"""The School on the Table — a brick-built vignette, in native LDraw units."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view, parts

X = (1, 0, 0)
Z = (0, 0, 1)
FRONT = spin(X, 90)  # ordinary plates/tile surfaces face toward -Z


def put(a, stem, x, y, z, color, rot=ID):
    """Seat a part at an exact planned grid location, recording a stud join when present."""
    pose = move(x, y, z) @ rot
    holes = [c for c in connectors(stem) if c.kind == 'hole']
    for old in reversed(a.children):
        if isinstance(old.what, Assembly):
            continue
        targets = (*old.stud, *old.open)
        for h in holes:
            hp = pose(h.at)
            for s in targets:
                if compatible(s, h) and sum((u-v)**2 for u,v in zip(hp, s.at)) < 1e-12:
                    if sum((u-v)**2 for u,v in zip(pose.dir(h.axis), s.axis)) < 1e-12:
                        return a.attach(stem, to=s, by=h, orient=rot, color=color)
    return a.add(stem, pose=pose, color=color)


def school():
    a = Assembly('Classical school miniature')
    base = put(a, '3033', 0, 0, 0, 'dark green')
    # Two very shallow, broad, pale stone steps.
    put(a, '3832', 0, -8, -40, 'light bluish gray')
    put(a, '3034', 0, -16, -20, 'tan')
    put(a, '3034', 0, -16, 20, 'tan')
    put(a, '4162', 0, -16, -50, 'light bluish gray')
    for x in [-90,90]:
        for z in [-50,-30]:
            put(a, '3070b', x, -16, z, 'light bluish gray')
    for x in [-50,-10,10,50]:
        put(a, '3070b', x, -24, -30, 'tan')
    # The building is deliberately small: two brick courses and four narrow columns.
    for y in [-40, -64]:
        put(a, '3001', -40, y, 20, 'tan')
        put(a, '3001', 40, y, 20, 'tan')
    # Recessed blue-black window faces on the front, with an oak central door.
    for x, col in [(-70,'tan'),(-50,'trans dark blue'),(-30,'tan'),(-10,'reddish brown'),
                   (10,'reddish brown'),(30,'tan'),(50,'trans dark blue'),(70,'tan')]:
        put(a, '3005', x, -40, -10, col)
        put(a, '3005', x, -64, -10, col)
    for x in [-70, -30, 30, 70]:
        put(a, '6141', x, -24, -30, 'white')
        put(a, '3062b', x, -48, -30, 'white')
        put(a, '3062b', x, -72, -30, 'white')
        put(a, '6141', x, -80, -30, 'white')
    put(a, '3034', 0, -72, 20, 'tan')
    put(a, '3034', 0, -80, 20, 'tan')
    put(a, '3033', 0, -88, 0, 'white')
    # Smooth exposed cornice; a single hidden stud retains the displaced roof.
    for z in [-50, 50]:
        put(a, '6636', -40, -96, z, 'tan')
        put(a, '2431', 60, -96, z, 'tan')
    for x in [-90,90]:
        put(a, '2431', x, -96, 0, 'tan', spin(UP,90))
    pivot = put(a, '6141', 10, -96, 10, 'tan')
    roof, anchor = roof_unit()
    a.attach(roof, to=pivot.stud[0], by=anchor, orient=spin(UP, 17))
    return a, base.hole[0]


def roof_unit():
    r = Assembly('Roof knocked askew')
    deck = put(r, '3033', 0, 0, 0, 'tan')
    # Long low-pitched roof, with a cream classical gable facing the viewer.
    for z in [-40,0,40]:
        col = 'tan' if z == -40 else 'sand blue'
        put(r, '30363', -30, -24, z, col, spin(UP,-90))
        put(r, '30363', 30, -24, z, col, spin(UP,90))
        if z == -40:
            clock_holder = put(r, '11211', 0, -24, -50, col)
            put(r, '3004', 0, -24, -30, col)
        else:
            put(r, '3003', 0, -24, z, col)
        put(r, '3068b', 0, -32, z, 'sand blue')
    # School clock in the pediment.
    r.attach('98138p2r', to=clock_holder.open[0], by=('tube',0), orient=FRONT, color='white')
    return r, deck.hole[22]  # off-centre support shifts the roof as well as skewing it


def table():
    t = Assembly('Broad wooden display table')
    first = None
    for x in [-200,40]:
        for z in [-120,40]:
            foot = put(t, '3003', x, -24, z, 'dark brown')
            if first is None: first=foot
            for y in [-48,-72,-96]:
                put(t, '3003', x, y, z, 'dark brown')
    # Long bearers bind all legs to a substantial table top.
    for z in [-120,40]:
        put(t, '4282', -80, -104, z, 'reddish brown')
    label_left=put(t, '30414', -140, -104, -150, 'reddish brown')
    label_right=put(t, '11211', -80, -104, -150, 'reddish brown')
    letters=['s','c','h','o','o','l']
    for letter, stud in zip(letters, (*label_left.open,*label_right.open)):
        t.attach('3070bpt'+letter, to=stud, by=('hole',0), orient=FRONT, color='black')
    for x in [-200,-80,40]:
        put(t, '3028', x, -112, -40, 'reddish brown', spin(UP,90))
    # Smooth tabletop fitted around the ten by six miniature plinth.
    for x in [-200,-80,40]:
        for z in [-150,-130,-110,30,50,70]:
            put(t, '6636', x, -120, z, 'dark tan')
    for z in [-80,-40,0]:
        put(t, '3068b', -240, -120, z, 'dark tan')
    put(t, '10202', 40, -120, -40, 'dark tan')
    mini, anchor = school()
    # Planned school centre (-120,-120,-40), seated on the table's studs.
    # Resolve the exact table stud without relying on placement numbering.
    candidates = [s for p in t.children if not isinstance(p.what,Assembly) for s in p.stud
                  if sum((u-v)**2 for u,v in zip(s.at,(-210,-112,-90))) < 1e-12]
    t.attach(mini, to=candidates[0], by=anchor, orient=ID)
    return t, first.hole[0]


def open_hand():
    h = Assembly('Open palm with spread fingers')
    palm = put(h, '3022', 0, 0, 0, 'light nougat')
    for x in [-10,10]:
        put(h, '3023', x, -8, -20, 'light nougat', spin(UP,90))
        put(h, '98138', x, -16, -30, 'light nougat')
        put(h, '3070b', x, -16, -10, 'light nougat')
    put(h, '3023', 20, -8, 10, 'light nougat')
    put(h, '98138', 30, -16, 10, 'light nougat')
    put(h, '3070b', 10, -16, 10, 'light nougat')
    put(h, '3070b', -10, -8, 10, 'light nougat')
    return h, palm.hole[2]


def arm():
    a=Assembly('Gray sleeve and open hand')
    shoulder = put(a, '14418', 0, 0, 0, 'dark bluish gray')
    put(a,'3020',-20,-8,10,'light bluish gray')
    put(a,'3001',-20,-32,10,'light bluish gray')
    put(a,'3020',-20,-40,10,'light bluish gray')
    holder=put(a,'22890',-40,-48,0,'white',spin(UP,180))
    mount=a.attach('14418',to=holder.ball[0],by=('ball',0),orient=ID,color='light nougat')
    hand, handbase=open_hand()
    a.attach(hand,to=mount.open[0],by=handbase,orient=ID)
    return a, shoulder.ball[0]


def face_and_hair():
    h=Assembly('Angry dark haired head')
    base=put(h,'3020',0,0,0,'light nougat')
    # Three courses: mouth, eyes, brows. Side-stud bricks retain all facial detail.
    holders=[]
    for y in [-24,-48,-72]:
        holder=put(h,'30414',0,y,-10,'light nougat')
        holders.append(holder)
        if y == -72:
            put(h,'3004',0,y,10,'light nougat')
            for sx in [-30,30]: put(h,'3005',sx,y,10,'black')
        else:
            put(h,'3010',0,y,10,'light nougat')
    mouth=holders[0]
    h.attach('3069b',to=mouth.open[1],by=('hole',0),orient=FRONT,color='black')
    for idx in [0,3]:
        h.attach('3070b',to=mouth.open[idx],by=('hole',0),orient=FRONT,color='light nougat')
    # Eyes are separated by a protruding nose; the top row makes an angry brow.
    eyes=holders[1]
    for idx in [0,3]:
        h.attach('98138p07',to=eyes.open[idx],by=('tube',0),orient=FRONT,color='white')
    h.attach('3069b',to=eyes.open[1],by=('hole',0),orient=FRONT,color='light nougat')
    brows=holders[2]
    for idx, angle, hole in [(0,-45,0),(3,45,2)]:
        spacer=h.attach('6141',to=brows.open[idx],by=('tube',0),orient=FRONT,color='light nougat')
        h.attach('3069b',to=spacer.stud[0],by=('hole',hole),orient=FRONT @ spin(UP,angle),color='black')
    for idx in [1,2]:
        h.attach('3070b',to=brows.open[idx],by=('hole',0),orient=FRONT,color='light nougat')
    # Dark sideburns and swept black hair cap.
    put(h,'3710',0,-80,-10,'black')
    put(h,'3010',0,-96,10,'black')
    put(h,'3710',0,-88,-10,'black')
    for x in [-30,-10,10,30]:
        put(h,'11477',x,-88,0,'black')
    return h,base.tube[1]


def upper_body():
    b=Assembly('Leaning tailored jacket')
    waist=put(b,'3938',0,0,0,'dark bluish gray')
    put(b,'3031',0,-8,-10,'dark bluish gray')
    faces=[]
    for y in [-32,-56,-80]:
        put(b,'3001',0,y,10,'light bluish gray')
        holder=put(b,'30414',0,y,-20,'light bluish gray')
        faces.append(holder)
        for idx in [0,3]:
            if y == -32:
                b.attach('3070b',to=holder.open[idx],by=('hole',0),orient=FRONT,color='light bluish gray')
            else:
                b.attach('54200',to=holder.open[idx],by=('hole',0),orient=FRONT @ spin(UP,90 if idx==0 else -90),color='dark bluish gray')
    # White shirt inset and a single slim black tie, centred with a jumper plate.
    shirt_spacer=b.attach('3023',to=faces[1].open[1],by=('hole',0),orient=FRONT,color='white')
    shirt=b.attach('3021',to=shirt_spacer.stud[1],by=('hole',2),orient=FRONT @ spin(UP,90),color='white')
    for idx in [0,1,2,3]:
        b.attach('3070b',to=shirt.stud[idx],by=('hole',0),orient=FRONT,color='white')
    tie_mount=b.attach('3794b',to=shirt.stud[4],by=('hole',1),orient=FRONT,color='white')
    b.attach('63864',to=tie_mount.open[0],by=('hole',2),orient=FRONT @ spin(UP,90),color='black')
    put(b,'3795',0,-88,10,'light bluish gray')
    shoulder_parts=[]
    for sign in [-1,1]:
        shoulder_parts.append(put(b,'22890',sign*40,-96,0,'light bluish gray', ID if sign==1 else spin(UP,180)))
    for side in [-1,1]:
        put(b,'3069b',side*40,-96,20,'light bluish gray')
        put(b,'3069b',side*40,-104,0,'light bluish gray')
    put(b,'3003',0,-112,10,'light nougat')
    necktop=put(b,'87580',0,-120,10,'white')
    head,anchor=face_and_hair()
    b.attach(head,to=necktop.open[0],by=anchor,orient=spin(UP,35))
    for sign,joint in zip([-1,1],shoulder_parts):
        unit,anchor=arm()
        orient=spin(UP,35 if sign==-1 else -35) @ spin(Z,20 if sign==-1 else 15) @ spin(UP,0 if sign==-1 else 180)
        b.attach(unit,to=joint.ball[0],by=anchor,orient=orient)
    return b,waist.hinge[0]


def man():
    m=Assembly('Outraged man in a gray suit')
    first=None
    for x in [-40,40]:
        shoe=put(m,'3020',x,-8,0,'black',spin(UP,90))
        if first is None:first=shoe
        put(m,'3039',x,-32,-10,'black')
        for y in [-32,-56,-80,-104]:
            put(m,'3003',x,y,20,'dark bluish gray')
    put(m,'3795',0,-112,20,'dark bluish gray')
    put(m,'3795',0,-120,20,'dark bluish gray')
    hinge=put(m,'3937',0,-144,10,'dark bluish gray')
    upper,anchor=upper_body()
    m.attach(upper,to=hinge.hinge[0],by=anchor,orient=spin(X,25))
    return m,first.hole[0]


def build():
    scene=Assembly('The School on the Table')
    # Six standard plates make a compact 32 by 24 stud exhibition base.
    floor=[]
    for x in [-160,160]:
        for z in [-160,0,160]:
            floor.append(scene.add('92438',pose=move(x,0,z),color='dark bluish gray'))
    def ground_stud(pt):
        return min((s for p in floor for s in p.stud),key=lambda s:sum((u-v)**2 for u,v in zip(s.at,pt)))
    for z in [-230,230]:
        for x in [-240,-80,80,240]:
            put(scene,'4162',x,-8,z,'black')
    for x in [-310,310]:
        for z in [-140,20]:
            put(scene,'4162',x,-8,z,'black',spin(UP,90))
        put(scene,'6636',x,-8,160,'black',spin(UP,90))
    t,anchor=table()
    scene.attach(t,to=ground_stud((-210,0,-130)),by=anchor,orient=ID)
    m,anchor=man()
    scene.attach(m,to=ground_stud((170,0,130)),by=anchor,orient=spin(UP,-90))
    # A smooth stone floor also bridges the six base plates. Leave attachment studs
    # directly underneath the table legs and the man's two shoes.
    footprints=[(-220,-180,-140,-100),(20,60,-140,-100),
                (-220,-180,20,60),(20,60,20,60),
                (160,240,120,160),(160,240,40,80)]
    def free(x,z,half):
        return not any(x-half < hi and x+half > lo and z-half < back and z+half > front
                       for lo,hi,front,back in footprints)
    for x in [-240,-160,-80,0,80,160,240]:
        for z in [-160,-80,0,80,160]:
            if free(x,z,40):
                put(scene,'1751',x,-8,z,'light bluish gray')
            else:
                for dx in [-20,20]:
                    for dz in [-20,20]:
                        if free(x+dx,z+dz,20):
                            put(scene,'3068b',x+dx,-8,z+dz,'light bluish gray')
    # Complete the narrow rings around the four table feet.
    for x in [-200,40]:
        for z in [-120,40]:
            for dz in [-30,30]:
                put(scene,'2431',x,-8,z+dz,'light bluish gray')
            for dx in [-30,30]:
                put(scene,'3069b',x+dx,-8,z,'light bluish gray',spin(UP,90))
    for z in [-210,210]:
        for x in [-240,-120,0,120,240]:
            put(scene,'6636',x,-8,z,'light bluish gray')
    for x in [-290,290]:
        for z in [-140,-20,100]:
            put(scene,'6636',x,-8,z,'light bluish gray',spin(UP,90))
        put(scene,'3069b',x,-8,180,'light bluish gray',spin(UP,90))
    assert len(parts(scene)) <= 400
    return scene


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=-40,el=22)
