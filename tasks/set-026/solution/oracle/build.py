"""Roof of the West: a frozen train-rooftop leap, designed in native LEGO geometry."""
from brickagent import Assembly, ID, UP, Pose, at, move, spin, connectors, compatible, check, view, parts
from pathlib import Path

R90 = spin(UP, 90)
R180 = spin(UP, 180)

class Builder:
    """Seat grid parts by real connectors, retaining every authored join."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.studs = {}
    @staticmethod
    def key(p, a):
        return tuple(round(v, 6) for v in (*p, *a))
    def register(self, p):
        for typ in ('stud', 'open'):
            for c in p.connectors(typ):
                self.studs[self.key(c.at,c.axis)] = c
        return p
    def put(self, stem, x=0, y=0, z=0, c='white', r=ID):
        pose = move(x,y,z) @ r
        for h in (*connectors(stem,'hole'), *connectors(stem,'tube')):
            target = self.studs.get(self.key(pose(h.at), pose.dir(h.axis)))
            if target is not None and compatible(target,h):
                p = self.model.attach(stem, to=target, by=h, orient=r, color=c)
                assert max(abs(a-b) for a,b in zip(p.pose.t,pose.t)) < 1e-5
                return self.register(p)
        return self.register(self.model.add(stem,pose=pose,color=c))
    def rect(self, stem, x, z, top, c='white', r=ID):
        """Place standard rectangular part with its lower-left stud at grid (x,z)."""
        hs = connectors(stem,'hole')
        pts = [r(h.at) for h in hs if abs(r.dir(h.axis)[1]-1)<1e-8]
        lowx, lowz = min(p[0] for p in pts), min(p[2] for p in pts)
        return self.put(stem,20*x-lowx,top,20*z-lowz,c,r)
    def attached(self, stem, **kw):
        return self.register(self.model.attach(stem,**kw))


def seated_passenger():
    """A period traveler seen through the coach's glazed window."""
    f=Assembly('Passenger with fedora')
    hips=f.add('3815b',color='dark tan')
    right=f.attach('3816c',to=hips.hinge[0],by=('hinge',0),yaw=-90,color='dark tan')
    f.attach('3817c',to=hips.hinge[1],by=('hinge',0),yaw=90,color='dark tan')
    torso=f.attach('973',to=hips.fixed[1],by=('fixed',0),color='dark red')
    for stem,j,angle in [('3818',0,180),('3819',1,180)]:
        arm=f.attach(stem,to=torso.hinge[j],by=('hinge',0),yaw=angle,color='dark red')
        f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=f.attach('3626bpa3',to=torso.pin[0],by=('socket',0),color='yellow')
    f.attach('61506',to=head.open[0],by=('hole',0),color='reddish brown')
    return f,right.hole[1]


def coach(name):
    b = Builder(name)
    # Hidden chassis anchors make the moving train safe to display.
    for x in (-3,2):
        for y in (-24,-48): b.rect('3003',x,-1,y,'black')
    for x in (-5,4):
        holder=b.put('2926',20*x,-40,-10,'black',R90)
        for i in range(2):
            b.attached('50254',to=holder.hinge[i],by=('hinge',0),color='black')
    for x in (-3,2): b.rect('3022',x,-1,-56,'black')
    for x in (-5,4):
        for y in (-48,-56): b.rect('3710',x,-2,y,'black',R90)
    b.rect('3036',-7,-3,-64,'black')
    b.rect('3958',1,-3,-64,'black')
    seat=b.rect('4079',-4,-2,-72,'reddish brown')
    traveler,mount=seated_passenger()
    b.model.attach(traveler,to=seat.stud[0],by=mount,orient=ID)
    # A second empty seat and a travel trunk furnish the interior.
    b.rect('4079',2,-2,-72,'reddish brown')
    b.rect('3003',0,0,-88,'reddish brown')
    b.rect('3068b',0,0,-96,'dark brown')
    # Dark green wooden lower panels and a fine golden waistline.
    for z in (-3,2):
        for x,n in ((-7,4),(-3,4),(1,4),(5,2)):
            b.rect('3010' if n==4 else '3004',x,z,-88,'dark green')
            b.rect('3710' if n==4 else '3023',x,z,-96,'tan')
        for x in (-6,-2,2): b.rect('4033c01',x,z,-168,'tan')
    # End vestibules, with inset glazed doors.
    for x in (-7,6):
        for z in (-3,2):
            for y in (-120,-144,-168): b.rect('3005',x,z,y,'tan')
        b.rect('3010',x,-2,-88,'dark green',R90)
        b.rect('3710',x,-2,-96,'tan',R90)
        for y in (-120,-144,-168): b.rect('3010',x,-2,y,'dark green',R90)
    # Roof rim ties the tall side walls together.
    b.rect('3036',-7,-3,-176,'dark brown')
    b.rect('3958',1,-3,-176,'dark brown')
    for x in range(-7,7,2):
        b.put('3298',20*(x+.5),-200,-20,'dark brown')
        b.put('3298',20*(x+.5),-200,0,'dark brown',R180)
        b.rect('3022',x,-1,-208,'dark brown')
        # The leading two studs remain exposed for the action support.
        if x != -7: b.rect('3068b',x,-1,-216,'dark brown')
    return b.model


def locomotive():
    b=Builder('Black Canyon locomotive')
    # X -24..-8 in the scene; local length 16 studs.
    for x in (-3,2):
        for y in (-24,-48,-72): b.rect('3003',x,-1,y,'black')
    b.rect('3035',-8,-2,-80,'black')
    b.rect('3035',0,-2,-80,'black')
    # Three coupled, large red driving wheel pairs.
    drivers={-1:[],1:[]}
    for x in (-6,-1,4):
        mount=b.rect('3700',x,-2,-72,'black')
        axle=b.attached('3707',to=mount.socket[0],by=('axle',0),orient=R90,slide=-30,color='black')
        for side in (-1,1):
            wheel=b.attached('85489a',to=axle.axle[0],by=('cross',0),orient=ID if side==-1 else R180,slide=side*60,color='dark red')
            drivers[side].append(wheel)
    for side,wheels in drivers.items():
        pins=[]
        for wheel in wheels:
            pins.append(b.attached('2780',to=wheel.socket[0],by=('pin',0),orient=R90 if side==-1 else spin(UP,270),color='light bluish gray'))
        rodrot=Pose((0,0,1,1,0,0,0,1,0))
        rod=b.attached('32525',to=pins[0].pin[1],by=('socket',0),orient=rodrot,color='light bluish gray')
        # The same rod closes the loop at the middle and final drivers.
    # SNOT end wall supports a genuine cylindrical boiler.
    for y in (-104,):
        for z in (-1,0): b.rect('3005',4,z,y,'black')
    b.rect('3022',4,-1,-112,'black')
    b.rect('3003',4,-1,-144,'black')
    holders=[]
    for z in (-1,0): holders.append(b.rect('87087',4,z,-168,'black',spin(UP,270)))
    rot=spin((0,0,1),-90)
    # The boiler is built end-to-end along X; its back face is at x=70.
    cyl=b.put('6222',46,-168,-10,'black',rot)
    boilers=[cyl]
    for k in range(6):
        cyl=b.attached('6222',to=(cyl.open or cyl.stud)[3],by=('hole',3),orient=rot,color='black')
        boilers.append(cyl)
        if k in (1,4):
            cyl=b.attached('60474',to=(cyl.open or cyl.stud)[3],by=('hole',3),orient=rot,color='pearl gold')
    b.attached('60474',to=(cyl.open or cyl.stud)[3],by=('hole',3),orient=rot,color='black')
    # Radial half-pins turn the boiler's Technic holes into top studs.
    for cylinder,kind in ((boilers[1],'chimney'),(boilers[0],'dome')):
        pin=b.attached('4274',to=cylinder.socket[3],by=('pin',0),orient=rot,color='black')
        if kind=='chimney':
            base=b.attached('3062b',to=pin.open[0],by=('tube',0),orient=ID,color='black')
            rim=b.attached('4032',to=base.stud[0] if base.stud else base.open[0],by=('tube',0),orient=ID,color='black')
            b.attached('4150',to=rim.stud[0],by=('hole',0),orient=ID,color='black')
        else:
            dome=b.attached('6141',to=pin.open[0],by=('tube',0),orient=ID,color='pearl gold')
            b.attached('98138',to=dome.stud[0],by=('tube',0),orient=ID,color='pearl gold')
    # Cab behind the boiler: raised running board clears the drivers.
    b.rect('3022',6,-1,-88,'black')
    b.rect('3003',6,-1,-112,'black')
    b.rect('3032',4,-3,-120,'black',R90)
    for z in (-3,2): b.rect('4033c01',4,z,-192,'black')
    for y in (-144,-168,-192): b.rect('3004',7,-1,y,'black',R90)
    b.rect('3032',4,-3,-200,'black',R90)
    for x in (4,6):
        b.put('3298',20*(x+.5),-224,-20,'black')
        b.put('3298',20*(x+.5),-224,0,'black',R180)
    return b.model


def terrain(b):
    # Interlocked two-layer 60 x 24 stud display plinth.
    for x in range(-30,30,6):
        for z in range(-12,12,4): b.rect('3032',x,z,8,'black')
    for x in range(-30,30,4):
        for z in range(-12,12,6): b.rect('3032',x,z,0,'dark tan',R90)
    # Black polished edge, sandstone in the open country.
    for x in range(-30,30,4):
        for z in (-12,11): b.rect('2431',x,z,-8,'black')
    for z in range(-11,11,2):
        for x in (-30,29): b.rect('3069b',x,z,-8,'black',R90)
    # Sleepers and continuous steel rails. Their supports are fully stud-connected.
    for x in range(-29,29,2):
        if x not in (-19,-13,-1,3,15,21): b.rect('3666',x,-3,-8,'reddish brown',R90)
    for x in range(-29,27,4):
        for z in (-3,2): b.rect('2431',x,z,-16,'dark bluish gray')
    # Mountain columns leave a real hollow tunnel through the rock.
    for x in range(-29,-19,2):
        for z in range(-11,11,2):
            if -5<=z<=3: continue
            # Highest strata hug the bore; the outside slopes fall away.
            edge=abs(z+.5)
            h=10 if edge<7 else (8 if edge<9 else 5)
            if h != 10: h += ((x+29)//2 + (z+11)//2)%3-1
            for k in range(h):
                col='dark bluish gray' if k%5 not in (2,3) else 'light bluish gray'
                if k==1: col='dark tan'
                b.rect('3003',x,z,-24*(k+1),col)
            # Faceted caps directed out from the tunnel.
            rr=ID if z<0 else R180
            highz=z+1 if z<0 else z
            if h != 10: b.put('3039',20*(x+.5),-24*(h+1),20*highz,'dark bluish gray',rr)
    # Portal: heavy stone piers and a shallow twelve-stud masonry arch.
    for x in (-18,-17):
        for k in range(7):
            for z in (-7,5):
                b.rect('98283',x,z,-24*(k+1),'light bluish gray' if k%3 else 'dark bluish gray',R90)
        b.put('6108',20*x,-240,-10,'light bluish gray',R90)
    # Roof over the tunnel anchored into both rock walls and the portal.
    for x in (-29,-23): b.rect('3028',x,-6,-248,'dark bluish gray',R90)
    # Terraced summit, broken into asymmetrical outcrops.
    for x in range(-29,-17,2):
        for z in range(-5,5,2):
            b.rect('3003',x,z,-272,'dark bluish gray')
            if (x+z)%6:
                b.rect('3003',x,z,-296,'light bluish gray')
                b.put('3039',20*(x+.5),-320,20*(z+1),'dark bluish gray')
            else: b.put('3039',20*(x+.5),-296,20*(z+1),'light bluish gray')
    # Scattered low boulders and dry scrub beyond the tunnel mouth.
    for x,z in [(-14,-9),(-12,8),(-7,-8),(0,8),(9,-9),(18,7),(24,-7),(25,9),(4,-6)]:
        b.rect('3003',x,z,-24,'dark tan')
        b.put('3039',20*(x+.5),-48,20*(z+1),'dark bluish gray' if x<0 else 'dark tan')
    for x,z in [(-11,-11),(-4,10),(8,8),(16,-8),(27,6),(0,-9)]:
        b.put('15279',20*x,0,20*z,'olive green',spin(UP,25 if z>0 else -20))
    # Wind-worn stone chips form small, coherent clusters in the sand.
    for x,z in [(-9,-10),(-8,-10),(-9,-9),(-1,7),(1,7),(3,8),(11,-8),(12,-8),(13,-9),(20,8),(21,9),(23,8)]:
        b.put('54200',20*x,0,20*z,'tan' if x%3 else 'dark tan',spin(UP,(x%4)*90))
    for x,z in [(-15,8),(-16,9),(5,-8),(6,-9),(23,-10),(25,-9)]:
        b.put('6141',20*x,-8,20*z,'dark tan')


def leaping_horse():
    b=Builder('Silver in mid-leap')
    # Two studs across the body, six long; curved shells cover the skeleton.
    b.rect('3795',-3,-1,0,'white')
    b.rect('3001',-1,-1,-24,'white')
    b.rect('3003',-3,-1,-24,'white')
    # Rounded chest and slanted neck leading into a long muzzle.
    b.put('3039',-60,-48,-10,'white',R90)
    headbase=b.rect('3021',-5,-1,-56,'white')
    b.attached('3039',to=headbase.stud[0],by=('hole',2),orient=spin(UP,270),color='white')
    for z,rr in ((-1,ID),(0,R180)):
        eye=b.rect('87087',-3,z,-80,'white',rr)
        b.attached('98138p07',to=eye.open[0],by=('tube',0),color='white')
    b.rect('3023',-3,-1,-88,'white',R90)
    b.rect('3023',-4,-1,-88,'black',R90)
    for z in (-1,0): b.put('54200',-60,-88,20*z,'white',R90)
    # Flowing white mane, a separate texture down the back of the neck.
    # Saddle blankets and the actual molded Western saddle.
    blanket=b.rect('3022',0,-1,-32,'dark blue')
    saddle=b.attached('4491b',to=blanket.stud[0],by=('hole',1),orient=spin(UP,270),color='reddish brown')
    # Four independently aimed legs. The front pair reaches to the next coach.
    base=Pose((0,0,1,1,0,0,0,1,0))
    for x,z,angle in [(-2,-1,62),(-2,0,44),(2,-1,-61),(2,0,-42)]:
        rr=ID if z==-1 else R180
        root=b.rect('87087',x,z,8,'white',rr)
        legrot=spin((0,0,1),angle) @ base
        if z==0: legrot=legrot @ spin((1,0,0),180)
        leg=b.attached('3623',to=root.open[0],by=('hole',0),orient=legrot,color='white')
        b.attached('11477',to=leg.stud[1],by=('hole',1),orient=legrot@R90,color='white')
        b.attached('3070b',to=leg.stud[2],by=('hole',0),orient=legrot,color='light bluish gray')
    # A tail streams backward instead of hanging into the roof.
    rump=b.studs[b.key((40,-24,-20),(0,1,0))]
    b.attached('61678',to=rump,by=('hole',2),orient=spin(UP,270),color='white')
    return b.model, saddle


def rider():
    b=Builder('The masked rider')
    # In riding position the legs' rear holes seat on the saddle studs.
    hips=b.put('3815b',0,0,0,'dark blue')
    for stem,j,ang in [('3816c',0,-90),('3817c',1,90)]:
        b.attached(stem,to=hips.hinge[j],by=('hinge',0),yaw=ang,color='dark blue')
    torso=b.attached('973par',to=hips.fixed[1],by=('fixed',0),color='light bluish gray')
    hands=[]
    for stem,j,swing in [('3818',0,260),('3819',1,300)]:
        arm=b.attached(stem,to=torso.hinge[j],by=('hinge',0),yaw=swing,color='light bluish gray')
        hands.append(b.attached('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=b.attached('3626cpd8k',to=torso.pin[0],by=('socket',0),yaw=55,color='yellow')
    b.attached('3629',to=head.open[0],by=('tube',0),color='white')
    # A coiled black rein in the forward hand reads clearly against the horse.
    b.attached('61975',to=hands[0].clip[0],by=('bar',1),color='black')
    return b.model


def build():
    b=Builder('ROOF OF THE WEST')
    terrain(b)
    b.model.add(locomotive(),pose=move(-320,0,0))
    b.model.add(coach('Front passenger coach'),pose=move(20,0,0))
    rear=b.model.add(coach('Rear passenger coach'),pose=move(360,0,0))
    # Clear display pier under the horse's haunches, attached to exposed roof studs.
    # The rear roof's leading ridge plate lies at world X 220..240, Y -208.
    ridge=next(p for p in rear.what.children if p.what=='3022' and abs(p.pose.t[0]+130)<1e-5 and abs(p.pose.t[1]+208)<1e-5)
    anchor=rear.connector(ridge.stud[0])
    support=b.model.attach('3004',to=anchor,by=('hole',0),orient=R90,color='trans clear')
    horse,saddle=leaping_horse()
    mount=next(p for p in horse.children if p.what=='87087' and p.pose.t==(40.0,8.0,-20.0)).hole[0]
    h=b.model.attach(horse,to=support.stud[0],by=mount,orient=ID)
    b.put('3666',190,-56,-20,'black')
    b.put('3666',-150,-56,-20,'black')
    fig=rider()
    # Use the hole in the seated right leg as the physical rider mount.
    right=fig.children[1]
    b.model.attach(fig,to=h.connector(saddle.stud[0]),by=right.hole[0],orient=spin(UP,270))
    return b.model

if __name__=='__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=28,el=22,width=1800,height=1000)
