"""THE LAST HAUL — a brick-built fishing-boat and breaching great-white diorama."""
from brickagent import Assembly, ID, UP, move, spin, connectors, parts, check, view
from pathlib import Path
import random

class Grid:
    """Stud-addressed construction; coordinates are LDU and all seats use attach."""
    def __init__(self, model):
        self.m=model
        self.studs={}
    def register(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                if tuple(round(v,6) for v in c.axis)==(0.0,1.0,0.0):
                    self.studs[tuple(round(v,6) for v in c.at)]=c
        return p
    def put(self,stem,x,y,z,color,rot=0,free=False):
        ori=spin(UP,rot) if rot else ID
        desired=move(x,y,z)@ori
        # Pick an exactly coincident underside socket, never approximate a seat.
        for c in tuple(connectors(stem,'hole'))+tuple(connectors(stem,'tube')):
            q=desired(c.at)
            key=tuple(round(v,6) for v in q)
            if key in self.studs:
                p=self.m.attach(stem,to=self.studs[key],by=(c.type,c.index),orient=ori,color=color)
                return self.register(p)
        if not free:
            raise ValueError(f'No supporting stud for {stem} at {(x,y,z)}')
        return self.register(self.m.add(stem,pose=desired,color=color))
    def rect(self,x0,z0,nx,nz,y,color,brick=False):
        # x0/z0 are lower footprint boundaries, in studs.
        table={(1,1):'3005' if brick else '3024',(2,1):'3004' if brick else '3023',
               (3,1):'3622' if brick else '3623',(4,1):'3010' if brick else '3710',
               (6,1):'3009' if brick else '3666',(8,1):'3008' if brick else '3460',
               (2,2):'3003' if brick else '3022',(3,2):'3002' if brick else '3021',
               (4,2):'3001' if brick else '3020',(6,2):'2456' if brick else '3795',
               (8,2):'3007' if brick else '3034',(4,4):'3031',(8,4):'3035'}
        step=2 if nz%2==0 else 1
        for iz in range(0,nz,step):
            rem=nx; ix=0
            while rem:
                n=next(v for v in [8,6,4,3,2,1] if v<=rem and (v,step) in table)
                self.put(table[n,step],20*(x0+ix+n/2),y,20*(z0+iz+step/2),color,free=(y==0))
                rem-=n; ix+=n


def fisherman(name,harpoon=False):
    f=Assembly(name)
    hips=f.add('3815b',color='dark blue' if harpoon else 'dark tan')
    right=f.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='dark blue' if harpoon else 'dark tan')
    f.attach('3817c',to=hips.hinge[1],by=('hinge',0),yaw=0 if harpoon else 55,color='dark blue' if harpoon else 'dark tan')
    torso=f.attach('973p73' if harpoon else '973p13',to=hips.fixed[1],by=('fixed',0),color='olive green' if harpoon else 'medium blue')
    hands=[]
    for stem,i,a in [('3818',0,245 if harpoon else 265),('3819',1,225 if harpoon else 285)]:
        arm=f.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=a,color='olive green' if harpoon else 'medium blue')
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=f.attach('3626bpa4' if harpoon else '3626cpbh',to=torso.pin[0],by=('socket',0),yaw=0 if harpoon else 180,color='yellow')
    f.attach('90541' if harpoon else '3901',to=head.open[0],color='black' if harpoon else 'dark brown')
    if harpoon:
        spear=f.attach('57467',to=hands[0].clip[0],by=('bar',1),color='light bluish gray',flip=False)
    return f,right.hole[2]


def boat():
    m=Assembly('01 Weathered fishing vessel'); g=Grid(m)
    base=None # first plate is the keel mounting reference
    # Lower hull: eight studs wide, flared sides, and a flat working transom.
    for z in [-3,-1,1,3]:
        for x in [-6,2,10]:
            p=g.put('3034',x*20,0,z*20,'dark brown',free=True)
            if base is None:base=p
    for z in [-3,-1,1,3]:g.put('3022',300,0,z*20,'dark brown',free=True)
    # First hull course, including outward flare.
    g.rect(-10,-3,26,6,-24,'reddish brown',brick=True)
    for x in range(-10,16,2):
        g.put('3660b',(x+1)*20,-24,-70,'dark brown')
        g.put('3660b',(x+1)*20,-24,70,'dark brown',180)
    # Second hull course. Irregular oxides and grey repairs interrupt the timber.
    g.rect(-10,-4,26,8,-48,'reddish brown',brick=True)
    for z in [-4.5,4.5]:
        for x in range(-10,16,2):
            c='dark brown' if x%6 else 'dark tan'
            p=g.put('11211',(x+1)*20,-48,z*20,c,0 if z<0 else 180)
            # External rubbing strip, with a few oxidized patches.
            m.attach('3069b',to=p.open[0],by=('hole',0),color='dark brown' if x%8 else 'dark orange')
    # Structural deck plates span all lower seams.
    g.rect(-10,-5,26,10,-56,'dark tan')
    # Fine deck planks. Leave the mounting studs for equipment and crew exposed.
    reserved=set((x,z) for x in range(-10,-8) for z in [-1,0])
    for x0,z0,nx,nz in [(-9,-3,10,6),(4,-3,2,2),(9,-2,2,2),(2,2,4,2),(11,2,4,2),(12,-1,2,2),(1,-3,5,3),(7,2,2,2)]:
        reserved.update((x,z) for x in range(x0,x0+nx) for z in range(z0,z0+nz))
    rng=random.Random(4)
    for z in range(-4,4):
        x=-10
        while x<15:
            if (x,z) in reserved: x+=1; continue
            n=2 if x+1<15 and (x+1,z) not in reserved else 1
            g.put('3069b' if n==2 else '3070b',(x+n/2)*20,-64,(z+.5)*20,rng.choice(['tan','dark tan','reddish brown','dark tan']))
            x+=n
    # Gunwales: low sides show the crowded rear deck and sit very near the sea.
    for z in [-4.5,4.5]:
        for x in range(-10,16,2):
            p=g.put('3004',(x+1)*20,-80,z*20,'reddish brown' if x%4 else 'dark brown')
            if not (z>0 and x==8):g.put('3069b',(x+1)*20,-88,z*20,'dark tan')
    # Transom.
    for z in [-3,-1,1,3]:
        g.put('3004',310,-80,z*20,'dark brown',90)
        g.put('3069b',310,-88,z*20,'dark tan',90)
    # A continuous boat-bow silhouette, with interleaved oxidized timber layers.
    for y in range(-8,-57,-8):
        g.put('2621',-290,y,0,'dark tan' if y==-56 else 'reddish brown' if y%24 else 'dark brown',-90,free=(y==-8))
    g.put('3022',-200,-64,0,'dark tan')
    for x in [-320,-280]:
        for z in [-10,10]:
            g.put('3069b',x,-64,z,'tan')
    for z in [-30,30]:
        bollard=g.put('3062b',-250,-80,z,'black')
        g.put('6141',-250,-88,z,'dark bluish gray')
    # Cabin: white paint, dark blue sill, windows on both sides, open rear doorway.
    g.rect(-9,-3,10,6,-64,'dark blue')
    for z in [-2.5,2.5]:
        for x in [-8,-6,-4,-2,0]:
            g.put('3004',x*20,-88,z*20,'white')
        for x in [-6]:
            win=g.put('3853',x*20,-160,z*20,'white',0 if z<0 else 180)
            m.attach('3855b',to=win.hinge[6],by=('hinge',0),color='trans light blue')
        for x in [-8.5,-3.5,.5]:
            for y in [-112,-136,-160]:g.put('3005',x*20,y,z*20,'white')
        for y in [-112,-136,-160]:g.put('3622',-30,y,z*20,'white' if y==-160 else 'trans light blue')
        g.put('3460',-80,-168,z*20,'white')
        for x in [-8.5,.5]:g.put('3024',x*20,-168,z*20,'white')
    # Forward windscreen: stacked transparent bricks give a broad seaworthy view.
    for z in [-1.5,-.5,.5,1.5]:
        g.put('3005',-170,-88,z*20,'white')
        g.put('3005',-170,-112,z*20,'trans light blue')
        g.put('3005',-170,-136,z*20,'trans light blue')
        g.put('3005',-170,-160,z*20,'white')
        g.put('3024',-170,-168,z*20,'white')
    for z in [-1.5,1.5]:
        for y in [-88,-112,-136,-160]:g.put('3005',10,y,z*20,'white')
        g.put('3024',10,-168,z*20,'white')
    # Rear lintel bridges the open doorway.
    g.put('3710',10,-176,0,'white',90)
    for z in [-2.5,2.5]:
        g.put('3460',-80,-176,z*20,'white')
        for x in [-8.5,.5]:g.put('3024',x*20,-176,z*20,'white')
    for z in [-1.5,-.5,.5,1.5]:g.put('3024',-170,-176,z*20,'white')
    # White roof with rounded navy perimeter and equipment.
    g.rect(-10,-4,12,8,-184,'white')
    for z in [-3.5,3.5]:
        for x in [-8,-4,0]:g.put('2431',x*20,-192,z*20,'dark blue')
    # Roof interior uses tiles, with selected studs retained for the mast and fixtures.
    for z in range(-3,3):
        for x in range(-9,1,2):
            if x in [-3,-1] and z in [-1,0]:continue
            g.put('3069b',(x+1)*20,-192,(z+.5)*20,'white')
    # Tall mast: reinforced base, narrowing stepped timber spar, cross tree and lamp.
    mast=g.put('4032a',-40,-192,0,'dark bluish gray')
    for y in range(-216,-337,-24):mast=g.put('3941',-40,y,0,'reddish brown')
    cap=g.put('4032a',-40,-344,0,'dark brown')
    cross=g.put('3666',-40,-352,-10,'dark brown')
    spar=g.put('3062b',-50,-376,-10,'reddish brown')
    spar=g.put('3062b',-50,-400,-10,'reddish brown')
    spar=g.put('3062b',-50,-424,-10,'reddish brown')
    flag=g.put('4495',-50,-448,-10,'dark red',90)
    # Cross tree, attached off the square stud grid on the mast cap.
    for x in [-90,10]:
        lamp=g.put('3062b',x,-376,-10,'black')
        g.put('6141',x,-384,-10,'trans yellow')
    # Short exhaust stack beside roof, mounted on the exposed roof strip.
    pipe=g.put('3062b',-190,-208,50,'black')
    g.put('3062b',-190,-232,50,'black');g.put('6141',-190,-240,50,'dark bluish gray')
    # Working deck: hatch, fish bin, coiled lines, bollards, fishing rod and crate.
    g.rect(2,2,4,2,-64,'dark brown')
    g.put('3068b',60,-72,60,'dark bluish gray');g.put('3068b',100,-72,60,'dark bluish gray')
    for x in [240,280]:
        p=g.put('3004',x,-80,70,'dark brown')
        g.put('3069b',x,-88,70,'dark tan')
    # Rope coils: round plates and centrally fitted round bricks on open deck.
    for x,z in [(60,-40),(160,60)]:
        g.put('4032a',x,-64,z,'tan')
        g.put('4032a',x,-72,z,'dark tan')
    # Deck winch.
    w=g.put('3022',260,-64,0,'dark bluish gray')
    g.put('3941',260,-88,0,'black')
    g.put('4032a',260,-96,0,'dark bluish gray')
    g.put('6141',250,-104,-10,'reddish brown')
    # Fishing pole in an upright clip at the far rail.
    clip=g.put('4085c',170,-88,90,'black',180)
    m.attach('93222',to=clip.clip[0],by=('bar',0),color='dark tan',orient=spin(UP,180),slide=12)
    # Crew at the stern and just outside the cabin, both looking at the shark.
    f,foot=fisherman('Captain — harpoon poised',True)
    m.attach(f,to=g.studs[(190.0,-56.0,-30.0)],by=foot,orient=ID)
    f,foot=fisherman('Deckhand — retreating',False)
    m.attach(f,to=g.studs[(90.0,-56.0,-30.0)],by=foot,orient=spin(UP,0))
    return m,base.hole[0]


def shark():
    m=Assembly('02 Breaching great white');g=Grid(m)
    base=g.put('3035',0,0,20,'dark bluish gray',free=True)
    g.rect(-4,-2,8,1,0,'dark bluish gray')
    mount=m.attach('14418',to=base.hole.near((10,8,30)),by=('open',0),orient=spin(UP,90),color='dark bluish gray')
    dorsal=None;upper=None
    # Narrow cylindrical back and a white ventral surface.
    for y in range(-24,-145,-24):
        for z in [.5,1.5,2.5]:
            for x in [-2.5,-1.5,-.5,.5,1.5,2.5]:
                if x==.5 and z==2.5 and y in [-120,-144]:continue
                if y==-96 and z==2.5 and x==.5:continue
                if y==-96 and z==2.5 and x==-.5:
                    dorsal=g.put('11211',0,y,50,'light bluish gray',180);continue
                stem='3005';c='light bluish gray';rot=0
                if z==.5 and abs(x)<2:c='light bluish gray' if y==-144 else 'dark red' if y==-48 else 'black'
                if z<0:c='white'
                if y==-144 and z==.5 and x==-.5:
                    stem='87087'
                if y==-144 and z==.5 and x==-.5:
                    upper=g.put(stem,x*20,y,z*20,c);continue
                if abs(x)==2.5 and y==-144 and z==1.5:stem='87087';rot=90 if x>0 else -90
                if abs(x)==2.5 and y in [-96,-120,-144] and z==2.5:stem='87087';rot=90 if x>0 else -90
                p=g.put(stem,x*20,y,z*20,c,rot)
                if stem=='87087' and y==-144:
                    m.attach('98138',to=p.open[0],by=('tube',0),color='black')
                elif stem=='87087':
                    m.attach('2412b',to=p.open[0],by=('hole',0),color='dark bluish gray')
    # White jaw projects forward at sea level, topped with a dark red gum line.
    g.put('3032',0,-8,-40,'white')
    g.put('3795',0,-16,-60,'dark red')
    for x in [-50,-30,-10,10,30,50]:
        socket=g.put('85861',x,-24,-70,'white')
        m.attach('88695',to=socket.clip[0],by=('bar',0),orient=ID,slide=4,color='white')
    for x in [-50,50]:
        socket=g.put('85861',x,-24,-50,'white')
        m.attach('88695',to=socket.clip[0],by=('bar',0),orient=ID,slide=4,color='white')
    # Tapered cheeks, without filling the open mouth.
    for x in [-50,50]:
        g.put('4460a',x,-80,-10,'light bluish gray')
    # Upper jaw is built upside down through genuine headlight-brick connections.
    jaw=Assembly('Upper jaw — inverted stud construction');jg=Grid(jaw)
    root=jg.put('4070',10,0,10,'light bluish gray',free=True)
    slab=jg.put('3032',0,-8,-20,'light bluish gray')
    gum=jg.put('3795',0,-16,-40,'dark red')
    for x in [-50,-30,-10,10,30,50]:
        socket=jg.put('85861',x,-24,-50,'white')
        jaw.attach('88695',to=socket.clip[0],by=('bar',0),orient=ID,slide=4,color='white')
    for x in [-50,50]:
        socket=jg.put('85861',x,-24,-30,'white')
        jaw.attach('88695',to=socket.clip[0],by=('bar',0),orient=ID,slide=4,color='white')
    # Curved inverted slopes form a smooth, low shark muzzle after inversion.
    for x in [-50,-30,-10,30,50]:
        jaw.add('13547',pose=move(x,0,10),color='light bluish gray')
    for z in [-50]:jaw.add('24201',pose=move(10,0,z),color='light bluish gray')
    m.attach(jaw,to=upper.open[0],by=root.hole[0],orient=spin((0,0,1),180))
    # Rear shoulder slopes follow the upper snout silhouette.
    for x in [-40,0,40]:
        g.put('3039',x,-168,30,'light bluish gray',180)
    # Pectoral fins swept outward from submerged shoulder roots.
    for x in [-70,70]:
        g.put('3005',x,-24,50,'light bluish gray');g.put('3005',x,-48,50,'light bluish gray')
    g.put('54383',120,-56,70,'light bluish gray',90)
    g.put('54384',-120,-56,70,'light bluish gray',90)
    # A thin swept triangular dorsal fin, mounted behind the rounded shoulders.
    g.put('3023',10,-104,60,'light bluish gray',90)
    finroot=g.put('87087',10,-128,70,'light bluish gray',90)
    m.attach('41769',to=finroot.open[0],by=('hole',0),orient=spin((0,0,1),90)@spin(UP,180),color='dark bluish gray')
    return m,mount.ball[0]


def yellow_barrel():
    m=Assembly('Yellow float barrel');g=Grid(m)
    base=g.put('3941',0,0,0,'yellow',free=True)
    g.put('4032a',0,-8,0,'dark bluish gray')
    g.put('3941',0,-32,0,'yellow')
    cap=g.put('4032a',0,-40,0,'yellow')
    for x,z in [(-10,-10),(-10,10),(10,-10),(10,10)]:g.put('98138',x,-48,z,'black' if (x,z)==(-10,-10) else 'yellow')
    return m,base.hole[0]


def decorate_ocean(scene,g):
    rng=random.Random(44)
    floats=[(-16,-7),(-4,-9),(0,12),(18,4),(19,-12)]
    b,foot=yellow_barrel()
    for x,z in floats:
        scene.attach(b,to=g.studs[(x*20-10,-8.0,z*20-10)],by=foot,orient=ID)
    def occupied(x,z):
        if -24<x<15 and -4<z<11:return True
        if 2<x<24 and -16<z<0:return True
        if any(abs(x-bx)<3.5 and abs(z-bz)<3.5 for bx,bz in floats):return True
        return False
    # Smooth sea panels alternate with rising curved wave fronts.
    for x in range(-23,24,2):
        for z in range(-15,16,2):
            if occupied(x,z):continue
            r=rng.random()
            if r<.40:
                c=rng.choice(['blue','dark azure','dark blue','dark blue'])
                g.put('3022',20*x,-16,20*z,c)
                g.put('15068',20*x,-16,20*z,'white' if r<.045 else 'trans light blue' if r<.12 else c,180 if rng.random()<.5 else 0)
            else:
                g.put('3068b',20*x,-16,20*z,'dark blue' if r<.9 else 'blue')
    # Broken wake beside the boat: connected white caps and translucent spray.
    for z in [-2.5,9.5]:
        for x in range(-18,14,2):
            if z<0 and x>=0:continue
            p=g.put('3023',(x)*20,-16,z*20,'blue')
            for dx in [-10,10]:
                if rng.random()<.68:g.put('6141',x*20+dx,-24,z*20,'white')
    # Crest around the shark's breach. Tiered, irregular splash plumes break the grid.
    for x,z,h in [(9,-14,2),(11,-14,3),(13,-14,2),(15,-14,3),(17,-14,2),(7,-9,3),(19,-9,3),(7,-4,2),(11,-3,2),(15,-3,2),(19,-4,2)]:
        pad=g.put('3022',x*20,-16,z*20,'blue')
        for step in range(h):
            g.put('3022',x*20,-24-8*step,z*20,'trans light blue')
        g.put('15068',x*20,-16-8*h,z*20,'white',180 if x%4==1 else 0)
    # Floating foam near each barrel anchors the illusion of bobbing drums.
    for bx,bz in floats:
        for dx,dz in [(-2,0),(2,0),(0,-2),(0,2)]:
            x=bx*20+dx*20-10;z=bz*20+dz*20-10
            levels=[key[1] for key in g.studs if key[0]==x and key[2]==z]
            g.put('6141',x,min(levels)-8,z,'white')

def build():
    scene=Assembly('THE LAST HAUL — sea encounter'); g=Grid(scene)
    # 48 x 32 stud ocean foundation. The offset upper layer locks all modules.
    for z in range(-16,16,4):
        for x in range(-24,24,8):g.put('3035',(x+4)*20,0,(z+2)*20,'black',free=True)
    xs=[-24,-22]+list(range(-18,23,4))+[24]
    zs=[-16,-14]+list(range(-10,15,4))+[16]
    for a,b in zip(xs,xs[1:]):
        for c,d in zip(zs,zs[1:]):
            nx,nz=b-a,d-c
            stem={(4,4):'3031',(4,2):'3020',(2,4):'3020',(2,2):'3022'}[nx,nz]
            g.put(stem,(a+b)*10,-8,(c+d)*10,'dark blue',90 if nx==2 and nz==4 else 0)
    vessel,keel=boat()
    scene.attach(vessel,to=g.studs[(-250.0,-8.0,10.0)],by=keel,orient=ID)
    beast,foot=shark()
    g.put('3004',270,-32,-60,'trans light blue',90)
    g.put('3023',270,-40,-60,'trans light blue',90)
    g.put('3023',270,-48,-60,'trans light blue',90)
    mount=g.put('22890',270,-56,-60,'dark bluish gray',-90)
    scene.attach(beast,to=mount.ball[0],by=foot,orient=spin((1,0,0),20))
    decorate_ocean(scene,g)
    return scene

if __name__=='__main__':
    model=build()
    validated = check(model)
    assert 400 <= len(validated) <= 4000
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=35, el=24)
