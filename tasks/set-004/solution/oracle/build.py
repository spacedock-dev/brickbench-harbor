"""Tilting at Windmills — a literary LEGO display diorama.

Native LDraw coordinates; all dimensions are in LDU.  Reusable rotor,
animals and characters are kept as nested MPD definitions.
"""
from brickagent import Assembly, ID, UP, Pose, move, spin, check, view, placement


class Surface:
    """A stud map: new masonry is seated on actual underlying connectors."""
    def __init__(self, assembly):
        self.a = assembly
        self.top = {}
    def register(self, p):
        for c in p.stud + p.open:
            if c.axis == (0.0, 1.0, 0.0):
                self.top[tuple(round(c.at[i], 5) for i in (0, 2))] = c
        return p
    def put(self, stem, x, z, color, orient=ID, hole=0):
        target = self.top[round(x,5), round(z,5)]
        p = self.a.attach(stem, to=target, by=('hole',hole), orient=orient, color=color)
        return self.register(p)


def rider(knight=True, arm_angle=336.88919264, wrist_angle=173.94968632):
    f = Assembly('Don Quixote' if knight else 'Sancho Panza')
    hips = f.add('3815b', color='dark bluish gray' if knight else 'dark brown')
    legs=[]
    for p,i in [('3816c',0),('3817c',1)]:
        legs.append(f.attach(p,to=hips.hinge[i],by=('hinge',0),color='dark bluish gray' if knight else 'dark brown'))
    torso=f.attach('973p45' if knight else '973pdg',to=hips.fixed[1],by=('fixed',0),color='light bluish gray' if knight else 'tan')
    hands=[]
    for arm,i,a in [('3818',0,arm_angle if knight else 185),('3819',1,130 if knight else 175)]:
        limb=f.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=a,color='dark bluish gray' if knight else 'tan')
        hands.append(f.attach('3820',to=limb.hinge[1],by=('hinge',0),yaw=wrist_angle if knight and i==0 else 0,color='yellow'))
    if not knight:
        # A curved overshirt gives the companion a distinctly round belly.
        bracket=f.attach('42446',to=torso.fixed[2],by=('fixed',1),color='tan')
        belly=f.attach('4740',to=bracket.open[0],by=('tube',0),color='tan')
    head=f.attach('3626bps4' if knight else '3626bpa3',to=torso.pin[0],by=('socket',0),slide=3 if not knight else 0,yaw=-12 if knight else -25,color='yellow')
    f.attach('30048' if knight else '30167',to=head.open[0],by=('tube',0),color='dark bluish gray' if knight else 'dark tan')
    return f, legs[0].hole[2], hands[0].clip[0]


def animal(knight=True, arm_angle=336.88919264, wrist_angle=173.94968632):
    a=Assembly('Rocinante - lean horse' if knight else 'Dapple - donkey')
    s=Surface(a)
    ends=50 if knight else 30
    bodycolor='dark tan' if knight else 'light bluish gray'
    feet=[]
    for x in (-10,10):
        for z in (-ends,ends):
            hoof=s.register(a.add('3024',pose=move(x,0,z),color='black'))
            feet.append(hoof.hole[0])
            leg=a.attach('3062b',to=hoof.stud[0],by=('tube',0),color=bodycolor)
            s.register(leg)
            for _ in range(2 if knight else 1):
                leg=a.attach('3062b',to=leg.open[0],by=('tube',0),color=bodycolor);s.register(leg)
    # Narrow legs support a shallow belly, with a real two-stud saddle recess.
    floor=s.put('3795' if knight else '3020',-10,-ends,bodycolor,orient=spin(UP,90),hole=1)
    # The minifigure feet connect inside the saddle recess.
    saddle=floor.stud.near((-10, floor.stud[0].at[1], 10))
    if knight:
        front=s.put('3003',-10,-50,bodycolor)
        rear=s.put('3003',-10,30,bodycolor)
        # The taller neck and longer jaw distinguish the lean horse.
        neck=s.put('3004',-10,-50,bodycolor)
        headbase=s.put('3020',-10,-50,bodycolor,orient=spin(UP,90),hole=7)
        # headbase extends toward -Z after choosing its opposite end below
    else:
        front=s.put('3004',-10,-30,bodycolor)
        rear=s.put('11211',-10,30,bodycolor,orient=spin(UP,180),hole=1)
        neck=s.put('3004',-10,-30,bodycolor)
        headbase=s.put('3021',-10,-30,bodycolor,orient=spin(UP,90),hole=5)
    # Eye blocks at the back of the head, muzzle at its far end.
    hz=-50 if knight else -30
    # Build an elongated head away from the body, not through the rider.
    for x,angle in [(-10,-90),(10,90)]:
        e=s.put('87087',x,hz,bodycolor,orient=spin(UP,angle))
        a.attach('98138p0b' if knight else '98138p07',to=e.open[0],by=('tube',0),color='white')
    # Ears above the eyes: much longer on the donkey.
    for x in (-10,10):
        if not knight:
            s.put('3005',x,hz,bodycolor)
        ear=a.attach('4589' if not knight else '54200',to=s.top[x,hz],by=('tube',0) if not knight else ('hole',0),color=bodycolor)
    # Nose cap and nostrils on the end of the head.
    s.put('3004',-10,hz-20,bodycolor)
    if knight:
        s.put('2412b',-10,hz-20,'black')
    muzzle=s.put('11211',-10,hz-40, 'tan' if knight else 'dark bluish gray')
    for nose in muzzle.open:
        a.attach('98138',to=nose,by=('tube',0),color='black')
    # Tail anchored behind the saddle.
    tail=s.put('87087',-10,ends,'black',orient=spin(UP,180)) if knight else rear
    a.attach('3039' if knight else '54200',to=tail.open[0],by=('tube',0) if knight else ('hole',0),color='black')
    fig,feet_ref,hand_ref=rider(knight,arm_angle,wrist_angle)
    mounted=a.attach(fig,to=saddle,by=feet_ref,orient=ID)
    return a,feet[0],mounted.connector(hand_ref)


def rotor():
    r=Assembly('Four wooden lattice sails')
    hub=r.add('60474',color='reddish brown')
    # Each blade is built in a local horizontal frame and then copied around the hub.
    blade=Assembly('Lattice sail')
    inner=blade.add('60479',pose=move(-10,0,140) @ spin(UP,-90),color='reddish brown')
    outer=blade.add('60479',pose=move(30,0,140) @ spin(UP,-90),color='reddish brown')
    crossbars=[]
    for z in range(50,251,40):
        bar=blade.attach('3623',to=inner.stud.near((-10,0,z)),by=('hole',0),orient=ID,color='dark tan')
        crossbars.append(bar)
        # Timber end caps reinforce the lattice rails.
        if z in (50,250):
            blade.attach('98138',to=bar.stud[0],by=('tube',0),color='dark brown')
            blade.attach('98138',to=bar.stud[2],by=('tube',0),color='dark brown')
    # Rotate copies about the mill's axle, retaining the offset traditional sail geometry.
    copies=[]
    for deg in (0,90,180,270):
        p=r.add(blade,pose=move(0,-8,0) @ spin(UP,deg))
        copies.append(p)
    middle=r.attach('4032a',to=hub.stud[3],by=('hole',0),orient=ID,color='dark brown')
    for c in middle.stud:
        r.attach('98138',to=c,by=('tube',0),color='flat silver')
    return r,hub.tube[4],copies[1].connector(crossbars[4].stud[1])


def build():
    scene=Assembly('Tilting at Windmills')
    ground=Surface(scene)
    # A black plinth under six green landscape modules, 40 by 32 studs.
    for x in (-240,80):
        for z in (-160,160):
            p=scene.add('91405',pose=move(x,0,z),color='black')
            grass=scene.attach('91405',to=p.stud[0],by=('hole',0),orient=ID,color='olive green')
            ground.register(grass)
    for z in (-160,160):
        p=scene.add('92438',pose=move(320,0,z) @ spin(UP,90),color='black')
        grass=scene.attach('92438',to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='olive green');ground.register(grass)
    # The inset black rim and thin tan path lead directly to the mill doorway.
    for x in range(-390,391,40):
        for z in (-310,310):
            ground.put('3069b',x,z,'black')
    for z in range(-290,291,40):
        for x in (-390,390):
            ground.put('3069b',x,z,'black',orient=spin(UP,90))
    # Smooth path tiles leave a single exposed stud for the posed horse.
    for x in range(-350,211,40):
        for z in (-30,10):
            if z==10 and x>=50:continue
            if z==-30 and x in (90,130):continue
            if x==-70 and z==-30:
                for xx,zz in [(-70,-30),(-50,-30),(-70,-10),(-50,-10)]:
                    ground.put('3024' if (xx,zz)==(-70,-10) else '3070b',xx,zz,'dark tan')
            else:
                ground.put('3068b',x,z,'tan' if (x//40+z//40)%3 else 'dark tan')
    for xx,zz in [(90,-30),(110,-30),(130,-30),(150,-30),(90,-10),(150,-10)]:
        ground.put('3070b',xx,zz,'dark tan')
    ground.put('3023b',110,-10,'dark tan')
    # A chamfered masonry tower with a dark recessed entrance.
    cx,cz=160,140
    mill=Assembly('Whitewashed windmill tower')
    ms=Surface(mill)
    # Use a local plate floor to unify every wall with the landscape.
    # A full 12x12 footing made from overlapping plate courses.
    for x in (-80,0,80):
        for z in (-80,0,80):
            ms.register(mill.add('3031',pose=move(x,0,z),color='light bluish gray'))
    for x in (-60,60):
        for z in (-80,0,80):
            ms.register(mill.add('3032',pose=move(x,-8,z),color='light bluish gray'))
    holder=None
    for layer in range(16):
        n=12 if layer<7 else 10 if layer<13 else 8
        values=list(range(-n*10+10,n*10,20))
        cells=set()
        for x in values:
            for z in values:
                # The chamfered solid core supports each narrowing course.
                outer=abs(x)+abs(z)<=n*20-60
                if outer:cells.add((x,z))
        if layer<4:
            cells={p for p in cells if not(abs(p[0])<=30 and p[1]<=-90)}
        if layer==4:
            cells={p for p in cells if not(abs(p[0])<=50 and p[1]<=-90)}
            for z in (-110,-90):
                ms.put('3455',-50,z,'white')
        # Leave a small side window on the right, with a proper lintel.
        if layer in (8,9): cells={p for p in cells if not(p[0]>=70 and abs(p[1])<=10)}
        if layer==10:
            # Side window's two-cell gap is spanned by bricks running along Z.
            for x in (70,90):
                ms.put('3010',x,30,'white',orient=spin(UP,-90))
            cells={p for p in cells if not(p[0]>=70 and -30<=p[1]<=30)}
        # Hub mount occupies one front wall brick.
        if layer==13:
            cells.discard((-10,-70))
            holder=ms.put('87087',-10,-70,'white')
        while cells:
            x,z=min(cells,key=lambda p:(p[1],p[0]))
            if (x+20,z) in cells:
                stem='98283' if layer in (0,1,2,6) and (x//20+z//20)%4==0 else '3004'
                col='light bluish gray' if layer<2 else 'white'
                if layer<4 and abs(x)<=30 and z==-70: col='black'
                if layer in (2,3,5,8,12) and (x//20+z//20+layer)%17==0:col='tan'
                ms.put(stem,x,z,col)
                cells.remove((x,z));cells.remove((x+20,z))
            else:
                ms.put('3005',x,z,'light bluish gray' if layer<2 else 'white');cells.remove((x,z))
    # Four sloping roof faces with overlapping roof plates below.
    for x in (-40,40):
        for z in (-40,40):ms.register(mill.add('3031',pose=move(x,-400,z),color='dark brown'))
    for tier,n in enumerate((8,6,4)):
        y=-424-24*tier
        inner=(n-3)*10
        # Convex corner slopes and straight side slopes make a continuous roof.
        for turn in (0,90,180,270):
            orient=spin(UP,turn)
            corner=mill.add('3045',pose=orient @ move(inner,y,-inner),color='dark red')
            ms.register(corner)
            for x in range(-(n-4)*10+20,(n-4)*10,40):
                side=mill.add('3039',pose=orient @ move(x,y,-inner),color='dark red' if turn!=180 else 'reddish brown')
                ms.register(side)
        for x in range(-(n-4)*10+10,(n-4)*10,20):
            for z in range(-(n-4)*10+10,(n-4)*10,20):
                ms.register(mill.add('3005',pose=move(x,y,z),color='dark red'))
    cap=ms.put('3688',-10,-10,'dark red')
    mill.attach('4589',to=cap.open[0],by=('tube',0),color='black')
    # An open oak door, angled out beside the arched entrance.
    door=Assembly('Open oak door')
    doorbase=door.add('2430',color='dark brown')
    ds=Surface(door);ds.register(doorbase)
    sill=ds.put('3710',10,10,'reddish brown')
    for level in range(4):
        for x in (10,50): ds.put('30136',x,10,'reddish brown')
    for x in (10,30,50,70): ds.put('3070b',x,10,'dark brown')
    sails,sail_mount,catch_stud=rotor()
    spindle=mill.attach('3062b',to=holder.open[0],by=('tube',0),orient=spin((1,0,0),90),color='dark brown')
    spindle=mill.attach('3062b',to=spindle.open[0],by=('tube',0),orient=spin((1,0,0),90),color='dark brown')
    rp=mill.attach(sails,to=spindle.open[0],by=sail_mount,orient=spin((1,0,0),90) @ spin(UP,25))
    # Tower base bottom y=8 sits on landscape top y=-8 => local shift -16.
    tower=scene.add(mill,pose=move(cx,-16,cz))
    # Solve the rider's shoulder, wrist and horse heading so a real lance joins
    # both hand and sail, while the foremost hoof stays seated on the path.
    import numpy as np
    from scipy.optimize import least_squares
    hinge=scene.attach('2429',to=ground.top[110,-10],by=('hole',0),orient=ID,color='dark brown')
    scene.attach(door,to=hinge.hinge[0],by=doorbase.hinge[0],yaw=-65)
    catchbase=scene.attach('6141',to=tower.connector(rp.connector(catch_stud)),by=('tube',0),color='dark brown')
    catch=catchbase.stud[0]
    foot=ground.top[-70,-10]
    def fit(v, result=False):
        ang,wrist,heading,length=v
        horse,hfoot,hhand=animal(True,ang,wrist)
        hp_pose=placement(foot,hfoot,orient=spin(UP,heading))
        hand=np.array(hp_pose(hhand.at))
        direction=np.array(hp_pose.dir(hhand.axis))
        d=direction.copy();d[2]=0;d/=np.linalg.norm(d)
        transverse=np.array((d[1],-d[0],0.))
        catchpoint=np.array(catch.at)-np.array((0.,0.,6.))-20*transverse
        error=np.r_[hand+length*direction-catchpoint,direction[2]*100]
        if result:return horse,hfoot,hhand,hp_pose,d,length
        return error
    solution=least_squares(fit,[186,6,110,135],bounds=([150,-50,50,60],[240,70,170,145]),xtol=1e-12,ftol=1e-12,gtol=1e-12)
    if np.linalg.norm(solution.fun)>1e-6:raise ValueError(f'Lance fit did not converge: {solution.x} {solution.fun}')
    horse,hfoot,hhand,hp_pose,d,length=fit(solution.x,True)
    hp=scene.attach(horse,to=foot,by=hfoot,orient=spin(UP,solution.x[2]))
    lance=scene.attach('3849',to=hp.connector(hhand),by=('bar',1),color='reddish brown')
    yaxis=np.array((0.,0.,1.));zaxis=np.cross(d,yaxis)
    rotation=Pose(tuple(np.column_stack((d,yaxis,zaxis)).ravel()))
    catchclip=scene.attach('61252',to=catch,by=('hole',0),orient=rotation,color='dark brown')
    scene.lance_contact=(catchclip.clip[0],lance.bar[0])
    donkey,dfoot,dhand=animal(False)
    scene.attach(donkey,to=ground.top[-290,-230],by=dfoot,orient=spin(UP,90))
    # Weathered shield, lying in grass, seated through a concealed clip.
    pedestal=ground.put('3024',-90,-230,'olive green')
    pedestal=ground.put('3024',-90,-230,'olive green')
    shieldclip=ground.put('4085b',-90,-230,'olive green')
    shield=scene.attach('3876',to=shieldclip.clip[0],by=('bar',0),orient=spin((1,0,0),-90),color='flat silver')
    scene.attach('98138',to=shield.open[0],by=('tube',0),color='dark red')
    # Sparse meadow mosaic: low grass, stones and dried ochre earth.
    import random
    rng=random.Random(7)
    for x in range(-370,371,40):
        for z in range(-290,291,40):
            if -90<=z<=70 and x<=230:continue
            if -250<=x<=290 and 0<=z<=270:continue
            if -370<=x<=-150 and -290<=z<=-150:continue
            if -130<=x<=-30 and -270<=z<=-190:continue
            c=rng.choice(['olive green','olive green','dark green','dark tan','sand green'])
            ground.put('3022',x,z,c)
            if rng.random()<.45:
                ground.put('3069b',x,z,c)
    for x,z in [(-350,110),(-290,250),(-190,170),(-70,230),(330,210),(350,90),(310,-70),(130,-230),(-30,-270),(-350,-150),(-230,110)]:
        stem=scene.attach('15279',to=ground.top[x,z],by=('tube',0),color='dark green')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    check(model, contacts=[model.lance_contact], stability=False)
    from pathlib import Path
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=24,width=1600,height=1100)
