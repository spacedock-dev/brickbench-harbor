"""TERROR IN THE GOLDEN GATE — a brick-built collectible bay diorama.

Coordinates are a common integer stud lattice. Heights are plates above the
water foundation. Every section uses real LDraw elements, with connectors used
for all available stud attachments. The overlapping foundation locks the sections.
"""
from brickagent import Assembly, UP, move, spin, connectors, check, view, parts, measure
from functools import lru_cache
import math
import random

CHARCOAL = 'dark bluish gray'
# Red shafts with orange crossbar and crown accents.
BRIDGE = 'red'
OCCUPIED = set()

@lru_cache(None)
def geom(stem, angle):
    rot = spin(UP, angle)
    hs = [(c, rot(c.at)) for c in connectors(stem, 'hole')]
    if not hs:
        hs = [(c, rot(c.at)) for c in connectors(stem, 'tube')]
    # Only the bottom-plane connectors of side-stud bricks.
    yy = max(p[1] for c,p in hs)
    hs = [(c,p) for c,p in hs if abs(p[1]-yy)<1e-6]
    minx = min(p[0] for c,p in hs)
    minz = min(p[2] for c,p in hs)
    return rot, hs, minx, minz, yy

class Builder:
    def __init__(self, label):
        self.a = Assembly(label)
        self.studs = {}
        self.loose = []
    def put(self, stem, x, z, h=0, color=CHARCOAL, angle=0):
        """Set the minimum underside stud at (x,z), with underside at h plates."""
        rot, hs, minx, minz, yy = geom(stem, angle)
        pos = (20*x-minx, -8-8*h-yy, 20*z-minz)
        # Reserve body volumes on the common stud/plate lattice. This is also
        # used when a sculpted limb merges with the torso, to trim its interior.
        lo,hi=measure(stem)
        corners=[rot((xx,yy3,zz)) for xx in (lo[0],hi[0]) for yy3 in (lo[1],hi[1]) for zz in (lo[2],hi[2])]
        low=[min(p[k] for p in corners)+pos[k] for k in range(3)]
        high=[max(p[k] for p in corners)+pos[k] for k in range(3)]
        # Ignore the stud tips, which mate inside the following element.
        top=round((-low[1]-8)/8)
        studtop=max([h]+[round((-rot(c.at)[1]-pos[1]-8)/8) for typ in ('stud','open') for c in connectors(stem,typ) if tuple(rot.dir(c.axis))==(0.,1.,0.)])
        if studtop>h: top=studtop
        xx0=math.ceil(low[0]/20-0.49); xx1=math.floor(high[0]/20+0.49)
        zz0=math.ceil(low[2]/20-0.49); zz1=math.floor(high[2]/20+0.49)
        volume={(xx,zz,hh) for xx in range(xx0,xx1+1) for zz in range(zz0,zz1+1) for hh in range(int(h),int(top))}
        if volume & OCCUPIED: return None
        found = None
        for source,p in hs:
            key = (round((pos[0]+p[0])/20,6), round((pos[2]+p[2])/20,6), h)
            if key in self.studs:
                found = (self.studs[key], source)
                break
        if found is None and h>1 and stem in ('3005','3024','6141','54200','60481'):
            return None
        OCCUPIED.update(volume)
        if found:
            obj = self.a.attach(stem, to=found[0], by=found[1], orient=rot, color=color)
        else:
            obj = self.a.add(stem, pose=move(*pos) @ rot, color=color)
            if h != 0 and h != -1:
                self.loose.append((stem,x,z,h))
        for kind in ('stud','open'):
            for c in obj.connectors(kind):
                xx,yy2,zz = c.at
                if tuple(round(v,6) for v in c.axis) == (0.,1.,0.):
                    self.studs[(round(xx/20,6),round(zz/20,6),round((-yy2-8)/8,6))] = c
        return obj
    def box(self, x,z,w,d,h,color=CHARCOAL,plate=False):
        cells={(i,j) for i in range(x,x+w) for j in range(z,z+d)}
        self.fill(cells,h,color,plate=plate)
    def fill(self, cells, h, color=CHARCOAL, plate=False, seed=0):
        cells={p for p in cells if not any((p[0],p[1],hh) in OCCUPIED for hh in range(h,h+(1 if plate else 3)))}
        sizes = ([(8,4,'3035'),(8,2,'3034'),(6,2,'3795'),(4,2,'3020'),(4,1,'3710'),(3,1,'3623'),(2,2,'3022'),(2,1,'3023'),(1,1,'3024')] if plate else
                 [(4,2,'3001'),(3,2,'3002'),(2,2,'3003'),(4,1,'3010'),(3,1,'3622'),(2,1,'3004'),(1,1,'3005')])
        while cells:
            x,z=min(cells,key=lambda p:(p[1],p[0]))
            candidates=[]
            for rank,(w,d,stem) in enumerate(sizes):
                angles=(0,90) if w!=d else (0,)
                if (seed+h)%2: angles=angles[::-1]
                for angle in angles:
                    ww,dd=(w,d) if angle==0 else (d,w)
                    subset={(x+i,z+j) for i in range(ww) for j in range(dd)}
                    if subset <= cells:
                        supports={self.studs[(xx,zz,h)].path[0].index for xx,zz in subset if (xx,zz,h) in self.studs}
                        # A cap bridging multiple lower pieces wins over a strip
                        # following the seam underneath it.
                        score=ww*dd + (18*len(supports) if plate else 3*len(supports))
                        candidates.append((score,-rank,stem,angle,subset))
            _,_,stem,angle,subset=max(candidates,key=lambda v:(v[0],v[1]))
            self.put(stem,x,z,h,color,angle)
            cells-=subset
    def rows(self,cells,h,color=CHARCOAL,reverse=False):
        cells=set(cells)
        for z in sorted({z for x,z in cells}):
            row=sorted(x for x,zz in cells if zz==z)
            while row:
                x=row[0]
                n=1
                while x+n in row: n+=1
                for w,stem in [(8,'3460'),(6,'3666'),(4,'3710'),(3,'3623'),(2,'3023'),(1,'3024')]:
                    if w<=n:
                        xx=x+n-w if reverse else x
                        self.put(stem,xx,z,h,color)
                        row=[i for i in row if not xx<=i<xx+w]
                        break
    def sculpt(self,cells,h,color=CHARCOAL,seed=0):
        """Outward-facing 45 degree skin over a solid, staggered brick core."""
        cells={p for p in cells if not any((p[0],p[1],hh) in OCCUPIED for hh in range(h,h+3))}
        # Edge slopes span an outer cell and its inner neighbor, keeping an
        # inward stud for the next course. The four directions make a faceted skin.
        choices=[(0,(0,-1)),(180,(0,1)),(90,(1,0)),(270,(-1,0))]
        for angle,(dx,dz) in choices:
            candidates=sorted(cells,key=lambda p:(p[1],p[0]))
            for x,z in candidates:
                if (x,z) not in cells: continue
                if (x+dx,z+dz) in cells: continue
                inner=(x-dx,z-dz)
                if inner not in cells: continue
                xx=min(x,inner[0]); zz=min(z,inner[1])
                self.put('3040b',xx,zz,h,color,angle)
                cells.remove((x,z)); cells.remove(inner)
        self.fill(cells,h,color,seed=seed)

def ellipse(cx,cz,rx,rz):
    return {(x,z) for x in range(math.floor(cx-rx),math.ceil(cx+rx)+1)
            for z in range(math.floor(cz-rz),math.ceil(cz+rz)+1)
            if ((x-cx)/rx)**2+((z-cz)/rz)**2<=1}

def foundation():
    b=Builder('01 | black-edged bay foundation')
    for x in range(-32,32,8):
        for z in range(-20,20,8):
            b.put('41539',x,z,-1,'black')
    # Offset seams in both directions, with a tailored border.
    for z,d in [(-20,2)]+[(z,4) for z in range(-18,18,4)]+[(18,2)]:
        for x,w in [(-32,4),(-28,8),(-20,8),(-12,8),(-4,8),(4,8),(12,8),(20,8),(28,4)]:
            b.put(('3035' if w==8 else '3031') if d==4 else ('3034' if w==8 else '3020'),x,z,0,'dark blue')
    return b

def shores():
    b=Builder('02 | weathered Marin and San Francisco cliffs')
    footprint=set()
    for side in (-1,1):
        # Main shore headlands at the road's ends, uneven water-facing edges.
        for level in range(3):
            h=1+4*level
            cells=set()
            for x in range(-32,32):
                for z in range(-18,8):
                    xx=x*side
                    coast=24+int(2*math.sin((z+11)/3))
                    if xx>=coast+level//2 and (z+8)**2/180+(xx-31)**2/110<1.15:
                        cells.add((x,z))
            if level==0: footprint|=cells
            b.sculpt(cells,h,'dark bluish gray' if level<1 else 'light bluish gray',level)
            b.fill(cells,h+3,'dark bluish gray' if level<1 else 'light bluish gray',plate=True,seed=level)
        # Road abutment terrace, continuously supported by rock core.
        b.box(26 if side==1 else -31,-11,6,10,13,'dark tan',plate=True)
        # Small scrub plants and boulders outside the roadway.
        for x,z in [(29,-15),(30,2),(27,-14),(31,4)]:
            xx=x if side==1 else -x
            if (xx,z,13) in b.studs:
                b.put('54200',xx,z,13,'olive green',90)
    return b,footprint

def bridge():
    b=Builder('03 | Golden Gate Bridge')
    # Four tower piers reach the water; 2x2 shafts have recessed horizontal portals.
    for tx in (-18,18):
        for zz in (-11,-2):
            b.put('3020',tx-1,zz-1,1,'light bluish gray')
            for h in range(2,14,3): b.put('3003',tx,zz,h,'dark bluish gray')
    # Load-carrying road girder. Two plate courses tie the entire span together.
    for x in range(-30,30,6):
        for zz in (-10,-8,-6,-4): b.put('3795',x,zz,13,BRIDGE)
    for x,w in [(-30,3),(-27,6),(-21,6),(-15,6),(-9,6),(-3,6),(3,6),(9,6),(15,6),(21,6),(27,3)]:
        stem='3795' if w==6 else '3021'
        for zz in (-10,-8,-6,-4): b.put(stem,x,zz,14,'dark bluish gray')
    # The rail ledges also anchor the thin vertical suspenders.
    for zz in (-10,-3):
        for x in range(-30,30,4): b.put('3710',x,zz,14,BRIDGE)
    # Fine lane dashes and four micro-scale cars establish the bridge's scale.
    cars=[(-24,-8,'yellow'),(-8,-5,'white'),(8,-8,'bright light blue'),(24,-5,'yellow')]
    carcells={(xx+i,zz) for xx,zz,col in cars for i in (0,1)}
    road={(x,z) for x in range(-30,30) for z in range(-8,-4)}-carcells
    dashes={(x+i,-7) for x in range(-27,28,8) for i in (0,1)}
    while road:
        x,z=min(road,key=lambda p:(p[1],p[0]))
        white=(x,z) in dashes
        for w,d,stem in [(4,2,'87079'),(2,2,'3068b'),(2,1,'3069b'),(1,1,'3070b')]:
            sub={(x+i,z+j) for i in range(w) for j in range(d)}
            if sub<=road and all((q in dashes)==white for q in sub):
                b.put(stem,x,z,15,'white' if white else 'black')
                road-=sub
                break
    for x in range(-29,29):
        b.put('3070b',x,-9,15,'light bluish gray')
        b.put('3070b',x,-4,15,'light bluish gray')
    for x,z,col in cars:
        b.put('3023',x,z,15,'black')
        b.put('3023',x,z,16,col)
        b.put('6141',x,z,17,'trans light blue')
        b.put('3070b',x,z,18,col)
        b.put('54200',x+1,z,17,col,90)
    # Three clear portals, with interlocked beams and fluted tower shafts.
    for tx in (-18,18):
        for zz in (-11,-2):
            b.put('3022',tx,zz,14,BRIDGE)
        for h0,h1 in [(15,24),(26,41),(43,55)]:
            for h in range(h0,h1,3):
                for zz in (-11,-2): b.put('3003',tx,zz,h,BRIDGE)
        for h in (24,41,55):
            b.put('3034',tx,-11,h,BRIDGE,90)
            b.put('3022',tx,-3,h,BRIDGE)
            b.put('3022',tx,-11,h+1,'orange')
            b.put('3034',tx,-9,h+1,'orange',90)
        for zz in (-11,-2):
            b.put('3022',tx,zz,57,'orange')
    # Suspension cables: overlapping 1x2 plates form continuous narrow catenaries.
    # Build from the supported midpoint up to the tower; brick spacers at each
    # overlap maintain exact plate heights. Hangars are only at four-stud intervals.
    cable_zs=(-10,-3)
    def column(x,z,h0,h1,col):
        h=h0
        while h+3<=h1:
            b.put('3005',x,z,h,col); h+=3
        while h<h1:
            b.put('3024',x,z,h,col); h+=1
    for zz in cable_zs:
        center_h=29
        column(0,zz,15,center_h,BRIDGE)
        # center connector plate, then the two rising chains
        b.put('3024',0,zz,center_h,BRIDGE)
        for sign in (-1,1):
            prev_h=center_h+1
            for i in range(18):
                new_h=30+int(round(28*((i+1)/18)**1.5))
                anchor=sign*i
                column(anchor,zz,prev_h,new_h,BRIDGE)
                left=anchor if sign==1 else anchor-1
                b.put('3023',left,zz,new_h,BRIDGE)
                if (i+1)%4==0 and i+1<17:
                    # Suspenders approach the underside at the unobstructed outer stud.
                    column(sign*(i+1),zz,15,new_h,BRIDGE)
                prev_h=new_h+1
        # Side spans rise from shore anchorages to each tower.
        for sign in (-1,1):
            column(sign*29,zz,15,20,BRIDGE)
            prev_h=20
            for i in range(11):
                anchor=sign*(29-i)
                new_h=20+round(38*(i/10))
                column(anchor,zz,prev_h,new_h,BRIDGE)
                left=anchor-1 if sign==1 else anchor
                b.put('3023',left,zz,new_h,BRIDGE)
                if i%4==0 and i>0:
                    column(sign*(28-i),zz,15,new_h,BRIDGE)
                prev_h=new_h+1
    for tx in (-18,18):
        for zz in cable_zs: b.put('3710',tx-1,zz,59,'orange')
    return b

def monster():
    b=Builder('04 | charcoal leviathan')
    profiles=[(6,4.5,8),(7,5,8),(7.5,5,7.5),(8,5,7),
              (8,4.8,6.5),(7.5,4.5,6),(7,4.3,5.5),(6,4,5),
              (5,3.5,4.5),(4,3,4),(3.5,3,4)]
    for k,(rx,rz,cz) in enumerate(profiles):
        h=1+4*k
        cells=ellipse(-2,cz,rx,rz)
        # Arms grow out of the shoulder as continuous sections of the same skin.
        if h==5: b.put('3460',-9,8,h+3,CHARCOAL)
        if h==13: b.put('3460',-10,7,h+3,CHARCOAL)
        if h==25:
            cells|={(x,z) for x in range(-11,-5) for z in range(8,12)}
            cells|={(x,z) for x in range(3,8) for z in range(1,6)}
        if h==29:
            cells|={(x,z) for x in range(-13,-8) for z in range(9,13)}
            cells|={(x,z) for x in range(5,10) for z in range(-1,4)}
        if h==33:
            cells|={(x,z) for x in range(-14,-9) for z in range(10,13)}
            cells|={(x,z) for x in range(7,12) for z in range(-2,2)}
        if h==37:
            cells|={(x,z) for x in range(9,13) for z in range(-2,2)}
        if h==41:
            cells|={(x,z) for x in range(10,13) for z in range(-2,1)}
        if h in (9,17,25):
            front={9:12,17:11,25:9}[h]
            for xx in (-4,-2,0):
                holder=b.put('87087',xx,front,h,CHARCOAL,180)
                if holder:
                    b.a.attach('15068',to=holder.open[0],by=('hole',2),color='dark gray')
        b.sculpt(cells,h,CHARCOAL,k)
        if h==25:
            b.put('3034',-11,8,h+3,CHARCOAL)
            b.put('3034',0,3,h+3,CHARCOAL)
        if h==29:
            b.put('3034',-13,9,h+3,CHARCOAL)
            b.put('2445',0,2,h+3,CHARCOAL)
        if h==33: b.put('3034',5,0,h+3,CHARCOAL)
        if h==37: b.put('3795',7,-1,h+3,CHARCOAL)
        b.fill(cells,h+3,CHARCOAL,plate=True,seed=k+1)
    # Three ivory claw tips on the free, forward-reaching hand.
    for xx in (-14,-12,-10):
        if (xx,12,37) in b.studs: b.put('54200',xx,12,37,'white',180)
    # The cable runs between the knuckles and the curled thumb. Finger slabs
    # climb on either side of the red ribbon, leaving the cable itself clear.
    for xx in (10,12):
        b.put('3004',xx,-2,45,CHARCOAL,90)
        b.put('3623',xx,-4,48,CHARCOAL,90)
        b.put('54200',xx,-4,49,'white',180)
    b.put('3004',11,0,45,CHARCOAL,90)
    b.put('54200',11,1,48,'white',180)
    # A long jaw with a genuinely open mouth, supported at its rear.
    jaw=ellipse(-2,9,4,6)
    b.put('3034',-3,6,45,CHARCOAL,90)
    b.fill(jaw,45,CHARCOAL,plate=True)
    b.rows(jaw,46,CHARCOAL)
    b.rows(jaw,47,'black',reverse=True)
    b.box(-5,3,7,4,48,CHARCOAL)
    for x in range(-4,1): b.put('3069b',x,12,48,'dark red',90)
    for x,z in [(-5,9),(-5,11),(-4,13),(-2,14),(0,13),(1,11),(1,9)]:
        b.put('54200',x,z,48,'white',180)
    upper=ellipse(-2,8,4.7,6.5)
    b.put('3034',-3,3,51,CHARCOAL,90)
    b.fill(upper,51,CHARCOAL,plate=True)
    b.rows(upper,52,CHARCOAL)
    b.rows(upper,53,CHARCOAL,reverse=True)
    b.put('3710',-2,2,54,CHARCOAL,90)
    # Glowing eyes at the forward corners are visible from the main view.
    for x,angle in [(-6,270),(2,90)]:
        mount=b.put('87087',x,9,54,CHARCOAL,angle)
        if mount:
            b.a.attach('98138',to=mount.open[0],by=('tube',0),color='orange')
    skull=ellipse(-2,7,4.4,4.7)
    b.sculpt(skull,54,CHARCOAL)
    b.fill(skull,57,CHARCOAL,plate=True,seed=1)
    # Nose with two black nostrils.
    for x in (-4,0):
        b.put('6141',x,13,54,'black')
    # Smooth armored crown and snout, instead of a stud-covered flat roof.
    for x in range(-5,2,2):
        for z in range(5,10,2): b.put('15068',x,z,58,CHARCOAL,180)
    for x in range(-5,2):
        for z in (11,13): b.put('11477',x,z,54,CHARCOAL,180)
    # Dorsal scutes fan out from the far shoulder, tapering up the neck.
    for x,z,h in [(-11,6,21),(-10,6,25),(-9,6,29),(-9,5,33),(-7,5,37),(-7,4,41)]:
        b.put('60481',x,z,h,'light bluish gray',270)
    return b

def tail():
    b=Builder('05 | sweeping serpentine tail')
    # Distance field around an S-curve. This produces one connected, tapering mass
    # instead of an assortment of floating cylinders.
    points=[(2,6,4.3,10),(7,7,4,9),(12,9,3.5,8),(17,12,3,7),
            (20,15,2.5,6),(19,17,2,5),(15,18,1.4,3),(11,17,0.7,1)]
    field={}
    for a,c in zip(points,points[1:]):
        for tstep in range(21):
            t=tstep/20
            x=a[0]*(1-t)+c[0]*t; z=a[1]*(1-t)+c[1]*t
            r=a[2]*(1-t)+c[2]*t; hh=a[3]*(1-t)+c[3]*t
            for xx,zz in ellipse(x,z,r,r):
                dd=math.hypot(xx-x,zz-z)/r
                height=max(1,round(hh*math.sqrt(max(0,1-dd*dd))))
                field[(xx,zz)]=max(field.get((xx,zz),0),height)
    # Do not double-fill the creature's submerged torso footprint.
    body=ellipse(-2,8,6,4.5)
    for p in body: field.pop(p,None)
    for h,threshold in [(1,3),(5,6),(9,9)]:
        cells={p for p,hh in field.items() if hh>=threshold}
        b.sculpt(cells,h,CHARCOAL)
        b.fill(cells,h+3,CHARCOAL,plate=True,seed=0)
    # Dorsal ridge follows the bend, with shark-like gray triangular scutes.
    for x,z in [(7,7),(10,8),(13,10),(16,12),(18,14),(18,16),(15,18)]:
        levels=[h for (xx,zz,h) in b.studs if xx==x and zz==z]
        if levels:
            h=max(levels)
            b.put('60481',x,z,h,'light bluish gray',90)
    for h in (13,9,5):
        for x,z,hh in sorted(list(b.studs)):
            if hh==h and (x,z,h+4) not in b.studs:
                b.put('15068',x,z,h,CHARCOAL,90)
    return b,set(field)

def water(exclusions):
    b=Builder('06 | Pacific swells and explosive whitewater')
    rng=random.Random(1937)
    cells={(x,z) for x in range(-32,32) for z in range(-20,20)}-exclusions
    # Calm tiles alternate deep blues; leave deliberate sparse studs as ripples.
    while cells:
        x,z=min(cells,key=lambda p:(p[1],p[0]))
        col=rng.choices(['dark blue','blue','dark turquoise'],[90,8,2])[0]
        selected=False
        for w,d,stem in [(4,2,'87079'),(2,2,'3068b'),(2,1,'3069b'),(1,1,'3070b')]:
            sub={(x+i,z+j) for i in range(w) for j in range(d)}
            if sub<=cells:
                b.put(stem,x,z,1,col)
                cells-=sub; selected=True; break
    return b

def build():
    OCCUPIED.clear()
    scene=Assembly('TERROR IN THE GOLDEN GATE')
    base=foundation(); scene.add(base.a)
    coast,shorefoot=shores(); scene.add(coast.a)
    span=bridge(); scene.add(span.a)
    beast=monster(); scene.add(beast.a)
    reptile_tail,tailfoot=tail(); scene.add(reptile_tail.a)
    # All submerged objects reserve their underside studs in the water mosaic.
    objects=shorefoot | ellipse(-2,8,6,4.5) | tailfoot
    objects|={(tx+i,zz+j) for tx in (-18,18) for zz in (-11,-2) for i in (-1,0,1,2) for j in (-1,0)}
    # Foam is built on reserved foundation studs, several scales of crest and spray.
    ring=ellipse(-2,8,9,7)-ellipse(-2,8,6.5,4.7)-objects
    wake=set()
    for x,z in tailfoot:
        for dx,dz in [(1,0),(-1,0),(0,1),(0,-1)]:
            q=(x+dx,z+dz)
            if q not in objects and -32<=q[0]<32 and -20<=q[1]<20: wake.add(q)
    foam=Builder('07 | breaking foam around chest and tail')
    foamcells=ring|wake
    # Small plates keep the irregular white foam connected to the water base.
    for x,z in sorted(foamcells):
        foam.put('6141' if (x+z)%3 else '3024',x,z,1,'white')
        if (x*3+z)%5==0:
            foam.put('54200',x,z,2,'white',180)
        elif (x-z)%4==0:
            foam.put('6141',x,z,2,'trans clear')
    for x,z in sorted(foamcells):
        if (x*2+z)%7==0 and (x,z,2) in foam.studs:
            foam.put('11477',x,z,2,'white',180)
    for x,z in [(-10,7),(-8,10),(-5,12),(1,11),(5,9),(5,3),(-8,0)]:
        if (x,z,2) in foam.studs:
            foam.put('4589b',x,z,2,'trans clear')
    scene.add(foam.a)
    bay=water(objects|foamcells); scene.add(bay.a)
    return scene

if __name__ == '__main__':
    model=build()
    model.write('/work/model.mpd')
    print('Total:',len(parts(model)))
    check(model)
    view(model,'/work/preview.png',az=210,el=23,width=1600,height=1000)
    view(model,'/work/back.png',az=30,el=25,width=1600,height=1000)
