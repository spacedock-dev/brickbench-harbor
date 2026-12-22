"""Marshmallow Mayhem — a brick-built city showdown.
Coordinates are LDraw units; the shared street grid has studs at 20*i+10.
"""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
from functools import lru_cache

@lru_cache(None)
def cs(stem, typ):
    return tuple(connectors(stem, typ))

def key(p):
    return tuple(round(v, 6) for v in p)

class Builder:
    def __init__(self, title):
        self.a = Assembly(title)
        self.studs = {}
        self.placed = []
    def put(self, stem, x, h, z, col, rot=ID):
        # h is the height of the part's native origin above street datum.
        pose = move(x, -h, z) @ rot
        occ = None
        for typ in ('hole', 'tube'):
            for i,c in enumerate(cs(stem,typ)):
                if tuple(round(v,5) for v in pose.dir(c.axis)) != (0,1,0):
                    continue
                target = self.studs.get(key(pose(c.at)))
                if target is not None:
                    occ = self.a.attach(stem, to=target, by=(typ,i), orient=rot, color=col)
                    break
            if occ is not None: break
        if occ is None:
            occ = self.a.add(stem, pose=pose, color=col)
        self.placed.append(occ)
        for typ in ('stud','open'):
            for c in getattr(occ,typ):
                if tuple(round(v,5) for v in c.axis)==(0,1,0):
                    self.studs[key(c.at)] = c
        return occ
    def rect(self, x0,z0,w,d,bottom,col,plate=False, masonry=False, singles=None):
        # Fill an integer-stud rectangle, reserving selected cells for special bricks.
        singles = singles or {}
        used=set()
        for (i,j),(stem,c,rot) in singles.items():
            self.put(stem,(x0+i+.5)*20,bottom+ (8 if plate else 24),(z0+j+.5)*20,c,rot)
            used.add((i,j))
        for j in range(d):
            i=0
            while i<w:
                if (i,j) in used: i+=1; continue
                widths=((2,1) if i==0 and bottom==512 else (4,3,2,1)) if not masonry else (2,1)
                n=next(n for n in widths if i+n<=w and all((k,j) not in used for k in range(i,i+n)))
                stem=({4:'3710',3:'3623',2:'3023',1:'3024'} if plate else {4:'3010',3:'3622',2:'3004',1:'3005'})[n]
                if masonry and n==2: stem='98283'
                self.put(stem,(x0+i+n/2)*20,bottom+(8 if plate else 24),(z0+j+.5)*20,col)
                used.update((k,j) for k in range(i,i+n)); i+=n
    def rounded(self,cx,cz,w,d,bottom,col='white',r=4, special=None, cap=False):
        x0=cx-w/2; z0=cz-d/2
        # Corner parts have a concave origin and a convex outer edge.
        stem = '5651' if cap and r==4 else {2:'3063b',3:'5152',4:'2577'}[r]
        base_rot=[ID,spin(UP,90),spin(UP,180),spin(UP,270)]
        # Native corner is +X/-Z, then turn around its inner corner.
        specs=[(x0+w-r,z0+r,0),(x0+w-r,z0+d-r,1),(x0+r,z0+d-r,2),(x0+r,z0+r,3)]
        for x,z,k in specs:
            rot=base_rot[k]
            # 3063's inner corner is (-10,10), unlike 2577/5152's (0,0).
            offset=rot((10,0,-10)) if r==2 else (0,0,0)
            self.put(stem,x*20+offset[0],bottom+24,z*20+offset[2],col,rot)
        # Full-width middle courses cross the corner seams, bonding the shell to its core.
        special=special or {}
        back={(i,j):v for (i,j),v in special.items() if j<r}
        front={(i,j-(d-r)):v for (i,j),v in special.items() if j>=d-r}
        self.rect(x0+r,z0,w-2*r,r,bottom,col,singles=back)
        self.rect(x0+r,z0+d-r,w-2*r,r,bottom,col,singles=front)
        if d>2*r:
            middle={(i+r,j-r):v for (i,j),v in special.items() if r<=j<d-r}
            self.rect(x0,z0+r,w,d-2*r,bottom,col,singles=middle)


def street():
    b=Builder('City street and display plinth')
    # 48 x 36 studs, with three overlapping structural plate layers.
    for z in range(-18,18,4):
        for x in range(-24,24,8): b.put('3035',(x+4)*20,-8,(z+2)*20,'black')
    for x in range(-24,24,4):
        for z in range(-18,18,8):
            d=min(8,18-z)
            if d==8: b.put('3035',(x+2)*20,0,(z+4)*20,'black',spin(UP,90))
            else: b.put('3031',(x+2)*20,0,(z+2)*20,'black')
    # Staggered bottom plates bridge every seam of the two upper plate layers.
    for z,d in [(-18,2)]+[(q,4) for q in range(-16,16,4)]+[(16,2)]:
        for x,w in [(-24,4)]+[(q,8) for q in range(-20,20,8)]+[(20,4)]:
            stem={(4,2):'3020',(8,2):'3034',(4,4):'3031',(8,4):'3035'}[(w,d)]
            b.put(stem,(x+w/2)*20,-16,(z+d/2)*20,'black')
    # The road has exposed attachment studs and smooth patches beneath the car tyres.
    for z in range(-18,18,2):
        for x in range(-24,24,4):
            b.put('87079' if x in (0,4) and z in (-2,8) else '3020',(x+2)*20,8,(z+1)*20,'dark bluish gray' if -14<=x<14 else 'light bluish gray')
    # Curbs, sidewalk paving, and dashed road markings.
    for x in (-14,13):
        for z in range(-18,18,2): b.put('3069b',(x+.5)*20,16,(z+1)*20,'light bluish gray',spin(UP,90))
    for x0 in (-24,14):
        for z in range(-18,18,2):
            for x in range(x0,x0+10,2):
                if z<6 or (x in (-20,18) and z==10): continue
                b.put('3068b',(x+1)*20,16,(z+1)*20,'dark tan' if (x+z)%6==0 else 'light bluish gray')
    for z in (-15,-11,13):
        b.put('3069b',10,16,(z+1)*20,'yellow',spin(UP,90))
    return b


def building(title,cx,col,height):
    b=Builder(title)
    x0=cx-5; z0=-14; front=1
    # Enclosed back and side walls, shopfront plus three floors.
    for level in range(height):
        h=8+level*24
        b.rect(x0,z0,10,1,h,col,masonry=True)
        for x in (x0,x0+9):
            b.rect(x,z0+1,1,14,h,col)
        # Two broad windows, framed by masonry piers. 3-brick openings every 5 courses.
        winlevel = level%5
        b.rect(x0,front,1,1,h,col)
        b.rect(x0+9,front,1,1,h,col)
        if winlevel==1:
            for wx in (x0+1,x0+5):
                b.put('4033c01',(wx+2)*20,h+72,(front+.5)*20,'tan' if col=='dark red' else 'white',spin(UP,180))
        elif winlevel not in (2,3):
            b.rect(x0+1,front,8,1,h,'tan' if winlevel==4 else col,masonry=winlevel!=4)
    # Wide roof plates span both side walls; the upper layer supports the parapet.
    roof=8+height*24
    for h in (roof+8,roof+16):
        for z in (-12,-8,-4,0): b.put('3030',cx*20,h,z*20,('tan' if col=='dark red' else 'light bluish gray') if h==roof+16 and z==0 else 'dark bluish gray')
    for z in (z0,front): b.rect(x0,z,10,1,roof+16,col,masonry=True)
    for x in (x0,x0+9): b.rect(x,z0+1,1,14,roof+16,col)
    for z in (z0,front): b.rect(x0,z,10,1,roof+40,'tan' if col=='dark red' else 'light bluish gray',plate=True)
    # Rooftop ventilation drums and a masonry chimney.
    for lev in range(3): b.rect(x0+1,z0+2,2,2,roof+16+24*lev,'dark red',masonry=True)
    for x in (x0+5,x0+7):
        p=b.put('3941',(x+1)*20,roof+40,(z0+5)*20,'light bluish gray')
        b.a.attach('14769',to=p.stud[0],by=('hole',0),color='dark bluish gray')
    return b.a


def sailor():
    b=Builder('The marshmallow sailor')
    # Back foot and leg. Rounded 6-stud limbs, with small offsets for the stride.
    for lev in range(2): b.rounded(-4,-7,6,8,8+24*lev,r=2)
    for lev in range(9):
        z=-7+min(3,lev//2)
        b.rounded(-4,z,6,6,56+24*lev,r=2)
    # Raised foot rests on a squashed car roof, 48 LDU above the other foot.
    for lev in range(2): b.rounded(4,3,6,8,56+24*lev,r=2)
    for lev in range(7):
        z=3-min(5,lev)
        b.rounded(4,z,6,6,104+24*lev,r=2)
    # Belly expands and contracts, giving the characteristic soft silhouette.
    for lev in range(9):
        w,d = ((12,10) if lev==0 else (14,10) if lev in (1,8) else (16,12))
        if lev==7: w,d=14,10
        radius=3 if lev%2 else 4
        special={}
        if lev in (7,8):
            for i in range(w-2*radius): special[(i,d-1)]=('87087','white',spin(UP,180))
        b.rounded(0,-3,w,d,272+24*lev,r=radius,special=special)
    # Fists and arms hang beside the belly and are united by shoulder courses.
    for side in (-1,1):
        for lev in range(6):
            b.rounded(side*11,-3+(1 if side>0 else -1),6,6,344+24*lev,r=2)
    b.rounded(0,-3,28,10,488,r=4,special={(i,9):('87087','white',spin(UP,180)) for i in (6,10,13)})
    b.rounded(0,-3,26,10,512,r=3,special={(i,9):('87087','white',spin(UP,180)) for i in (5,6,13,14)})
    # Blue sailor collar and white neck.
    b.rounded(0,-3,14,10,536,'blue',r=4)
    b.rounded(0,-3,8,8,560,r=4)
    # Head: alternate corner radii to bond the courses and soften the silhouette.
    for lev in range(7):
        w,d=(12,10) if lev in (0,6) else (14,12)
        radius=4 if lev%2==0 else 3
        special={}
        if lev in (2,4):
            for i in (range(6) if lev==2 else (0,2,5)): special[(i,11)]=('87087','white',spin(UP,180))
        b.rounded(0,-3,w,d,584+24*lev,r=radius,special=special)
    # Dark eyes, a small nose, and a broad smiling mouth.
    for o in list(b.placed):
        if o.what!='87087': continue
        x,y,z=o.open[0].at
        if y in (-526,-502) and abs(x)>=50:
            b.a.attach('3070b',to=o.open[0],by=('hole',0),color='blue')
        if y==-478 and abs(x)==50:
            b.a.attach('3070b',to=o.open[0],by=('hole',0),color='blue')
        if y==-502 and x==10:
            b.a.attach('3069b',to=o.open[0],by=('hole',1),color='red')
        if y==-478 and x==-10:
            b.a.attach('3070b',to=o.open[0],by=('hole',0),color='red')
        if y==-454 and x==10:
            b.a.attach('3070b',to=o.open[0],by=('hole',0),color='red')
        if y==-694 and abs(x)==50:
            b.a.attach('14769',to=o.open[0],by=('tube',0),color='black')
        if y==-646:
            stem='25269' if abs(x)==50 else '3070b'
            b.a.attach(stem,to=o.open[0],by=('hole',0),color='black',yaw=0 if x<0 else 90)
        if y==-694 and x==-10:
            b.a.attach('6141',to=o.open[0],by=('tube',0),color='white')
    # Broad sailor hat with blue band, white brim, and rounded crown.
    b.rounded(0,-3,16,14,752,'blue',r=4)
    b.rounded(0,-3,16,14,776,'white',r=3)
    b.rounded(0,-3,14,12,800,'white',r=4)
    b.rounded(0,-3,12,10,824,'white',r=4,cap=True)
    for x in (-1,1):
        for z in (-7,-5,-3,-1,1): b.put('3068b',x*20,856,z*20,'white')
    for x in (-5,-3,3,5): b.put('3068b',x*20,856,-60,'white')
    return b


def crushed_car(b):
    # A small red saloon with its roof pancaked beneath the forward foot.
    for h in (16,32):
        b.put('3035',80,h,20,'black',spin(UP,90))
        b.put('3031',80,h,140,'black')
        b.put('3020',80,h,200,'black')
    b.rect(2,-3,4,14,16,'black',plate=True)
    for z in (-1.5,8.5):
        axle=b.put('2926',80,40,z*20,'black')
        for i in (0,1):
            rim=b.a.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='light bluish gray')
            b.a.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
    for j in range(-3,11):
        if j in (-2,8,10): continue
        b.rect(2,j,4,1,32,'red',plate=True)
    b.rect(2,-3,4,13,40,'red',plate=True)
    b.rect(2,-1,4,8,48,'dark bluish gray',plate=True)
    b.rect(2,7,4,3,48,'red',plate=True)
    b.rect(2,-3,4,2,48,'red',plate=True)
    b.rect(3,10,2,1,32,'red')
    # Headlights and a displaced bumper remain visible beyond the huge shoe.
    for x in (2.5,5.5):
        lamp=b.put('87087',x*20,56,10.5*20,'red',spin(UP,180))
        b.a.attach('98138',to=lamp.open[0],by=('tube',0),color='trans yellow')
    b.rect(3,11,2,1,8,'light bluish gray',plate=True)


def hunter(index,angle,length):
    f=Assembly('Ghost hunter '+str(index+1))
    hip=f.add('3815b',color='tan')
    legs=[f.attach(st,to=hip.hinge[i],by=('hinge',0),color='tan') for i,st in enumerate(('3816','3817'))]
    t=f.attach('973px4' if index%2==0 else '973pxl',to=hip.fixed[1],by=('fixed',0),color='tan')
    f.attach('3838',to=t.fixed[2],by=('fixed',0),color='black')
    hands=[]
    for st,i,ang in [('3818',0,angle),('3819',1,250)]:
        arm=f.attach(st,to=t.hinge[i],by=('hinge',0),yaw=ang,color='tan')
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='black'))
    heads=('3626bpa5','3626bp7g','3626cp8s','3626bpa3')
    head=f.attach(heads[index],to=t.pin[0],by=('socket',0),slide=8,color='yellow')
    f.attach('3901',to=head.open[0],by=('tube',0),color=('dark brown','black','reddish brown','black')[index])
    gun=f.attach('60849',to=hands[0].clip[0],by=('bar',1),flip=True,color='dark bluish gray')
    rot=gun.pose @ spin((1,0,0),-90)
    ray=f.attach('3062b',to=gun.post[0],by=('open',0),orient=rot,color='trans orange')
    for i in range(length-1):
        ray=f.attach('3062b',to=ray.tube[0],by=('open',0),orient=rot,color='trans orange' if i%3 else 'orange')
    return f,legs[0].hole[2]


def road_barrier(b):
    # The raised stripe rail stands behind the crumpled bonnet, keeping it visible.
    for x in (-10,10):
        b.rect(x-1,7,2,3,8,'black',plate=True)
        for h in (16,40): b.rect(x-1,8,2,1,h,'light bluish gray')
    for x in range(-11,11):
        b.put('3005',(x+.5)*20,88,170,'yellow' if (x//2)%2==0 else 'black')
    b.put('60479',-100,96,170,'light bluish gray')
    b.put('4477',120,96,170,'light bluish gray')
    for x,stem in ((-140,'3460'),(20,'3460'),(160,'3666')): b.put(stem,x,104,170,'light bluish gray')
    for x in (-10.5,10.5):
        p=b.put('6141',x*20,112,170,'trans orange')
        b.a.attach('98138',to=p.stud[0],by=('tube',0),color='trans orange')


def build():
    b=street()
    b.a.add(building('Hudson brick building',-19,'dark red',19))
    b.a.add(building('Broadway brick building',19,'dark orange',19))
    for x in (-19,19):
        b.put('4032a',x*20,16,220,'black')
        b.put('18674',x*20,24,220,'black')
        for h in (48,72,96,120,144,168): b.put('3062b',x*20,h,220,'black')
        b.put('3941',x*20,192,220,'trans yellow')
        b.put('14769',x*20,200,220,'black')
    crushed_car(b)
    s=sailor()
    b.a.add(s.a)
    road_barrier(b)
    for i,(x,angle,n) in enumerate(((-9,280,13),(-3,275,11),(3,280,12),(9,280,14))):
        fig,foot=hunter(i,angle,n)
        b.a.attach(fig,to=b.studs[key(((x-.5)*20,-8,310))],by=foot,orient=ID)
    return b.a

if __name__=='__main__':
    m=build()
    check(m)
    m.write('model.mpd')
    view(m,'preview.png',az=205,el=25,width=1600,height=1200)
    view(m,'preview_back.png',az=25,el=25,width=1600,height=1200)
