"""A small caretaker robot, preserving a seedling in a salvaged boot."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, parts

X=(1,0,0)
Z=(0,0,1)
FRONT=spin(X,90)


def track_unit():
    unit=Assembly('linked_caterpillar')
    angles=[0]*6+[-30,-60,-90,-120,-150,-180]+[-180]*6+[-210,-240,-270,-300,-330,-360]
    links=[unit.add('3873',pose=move(0,0,-47),color='black')]
    for a in angles[1:]:
        links.append(unit.attach('3873',to=links[-1].hinge[0],by=('hinge',1),orient=spin(X,a),color='black'))
    # The bar fits the small tread aperture without forcing a full-size stud into it.
    anchor=unit.attach('20482',to=links[2].clip[2],by=('bar',0),orient=spin(X,180),color='dark bluish gray')
    socket=unit.attach('4733',to=anchor.hole[0],by=('open',2),orient=spin(X,90),color='dark bluish gray')
    return unit, socket.open[3], (links[-1].hinge[0], links[0].hinge[1])


def build():
    model=Assembly('A little hope')
    track, mount, closure=track_unit()
    left=model.add(track,pose=move(-70,0,0))
    right=model.add(track,pose=move(70,0,0))
    required_contacts = [
        (copy.connector(closure[0]), copy.connector(closure[1]))
        for copy in (left, right)
    ]
    chassis=model.attach('3036',to=left.connector(mount),by=('hole',2),orient=ID,color='dark bluish gray')
    required_contacts.append((
        chassis.hole.near((70,-38.5,-10)), right.connector(mount)
    ))
    # A compact black gearbox fills the gap between the body and the tracks.
    gearbox=[]
    for x in (-20,20):
        block=model.attach('2456',to=chassis.hole.near((x+10,-38.5,-50)),by=('stud',0),orient=spin(UP,90),color='black')
        block=model.attach('2456',to=block.hole[0],by=('stud',0),orient=spin(UP,90),color='black')
        gearbox.append(block)
    belly=model.attach('3032',to=gearbox[0].hole[0],by=('stud',2),orient=spin(UP,90),color='black')
    for side in (-1,1):
        model.attach('6636',to=chassis.stud.near((side*70,0,-50)),by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
        for z in (-50,-10,30):
            bearing=model.attach('87087',to=belly.hole.near((side*30,17.5,z)),by=('stud',0),orient=spin(UP,side*90),color='black')
            wheel_orientation=spin(Z,side*90)
            wheel=model.attach('6143',to=bearing.open[0],by=('tube',0),orient=wheel_orientation,color='black')
            rim=model.attach('18674',to=wheel.stud[0],by=('hole',0),orient=wheel_orientation,color='dark bluish gray')
            model.attach('98138',to=rim.open[0],by=('tube',0),orient=wheel_orientation,color='light bluish gray')
    # chassis is 8 wide and 6 deep, with a 6 x 6 cube above it.
    deck=model.attach('3958',to=chassis.stud.near((-50,-46.5,-50)),by=('hole',0),orient=ID,color='yellow')
    def top_grid(items):
        grid={}
        for obj in items:
            for kind in ('stud','open'):
                for c in getattr(obj,kind):
                    if abs(c.axis[1]-1)<1e-8:
                        grid[(round(c.at[0],6),round(c.at[2],6))]=c
        return grid
    def grid_part(stem,x,z,grid,orient=ID,color='yellow'):
        from brickagent import connectors
        h=connectors(stem,'hole')[0]
        px,py,pz=orient.dir(h.at)
        return model.attach(stem,to=grid[(round(x+px,6),round(z+pz,6))],by=('hole',0),orient=orient,color=color)
    grid=top_grid([deck])
    front_panels=[]
    shoulders={}
    for tier in range(4):
        upper=[]
        for x in (-40,0,40):
            stem='11211' if tier in (1,3) else ('2877' if x==0 and tier==0 else '3004')
            obj=grid_part(stem,x,-50,grid,color='dark bluish gray' if tier==0 and x==0 else 'yellow')
            upper.append(obj)
            if stem=='11211': front_panels.append((tier,x,obj))
        for side in (-1,1):
            if tier==2:
                for z in (-20,20):
                    obj=grid_part('11211',side*50,z,grid,spin(UP,side*90))
                    upper.append(obj)
                    if z==-20: shoulders[side]=obj
                    else: model.attach('2412b',to=obj.open[0 if side==1 else 1],by=('hole',0),orient=spin(Z,side*90)@spin(UP,90),color='yellow')
            else:
                upper.append(grid_part('3010',side*50,0,grid,spin(UP,90)))
        if tier==2:
            for x in (-40,0,40):
                vent=grid_part('11211',x,50,grid,spin(UP,180))
                upper.append(vent)
                model.attach('2412b',to=vent.open[0],by=('hole',1),orient=spin(X,-90),color='dark bluish gray')
        else:
            upper.append(grid_part('3009',0,50,grid))
        for z in (-20,20): upper.append(grid_part('3001',0,z,grid))
        grid=top_grid(upper)
    roof=grid_part('3958',0,0,grid)
    # Smooth top with a centered neck mount.
    for x in (-40,0,40):
        for z in (-40,0,40):
            if x==0 and z==0: continue
            model.attach('3068b',to=roof.stud.near((x-10,0,z-10)),by=('hole',0),orient=ID,color='yellow')
    neck=model.attach('3003',to=roof.stud.near((-10,0,-10)),by=('hole',0),orient=ID,color='dark bluish gray')
    hinge=model.attach('3937',to=neck.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    tilt=model.attach('3938',to=hinge.hinge[0],by=('hinge',0),orient=spin(X,24),color='light bluish gray')
    # A pitched head with twin deep lens barrels. Local -Z is the gaze direction.
    head=Assembly('binocular_head')
    headbase=head.add('3020',color='dark bluish gray')
    for x in (-20,20):
        h=head.attach('11211',to=headbase.stud.near((x-10,0,-10)),by=('hole',0),orient=ID,color='light bluish gray')
        barrel=head.attach('6143',to=h.open[0],by=('hole',0),orient=FRONT,color='light bluish gray')
        rim=head.attach('4032a',to=barrel.stud[0],by=('hole',0),orient=FRONT,color='black')
        glass=head.attach('18674',to=rim.stud[0],by=('hole',0),orient=FRONT,color='trans light blue')
        pupil=head.attach('98138',to=glass.open[0],by=('tube',0),orient=FRONT,color='black')
        head.attach('11477',to=h.stud[1 if x<0 else 0],by=('hole',1),orient=spin(UP,90 if x<0 else -90),color='light bluish gray')
        back=head.attach('3004',to=headbase.stud.near((x-10,0,10)),by=('hole',0),orient=ID,color='light bluish gray')
        head.attach('3069b',to=back.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    model.attach(head,to=tilt.open[0],by=headbase.hole[2],orient=spin(X,24))
    # Chest plates and the upper instrument strip.
    for tier,x,panel in front_panels:
        if tier==1:
            model.attach('3069b',to=panel.open[0],by=('hole',0),orient=FRONT,color='yellow' if x else 'dark bluish gray')
        elif x==0:
            model.attach('3069b',to=panel.open[0],by=('hole',0),orient=FRONT,color='black')
        else:
            model.attach('2412b',to=panel.open[0],by=('hole',0),orient=FRONT,color='yellow')
    hands={}
    for side in (-1,1):
        shoulder=shoulders[side]
        spacer=model.attach('3024',to=shoulder.open[0 if side==1 else 1],by=('hole',0),orient=spin(Z,side*90),color='dark bluish gray')
        spacer=model.attach('3024',to=spacer.stud[0],by=('hole',0),orient=spin(Z,side*90),color='dark bluish gray')
        base=model.attach('14417',to=spacer.stud[0],by=('hole',1 if side==1 else 0),orient=spin(Z,side*90),color='dark bluish gray')
        upper=model.attach('14419',to=base.ball[0],by=('ball',1),orient=spin(X,25 if side==1 else 35)@spin(UP,90),color='light bluish gray')
        model.attach('3069b',to=upper.open[0],by=('hole',0),orient=spin(X,25 if side==1 else 35)@spin(UP,90),color='yellow')
        forearm_orientation=spin(X,20)@spin(UP,60) if side==1 else spin(X,60)@spin(UP,120)
        forearm=model.attach('14419',to=upper.ball[0],by=('ball',1),orient=forearm_orientation,color='light bluish gray')
        model.attach('2412b',to=forearm.open[0],by=('hole',0),orient=forearm_orientation,color='dark bluish gray')
        hands[side]=model.attach('14418',to=forearm.ball[0],by=('ball',0),orient=spin(UP,25) if side==1 else forearm_orientation,color='light bluish gray')
    palm=hands[1]
    toe_support=model.attach('3024',to=palm.open[1],by=('hole',0),color='light bluish gray')
    model.attach('63864',to=palm.open[0],by=('hole',2),orient=spin(UP,25),color='light bluish gray')
    relaxed_pose=spin(X,60)@spin(UP,120)
    adapter=model.attach('3023',to=hands[-1].open[0],by=('hole',0),orient=relaxed_pose,color='light bluish gray')
    relaxed=model.attach('3022',to=adapter.stud[0],by=('hole',3),orient=relaxed_pose,color='light bluish gray')
    for i in (0,1):
        model.attach('11477',to=relaxed.stud[i],by=('hole',1),orient=relaxed_pose@spin(UP,-90),color='light bluish gray')
    model.attach('54200',to=adapter.stud[1],by=('hole',0),orient=relaxed_pose,color='light bluish gray')
    # Brick-built boot with an open square cuff and a layered, worn sole.
    boot=Assembly('salvaged_boot_and_seedling')
    sole=boot.add('11212',color='dark brown')
    toeplate=boot.add('3021',pose=move(0,0,-50),color='dark brown')
    bridge=boot.attach('3021',to=toeplate.stud[1],by=('hole',0),orient=ID,color='reddish brown')
    for x in (-20,0,20):
        boot.attach('11477',to=toeplate.stud.near((x,0,-60)),by=('hole',1),orient=ID,color='dark brown' if x==-20 else 'reddish brown')
    rear=boot.attach('3623',to=sole.stud.near((-20,0,20)),by=('hole',0),color='reddish brown')
    sides=[]
    for x in (-20,20):
        sides.append(boot.attach('3024',to=sole.stud.near((x,0,0)),by=('hole',0),color='reddish brown'))
    front=[]
    for x in (-20,0,20):
        front.append(boot.attach('87087',to=bridge.stud.near((x,0,-20)),by=('hole',0),color='reddish brown'))
    back=boot.attach('3622',to=rear.stud[0],by=('hole',0),color='reddish brown')
    sidebricks=[]
    for i,x in enumerate((-20,20)):
        sidebricks.append(boot.attach('3005',to=sides[i].stud[0],by=('hole',0),color='dark brown' if i==0 else 'reddish brown'))
    for x,f in zip((-20,0,20),front):
        cap=boot.attach('87087',to=f.stud[0],by=('hole',0),color='reddish brown')
        # The horizontal ridges read as battered lace straps.
        if x==-20: boot.attach('2412b',to=cap.open[0],by=('hole',0),orient=FRONT,color='dark tan')
        if x==20: boot.attach('3070b',to=cap.open[0],by=('hole',0),orient=FRONT,color='reddish brown')
        boot.attach('3070b',to=cap.stud[0],by=('hole',0),color='dark brown')
    back=boot.attach('3622',to=back.stud[0],by=('hole',0),color='reddish brown')
    boot.attach('63864',to=back.stud[0],by=('hole',0),color='dark brown')
    for b in sidebricks:
        upper=boot.attach('3005',to=b.stud[0],by=('hole',0),color='reddish brown')
        boot.attach('3070b',to=upper.stud[0],by=('hole',0),color='dark brown')
    soil=boot.attach('3062b',to=sole.stud.near((0,0,0)),by=('tube',0),color='dark brown')
    soil=boot.attach('3062b',to=soil.open[0],by=('tube',0),color='dark brown')
    for _ in range(2): soil=boot.attach('85861',to=soil.open[0],by=('tube',0),color='dark brown')
    boot.attach('37695',to=soil.open[0],by=('post',0),orient=spin(UP,25),color='bright green')
    held_boot=model.attach(boot,to=toe_support.stud[0],by=toeplate.hole[5],orient=ID)
    required_contacts.append((
        held_boot.connector(bridge.hole[1]), held_boot.connector(sole.stud[0])
    ))
    model.required_contacts = tuple(required_contacts)
    return model

if __name__=='__main__':
    model=build()
    assert len(parts(model)) <= 400
    check(model, contacts=model.required_contacts)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=30, el=20)
    view(model, output_dir / 'back.png', az=210, el=22)
    view(model, output_dir / 'side.png', az=75, el=16)
