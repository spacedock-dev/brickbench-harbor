"""The Unexpected Visitor — a woodland encounter in LEGO bricks.

Native LDraw coordinates: X/Z horizontal and -Y up. All vertical dimensions
in the Grid helper are plate heights. Its registry seats every layer using
BrickNet connectors; assemblies retain their authored joints in the MPD.
"""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, compatible, check, view, parts
import random


def key(p):
    return tuple(round(v, 7) for v in p)


class Grid:
    def __init__(self, name):
        self.a = Assembly(name)
        self.studs = {}
        self.offset = 0

    def register(self, occ):
        for typ in ('stud', 'open'):
            for c in occ.connectors(typ):
                if key(c.axis) == (0.0, 1.0, 0.0):
                    self.studs[key(c.at)] = c
        return occ

    def p(self, stem, x, z, h, color, rot=0):
        """Place with the lowest underside connector seated at height h."""
        h += self.offset
        orientation = spin(UP, rot)
        holes = [c for c in connectors(stem) if c.kind == 'hole' and key(c.axis)==(0.0, 1.0, 0.0)]
        bottom = max(c.at[1] for c in holes)
        pose = move(x*20, -h*8-bottom, z*20) @ orientation
        for c in holes:
            target = self.studs.get(key(pose(c.at)))
            if target is not None and compatible(target, c):
                occ = self.a.attach(stem, to=target, by=c, orient=orientation, color=color)
                assert max(abs(a-b) for a,b in zip(occ.pose.t,pose.t)) < 1e-6
                return self.register(occ)
        return self.register(self.a.add(stem, pose=pose, color=color))

    def mount(self, unit, reference, x, z, angle=0):
        pose = at(x=x, z=z) @ spin(UP, angle)
        target = self.studs[key(pose(reference.at))]
        return self.a.attach(unit, to=target, by=reference, orient=spin(UP, angle))


def eye(a, holder, side, weary=False, reptile=False):
    # A printed half-lidded eye supplies the gray unicorn's tired expression.
    stem = '98138p0b' if weary else ('98138pa2' if reptile else '98138p07')
    # Keep the pattern's top facing -Y on either cheek.
    orient = spin((0,0,1), 90*side) @ spin(UP, -90*side)
    return a.attach(stem, to=holder.open[0], by=('tube',0), orient=orient, color='white' if not reptile else 'yellow')


def unicorn(label, coat, mane, accent, lean=25, weary=False):
    g = Grid(label)
    hoof = 'dark bluish gray' if weary else accent
    feet=[]
    # Four slim, well separated legs under a six-stud-long barrel.
    for x in (-1.5,1.5):
        for z in (-2,2):
            f=g.p('3023', x,z,0,hoof,90)
            feet.append(f)
            for h in (1,4,7):
                g.p('3005',x,z-.5, h,coat)
            g.p('3005',x,z-.5,10,coat)
    # Bridging layers bind all four legs into one rigid animal.
    for x in (-1,1):
        g.p('3795',x,0,13,coat,90)  # 2x6
    for z in (-2,0,2):
        g.p('3020',0,z,14,coat)
    for x in (-1,1):
        g.p('3001',x,-1,15,coat,90)
        g.p('3003',x,2,15,coat)
    # Slope shoulders leave a two-stud-wide ridge for neck, mane and tail.
    for z in (-2.5,-1.5,-.5,.5,1.5,2.5):
        g.p('3040b',-.5,z,18,coat,270)
        g.p('3040b',.5,z,18,coat,90)
    for z in (-1.5,.5):
        g.p('3069b',0,z,21,coat)
    for x in (-.5,.5):
        holder=g.p('87087',x,2.5,21,mane,180)
        g.a.attach('50950',to=holder.open[0],by=('hole',1),
                   orient=spin((1,0,0),-90),color=mane)
    base=g.p('14417',0,-2.5,21,coat)
    n=Grid(label+' neck and face')
    socket=n.p('14704',0,0,0,coat,180)
    n.p('3022',0,-.5,1,coat)
    for h in (2,5):
        n.p('3003',0,-.5,h,coat)
        for x in (-.5,.5):
            holder=n.p('87087',x,1,h,mane,180)
            n.a.attach('54200',to=holder.open[0],by=('hole',0),
                       orient=spin((1,0,0),-90),color=accent if h==5 else mane)
    n.offset = -3
    # A four-stud equine muzzle projects ahead of the slender neck.
    n.p('3020',0,-1.5,11,coat,90)
    n.p('3003',0,-.5,12,coat)
    n.p('3003',0,-2.5,12,coat)
    n.p('3004',0,1,11,mane)
    n.p('3023',0,1,14,mane)
    for x,side in ((-.5,-1),(.5,1)):
        holder=n.p('87087',x,0,15,coat,90 if side>0 else 270)
        eye(n.a,holder,side,weary=weary)
        n.p('3005',x,-1,15,coat)
        n.p('3005',x,1,15,mane)
    muzzle='light bluish gray' if weary else accent
    n.p('3022',0,-2.5,15,muzzle)
    for x in (-.5,.5):
        nostril=n.p('87087',x,-3,16,muzzle)
        n.a.attach('98138p2e',to=nostril.open[0],by=('tube',0),color=muzzle)
    n.p('15068',0,-2.5,19,'white' if weary else coat)
    n.p('3020',0,-.5,18,coat,90)
    for x in (-.5,.5):
        n.p('54200',x,0,19,coat,180)
    forehead=n.p('15573',0,-1,19,coat)
    n.a.attach('89522',to=forehead.open[0],by=('post',0),
               orient=spin((0,0,1),90),color='pearl gold')
    n.p('15068',0,1.5,19,mane,0)
    g.a.attach(n.a,to=base.ball[0],by=socket.ball[0],
               orient=spin((1,0,0),lean))
    return g.a,feet[0].hole[0]


def reptile():
    g=Grid('Stranded marine reptile')
    dark='dark green'; mid='sand green'; belly='tan'
    # Long, low belly. Spine runs along X; face points toward +X.
    roots=[]
    for x in (-6,-2,2,6):
        for z in (-2,0,2):
            roots.append(g.p('3020',x,z,0,belly))
    # Main lower torso, contiguous 16x6 footprint.
    # Individual courses make the color separation along the belly readable.
    for x in (-6,-2,2,6):
        for z in (-2,0,2):
            g.p('3020',x,z,1,mid)
    for x in (-6,-2,2,6):
        for z in (-2,0,2):
            g.p('3001',x,z,2,dark)
    # Rounded outer shoulders and back; no dorsal fin: a four-flipper reptile.
    for x in (-6,-4,-2,0,2,4,6):
        g.p('15068',x,-2,5,mid,0)
        g.p('15068',x,2,5,mid,180)
        g.p('3022',x,0,5,dark)
        g.p('15068',x,0,6,dark,90 if x<0 else 270)
    # Tail smoothly narrows from four studs to a tiny rounded tip.
    for x,width,h in [(-10,4,0),(-14,2,0),(-18,2,0)]:
        stem='3031' if width==4 else '3020'
        g.p(stem,x,0,h,mid)
    # Tail courses are stepped and capped with long low slopes.
    g.p('3031',-10,0,1,dark)
    g.p('3020',-14,0,1,dark)
    g.p('3022',-18,0,1,dark)
    for z in (-1.5,-.5,.5,1.5):
        g.p('60477',-9.5,z,2,dark,270)
    for z in (-.5,.5):
        g.p('60477',-13.5,z,2,mid,270)
    g.p('15068',-18,0,2,mid,270)
    # Four broad paddles: paired mirrored wedge plates, each six studs long.
    # Their solid sides meet; overlap plates tie each pair together.
    for x in (-5,5):
        for side in (-1,1):
            z=side*6
            rot=0 if side<0 else 180
            g.p('54383' if side<0 else '54384',x-1.5,z,0,mid,rot)
            g.p('54384' if side<0 else '54383',x+1.5,z,0,mid,rot)
            # Sparse vein-like ridges preserve the paddle silhouette.
            for dx in (-.5,.5):
                g.p('3069b',x+dx,side*6,1,dark,90)
    # Low crocodile-like skull blends into the main body.
    g.p('3031',10,0,0,belly)
    g.p('3020',14,0,0,belly)
    g.p('3022',17,0,0,belly)
    for x in (10,14):
        g.p('3031' if x==10 else '3020',x,0,1,'dark red')
    g.p('3022',17,0,1,'dark red')
    # A visible dark mouth line carries rows of ivory triangular teeth.
    for x in [9.5,10.5,11.5,12.5,13.5,14.5,15.5,16.5,17.5]:
        for side in (-1,1):
            g.p('49668',x,side*(1.5 if x<12 else .5),2,'white',0 if side<0 else 180)
    for x in (10,14):
        g.p('3020',x,0,3,dark)
    g.p('3022',17,0,3,dark)
    # Upper snout is long, thin and curved; skull rises just at its base.
    for x in (10,12,14,16):
        g.p('15068',x,0,4,mid,270)
    g.p('15068',8,0,4,dark,90)
    for side in (-1,1):
        holder=g.p('87087',8.5,side*1.5,2,dark,0 if side<0 else 180)
        g.a.attach('98138pa2',to=holder.open[0],by=('tube',0),color='yellow')
        g.p('54200',8.5,side*1.5,5,mid,90)
    # Nostril pips at the tip, and irregular pale scale flecks along the back.
    for z in (-.5,.5):
        g.p('98138',17.5,z,4,'black')
    return g.a, roots[0].hole[0]


def tree(label,height=33):
    g=Grid(label)
    root=g.p('3031',0,0,0,'dark brown')
    # Spreading buttress roots, tapering to a textured four-stud trunk.
    for x in (-.5,.5):
        g.p('3040b',x,-1.5,1,'dark brown')
        g.p('3040b',x,1.5,1,'dark brown',180)
    for z in (-.5,.5):
        g.p('3040b',-1.5,z,1,'dark brown',270)
        g.p('3040b',1.5,z,1,'dark brown',90)
    for h in range(1,height,3):
        for z in (-.5,.5):
            g.p('30136',0,z,h,'reddish brown' if h%6==1 else 'dark brown')
    # Two broad crowns with separated leaf layers, using round stand-offs.
    top=1+3*len(range(1,height,3))
    g.p('3035',0,0,top,'dark brown')
    for x in (-2.5,2.5):
        for layer in range(4):
            h=top+1+2*layer
            g.p('6141',x,-.5,h,'reddish brown')
            g.p('2417',x,-.5,h+1,
                ['dark green','green','olive green','green'][layer],
                0 if (layer+(x>0))%2 else 180)
    g.p('6141',.5,-.5,top+9,'reddish brown')
    g.p('2417',.5,-.5,top+10,'olive green',0)
    return g.a,root.hole[0]


def build():
    rng=random.Random(14)
    g=Grid('The Unexpected Visitor')
    # A 48 x 36 display plinth. Staggered courses bond the forest into one base.
    for z in range(-16,18,4):
        for x in range(-20,24,8):
            g.p('3035',x,z,-3,'dark brown')
    for z in range(-14,14,8):
        for x in range(-21,24,6):
            g.p('3036',x,z,-2,'reddish brown',90)
    for x in range(-20,24,8):
        g.p('3035',x,16,-2,'reddish brown')
    for z in range(-17,18,2):
        for x in range(-22,24,4):
            # Rich earthy color with a broad sandy clearing down the center.
            col=rng.choice(['tan','tan','dark tan']) if abs(z)<11 else rng.choice(['dark tan','dark tan','olive green'])
            g.p('3020',x,z,-1,col)
    # Creature placement keeps four flippers fully visible in the clearing.
    r,ref=reptile(); g.mount(r,ref,0,0)
    for label,coat,mane,acc,lean,weary,x,z,angle in [
        ('Rosie the eager unicorn','bright pink','dark pink','lavender',40,False,-5,-12,180),
        ('Sky the eager unicorn','medium azure','blue','light aqua',36,False,12,-10,180),
        ('Ash the weary unicorn','white','light bluish gray','dark bluish gray',-4,True,-15,10,90)]:
        u,ref=unicorn(label,coat,mane,acc,lean,weary)
        g.mount(u,ref,x,z,angle)
    for label,x,z,height in [('Old oak',-20,-13,40),('Birch',21,-14,34),('Woodland crown',2,-15,31)]:
        t,ref=tree(label,height);g.mount(t,ref,x,z)
    # Low woodland planting avoids obscuring the animals' expressions.
    for x,z in [(-21.5,7.5),(-21.5,13.5),(20.5,8.5),(17.5,13.5),(-11.5,-15.5),(7.5,14.5),(-5.5,13.5)]:
        g.p('6141',x,z,0,'dark tan')
        g.p('2423',x,z,1,'olive green',0)
    # Mushrooms in three little clusters, attached to the earth.
    for x,z in [(-21.5,2.5),(-19.5,2.5),(20.5,3.5),(22.5,3.5),(10.5,13.5),(12.5,15.5)]:
        stalk=g.p('6141',x,z,0,'tan')
        g.a.attach('4740p01',to=stalk.stud[0],by=('tube',0),color='red')
    # Tree-ring stumps and a low pair of rounded woodland rocks.
    for x,z in [(4,13),(-9,13)]:
        g.p('3031',x,z,0,'olive green')
        g.p('3941',x,z,1,'reddish brown')
        g.p('14769p83',x,z,4,'tan')
    g.p('3022',15,10,0,'dark bluish gray')
    g.p('3039',15,10.5,1,'light bluish gray')
    g.p('3022',17,9,0,'dark bluish gray')
    g.p('15068',17,9,1,'light bluish gray',90)
    # Leaf litter, flat stones and small flowers soften the visible stud grid.
    reserved=[]
    for _ in range(160):
        x=rng.randrange(-23,24)+.5; z=rng.randrange(-17,18)+.5
        if z>16 or abs(z)<10 or any(abs(x-dx)<2.5 and abs(z-dz)<2.5 for dx,dz in [(4,13),(-9,13),(15,10),(17,9)]) or any(abs(x-px)<2 and abs(z-pz)<4 for px,pz in [(-21.5,7.5),(-21.5,13.5),(20.5,8.5),(17.5,13.5),(-11.5,-15.5),(7.5,14.5),(-5.5,13.5)]) or any(abs(x-tx)<5 and abs(z-tz)<4 for tx,tz in [(-20,-13),(21,-14),(2,-15),(-15,10)]):
            continue
        if (x,z) in reserved: continue
        reserved.append((x,z))
        g.p(rng.choice(['98138','3070b','25269']),x,z,0,rng.choice(['reddish brown','dark tan','tan','olive green']))
    # A quiet dark border finishes the display plinth.
    for x in range(-22,24,4):
        g.p('2431',x,17.5,0,'dark brown')
    return g.a


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=155,el=33,width=1800,height=1150)
