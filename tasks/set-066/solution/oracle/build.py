"""Konohana in bloom: a connected LEGO display scene."""
import math
import random
from brickagent import Assembly, ID, UP, at, move, spin, connectors, check, view, parts

class Grid:
    """Seat grid-designed elements by an exact real connector, wherever available."""
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}
    @staticmethod
    def key(p):
        return tuple(round(float(v), 5) for v in p)
    def register(self, p):
        for typ in ('stud', 'open'):
            for c in getattr(p, typ):
                self.studs[self.key(c.at)] = c
        return p
    def put(self, stem, x, y, z, col, rot=0, foundation=False):
        orient = spin(UP, rot)
        pose = move(20*x, y, 20*z) @ orient
        source = connectors(stem)
        for c in source:
            if c.kind != 'hole' or c.sub == 'post':
                continue
            pos = pose(c.at)
            t = self.studs.get(self.key(pos))
            if t is not None and self.key(t.axis) == self.key(orient.dir(c.axis)):
                p = self.a.attach(stem, to=t, by=(c.sub, c.index), orient=orient, color=col)
                return self.register(p)
        if not foundation:
            raise ValueError(f'No support for {stem} at {x,y,z}, rotation {rot}')
        return self.register(self.a.add(stem, pose=pose, color=col))


def elder():
    a = Assembly('The elder — blossom dance')
    hips = a.add('3815b', color='dark blue')
    leg = a.attach('3816c', to=hips.hinge[0], by=('hinge',0), color='dark blue')
    a.attach('3817c', to=hips.hinge[1], by=('hinge',0), yaw=-65, color='dark blue')
    torso = a.attach('973pr2', to=hips.fixed[1], by=('fixed',0), color='tan')
    for stem, side, angle in [('3818',0,0),('3819',1,0)]:
        arm = a.attach(stem,to=torso.hinge[side],by=('hinge',0),yaw=angle,color='tan')
        hand = a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    head = a.attach('3626cp8t',to=torso.pin[0],by=('socket',0),color='light nougat')
    a.attach('12893',to=head.open[0],by=('tube',0),color='white')
    return a, leg.hole[2]


def divine_mirror():
    a=Assembly('Solar mirror — silver heart and eight flames')
    g=Grid(a)
    disk=g.put('60474',0,0,0,'trans orange',foundation=True)
    center=g.put('87580',0,-8,0,'orange')
    dish=a.attach('4740',to=center.open[0],by=('tube',0),orient=ID,color='metallic silver')
    a.attach('98138',to=dish.open[0],by=('tube',0),color='trans light blue')
    # Side studs point four large flames and four small flames around the silver mirror.
    for idx in (0,1,2,5,6,9,10,11):
        st=disk.stud[idx]
        x,_,z=st.at
        theta=(-90 if x<0 else 90) if abs(x)>abs(z) else (0 if z<0 else 180)
        # Turn each hollow side stud toward the outside of the circular rim.
        c=a.attach('87087',to=st,by=('hole',0),orient=spin(UP,theta),color='orange')
        if idx in (0,5,6,11):
            a.attach('6126b',to=c.open[0],by=('post',0),orient=spin(UP,theta+180),color='trans orange')
        else:
            a.attach('37775',to=c.open[0],by=('post',0),orient=spin(UP,theta) @ spin((1,0,0),90),color='trans yellow')
    return a, disk.tube[4]


def wolf():
    a=Assembly('Amaterasu — white wolf with vermilion markings')
    g=Grid(a)
    # Four individually rooted legs, bridged by the breast and haunches.
    for x in (-2,2):
        for z in (-.5,.5):
            p=g.put('3023',x,0,z,'white',foundation=True)
            g.put('3005',x-.5,-24,z,'white')
            g.put('3005',x-.5,-48,z,'white')
    g.put('3020',-2,-56,0,'white',rot=90)
    g.put('3020',2,-56,0,'white',rot=90)
    g.put('3001',0,-80,0,'white')
    g.put('3020',-2,-88,0,'white',rot=90)
    g.put('3020',2,-88,0,'white',rot=90)
    g.put('3020',0,-88,0,'white',rot=90)
    # Neck, cheeks and alert triangular ears. Head faces -X.
    g.put('3001',-3,-112,0,'white')
    for z in (-.5,.5):
        cheek=g.put('87087',-2.5,-136,z,'white',rot=0 if z<0 else 180)
        g.put('3005',-1.5,-136,z,'white')
        eye=a.attach('98138',to=cheek.open[0],by=('tube',0),color='black')
    # Long muzzle and black nose; red forehead and shoulder stripes.
    g.put('3022',-4,-120,0,'white')
    g.put('3022',-4,-128,0,'white')
    g.put('3023',-4.5,-136,0,'black',rot=90)
    g.put('3022',-2,-144,0,'red')
    g.put('54200',-1.5,-144,-.5,'white',rot=90)
    g.put('54200',-1.5,-144,.5,'white',rot=90)
    # Red SNOT cheek stripes, a sculpted tail, and the saddle.
    for z,rot in [(-1.5,0),(1.5,180)]:
        holder=g.put('87087',-1.5,-112,z,'white',rot=rot)
        a.attach('3023',to=holder.open[0],by=('hole',0),orient=spin((1,0,0),-90 if rot==180 else 90) @ spin(UP,90),color='red')
    g.put('3003',2,-112,0,'white')
    g.put('3022',3,-120,0,'white')
    g.put('3003',3,-144,0,'white')
    g.put('15068',3,-144,0,'white',rot=270)
    saddle=g.put('87087',.5,-112,.5,'red',rot=180)
    saddle2=g.put('87087',.5,-136,.5,'red',rot=180)
    mirror,back=divine_mirror()
    spacer=a.attach('3062b',to=saddle2.open[0],by=('tube',0),orient=spin((1,0,0),-90),color='red')
    spacer=a.attach('85861',to=spacer.open[0],by=('tube',0),orient=spin((1,0,0),-90),color='red')
    a.attach(mirror,to=spacer.open[0],by=back,orient=spin((1,0,0),-90),color='white')
    return a, a.children[0].hole[0]


def cloud():
    a=Assembly('Curling white celestial cloud')
    g=Grid(a)
    # A thick ribbon turns through an open curl, with a sculpted smoke wisp at its tip.
    cells=set()
    for x in range(-7,4):
        for z in (0,1): cells.add((x,z))
    for x,z in [(4,0),(4,-1),(5,-1),(5,-2),(6,-2),(6,-3),(6,-4),(5,-5),(4,-5),(3,-5),(2,-4),(2,-3)]:
        cells.add((x,z)); cells.add((x,z+1))
    bases={}
    for x,z in sorted(cells):
        bases[x,z]=g.put('3024',x,0,z,'white',foundation=True)
    # Four disjoint edge matchings connect every adjacent cell without intersections.
    for lev in range(4):
        covered=set()
        vertical=lev>=2
        parity=lev%2
        for x,z in sorted(cells):
            if (x,z) in covered:continue
            nxt=(x,z+1) if vertical else (x+1,z)
            coord=z if vertical else x
            if coord%2==parity and nxt in cells and nxt not in covered:
                g.put('3023',x if vertical else x+.5,-8*(lev+1),z+.5 if vertical else z,'white',rot=90 if vertical else 0)
                covered.update([(x,z),nxt])
            else:
                g.put('3024',x,-8*(lev+1),z,'white');covered.add((x,z))
    covered={(3,1)}
    for x,z in sorted(cells):
        if (x,z) in covered:continue
        square={(x,z),(x+1,z),(x,z+1),(x+1,z+1)}
        if square<=cells and not square&covered and (3,1) not in square:
            g.put('15068',x+.5,-32,z+.5,'white',rot=90)
            covered|=square
        elif (x+1,z) in cells and (x+1,z) not in covered:
            g.put('3069b',x+.5,-40,z,'white')
            covered.update([(x,z),(x+1,z)])
        else:
            g.put('98138',x,-40,z,'white');covered.add((x,z))
    holder=g.put('87087',3,-56,1,'white',rot=90)
    a.attach('68547',to=holder.open[0],by=('post',0),orient=spin((0,0,1),90),color='white')
    return a,bases[0,0].hole[0]


def build():
    random.seed(24)
    m=Assembly('KONOHANA — Dance beneath the cherry blossoms')
    g=Grid(m)
    # Black gallery plinth. Sixteen inset green plates bridge the four foundations.
    for x in (-8,8):
        for z in (-8,8):g.put('91405',x,0,z,'black',foundation=True)
    for x in (-12,-4,4,12):
        for z in (-14,-10,-6,-2,2,6,10,14):
            g.put('3035',x,-8,z,'dark green')
    g.put('3020',0,-16,-14,'dark green')
    g.put('3020',-14,-16,0,'dark green')
    # Ceremonial stage, with wooden piles, open front, plank deck, and stone stair.
    for x in (-9,-3,3,9):
        for z in (3,7,11):g.put('3003',x,-32,z,'dark brown')
    for x in (-8,0,8):
        for z in (4,8,12):g.put('3035',x,-40,z,'reddish brown')
    # Planks alternate lengths around exact planted feet and ceremonial lanterns.
    blocked={(x,z) for x in (4.5,5.5,8.5,9.5) for z in (5.5,6.5)}
    blocked|={(-5.5,6.5),(-6.5,5.5),(-6.5,6.5),(-11.5,2.5),(11.5,2.5)}
    for x in (-10,-6,-2,2,6,10):
        for z in [2.5+i for i in range(12)]:
            row={(xx,z) for xx in (x-1.5,x-.5,x+.5,x+1.5)}
            col=random.choice(['reddish brown','reddish brown','dark orange','medium nougat'])
            if not row&blocked:g.put('2431',x,-48,z,col)
            else:
                for xx,zz in sorted(row-blocked):g.put('3070b',xx,-48,zz,col)
    for x in (-11.5,11.5):
        g.put('3062b',x,-64,2.5,'dark brown')
        g.put('3062b',x,-88,2.5,'white')
        g.put('6141',x,-96,2.5,'pearl gold')
        g.put('4589',x,-120,2.5,'dark brown')
    # Stone steps toward the viewer.
    for x in (-4,0,4):
        g.put('3001',x,-32,15,'dark bluish gray')
        g.put('2431',x,-40,14.5,'light bluish gray')
        g.put('2431',x,-40,15.5,'light bluish gray')
    # Ancient trunk: the centre shifts through an S curve; rounded buttresses enclose a core.
    centers=[0,0,0,1,1,2,2,1,1,0,0,-1,-1,0,0]
    front_holders=[]
    for lev,cx in enumerate(centers):
        top=-32-24*lev
        if lev>=10:cx=0
        for xx in ((-2,0,2) if lev<10 else (0,)):
            for zz in (-8,-6):
                if xx==0:
                    g.put('3003',cx+xx,top,zz,'dark brown')
                else:g.put('3941',cx+xx,top,zz,random.choice(['reddish brown','dark brown']))
        # Irregular bark ridges projecting from the front of the thick trunk.
        for xx in ((-2,0,2) if lev<10 else (0,)):
            holder=g.put('11211',cx+xx,top,-4.5,'reddish brown',rot=180)
            if lev==10 and xx==0:front_holders.append(holder)
            else:
                m.attach('11477',to=holder.open[0],by=('hole',1),orient=spin((1,0,0),-90) @ spin(UP,90),color=random.choice(['reddish brown','dark brown','dark orange']))
    # Long roots fan out from the base with tapering curved slopes.
    for x,z,rot in [(-5,-6,90),(5,-6,270),(-3,-10,0),(3,-10,0),(-4,-2,180),(4,-2,180)]:
        p=g.put('3020',x,-16,z,'reddish brown',rot=rot)
        for st in (0,2,4,6):
            m.attach('11477',to=p.stud[st],by=('hole',1),orient=spin(UP,rot),color='reddish brown')
    # The branches rise and divide beneath the bloom.
    for side in (-1,1):
        for i in range(1,6):
            g.put('3001',side*(2*i+1),-272-24*(i-1),-7,'reddish brown')
        g.put('3020',side*11,-376,-7,'reddish brown')
    g.put('3020',0,-376,-7,'reddish brown')
    # Concealed interlocking crown branches, two levels of transverse beams.
    for x in (-8,8):g.put('4282',x,-384,-7,'reddish brown')
    for x in (-14,-8,-2,4,10,14):
        for stem,z in [('3034',-11),('3832',-2)]:g.put(stem,x,-392,z,'reddish brown',rot=90)
    # Layered pink foliage follows an irregular dome over the interlocking branches.
    leaves=[]
    for row,z in enumerate((-12.5,-7.5,-2.5,2.5)):
        for j,x in enumerate((-13.5,-8.5,-3.5,3.5,9.5,14.5)):
            if (row==0 or row==3) and (j==0 or j==5):continue
            # Choose a beam stud nearest this organic canopy target.
            targets=[c for k,c in g.studs.items() if k[1]==-392 and abs(k[0]/20-x)<2.1 and abs(k[2]/20-z)<2.1]
            t=min(targets,key=lambda c:(c.at[0]/20-x)**2+(c.at[2]/20-z)**2)
            if row%2:
                for k in range(2):
                    pad=m.attach('6141',to=t,by=('tube',0),orient=ID,color='dark pink');t=pad.stud[0]
            lower=m.attach('2417',to=t,by=('tube',3),orient=ID,color='bright pink')
            for jj,st in enumerate(lower.open):
                if jj!=7:m.attach('24866',to=st,by=('tube',0),color='light pink' if jj%3 else 'bright pink')
            t=lower.open[7]
            rise = 1 + (0,1,3,0)[row] + (1 if j in (2,3) else 0)
            for k in range(rise):
                pedestal=m.attach('3062b',to=t,by=('tube',0),orient=ID,color='bright pink')
                t=pedestal.open[0]
            if j in (1,4):
                pedestal=m.attach('3062b',to=t,by=('tube',0),orient=ID,color='bright pink');t=pedestal.open[0]
                pad=m.attach('6141',to=t,by=('tube',0),orient=ID,color='bright pink');t=pad.stud[0]
            leaf=m.attach('2417',to=t,by=('tube',3),orient=ID,color='bright pink' if (j+row)%3 else 'dark pink')
            leaves.append(leaf)
    for i,leaf in enumerate(leaves):
        for j,st in enumerate(leaf.open):
            if i in (10,12,14) and j==7:continue
            flower=m.attach('98262' if j in (0,2,6,11,13) else '24866',to=st,by=('tube',0),orient=ID,color=random.choice(['bright pink','light pink','light pink','pink','pink','white']))
            if j in (0,2,6,11,13):
                m.attach('6141',to=(flower.stud[0] if j in (0,2,6,11,13) else flower.open[0]),by=('tube',0),color='yellow' if (i+j)%7==0 else 'light pink')
    # Additional elevated bloom fans broaden the silhouette and add a rounded crown.
    for i,leaf in enumerate(leaves):
        if i in (10,12,14):
            rise=m.attach('3062b',to=leaf.open[7],by=('tube',0),orient=ID,color='light pink')
            rise=m.attach('3062b',to=rise.open[0],by=('tube',0),orient=ID,color='light pink')
            upper=m.attach('2423',to=rise.open[0],by=('tube',1),orient=spin(UP,(i%4)*90),color='light pink')
            for st in upper.open:
                m.attach('24866',to=st,by=('tube',0),color=random.choice(['bright pink','pink','white']))
    # A celestial cloud crosses the trunk just below the crown.
    c,back=cloud()
    spacer=m.attach('3062b',to=front_holders[0].open[0],by=('tube',0),orient=spin((1,0,0),-90),color='white')
    m.attach(c,to=spacer.open[0],by=back,orient=spin((1,0,0),-90),color='white')
    # Elder dancing on one planted foot.
    dancer,foot=elder()
    t=g.studs[Grid.key((-110,-40,130))]
    m.attach(dancer,to=t,by=foot,orient=spin(UP,180),color='tan')
    # White wolf beside him, facing left toward the elder.
    w,paw=wolf()
    t=g.studs[Grid.key((90,-40,110))]
    m.attach(w,to=t,by=paw,orient=ID,color='white')
    # Low rocks, foliage and fallen blossom flecks around the ceremonial floor.
    for x,z in [(-12,-9),(-10,-12),(11,-11),(13,-7),(-13,5),(-14,9),(14,3),(13,12)]:
        p=g.put('3022',x,-16,z,'dark green')
        g.put('15068',x,-16,z,'dark bluish gray',rot=random.choice([0,90,180,270]))
    for x,z in [(-12.5,-3.5),(-10.5,-5.5),(8.5,-9.5),(12.5,-1.5),(-13.5,12.5),(13.5,8.5),(-7.5,-11.5),(6.5,-12.5)]:
        p=g.put('24866',x,-16,z,'bright pink')
        m.attach('6141',to=p.open[0],by=('tube',0),color='light pink')
    # Transparent bars hold petals at visibly different heights in the dancing breeze.
    for k,(x,z) in enumerate([(-10.5,.5),(-7.5,-1.5),(10.5,-1.5),(13.5,.5)]):
        root=g.put('85861',x,-16,z,'trans clear')
        bar=m.attach('4095' if k%2 else '30374',to=root.open[0],by=('post',1),orient=ID,color='trans clear')
        petal=m.attach('24866',to=bar.post[0],by=('open',0),orient=spin((1,0,0),180),color='bright pink')
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=155,el=25,width=1600,height=1200)
