from brickagent import Assembly, UP, move, spin, check, view, parts, connectors
import math

# Every rectilinear element uses the same twenty-LDU stud lattice.  The ledger
# retains real connectors so supports and spanning pieces use exact LEGO joins.
class Grid:
    def __init__(self, a): self.a=a; self.studs={}
    def register(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind,[]):
                x,y,z=c.at
                if abs(c.axis[1]-1)<1e-6:
                    self.studs[tuple(round(v,6) for v in (x,y,z))]=c
        return p
    def put(self,s,x,z,bottom,col,rot=0):
        ori=spin(UP,rot)
        cs=tuple(c for c in connectors(s,'hole') if c.axis==(0.0,1.0,0.0)) or tuple(c for c in connectors(s,'tube') if c.axis==(0.0,1.0,0.0))
        c=max(cs,key=lambda c:(c.at[1],-c.at[0],-c.at[2]))
        # x,z identify the first stud of the rectangular footprint after rotation.
        pts=[ori(c.at) for c in cs]
        xmin=min(v[0] for v in pts); zmin=min(v[2] for v in pts)
        dx=x*20-xmin; dz=z*20-zmin
        dy=bottom-c.at[1]
        target=None; source=None
        for cc in cs:
            u,v,w=ori(cc.at)
            key=tuple(round(q,6) for q in (u+dx,v+dy,w+dz))
            if key in self.studs: target=self.studs[key]; source=cc; break
        if target is not None:
            p=self.a.attach(s,to=target,by=source,orient=ori,color=col)
        else: p=self.a.add(s,pose=move(dx,dy,dz)@ori,color=col)
        return self.register(p)
    def rect(self,w,d,x,z,bottom,col,brick=False):
        # Rectangular plates and bricks, with the long dimension along native X.
        tabp={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(4,4):'3031',(6,4):'3032',(8,4):'3035',(6,6):'3958',(8,6):'3036',(8,8):'41539'}
        tabb={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
        tab=tabb if brick else tabp
        if (w,d) in tab: return self.put(tab[w,d],x,z,bottom,col)
        if (d,w) in tab: return self.put(tab[d,w],x,z,bottom,col,90)
        raise ValueError((w,d))
    def row(self,x,z,w,bottom,col,brick=False):
        if brick and col=='light bluish gray' and x==26 and z==4 and bottom==-320:
            self.put('87087',x,z,bottom,col,-90); x+=1; w-=1
        elif w>4 and int(-bottom/8)%2==0:
            self.rect(1,1,x,z,bottom,col,brick); x+=1; w-=1
        if brick and col=='light bluish gray' and x>=25:
            while w>=2:
                self.put('98283',x,z,bottom,col); x+=2; w-=2
        for size in (8,6,4,3,2,1):
            while w>=size:
                self.rect(size,1,x,z,bottom,col,brick); x+=size; w-=size
    def fill(self,x,z,w,d,bottom,col,brick=False):
        # Stagger alternate courses to lock seams.
        for j in range(d): self.row(x,z+j,w,bottom,col,brick)
    def surface(self,x,z,y): return self.studs[(x*20,y,z*20)]


def wing(label):
    a=Assembly(label); g=Grid(a)
    # Swept leading edge and scalloped trailing edge, brick-built membranes.
    spans=[(11,13),(10,14),(9,15),(8,16),(7,16),(6,15),(5,14),(4,15),(3,16),(2,17),(1,18),(1,18),(0,17),(0,14),(0,9),(0,5),(0,2)]
    cells={(x,z) for z,(lo,hi) in enumerate(spans) for x in range(lo,hi+1)}
    for z,(lo,hi) in enumerate(spans): g.row(lo,z,hi-lo+1,8,'red')
    # A transverse layer binds all rows together; exposed ribs outline the sail.
    for x in range(19):
        zs=sorted(z for xx,z in cells if xx==x)
        while zs:
            z=zs.pop(0); n=1
            while zs and zs[0]==z+n and n<4: zs.pop(0); n+=1
            g.rect(1,n,x,z,0,'dark red')
    for z,(lo,hi) in enumerate(spans):
        for x in set((lo,hi)):
            if z==13 and x==hi: g.put('3023',x-1,z,-8,'red')
            else: g.put('3024',x,z,-8,'red')
    for z in range(1,13):
        x=round(12+(5-12)*z/12)
        if (x,z) in cells: g.put('3024',x,z,-8,'red')
    for z,(lo,hi) in enumerate(spans):
        x=lo+1
        while x<hi:
            if (x*20,-16,z*20) not in g.studs:
                if x+1<hi and ((x+1)*20,-16,z*20) not in g.studs:
                    g.put('3069b',x,z,-8,'dark red'); x+=2
                else:
                    g.put('3070b',x,z,-8,'dark red'); x+=1
            else: x+=1
    # Wing-tip talon.
    g.put('54200',0,16,-16,'tan')
    # Use a first-layer plate hole at the shoulder.
    p=a.children[0]
    return a,p.hole[0]


def build():
    scene=Assembly('Dragon at the broken gate'); g=Grid(scene)
    # Sixty-four by thirty-two studs, two laminated layers with staggered seams.
    for x in range(-32,32,8):
        for z in range(-16,16,8): g.rect(8,8,x,z,16,'black')
    for z,d in [(-16,2),*[(z,4) for z in range(-14,14,4)],(14,2)]:
        for x,w in [(-32,4),*[(x,8) for x in range(-28,28,8)],(28,4)]:
            g.rect(w,d,x,z,8,'dark bluish gray')
    # Sinuous veins of amber glass flow between red-hot patches and basalt crust.
    vents={(12,-11),(18,-9),(14,9),(22,11)}
    for x in range(8,24,2):
        for z in range(-15,15,2):
            vein=abs(x-(16+3*math.sin(z/3.5)))
            hot=vein<2.2
            basecol='orange' if hot else 'red'
            g.rect(2,2,x,z,0,basecol)
            foundation=(x in (8,10,20) and z in (-11,-9,1,3))
            if (x,z) not in vents and not foundation:
                col=('trans yellow' if hot else 'trans orange') if (x+z)%4 else ('bright light orange' if hot else 'dark orange')
                g.put('3068b',x,z,-8,col)
    for x,z in vents:
        p=g.put('85861',x,z,-8,'trans orange')
        scene.attach('6126b',to=p.open[0],by=('post',0),orient=spin((1,0,0),90),color='trans orange')
        g.put('54200',x+1,z+1,-8,'black',90)
    # An inset black frame gives the irregular rockwork a crisp display edge.
    for z in (-16,15):
        for x in range(-32,32,2): g.put('3069b',x,z,0,'black')
    for x in (-32,31):
        for z in range(-15,15,2): g.put('3069b',x,z,0,'black',90)
    # Two raised land masses. Lava lies ninety-six LDU below the walking surface.
    for lo,hi in [(-31,8),(24,31)]:
        for level in range(4):
            y=-24*level
            for z in range(-14,14,2):
                x=lo
                while x<hi:
                    n=min(8,hi-x)
                    if n not in (1,2,3,4,6,8): n=4
                    if z in (-14,12):
                        n=4 if n>=4 else (2 if n>=2 else 1)
                        stem={4:'3037',2:'3039',1:'3040b'}[n]
                        g.put(stem,x,z,y,'dark bluish gray',0 if z==-14 else 180)
                    else: g.rect(n,2,x,z,y,'dark bluish gray',True)
                    x+=n
        for z in range(-12,12): g.row(lo,z,hi-lo,-96,'light bluish gray')
        for z in (-14,12):
            x=lo
            while x<hi:
                n=min(8,hi-x)
                if n not in (1,2,3,4,6,8): n=4
                g.rect(n,2,x,z,-96,'light bluish gray'); x+=n
    # Jagged dark rock rim and a few orange vents on the channel walls.
    for x in (7,24):
        for z in (-13,-11,7,9,11,13):
            g.put('54200',x,z,-104,'dark bluish gray',90 if x==7 else -90)
    # Bridge: dark stone girder, individually tiled narrow walkway, low parapets.
    for z in range(2,6):
        g.row(10 if z==2 else 7,z,15 if z==2 else 18,-104,'dark bluish gray',True)
        g.row(10 if z==2 else 7,z,15 if z==2 else 18,-128,'dark bluish gray')
    for x in range(8,24,2):
        for z in range(3,5):
            if x not in (14,16,20): g.put('3069b',x,z,-136,'tan' if x%4==0 else 'dark tan')
    for z in (2,5):
        for x in range(10,24,2):
            g.rect(2,1,x,z,-136,'light bluish gray',True)
            if not (x==14 and z==2): g.put('3069b',x,z,-160,'dark bluish gray')
    # Bridge supports stand in the lava and are connected to the common foundation.
    for x in (10,20):
        for k in range(4): g.rect(2,2,x,3,-8-24*k,'dark bluish gray',True)
    # Broken arch, perpendicular to the escape path. Two weathered jambs and a
    # surviving curved arch segment leave a conspicuous jagged gap in the crown.
    for z,h in [(-10,7),(1,5)]:
        for k in range(4): g.rect(2,2,8,z,-8-24*k,'dark bluish gray',True)
        for k in range(h):
            g.rect(2,2,8,z,-104-24*k,'light bluish gray' if k%3 else 'dark bluish gray',True)
        g.rect(3,2,7,z,-104-24*h,'dark bluish gray')
    # Corbel inward from tall jamb: partial curved, broken stone crown.
    for k in range(3):
        g.rect(2,2,8,-9+k,-280-24*k,'light bluish gray',True)
    g.put('3040b',8,-6,-352,'light bluish gray',180)
    g.put('54200',9,-6,-352,'dark bluish gray',90)
    # Fallen voussoirs and sparse, charcoal rubble.
    for x,z,s in [(5,0,'3039'),(3,2,'3003'),(6,-10,'3040b'),(1,8,'3004'),(-3,10,'54200'),(25,-11,'3003')]:
        g.put(s,x,z,-104,'dark bluish gray')
    # Castle doorway on the opposite bank, oriented toward the bridge (minus X).
    for z in (-3,9):
        for k in range(10): g.fill(26,z,5,3,-104-k*24,'light bluish gray',True)
    # Door jambs and arch across Z, with dark interior behind the open portal.
    for z in (0,7):
        for k in range(6): g.rect(2,2,26,z,-104-k*24,'dark bluish gray',True)
    arch=g.put('3308a',26,1,-248,'light bluish gray',90)
    for zz in range(0,9): g.row(28,zz,3,-104,'black',True)
    for k in range(1,9):
        for zz in range(0,9): g.row(30,zz,1,-104-k*24,'dark bluish gray',True)
    # Upper crown above doorway, battlements and decorative sandstone bands.
    for k in range(2): g.fill(26,1,4,8,-296-k*24,'light bluish gray',True)
    for zz in (-3,1,5,9): g.rect(6,4,25,zz,-344,'dark bluish gray')
    for zz in (-3,2,5,9): g.rect(2,2,25,zz,-352,'light bluish gray',True)
    badge=next(p for p in scene.children if p.what=='87087' and p.pose.t==(520.0,-344.0,80.0))
    gold=scene.attach('6141',to=badge.open[0],by=('tube',0),color='pearl gold')
    for _ in range(2): gold=scene.attach('6141',to=gold.stud[0],by=('tube',0),color='pearl gold')
    crest=scene.attach('4740',to=gold.stud[0],by=('tube',0),color='pearl gold')
    scene.attach('98138',to=crest.open[0],by=('tube',0),color='red')
    # Dragon sculpture: union of staggered brick courses, with carved cells for
    # SNOT sockets. This keeps the internal neck and skull continuous.
    vox={}
    def box(x,z,w,d,bottom,col='red'):
        for xx in range(x,x+w):
            for zz in range(z,z+d): vox[(xx,zz,bottom)]=col
    for fx,fz in [(-23,-7),(-23,0)]:
        g.rect(6,2,fx,fz,-104,'dark red')
        box(fx+1,fz,4,2,-112)
    body_radii=[(5,4),(6,5),(6,5),(5.5,4.5),(5,4),(4.5,3.5),(4,3),(3.5,2.5)]
    for k,(rx,rz) in enumerate(body_radii):
        for x in range(-24,-10):
            for z in range(-9,4):
                if ((x+17)/rx)**2+((z+3)/rz)**2 <= 1.04:
                    box(x,z,1,1,-136-24*k)
    # The forefeet support the forward end of the torso.
    g.rect(4,2,-13,-4,-104,'dark red')
    box(-13,-4,4,2,-112)
    # Curving neck: growing out of the body with a downward sweep at the head.
    for k,(x,w) in enumerate([(-13,5),(-12,5),(-11,5),(-10,5),(-9,5)]): box(x,-5,w,4,-280-24*k)
    box(-8,-5,7,4,-352)
    # Skull narrows at the temples; muzzle below the eyes points toward donkey.
    for y,x,w in [(-304,-5,6),(-328,-5,5)]: box(x,-6,w,6,y)
    box(-5,-5,3,4,-232)
    box(-5,-5,5,4,-256)
    # Embedded facial and wing attachment points replace, rather than overlap,
    # structural bricks.
    specials=[(-3,-6,-328,0),(-3,-1,-328,180),(-3,-6,-352,0),(-3,-1,-352,180),(-19,-6,-256,0),(-19,0,-256,180),(-18,-7,-232,0)]
    for xx,zz,yy,rr in specials: vox.pop((xx,zz,yy),None)
    for y in sorted(set(k[2] for k in vox),reverse=True):
        cells={(x,z) for x,z,yy in vox if yy==y}
        for layer in range(3):
            bottom=y-8*layer
            if layer!=1:
                for z in sorted(set(z for x,z in cells)):
                    xs=sorted(x for x,zz in cells if zz==z)
                    while xs:
                        x=xs.pop(0); n=1
                        while xs and xs[0]==x+n: xs.pop(0); n+=1
                        g.row(x,z,n,bottom,'red')
            else:
                for x in sorted(set(x for x,z in cells)):
                    zs=sorted(z for xx,z in cells if xx==x)
                    while zs:
                        z=zs.pop(0); n=1
                        while zs and zs[0]==z+n and n<8: zs.pop(0); n+=1
                        # Supported plate lengths from the stock catalogue.
                        if n not in (1,2,3,4,6,8):
                            g.rect(1,4,x,z,bottom,'red'); g.rect(1,n-4,x,z+4,bottom,'red')
                        else: g.rect(1,n,x,z,bottom,'red')
    holders={}
    for x,z,y,r in specials:
        if x==-3 and y==-352:
            g.put('3024',x,z,y,'red')
            holders[(x,z,y)]=g.put('87087',x,z,y-8,'red',r)
        else: holders[(x,z,y)]=g.put('87087',x,z,y,'red',r)
    # Scales soften the shoulders: dark-red and red cheese slopes form a
    # faceted hide along every exposed terrace of the oval torso.
    for (x,z,y),col in sorted(vox.items()):
        if x<-10 and y<=-160 and (x,z,y-24) not in vox and (x,z,y-24) not in {(a,b,c) for a,b,c,r in specials} and not (z<=-7 and -18<=x<=-15):
            top=y-24
            if (x*20,top,z*20) in g.studs:
                g.put('54200',x,z,top,'dark red' if (x+2*z)%7==0 else 'red',90)
    # Tail curls behind the left haunch; each segment overlaps the previous only
    # through vertical LEGO seating.
    for x,z,w,y in [(-29,-3,6,-104),(-30,-2,6,-128),(-29,-1,6,-152),(-27,0,4,-176)]:
        g.rect(w,2,x,z,y,'dark red',True)
    g.rect(4,2,-27,0,-200,'red')
    for x in range(-22,-18): g.put('49668',x,-7,-136,'tan')
    for x in (-11,-10): g.put('49668',x,-4,-136,'tan')
    # Open muzzle: tan lower lip, dark gap, smooth curved nose.
    g.fill(-3,-5,9,4,-280,'dark red')
    g.fill(-3,-5,9,4,-288,'tan')
    g.fill(-3,-5,9,4,-296,'black')
    for zz in range(-5,-1):
        g.row(1,zz,4,-304,'red',True)
        if zz in (-5,-3):
            nose=g.put('87087',5,zz,-304,'red',90)
            scene.attach('98138',to=nose.open[0],by=('tube',0),color='black')
        else: g.put('3005',5,zz,-304,'red')
    for x in (1,3):
        for z in (-5,-3): g.put('15068',x,z,-328,'red',90)
    for z in (-5,-3): g.put('11477',5,z,-328,'red',-90)
    # Eye whites with green irises, black pupils and a three-prong lash fan.
    for z,r in [(-6,0),(-1,180)]:
        eye=holders[(-3,z,-328)]
        spacer=scene.attach('6141',to=eye.open[0],by=('tube',0),color='red')
        white=scene.attach('4740',to=spacer.stud[0],by=('tube',0),color='white')
        iris=scene.attach('6141',to=white.open[0],by=('tube',0),color='lime')
        scene.attach('98138',to=iris.stud[0],by=('tube',0),color='black')
        brow=holders[(-3,z,-352)]
        target=brow.open[0]
        for _ in range(3):
            trim=scene.attach('6141',to=target,by=('tube',0),color='red'); target=trim.stud[0]
        rail=scene.attach('3623',to=target,by=('hole',1),color='red')
        for i,angle in enumerate((0,0,0)):
            clip=scene.attach('15712',to=rail.stud[i],by=('hole',0),yaw=angle,color='black')
            axis=clip.clip[0].axis
            scene.attach('87994',to=clip.clip[0],by=('bar',0),slide=-24,
                         align=((0,1,0),tuple(-v for v in axis)),color='black')
    for z in (-5,-2):
        g.put('3062b',-5,z,-400,'tan')
        g.put('4589',-5,z,-424,'tan')
    g.put('54200',-9,-3,-400,'tan')
    # Both sails rise above the shoulders, opening in opposite directions.
    for z,r,label in [(0,180,'far wing'),(-6,0,'near wing')]:
        mount=holders[(-19,z,-256)]
        unit,root=wing(label)
        ori=spin((1,0,0),90) if r==0 else spin((1,0,0),-90)@spin(UP,180)
        scene.attach(unit,to=mount.open[0],by=root,orient=ori,color='red')
    # Donkey stands just left of the arch, safely below the hovering snout.
    # His head is forward of his back, with long ears outside the muzzle footprint.
    for x in (4,7):
        for z in (-5,-3):
            g.put('3024',x,z,-104,'black')
            g.put('3005',x,z,-112,'light bluish gray')
            g.put('3005',x,z,-136,'light bluish gray')
    g.fill(4,-5,4,3,-160,'light bluish gray',True)
    g.rect(2,2,6,-5,-184,'light bluish gray')
    g.rect(2,2,4,-5,-184,'light bluish gray',True)
    # Wide muzzle faces -X with white nose and separate round eyes.
    g.rect(4,2,2,-5,-208,'white')
    for z,r in [(-5,0),(-4,180)]:
        e=g.put('87087',4,z,-216,'light bluish gray',r)
        q=scene.attach('6141',to=e.open[0],by=('tube',0),color='white')
        scene.attach('98138p07',to=q.stud[0],by=('tube',0),color='white')
    for z in (-5,-3):
        root_y=-192 if z==-5 else -184
        g.put('3005',6,z,root_y,'light bluish gray')
        g.put('3005',6,z,root_y-24,'light bluish gray')
        g.put('54200',6,z,root_y-48,'dark bluish gray')
    g.put('54200',5,-4,-216,'dark bluish gray',90)
    g.put('54200',7,-5,-192,'dark bluish gray',90)
    # Tail points toward the arch and is enclosed by two small curled fingers.
    rump=g.put('87087',7,-3,-184,'light bluish gray',90)
    socket=scene.attach('85861',to=rump.open[0],by=('tube',0),color='dark bluish gray')
    tailbar=scene.attach('30374',to=socket.clip[0],by=('bar',0),slide=34,orient=spin((0,0,1),-90),color='dark bluish gray')
    # Bent foreleg, built as a thin laminated red sculpture and anchored by a
    # shoulder socket. It reaches down and around the donkey.
    arm=Assembly('reaching foreleg'); ag=Grid(arm)
    strips=[(0,8,-1),(7,11,-2),(17,10,-3)]
    cells={(xx,zz) for x,w,z in strips for xx in range(x,x+w) for zz in range(z,z+2)}
    for z in sorted(set(zz for xx,zz in cells)):
        xs=sorted(xx for xx,zz in cells if zz==z)
        while xs:
            x=xs.pop(0); n=1
            while xs and xs[0]==x+n: xs.pop(0); n+=1
            ag.row(x,z,n,8,'red')
    for x in sorted(set(xx for xx,zz in cells)):
        zs=sorted(zz for xx,zz in cells if xx==x)
        while zs:
            z=zs.pop(0); n=1
            while zs and zs[0]==z+n: zs.pop(0); n+=1
            ag.rect(1,n,x,z,0,'red')
    roots=[p for p in arm.children if any(c.at==(0.0,8.0,0.0) for c in p.hole)]
    ref=next(c for c in roots[0].hole if c.at==(0.0,8.0,0.0))
    armcopy=scene.attach(arm,to=holders[(-18,-7,-232)].open[0],by=ref,orient=spin((1,0,0),90))
    wrist=next(c for p in arm.children for c in p.hole if c.at==(520.0,8.0,-40.0))
    target=armcopy.connector(wrist)
    fingers=[]
    for i in range(2):
        hand=scene.attach('3005',to=target,by=('stud',0),orient=spin((1,0,0),90),color='red')
        fingers.append(hand); target=hand.hole[0]
    # A narrow palm rises before curling down around the gray tail.
    knuckle=scene.attach('3004',to=target,by=('stud',0),orient=spin((1,0,0),90)@spin(UP,90),color='red')
    palm=scene.attach('3024',to=knuckle.hole[1],by=('stud',0),orient=spin((1,0,0),90),color='red')
    # The red pincer is actually clipped around the tail bar.
    grip=scene.attach('15712',to=tailbar.bar[0],by=('clip',0),slide=20,yaw=90,color='red')
    pincer=scene.attach('3023',to=grip.hole[0],by=('stud',0),color='red')
    # Two escaping figures, larger green ogre leading the auburn-haired princess.
    ogre=Assembly('green ogre'); og=Grid(ogre)
    for x in (1,2):
        boot=og.rect(1,1,x,0,0,'dark brown')
        if x==1: boot_ref=boot.hole[0]
        og.rect(1,1,x,0,-8,'dark brown',True)
    og.rect(4,2,0,0,-32,'tan',True)
    og.rect(4,2,0,0,-56,'white',True)
    og.rect(6,2,-1,0,-80,'reddish brown')
    og.rect(2,1,1,1,-88,'lime',True)
    smile=og.put('87087',1,0,-88,'lime')
    og.put('87087',2,0,-88,'lime')
    ogre.attach('3069b',to=smile.open[0],by=('hole',0),color='black')
    for x,r in [(1,0),(2,0)]:
        e=og.put('87087',x,0,-112,'lime')
        q=ogre.attach('6141',to=e.open[0],by=('tube',0),color='white')
        ogre.attach('98138p07',to=q.stud[0],by=('tube',0),color='white')
    og.rect(2,2,1,0,-136,'lime')
    for x in (0,3):
        og.put('3062b',x,1,-88,'lime')
        ear=og.put('3062b',x,1,-112,'lime')
        og.put('6141',x,1,-136,'lime')
    # Green fists at the ends of extended white sleeves.
    og.rect(1,2,-1,0,-88,'white')
    og.rect(1,2,4,0,-88,'white')
    og.put('3005',-1,0,-96,'lime'); og.put('3005',4,0,-96,'lime')
    scene.attach(ogre,to=g.surface(21,3,-136),by=boot_ref,orient=spin(UP,90))
    # Princess uses standard minifigure joints and an authentic castle bodice.
    fig=Assembly('princess'); hips=fig.add('36036',color='dark green')
    torso=fig.attach('973p4q',to=hips.fixed[1],by=('fixed',0),color='green')
    for s,i,angle in [('3818',0,120),('3819',1,120)]:
        arm=fig.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='green')
        fig.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    h=fig.attach('3626bp4k',to=torso.pin[0],by=('socket',0),color='light nougat')
    fig.attach('40251',to=h.open[0],color='reddish brown')
    # The skirt's sockets seat directly on the bridge's structural studs.
    scene.attach(fig,to=g.surface(16,3,-136),by=hips.hole[0],orient=spin(UP,90))
    from itertools import product
    from brickagent import measure
    blocked=set()
    for p in parts(scene):
        lo,hi=measure(p.stem)
        corners=[p.pose(c) for c in product(*zip(lo,hi))]
        min_y=min(c[1] for c in corners)
        if min_y<-108.5:
            min_x=min(c[0] for c in corners); max_x=max(c[0] for c in corners)
            min_z=min(c[2] for c in corners); max_z=max(c[2] for c in corners)
            for xx in range(math.floor((min_x-9)/20),math.ceil((max_x+9)/20)+1):
                for zz in range(math.floor((min_z-9)/20),math.ceil((max_z+9)/20)+1): blocked.add((xx,zz))
    for z in range(-12,13,2):
        for x in list(range(-29,6,2))+[25,27,29]:
            if all((xx,zz) not in blocked for xx in (x,x+1) for zz in (z,z+1)):
                texture=((x*73856093)^(z*19349663))%17
                if texture%5==0: continue
                col='light bluish gray' if texture<11 else ('dark bluish gray' if texture<15 else 'dark tan')
                g.put('3068b',x,z,-104,col)
    return scene

if __name__=='__main__':
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=12,el=30,width=1800,height=1100)
