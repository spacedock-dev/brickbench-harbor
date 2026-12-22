"""The Saltcrawler — a black pirate ship borne across a salt desert by crabs."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure
import random

PLATES={1:'3024',2:'3023',3:'3623',4:'3710',6:'3666',8:'3460'}
BRICKS={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}
TILES={1:'3070b',2:'3069b',4:'2431'}

def runs(cells):
    cells=sorted(cells)
    if not cells: return
    a=b=cells[0]
    for c in cells[1:]:
        if c==b+1: b=c
        else: yield a,b; a=b=c
    yield a,b

def row(a, start, end, z, y, family=PLATES, color='black', vertical=False):
    y+=getattr(a,'_height_shift',0)
    out=[]
    while start<=end:
        n=max(k for k in family if k<=end-start+1)
        center=(start+(n-1)/2)*20
        pose=move(z*20,y,center) @ spin(UP,90) if vertical else move(center,y,z*20)
        out.append(a.add(family[n],pose=pose,color=color))
        start+=n
    return out

def pirate(captain=False, lean=False, capswing=150):
    f=Assembly('Captain Saltbeard' if captain else 'The curious deckhand')
    hips=f.add('3815b',pose=spin((1,0,0),35) if lean else ID,color='black' if captain else 'dark brown')
    legs=[]
    for s,i in [('3816',0),('3817',1)]:
        legs.append(f.attach(s,to=hips.hinge[i],by=('hinge',0),orient=ID,color='black' if captain else 'dark brown'))
    # A torso may pitch at the hip by posing the entire upper-body assembly on
    # its foot-mounted legs; the leg hinges provide the anatomical articulation.
    torso=f.attach('973p36' if captain else '973p31',to=hips.fixed[1],by=('fixed',0),color='black' if captain else 'white')
    for s,i,angle in [('3818',0,capswing if captain else 230),('3819',1,235 if captain else 230)]:
        arm=f.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='black' if captain else 'white')
        f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=f.attach('3626cp30' if captain else '3626bpa3',to=torso.pin[0],by=('socket',0),yaw=-8 if captain else 0,color='yellow')
    f.attach('2528ap30' if captain else '2544',to=head.open[0],color='black' if captain else 'dark red')
    return f,legs[0].hole[2]

def sail(title,width,height,skull=False):
    a=Assembly(title)
    cells=set()
    starts=[2,0,3,1,0,2,0,1,3,0,2,1,0,3,1,0,2]
    for x in range(-width,width+1):
        low=starts[(x+width)%len(starts)]
        for z in range(low,height):
            # rounded shoulders, a long torn slit, and two open rips
            if z>=height-2 and abs(x)>width-1: continue
            if (x in (-3,-2) and z in (5,6)) or (x==3 and z in (3,4,5)): continue
            cells.add((x,z))
    # Backing columns and staggered horizontal face tiles lock the panel.
    for x in range(-width,width+1):
        for lo,hi in runs(z for xx,z in cells if xx==x):
            row(a,lo,hi,x,0,PLATES,vertical=True)
    for z in range(height):
        for lo,hi in runs(x for x,zz in cells if zz==z):
            row(a,lo,lo,z,8,PLATES)
            row(a,lo+1,hi,z,8,PLATES)
    white=set()
    if skull:
        pattern=['..####...','.######..','########.','##.##.##.','##.##.##.','.######..','..#..#...','.#.##.#..','#......#.']
        for j,line in enumerate(pattern):
            for i,c in enumerate(line):
                if c=='#': white.add((i-4,height-4-j))
    for z in range(height):
        for lo,hi in runs(x for x,zz in cells if zz==z):
            # Single tiles for the skull graphic, longer tiles for the canvas.
            p=lo
            while p<=hi:
                if (p,z) in white:
                    a.add('3070b',pose=move(p*20,-8,z*20),color='white'); p+=1
                else:
                    e=p
                    while e+1<=hi and (e+1,z) not in white: e+=1
                    row(a,p,e,z,-8,TILES); p=e+1
    return a

class Grid:
    def __init__(self,a): self.a=a; self.studs={}
    def add(self,s,x,y,z,c='black',r=ID):
        p=self.a.add(s,pose=move(x*20,y+getattr(self.a,'_height_shift',0),z*20)@r,color=c)
        self.register(p)
        return p
    def register(self,p):
        for kind in ('stud','open'):
            for s in getattr(p,kind):
                if abs(s.axis[1]-1)<1e-8:
                    self.studs[tuple(round(v,5) for v in s.at)]=s
    def stud(self,x,y,z): return self.studs[(round(x*20,5),round(y+getattr(self.a,'_height_shift',0),5),round(z*20,5))]
    def attach(self,s,x,y,z,c='black',by=('hole',0),orient=ID):
        p=self.a.attach(s,to=self.stud(x,y,z),by=by,orient=orient,color=c);self.register(p);return p

def cover(g,cells,y,tiles=False):
    """Tile an arbitrary outline; wide plates bind the underlying hull strakes."""
    options=([(4,2,'87079'),(2,2,'3068b'),(2,1,'3069b'),(1,1,'3070b')] if tiles else
             [(8,4,'3035'),(4,4,'3031'),(4,2,'3020'),(2,2,'3022'),(4,1,'3710'),(2,1,'3023'),(1,1,'3024')])
    cells=set(cells)
    while cells:
        x,z=min(cells,key=lambda t:(t[1],t[0]))
        for w,h,s in options:
            block={(x+i,z+j) for i in range(w) for j in range(h)}
            if block<=cells:
                g.add(s,x+(w-1)/2,y,z+(h-1)/2,'white' if tiles else 'black')
                cells-=block
                break

def build():
    a=Assembly('THE SALTCRAWLER | Desert corsair')
    g=Grid(a)
    rng=random.Random(14)
    # A two-layer, cross-bonded white salt-desert plinth, 64 x 32 studs.
    for x in range(-32,32,8):
        for z in range(-16,16,4): g.add('3035',x+3.5,8,z+1.5,'white')
    xb=[-32]+list(range(-30,31,4))+[32]
    zb=[-16]+list(range(-14,15,4))+[16]
    for x0,x1 in zip(xb,xb[1:]):
        for z0,z1 in zip(zb,zb[1:]):
            dx,dz=x1-x0,z1-z0
            stem={(4,4):'3031',(4,2):'3020',(2,2):'3022',(2,4):'3020'}[dx,dz]
            g.add(stem,(x0+x1-1)/2,0,(z0+z1-1)/2,'white',spin(UP,90) if (dx,dz)==(2,4) else ID)
    ground_parts=len(a.children)
    # Crab swarm: native molded legs and pincers, carrying the actual keel.
    crabs=[]
    for x in range(-5,24,3):
        for z in (-6,-3,0,3,6):
            if x>19 and abs(z)==6: continue
            # Round foot pads connect the carrying swarm to the salt surface.
            key=(x*20,-8,z*20)
            if key not in g.studs: g.attach('6141',x,0,z,'white',by=('tube',0))
            crab=g.attach('33121',x,-8,z,'very light bluish gray' if (x+z)%3 else 'white',by=('tube',0),orient=spin(UP,180 if (x+z)%2 else 0))
            crabs.append((x,z,crab))
    for x,z,c in crabs:
        if abs(z)<=3:
            upper=a.attach('33121',to=c.stud[0],by=('tube',0),orient=spin(UP,180 if z==0 else 0),color='very light bluish gray')
            g.register(upper)
            upper=a.attach('33121',to=upper.stud[0],by=('tube',0),orient=spin(UP,180),color='white')
            g.register(upper)
    # Rounded stone trail, narrowing and winding behind the stern.
    trail=[(-29,1),(-26,-1),(-23,1),(-20,0),(-17,2),(-14,1),(-11,0)]
    occupied=set()
    for i,(x,z) in enumerate(trail):
        for dx,dz in [(0,0),(1,2),(-1,-2)]:
            xx,zz=x+dx,z+dz
            p=g.attach('30367',xx,0,zz,'white',by=('hole',0))
            a.attach('98138',to=p.open[0],by=('tube',0),color='white')
            occupied.update((xx+u,zz+v) for u in (-1,0,1) for v in (-1,0,1))
        # Crabs appear between the stones, then join the dense carrying swarm.
        xx,zz=x, z-5
        g.attach('6141',xx,0,zz,'white',by=('tube',0))
        g.attach('33121',xx,-8,zz,'very light bluish gray' if i%3==0 else 'white',by=('tube',0),orient=spin(UP,90 if i%2 else 0))
        occupied.update((xx+u,zz+v) for u in (-1,0,1) for v in (-1,0,1))
    a._height_shift=-16
    # Main hull: a long narrow keel, wider successive strakes, and flared sides.
    keel={z:(-8+max(0,abs(z)-2),27-max(0,abs(z)-1)*2+(abs(z)==3)) for z in range(-3,4)}
    cover(g,{(x,z) for z,(l,r) in keel.items() for x in range(l,r+1)},-48)
    for z in range(-4,5):
        l=-8+max(0,abs(z)-2);r=27-max(0,abs(z)-1)*2+(abs(z)==3)
        for p in row(a,l,r,z,-56):g.register(p)
    # Solid core with inverted sloping outer strakes.
    for z in range(-4,5):
        l=-8+max(0,abs(z)-2);r=27-max(0,abs(z)-1)*2+(abs(z)==3)
        cells=[x for x in range(l,r+1) if not (abs(z)==4 and -6<=x<=21)]
        for lo,hi in runs(cells):
            for p in row(a,lo,hi,z,-80,BRICKS):g.register(p)
    for z,angle in [(-4,0),(4,180)]:
        for x in range(-6,22):
            p=g.attach('3665',x,-56,z,'black',orient=spin(UP,angle));
    # Deck frame and warm, weathered wood planking.
    deck={z:(-8+max(0,abs(z)-2),28-max(0,abs(z)-1)*2) for z in range(-5,6)}
    deckcells={(x,z) for z,(l,r) in deck.items() for x in range(l,r+1)}
    cover(g,deckcells,-88,False)
    for z in range(-4,5):
        l,r=deck[z]
        # leave mast seats and the captain's feet studded
        for x in range(l+1,r):
            c='reddish brown' if (x+2*z)%5 else 'dark brown'
            if (x,z) in [(3,0),(17,0),(12,-4)] or ((x in (-1,0,7,8)) and z in (2,3)) or x<=-3 or (x>=23 and abs(z)<=2): continue
            g.add('3070b',x,-96,z,c)
    # Freshwater supplies for a desert crossing.
    for x in (-1,7):g.attach('2489',x,-88,2,'reddish brown',by=('hole',0))
    # Low gunwale with brass bolts. Intermittent round uprights carry the rail.
    for z in (-5,5):
        l,r=deck[z]
        for x in range(l,r+1):
            if x%4==0:
                bolt=g.attach('87087',x,-88,z,'black',orient=spin(UP,180 if z>0 else 0))
                a.attach('98138',to=bolt.open[0],by=('tube',0),color='pearl gold')
            else:g.attach('3005',x,-88,z)
        for p in row(a,l,r,z,-120,PLATES):g.register(p)
        row(a,l,r,z,-128,TILES)
    # Raised quarterdeck with open balustrades and two stern lanterns.
    for z in range(-4,5):
        for p in row(a,-8,-3,z,-112,BRICKS):g.register(p)
        for p in row(a,-8,-3,z,-120,PLATES):g.register(p)
    for z in range(-3,4):
        for x in range(-7,-3):
            if (x,z) not in [(-7,0),(-7,1),(-4,0),(-4,1)]:g.add('3070b',x,-128,z,'reddish brown')
    for z in (-4,4):
        for x in range(-8,-2):g.attach('3062b',x,-120,z,'black',by=('tube',0))
        for p in row(a,-8,-3,z,-152,PLATES):g.register(p)
        row(a,-7,-3,z,-160,TILES)
        g.attach('6141',-8,-152,z,'pearl gold',by=('tube',0))
        g.attach('3062b',-8,-160,z,'trans yellow',by=('tube',0))
        g.attach('98138',-8,-184,z,'black',by=('tube',0))
    # Swept, sloping forecastle and a slender stepped bowsprit.
    for z in range(-2,3):
        g.attach('4286',24,-88,z,'black',by=('hole',2),orient=spin(UP,90))
    for y,l,r in [(-96,27,32),(-104,29,34),(-112,31,36)]:
        for p in row(a,l,r,0,y):g.register(p)
    # Two towering masts, with studded attachment blocks for thin sail panels.
    masts=[]
    for x,count,sailrow in [(3,21,7),(17,17,6)]:
        target=None
        rigging_mount=None
        for k in range(count):
            y=-112-k*24
            if k==sailrow:
                block=g.attach('87087',x,y+24,0,'black',orient=spin(UP,90));target=block.open[0]
            elif k==15:
                rigging_mount=g.attach('87087',x,y+24,0,'black',orient=spin(UP,180))
            else:g.attach('3062b',x,y+24,0,'black',by=('tube',0))
        # slender flagpole and printed pirate pennant
        top=-112-(count-1)*24
        pole=a.attach('30374',to=g.stud(x,top,0),by=('post',1),orient=ID,color='black')
        a.attach('2335p30',to=pole.bar[0],by=('clip',1),orient=spin(UP,-90),slide=0,color='black')
        # Black rope shrouds slope down from an actual clipped mast mount.
        orient=spin((1,0,0),-90)
        mount=a.attach('6141',to=rigging_mount.open[0],by=('tube',0),orient=orient,color='black')
        mount=a.attach('6141',to=mount.stud[0],by=('tube',0),orient=orient,color='black')
        clip=a.attach('4085c',to=mount.stud[0],by=('hole',0),orient=orient@spin(UP,180),color='black')
        a.attach('6057',to=clip.clip[0],by=('bar',10),orient=spin(UP,90)@spin((1,0,0),-75),slide=8,color='black')
        masts.append((x,target))
    # Position each sail from a backing hole at its central column.
    for j,((x,target),w,h) in enumerate(zip(masts,[7,6],[17,14])):
        canvas=sail('Ragged mainsail' if j==0 else 'Torn foresail',w,h,j==0)
        # Find a hole at native x=0, z=4 studs. All hole indices remain native.
        ref=None
        for child in canvas.children:
            for hole in child.hole:
                if abs(hole.at[0])<1e-6 and abs(hole.at[2]-80)<1e-6 and abs(hole.at[1]-16)<1e-6:
                    ref=hole;break
            if ref is not None:break
        a.attach(canvas,to=target,by=ref,orient=spin(UP,90)@spin((1,0,0),90),color='black')
    # Ships wheel: mounted vertically on a Technic pedestal.
    g.attach('3005',-4,-120,0)
    g.attach('3005',-4,-144,0)
    pedestal=g.attach('3700',-4,-168,0,'black',by=('hole',2),orient=spin(UP,90))
    wheel=a.attach('4790',to=pedestal.socket[0],by=('pin',0),orient=spin((0,0,1),-90),color='reddish brown')
    # Captain stands aft of the wheel, facing the bow.
    cap,foot=pirate(True)
    a.attach(cap,to=g.stud(-7,-120,0),by=foot,orient=spin(UP,90),color='black')
    # The deckhand bends 35 degrees at the hips, looking down over the rail.
    # An exposed deck stud fixes his boot while the articulated legs stay vertical.
    deckhand,foot=pirate(False,True)
    perch=g.attach('3024',12,-88,-4,'reddish brown')
    perch=a.attach('3024',to=perch.stud[0],by=('hole',0),color='reddish brown')
    a.attach(deckhand,to=perch.stud[0],by=foot,orient=ID,color='white')
    a._height_shift=0
    # Salt dunes and scattered pebbles, composed as low connected forms.
    for x,z in [(-25,-11),(-18,-10),(-7,11),(7,-12),(18,12),(27,-10)]:
        for dx in range(5):
            # low curved caps paired back-to-back over a central ridge
            for dz,angle in [(0,0),(1,180)]:
                xx,zz=x+dx,z+dz
                if (xx*20,-8,zz*20) in g.studs: continue
                p=g.attach('3024',xx,0,zz,'white')
                cap=g.attach('11477',xx,-8,zz,'white',by=('hole',0),orient=spin(UP,angle))
                occupied.update((xx,zz+v) for v in (-1,0,1))
    for i in range(95):
        x=rng.randrange(-31,31);z=rng.randrange(-15,15)
        if -10<=x<=29 and abs(z)<9:continue
        if (x,z) in occupied:continue
        if (x*20,-8,z*20) in g.studs:continue
        g.attach('98138',x,0,z,'white' if i%6 else 'very light bluish gray',by=('tube',0))
        occupied.add((x,z))
    free={(x,z) for x in range(-32,32) for z in range(-16,16)}
    # Keep the areas occupied by supports, stones, and dune caps clear.
    for p in a.children[ground_parts:]:
        if not isinstance(p.what,str):continue
        lo,hi=measure(p)
        if hi[1]>-7.9 and lo[1]<0:
            for x,z in list(free):
                if x*20+9.9>lo[0] and x*20-9.9<hi[0] and z*20+9.9>lo[2] and z*20-9.9<hi[2]:free.discard((x,z))
    cover(g,free,-8,True)
    return a

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=35,el=23,width=1800,height=1100)
