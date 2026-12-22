"""The Midnight Line: a spectral subway encounter, in native LDraw units."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, parts

R90 = spin(UP, 90)
R180 = spin(UP, 180)
FRONT = spin((1, 0, 0), -90)
SIDE = spin((0, 0, 1), 90)
BLUE = 'trans light blue'
PINK = 'trans pink'

def put(a, stem, x, y, z, color, orient=ID):
    return a.add(stem, pose=move(x, y, z) @ orient, color=color)

def figure(label, head, hair, arms=(240, 220), backpack=False):
    a = Assembly(label)
    hips = a.add('3815b', color='tan')
    right = a.attach('3816c', to=hips.hinge[0], by=('hinge',0), color='tan')
    left = a.attach('3817c', to=hips.hinge[1], by=('hinge',0), color='tan')
    torso = a.attach('973px4', to=hips.fixed[1], by=('fixed',0), color='tan')
    if backpack:
        pack = a.attach('15406', to=torso.fixed[2], by=('fixed',1), color='black')
        a.attach('3023', to=pack.hole[2], by=('stud',0), orient=ID, color='black')
    for stem, shoulder, angle in [('3818',0,arms[0]), ('3819',1,arms[1])]:
        arm = a.attach(stem, to=torso.hinge[shoulder], by=('hinge',0), yaw=angle, color='tan')
        a.attach('3820', to=arm.hinge[1], by=('hinge',0), color='light nougat')
    h = a.attach(head, to=torso.pin[0], by=('socket',0), slide=3 if backpack else 0, color='light nougat')
    a.attach(hair, to=h.open[0], by=('tube',0), color='dark brown')
    return a, right.hole[1]

def foundation():
    a = Assembly('Obsidian display plinth')
    for x in (-160,0,160):
        for z in (-160,160):
            put(a,'92438',x,0,z,'black',R90)
    # Offset courses bind every base-plate seam.
    for x in (-180,-60,60,180):
        for z in (-160,0,160):
            put(a,'3036',x,-8,z,'dark bluish gray',R90)
        put(a,'3958',x,-8,-300,'dark bluish gray')
        put(a,'3032',x,-8,280,'dark bluish gray')
    for x in (-160,0,160):
        put(a,'3034',x,0,-340,'black')
    return a

def platform():
    a = Assembly('Narrow platform and warning edge')
    for x in (-180,-140,-100):
        for z in (-120,-40,40,120,200,280):
            put(a,'3001',x,-32,z,'dark bluish gray',R90)
    for x in (-180,-140,-100):
        for z in range(-140,301,40):
            if x in (-180,-140) and z in (-100,140):
                if x == -180:
                    for zz in (z-10,z+10):
                        put(a,'3794b',-160,-40,zz,'dark bluish gray')
                    for xx in (-190,-130):
                        put(a,'3069b',xx,-40,z,'light bluish gray',R90)
            else:
                put(a,'3022' if x==-100 else '3068b',x,-40,z,'light bluish gray' if (z//40)%4 else 'dark bluish gray')
    # Single-stud-wide yellow safety strip at the edge of the platform.
    for z in range(-150,311,20):
        put(a,'3070b',-90,-48,z,'yellow' if (z//20)%3 else 'black')
    return a

def wall():
    a = Assembly('Staggered porcelain tiles and station furniture')
    face_orient = SIDE @ spin(UP,-90)
    for row in range(9):
        y=-32-row*24
        for z in range(-150,311,20):
            is_mount = row>=2 and (z%40 == (10 if row%2==0 else 30))
            edge_mount = row>=2 and row%2==1 and z in (-150,310)
            holder=put(a,'87087' if is_mount or edge_mount else '3005',-210,y,z,'dark bluish gray',R90)
            put(a,'3005',-230,y,z,'dark bluish gray')
            if is_mount:
                shade = 'sand green' if row==6 else 'white'
                if row != 6 and (row*13+z//20)%17==0:
                    shade='light bluish gray'
                if row==7 and z==110:
                    plate=a.attach('3023',to=holder.open[0],by=('hole',1),orient=face_orient,color='black')
                    a.attach('4150p03',to=plate.stud[0],by=('hole',1),orient=face_orient,color='white')
                elif row==7 and z==-90:
                    # Black railway emblem on a white enamel sign, proud of the tiles.
                    plate=a.attach('3023',to=holder.open[0],by=('hole',1),orient=face_orient,color='black')
                    a.attach('2431d0n',to=plate.stud[0],by=('hole',0),orient=face_orient,color='white')
                else:
                    a.attach('3069b',to=holder.open[0],by=('hole',2),orient=face_orient,color=shade)
            elif edge_mount:
                a.attach('3070b',to=holder.open[0],by=('hole',0),orient=face_orient,color='white')
    for z in (-120,-40,40,120,200,280):
        put(a,'3001',-220,-248,z,'sand green',R90)
        put(a,'3020',-220,-256,z,'black',R90)
        for zz in (z-20,z+20):
            put(a,'3068b',-220,-264,zz,'dark bluish gray')
    return a

def tunnel():
    a = Assembly('Deep barrel vault')
    # Flank masonry supports the hollow barrel vault.
    for x in (-110,110):
        for z in (-280,-200):
            for row in range(5):
                put(a,'3010',x,-32-24*row,z,'black' if z==-280 else 'dark bluish gray',R90)
    for z in (-290,-270,-250,-230,-210):
        put(a,'6184',0,-248,z,'black' if z<-230 else 'dark bluish gray')
    put(a,'3020',0,-256,-260,'dark bluish gray',R90)
    put(a,'3022',0,-256,-200,'dark bluish gray')
    # Backing wall of the tunnel, set beyond the locomotive.
    for row in range(10):
        for x in (-60,20):
            put(a,'3010',x,-32-24*row,-330,'black')
        put(a,'3004',80,-32-24*row,-330,'black')
    # Thick, blocky buttresses outside the curved opening.
    for x in (-160,160):
        for row in range(9):
            put(a,'3001',x,-32-24*row,-240,'dark bluish gray',R90)
        put(a,'3020',x,-232,-240,'light bluish gray',R90)
        put(a,'3068b',x,-240,-260,'dark bluish gray')
        put(a,'3068b',x,-240,-220,'dark bluish gray')
    return a

def track():
    a = Assembly('Rails sleepers and ectoplasm')
    # Charcoal sleepers run across the gauge; rails have a continuous tiled head.
    for z in (-280,-180,-80,20,120,220,300):
        put(a,'3034',0,-16,z,'black') # plate 2x8
    for x in (-70,70):
        for z in range(-280,281,80):
            put(a,'3710',x,-24,z,'dark bluish gray',R90)
            put(a,'2431',x,-32,z,'light bluish gray',R90)
    # Loose-looking ballast is in fact locked to the base.
    for x in (110,150):
        for j,z in enumerate(range(-150,311,40)):
            if (j+x//20)%3==0:
                put(a,'6141',x,-16,z,'dark bluish gray' if j%2 else 'light bluish gray')
    # A guarded third rail and paved service walkway finish the open side.
    for z in range(-120,281,80):
        put(a,'3710',130,-16,z,'black',R90)
        put(a,'2431',130,-24,z,'dark bluish gray',R90)
    for z in range(-140,301,40):
        put(a,'3068b',180,-16,z,'dark bluish gray')
        put(a,'3069b',210,-16,z,'light bluish gray' if z in (-140,300) else 'dark bluish gray',R90)
    for z in range(-320,241,80):
        put(a,'2431',230,-16,z,'black',R90)
    put(a,'3069b',230,-16,300,'black',R90)
    # Irregular glossy lime pools, layered with transparent green.
    puddles = [(-20,180),(20,180),(-20,260),(20,260),(-20,-240),(20,-240)]
    for j,(x,z) in enumerate(puddles):
        p=put(a,'4032a',x,-16,z,'lime')
        a.attach('18674',to=p.stud[0],by=('hole',0),orient=ID,color='trans neon green')
        if j%2:
            a.attach('98138',to=a.children[-1].open[0],by=('tube',0),color='trans bright green')
    for x,z in [(-30,150),(10,150),(30,150),(-10,-210),(30,-210),(-30,-210)]:
        put(a,'98138',x,-16,z,'lime')
    return a

def locomotive():
    a = Assembly('The translucent midnight locomotive')
    # Display anchors below the axles keep the ghost train securely on the track.
    wheels = {}
    for z in (-180,-80,20,120):
        for x in (-30,30):
            put(a,'3004',x,-32,z,'trans dark blue',R90)
            put(a,'3004',x,-56,z,'trans dark blue',R90)
            put(a,'3700',x,-80,z,BLUE,R90)
        axle=put(a,'3707',0,-70,z,'trans dark blue')
        for side in (-1,1):
            wheel=a.attach('85489a',to=axle.axle[0],by=('cross',0),orient=R90,slide=side*70,color=PINK if z in (-80,120) else BLUE)
            wheels[(side,z)] = wheel
    rod_contacts=[]
    for side in (-1,1):
        crankpins=[]
        for z in (-80,20,120):
            crankpins.append(a.attach('2780',to=wheels[(side,z)].socket[0],by=('pin',0 if side==-1 else 1),orient=ID,color='trans dark blue'))
        rod=a.attach('32525',to=crankpins[0].pin[1 if side==-1 else 0],by=('socket',0),orient=SIDE,color=BLUE)
        rod_contacts += [(rod.socket[5],crankpins[1].pin[1 if side==-1 else 0]), (rod.socket[10],crankpins[2].pin[1 if side==-1 else 0])]
    a.rod_contacts=rod_contacts
    for z in (-180,-20):
        put(a,'3035',0,-88,z,BLUE,R90)
    put(a,'3032',0,-88,120,BLUE,R90)
    for z in (-100,60):
        for x in (-30,30):
            put(a,'3023',x,-96,z,BLUE,R90)
    # Cab: open windows, contrasting luminous pillars and an arched roof.
    put(a,'3958',0,-96,-200,BLUE)
    for x in (-50,50):
        put(a,'3009',x,-120,-200,BLUE,R90)
        for z in (-250,-150):
            put(a,'3062b',x,-144,z,PINK)
            put(a,'3062b',x,-168,z,BLUE)
        put(a,'3009',x,-192,-200,BLUE,R90)
    for x in (-20,20):
        put(a,'3004',x,-120,-250,BLUE)
        put(a,'3004',x,-192,-250,BLUE)
    put(a,'3958',0,-200,-200,PINK)
    for z in range(-250,-149,20):
        put(a,'93273',0,-200,z,BLUE,R90)
        for x in (-50,50):
            put(a,'3070b',x,-208,z,PINK)
    # A vertical studded end plate carries the hollow cylindrical boiler.
    rear=[]
    for x in (-30,30):
        put(a,'3005',x,-120,-150,BLUE)
        rear.append(put(a,'87087',x,-144,-150,BLUE,R180))
    end=a.attach('3031',to=rear[0].open[0],by=('hole',2),orient=FRONT,color=BLUE)
    # Both half-cylinder shells have their cut edges on the boiler's equator.
    bottomorient=FRONT @ R180
    toporient=FRONT
    bottom=None; top=None
    for section in range(3):
        if section==0:
            bottom=a.attach('6259',to=end.stud.near((30,-134,-132)),by=('hole',0),orient=bottomorient,color=BLUE)
            top=a.attach('6259',to=end.stud.near((-30,-154,-132)),by=('hole',0),orient=toporient,color=BLUE)
        else:
            bottom=a.attach('6259',to=bottom.open[0],by=('hole',0),orient=bottomorient,color=BLUE)
            if section==1:
                top=a.attach('6259',to=top.open[0],by=('hole',0),orient=toporient,color=BLUE)
    # The front top is left open where the ghost passes around the man's torso.
    # Pink waist-band / chimney saddle; its slender columns sit outside the shell.
    put(a,'3795',0,-96,-60,BLUE)
    for x in (-50,50):
        for row in range(4):
            put(a,'3004',x,-120-row*24,-60,PINK,R90)
    put(a,'3795',0,-200,-60,PINK) # plate 2x6
    put(a,'3941',0,-224,-60,BLUE)
    smokestack=put(a,'3941',0,-248,-60,PINK)
    cap=a.attach('18674',to=smokestack.stud[0],by=('hole',0),orient=ID,color=BLUE)
    a.attach('6126b',to=cap.open[0],by=('post',0),orient=spin((1,0,0),90),color=PINK)
    # The figure is mounted to the back of his legs, leaving daylight below the feet.
    legmount=[]
    for x in (-10,10):
        put(a,'3794b',x,-96,180,BLUE,R90)
        legmount.append(put(a,'87087',x,-120,180,BLUE,R180))
    man, leg = figure('Peter caught inside the ghost boiler','3626cp80','3901',arms=(275,85))
    a.attach(man,to=legmount[1].open[0],by=leg,orient=R180)
    # Circular smokebox face: blue dish over a small pink inner lens.
    for x in (-10,10):
        put(a,'3005',x,-112,230,BLUE)
        put(a,'3024',x,-120,230,BLUE)
        put(a,'3024',x,-128,230,BLUE)
        face=put(a,'87087',x,-152,230,BLUE,R180)
        if x==-10:
            carrier=a.attach('3794b',to=face.open[0],by=('hole',0),orient=FRONT,color=PINK)
    disc=a.attach('3960',to=carrier.open[0],by=('tube',0),orient=FRONT,color=BLUE)
    a.attach('98138',to=disc.stud[0],by=('tube',0),orient=FRONT,color=PINK)
    # Front pilot, luminous bumper and two spectral lamps.
    put(a,'3958',0,-88,240,BLUE)
    for x in (-30,30):
        put(a,'3010',x,-112,200,BLUE,R90)
        rim=put(a,'3010',x,-136,200,BLUE,R90)
        wisp=a.attach('33291',to=rim.stud.near((x,-136,170)),by=('tube',0),color=PINK)
        a.attach('6126b',to=wisp.open[0],by=('post',0),orient=spin((1,0,0),90),color=PINK)
    for x in (-50,50):
        lamp=put(a,'3062b',x,-112,290,PINK)
        a.attach('4740',to=lamp.open[0],by=('tube',0),color=BLUE)
    for x in (-40,0,40):
        put(a,'2412b',x,-96,270,'light aqua')
    put(a,'2431',0,-96,290,PINK)
    return a

def build():
    scene=Assembly('THE MIDNIGHT LINE - ghost train subway encounter')
    scene.add(foundation())
    scene.add(platform())
    scene.add(wall())
    scene.add(tunnel())
    scene.add(track())
    train=locomotive()
    train_copy=scene.add(train,pose=move(0,-8,0))
    scene.required_contacts=[(train_copy.connector(c),train_copy.connector(d)) for c,d in train.rod_contacts]
    for label,z,head,hair,arms in [
        ('Ray pressed against the tiled wall',-100,'3626cp8j','21787',(285,80)),
        ('Winston pressed against the tiled wall',140,'3626cpbh','40233',(20,340))]:
        fig,_=figure(label,head,hair,arms=arms,backpack=True)
        put(scene,fig,-161.25,-80,z,'tan',R90)
    return scene

if __name__ == '__main__':
    model=build()
    assert 400 <= len(parts(model)) <= 4000
    check(model,contacts=model.required_contacts)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=160,el=24,width=1800,height=1250)
