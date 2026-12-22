"""Pip, the proudly overstuffed caterpillar. Native LDraw units throughout."""
from brickagent import Assembly, ID, UP, move, spin, check, view

BLUE='blue'
BELLY='light blue'
DARK='dark blue'
FRONT=spin((1,0,0),90)
RIGHT=spin((0,0,1),90) @ spin(UP,90)

def make_face():
    face=Assembly('Pip smiling face')
    disc=face.add('6177',color=BLUE)
    domes={}
    for angle in (0,90,180,270):
        r=spin(UP,angle)
        p=r @ move(10,0,-10)
        x,z=p.matrix[0][3],p.matrix[2][3]
        d=face.attach('49612',to=disc.stud.near((x,0,z)),by=('hole',3),orient=r,color=BLUE)
        domes[round(x),round(z)]=d
    for x in (-10,10):
        eye=face.attach('18674',to=domes[x,10].stud[0],by=('hole',0 if x>0 else 2),orient=ID,color='white')
        face.attach('98138pz4',to=eye.open[0],by=('tube',0),orient=ID,color='black')
    smile=face.attach('3069bp69',to=domes[-10,-10].stud[0],by=('hole',0),orient=ID,color=BLUE)
    return face,disc.tube[10],[(smile.hole[2],domes[10,-10].stud[0])]

def make_wing():
    wing=Assembly('Tiny butterfly wing')
    bridge=wing.add('3021',color='medium lavender')
    upper=wing.attach('30357',to=bridge.stud[2],by=('hole',0),orient=spin(UP,90),color='medium lavender')
    wing.attach('79393',to=upper.stud[4],by=('hole',1),orient=spin(UP,180),color='white')
    lower=wing.attach('4032',to=upper.stud[0],by=('hole',3),orient=ID,color='medium lavender')
    wing.attach('14769',to=lower.stud[0],by=('hole',0),orient=ID,color='bright pink')
    # Smooth the root without hiding the visible lavender border.
    wing.attach('3069b',to=bridge.stud[4],by=('hole',0),orient=spin(UP,90),color='medium lavender')
    return wing,bridge.hole[4]

def _build():
    m=Assembly('Pip - Too Small to Fly')
    bases=[]
    contacts=[]
    # Hollow but strongly cross-braced SNOT segments, separated by one plate.
    for row in range(3):
        y=-48*row
        base=m.add('41539',pose=move(0,y+24,0),color=BLUE)
        bases.append(base)
        corners={}
        for x in (-70,70):
            for z in (-70,70):
                c=m.attach('4733',to=base.stud.near((x,y+24,z)),by=('hole',0),orient=ID,color=BLUE)
                corners[x,z]=c
                for k in range(2):
                    c=m.attach('3024',to=c.open[0] if k==0 else c.stud[0],by=('hole',0),orient=ID,color=BLUE)
        # Each arc is attached at one end; the far end lands on the opposite corner.
        front=m.attach('11290',to=corners[-70,-70].open[2],by=('hole',18),orient=FRONT,color=BLUE)
        contacts.append((front.hole[20],corners[70,-70].open[2]))
        if row==1:
            belly_mount=m.attach('3022',to=front.open[0],by=('hole',0),orient=FRONT,color=BLUE)
        back=m.attach('11290',to=corners[70,70].open[3],by=('hole',18),orient=spin(UP,180) @ FRONT,color=BLUE)
        contacts.append((back.hole[20],corners[-70,70].open[3]))
        if row==2:
            back_mount=m.attach('3034',to=back.open[0],by=('hole',6),orient=spin(UP,180) @ FRONT,color=BLUE)
        else:
            m.attach('3068b',to=back.open[0],by=('hole',0),orient=spin(UP,180) @ FRONT,color=BLUE)
        side=m.attach('11290',to=corners[70,-70].open[4],by=('hole',18),orient=RIGHT,color=BLUE)
        contacts.append((side.hole[20],corners[70,70].open[4]))
        m.attach('3068b',to=side.open[0],by=('hole',0),orient=RIGHT,color=BLUE)
        side=m.attach('11290',to=corners[-70,70].open[1],by=('hole',18),orient=spin(UP,180) @ RIGHT,color=BLUE)
        contacts.append((side.hole[20],corners[-70,-70].open[1]))
        m.attach('3068b',to=side.open[0],by=('hole',0),orient=spin(UP,180) @ RIGHT,color=BLUE)
        # Interior columns give the horizontal platforms broad support.
        for x in (-40,40):
            for z in (-40,40):
                p=m.attach('3003',to=base.stud.near((x-10,y+24,z-10)),by=('hole',0),orient=ID,color=BLUE)
                for _ in range(2):
                    p=m.attach('3022',to=p.stud[0],by=('hole',0),orient=ID,color=BLUE)
    # Top platform seals the body and carries its round head.
    top=m.add('41539',pose=move(0,-120,0),color=BLUE)
    for z in (-70,70):
        m.attach('4162',to=top.stud.near((-70,-120,z)),by=('hole',0),orient=ID,color=BLUE)
    for x in (-70,70):
        m.attach('6636',to=top.stud.near((x,-120,-50)),by=('hole',0),orient=spin(UP,90),color=BLUE)
    for x in (-50,50):
        for z in (-50,50):
            m.attach('98138',to=top.stud.near((x,-120,z)),by=('tube',0),orient=ID,color=BLUE)
    # Six short, round legs, with curved little toes.
    for x,z in [(-80,-40),(-80,40),(80,-40),(80,40),(-40,-80),(40,-80)]:
        # One inner stud is sufficient; the other studs also line up with the belly floor.
        hx=x+10 if x<0 else x-10
        hz=z+10 if z<0 else z-10
        leg=m.attach('3941',to=bases[0].hole.near((hx,32,hz)),by=('stud',0 if (hx==x-10 and hz==z-10) else 3 if (hx==x+10 and hz==z+10) else 1 if hx==x-10 else 2),orient=ID,color=DARK)
        # Place the foot on the underside of the leg, pointing away from the body.
        if z==-80:
            foot=m.attach('3020',to=leg.hole[3],by=('stud',6),orient=spin(UP,90),color=DARK)
            m.attach('15068',to=foot.stud[1],by=('hole',2),orient=ID,color=BLUE)
        elif x>0:
            foot=m.attach('3020',to=leg.hole[0],by=('stud',0),orient=ID,color=DARK)
            m.attach('15068',to=foot.stud[6],by=('hole',2),orient=spin(UP,90),color=BLUE)
        else:
            foot=m.attach('3020',to=leg.hole[2],by=('stud',6),orient=ID,color=DARK)
            m.attach('15068',to=foot.stud[0],by=('hole',3),orient=spin(UP,270),color=BLUE)
    # A round blue head behind its domed, oversized face.
    neck=m.attach('11213',to=top.stud.near((-30,-120,-30)),by=('hole',3),orient=ID,color=BLUE)
    for _ in range(3):
        neck=m.attach('11213',to=neck.stud.near((-30,0,-30)),by=('hole',3),orient=ID,color=BLUE)
    head_rows=[]
    for _ in range(3):
        neck=m.attach('18897',to=neck.stud.near((-30,0,-30)),by=('hole',3),orient=ID,color=BLUE)
        head_rows.append(neck)
    for angle in (0,90,180,270):
        # Quarter domes meet at the four central studs.
        orient=spin(UP,angle)
        pos=orient @ move(10,0,-10)
        # Get the central dome hole's expected grid position after the turn.
        x,z=pos.matrix[0][3],pos.matrix[2][3]
        dome=m.attach('88293',to=neck.stud.near((x,-216,z)),by=('hole',2),orient=orient,color=BLUE)
        if angle in (0,270):
            root=m.attach('3794b',to=dome.stud[0],by=('hole',0 if angle==0 else 1),orient=ID,color=BLUE)
            stem=m.attach('3062b',to=root.open[0],by=('tube',0),orient=ID,color=BLUE)
            mount=m.attach('85861',to=stem.open[0],by=('tube',0),orient=ID,color=DARK)
            m.attach('22484',to=mount.open[0],by=('post',0),orient=spin((1,0,0),-90),color=DARK)
    for head_row in head_rows:
        for socket,direction in ((0,(1,0,0)),(3,(-1,0,0))):
            cap_pin=m.attach('4274',to=head_row.socket[socket],by=('pin',0),align=((-1,0,0),direction),color=BLUE)
            m.attach('98138',to=cap_pin.open[0],by=('tube',0),color=BLUE)
    pin=m.attach('4274',to=neck.socket[1],by=('pin',0),align=((-1,0,0),(0,0,1)),color=BLUE)
    back_pin=m.attach('4274',to=neck.socket[2],by=('pin',0),align=((-1,0,0),(0,0,-1)),color=BLUE)
    back_spacer=m.attach('3022',to=back_pin.open[0],by=('tube',0),orient=spin(UP,180) @ FRONT,color=BLUE)
    back_dish=m.attach('44375b',to=back_spacer.stud[0],by=('hole',0),orient=spin(UP,180) @ FRONT,color=BLUE)
    m.attach('3068b',to=back_dish.stud[0],by=('hole',0),orient=spin(UP,180) @ FRONT,color=BLUE)
    face, anchor, face_contacts=make_face()
    placed_face=m.attach(face,to=pin.open[0],by=anchor,orient=FRONT)
    contacts.extend((placed_face.connector(a),placed_face.connector(b)) for a,b in face_contacts)
    # The pale blue belly is a whole hemisphere pushed far ahead of the body.
    belly=Assembly('Pale blue proud belly')
    belly_disc=belly.add('6177',color=BELLY)
    for angle in (0,90,180,270):
        r=spin(UP,angle)
        p=r @ move(10,0,-10)
        x,z=p.matrix[0][3],p.matrix[2][3]
        next_dome=belly.attach('49612',to=belly_disc.stud.near((x,0,z)),by=('hole',3),orient=r,color=BELLY)
    # A tiny round belly button hides the four studs at the dome's centre.
    button=belly.attach('18674',to=next_dome.stud[0],by=('hole',0),orient=ID,color=BELLY)
    belly.attach('98138',to=button.open[0],by=('tube',0),orient=ID,color=BELLY)
    m.attach(belly,to=belly_mount.stud[0],by=belly_disc.hole.near((-10,8,-10)),orient=FRONT)
    back_orient=spin(UP,180) @ FRONT
    m.attach('87079',to=back_mount.stud[6],by=('hole',2),orient=back_orient,color=BLUE)
    for x in (-50,50):
        m.attach('3069b',to=back_mount.stud.near((x,-86,136)),by=('hole',0),orient=back_orient @ spin(UP,90),color=BLUE)
    # The wings barely reach beyond the body's twelve-stud breadth.
    wing,wing_root=make_wing()
    right_wing=m.attach(wing,to=back_mount.stud.near((70,-86,136)),by=wing_root,orient=spin(UP,180) @ FRONT)
    left_wing=m.add(right_wing.mirror('x'))
    contacts.append((left_wing.connector(wing_root),back_mount.stud.near((-70,-86,136))))
    return m,contacts

def build():
    """Return the complete, connected 192-piece character."""
    return _build()[0]

if __name__=='__main__':
    model,contacts=_build()
    check(model,contacts=contacts)
    model.write('model.mpd')
    view(model,'preview.png',az=30,el=20)
