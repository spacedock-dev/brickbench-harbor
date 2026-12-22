"""CORNER OF GRAVITY — a hotel corridor suspended at forty-five degrees."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, connectors

Z = (0,0,1)

def fighter(label, suit, torso_id, face, leg_angles=(0,0), arms=(240,230), bracket=False):
    a=Assembly(label)
    hips=a.add('3815b', color=suit)
    legs=[]
    for p,i,ang in [('3816c',0,leg_angles[0]),('3817c',1,leg_angles[1])]:
        legs.append(a.attach(p,to=hips.hinge[i],by=('hinge',0),yaw=ang,color=suit))
    torso=a.attach(torso_id,to=hips.fixed[1],by=('fixed',0),color=suit)
    for p,i,ang in [('3818',0,arms[0]),('3819',1,arms[1])]:
        arm=a.attach(p,to=torso.hinge[i],by=('hinge',0),yaw=ang,color=suit)
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    head=a.attach(face,to=torso.pin[0],by=('socket',0),slide=3 if bracket else 0,color='light nougat')
    a.attach('3901',to=head.open[0],by=('tube',0),color='dark brown' if suit=='black' else 'black')
    mount=a.attach('42446',to=torso.fixed[2],by=('fixed',0),color='trans clear') if bracket else None
    return a,legs,mount


def corridor():
    a=Assembly('Rotating hotel passage')
    # Two overlapping courses tie every wall column and floor panel together.
    for y in (8,0):
        if y==0:
            for x in (-100,-20,60):
                for z in (-80,80): a.add('3035',pose=move(x,y,z)@spin(UP,90),color='dark bluish gray')
            for z in (-80,80):a.add('3034',pose=move(120,y,z)@spin(UP,90),color='dark bluish gray')
        else:
            for z in (-100,20):a.add('3028',pose=move(-20,y,z),color='black')
            a.add('3032',pose=move(-80,y,120),color='black')
            a.add('3032',pose=move(40,y,120),color='black')
            for z in (-120,-40,40,120):a.add('3020',pose=move(120,y,z)@spin(UP,90),color='black')
    # An individually tiled Art Deco carpet with gold diamond medallions.
    for ix,x in enumerate(range(-110,120,20)):
        for iz,z in enumerate(range(-150,160,20)):
            u=abs(ix-5.5); v=abs((iz%8)-3.5)
            c='dark red'
            if ix in (0,11):c='dark blue'
            elif ix in (1,10):c='tan'
            elif abs(u+v-3)<0.6:c='tan'
            elif u+v<2:c='dark blue'
            elif (ix+iz)%2==0:c='reddish brown'
            a.add('3070b',pose=move(x,-8,z),color=c)
    holders={}
    for side in (-1,1):
        orient=spin(UP,90*side*-1)
        for k in range(1,11):
            for z in range(-150,160,20):
                # Full cream wall, walnut wainscot, and dark cornice.
                c='reddish brown' if k<=2 else ('dark brown' if k==10 else 'tan')
                needed=(k==2 and z in(-50,110)) or (k==9 and z in(-70,90)) or (k==6 and z in(-150,-10,150)) or (side==-1 and k==3 and z==-130) or (side==1 and k==7 and z==-30)
                p=a.add('87087' if needed else '3005',pose=move(side*130,-24*k,z)@orient,color=c)
                holders[side,k,z]=p
    # Four recessed walnut doors, with raised panels and brass handles.
    for side in (-1,1):
        rot=spin(Z,90 if side==-1 else -90)
        for zc in (-80,80):
            h=holders[side,2,zc+30]
            # Long 8-stud axis is vertical, four studs across the door.
            local=connectors('3035','hole')
            target_y=-38
            desired=move(side*112,-108,zc)@rot
            source=min(local,key=lambda c:sum((desired(c.at)[i]-h.open[0].at[i])**2 for i in range(3)))
            backing=a.attach('3035',to=h.open[0],by=source,orient=rot,color='dark brown')
            # Fine perimeter framing and three inset panels.
            for stud in backing.stud:
                x,y,z=stud.at
                if abs(y+108)>55 or abs(z-zc)>20:
                    if abs(y+98)<1 and abs(z-zc-30)<1:
                        knob=a.attach('6141',to=stud,by=('tube',0),orient=rot,color='pearl gold')
                        a.attach('98138',to=knob.stud[0],by=('tube',0),orient=rot,color='pearl gold')
                    else:
                        a.attach('3070b',to=stud,by=('hole',0),orient=rot,color='reddish brown')
            for dy in (-40,0,40):
                # 2x2 panels along the central two stud columns.
                t=backing.stud.near((side*112,-108+dy+10,zc+10))
                a.attach('3068b',to=t,by=('hole',3 if side==-1 else 1),orient=rot,color='dark brown')
            # A small room-number plaque above the wooden door.
            p=holders[side,9,zc+10]
            a.attach('3069b',to=p.open[0],by=('hole',0),orient=rot@spin(UP,90),color='pearl gold')
    # Upright ivory shades on brass wall-mounted elbows.
    for side in (-1,1):
        rot=spin(Z,90 if side==-1 else -90)
        for z in ((-150,-10,150) if side==-1 else (-10,150)):
            holder=holders[side,6,z]
            base=a.attach('3024',to=holder.open[0],by=('hole',0),orient=rot,color='pearl gold')
            elbow=a.attach('4733',to=base.stud[0],by=('hole',0),orient=rot,color='pearl gold')
            stem=elbow.open[1 if side==-1 else 4]
            bulb=a.attach('3062b',to=stem,by=('tube',0),orient=ID,color='trans yellow')
            shade=a.attach('98100',to=bulb.open[0],by=('tube',0),orient=ID,color='white')
            a.attach('98138',to=shade.open[0],by=('tube',0),orient=ID,color='pearl gold')
    # The ceiling is genuinely enclosed; inverted tiles make visible coffers.
    for x in (-100,-20,60):
        for z in (-80,80):a.add('3035',pose=move(x,-248,z)@spin(UP,90),color='dark brown')
    for z in (-80,80):a.add('3034',pose=move(120,-248,z)@spin(UP,90),color='dark brown')
    for x in range(-100,101,40):
        for z in range(-140,141,40):
            a.add('11203',pose=move(x,-240,z),color='dark tan' if ((x+100)//40)%3==0 or ((z+140)//40)%3==0 else 'white')
    # Exterior roof tiles, dark casing and exposed open-end rectangular rim.
    for x in range(-120,121,40):
        for z in range(-140,141,40):a.add('3068b',pose=move(x,-256,z),color='dark brown')
    # Fighter with both shoes connected to a wall-mounted pair of studs.
    h=holders[-1,3,-130]
    rot=spin(Z,90)
    support=a.attach('3022',to=h.open[0],by=('hole',3),orient=rot,color='reddish brown')
    f,legs,_=fighter('Wall braced agent','black','973p18','3626bpc6a',arms=(0,270))
    one=a.attach(f,to=support.stud[1],by=legs[0].hole[2],orient=rot)
    # Airborne opponent: a clear rear support holds a twisted, flailing pose.
    h=holders[1,7,-30]
    strut=a.attach('30374',to=h.open[0],by=('post',1),orient=spin(Z,-90),color='trans clear')
    block=a.attach('4733',to=strut.post[0],by=('open',0),orient=spin(Z,90),color='trans clear')
    bar=a.attach('30374',to=block.open[2],by=('post',0),orient=spin((1,0,0),-90),color='trans clear')
    f,legs,bracket=fighter('Falling opponent','dark bluish gray','973p9y','3626bp0f',leg_angles=(35,-30),arms=(35,315),bracket=True)
    a.attach(f,to=bar.bar[0],by=bracket.clip[0],orient=spin(Z,-150),slide=-38)
    # Paired longitudinal hinge axles support the tilted box at its lower corner.
    refs=[]
    for z in (-110,110):
        p=a.add('4276b',pose=move(120,16,z),color='black')
        refs.append(p.hinge[0])
    return a,refs


def build():
    scene=Assembly('CORNER OF GRAVITY')
    # Wide, interlocked two-course exhibition plinth.
    for x in (-60,100,260):
        for z in (-140,-20,100):scene.add('3036',pose=move(x,8,z),color='black')
        scene.add('3034',pose=move(x,8,180),color='black')
    for x in (-80,40,160,280):
        for z in (-160,-80,0,80,160):scene.add('3032',pose=move(x,0,z),color='black')
    for x in range(-120,321,40):
        for z in range(-180,181,40):
            if (x in (80,120) and z in(-100,100,-140,140)) or (z==-180 and x in (40,80,120,160)):continue
            scene.add('3068b',pose=move(x,-8,z),color='dark bluish gray' if x in (-120,320) or z in(-180,180) else 'black')
    # Tile closely around the two hinge feet rather than leaving exposed studs.
    for x in (70,90,110,130):
        for z in (-150,-130,-110,-90,90,110,130,150):
            if x in (90,110) and z in(-110,110):continue
            scene.add('3070b',pose=move(x,-8,z),color='black')
    # A gold hotel medallion dresses the front edge of the plinth.
    for x in range(30,171,20):
        for z in (-170,-190):
            if (x,z)==(90,-190):continue
            scene.add('3070b',pose=move(x,-8,z),color='dark bluish gray' if z==-190 else 'black')
    sign_mounts=[]
    for x in (90,):
        sign_mounts.append(scene.add('87087',pose=move(x,-24,-190),color='black'))
    scene.attach('14769p0n',to=sign_mounts[0].open[0],by=('tube',0),orient=spin((1,0,0),90),color='black')
    bases=[]
    for z in (-110,110):
        for y in (-24,-48):scene.add('3004',pose=move(100,y,z),color='black')
        bases.append(scene.add('4275b',pose=move(100,-56,z)@spin(UP,180),color='black'))
    box,refs=corridor()
    scene.attach(box,to=bases[0].hinge[0],by=refs[0],orient=spin(Z,45))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=8,el=15,width=1600,height=1200)
