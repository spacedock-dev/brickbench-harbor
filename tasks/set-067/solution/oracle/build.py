"""The Magic Conch Clearing — a brick-built kelp-forest vignette."""
from functools import lru_cache
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, check, view, parts

X = (1, 0, 0)
Z = (0, 0, 1)
FACE = spin(X, 90)
CANOPY_LEVELS = [0,1,5,3,1,4,0,2,4,1,2]

@lru_cache(None)
def ports(stem, kind):
    return tuple(connectors(stem, kind))

def key(p, axis):
    return tuple(round(v, 6) for v in (*p, *axis))

class Mason:
    """Place a specified pose by an exact matching underside connector."""
    def __init__(self, title):
        self.a = Assembly(title)
        self.studs = {}

    def remember(self, p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                self.studs[key(c.at, c.axis)] = c
        return p

    def put(self, stem, x=0, y=0, z=0, color='tan', rot=ID):
        pose = move(x, y, z) @ rot
        for kind in ('hole', 'tube', 'post'):
            for i, c in enumerate(ports(stem, kind)):
                target = self.studs.get(key(pose(c.at), pose.dir(c.axis)))
                if target is not None and compatible(target, c):
                    return self.remember(self.a.attach(stem, to=target, by=(kind, i), orient=rot, color=color))
        return self.remember(self.a.add(stem, pose=pose, color=color))

    def block(self, x, z, w, d, bottom, color, plate=False):
        ids = ({(1,1):'3024',(2,1):'3023b',(3,1):'3623',(4,1):'3710',
                (6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',
                (4,2):'3020',(6,2):'3795',(8,2):'3034',(4,4):'3031',
                (6,4):'3032',(8,4):'3035',(8,8):'41539'} if plate else
               {(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',
                (6,1):'3009',(8,1):'3008',(2,2):'3003',(3,2):'3002',
                (4,2):'3001',(6,2):'2456',(8,2):'3007'})
        rot = ID
        if (w,d) not in ids and (d,w) not in ids:
            if (d,2) in ids and w>=2:
                first=self.block(x,z,2,d,bottom,color,plate)
                if w>2: self.block(x+2,z,w-2,d,bottom,color,plate)
                return first
            first=self.block(x,z,w,2 if d>=2 else 1,bottom,color,plate)
            if d>2: self.block(x,z+2,w,d-2,bottom,color,plate)
            return first
        if (w,d) not in ids:
            w0,d0=d,w
            stem=ids[(w0,d0)]
            rot=spin(UP,90)
        else:
            stem=ids[(w,d)]
        return self.put(stem,(x+(w-1)/2)*20,bottom-(8 if plate else 24),
                        (z+(d-1)/2)*20,color,rot)

    def grid(self, x, z, w, d, bottom, color, face=False, special=None):
        out={}
        for xx in range(x,x+w):
            for zz in range(z,z+d):
                stem='87087' if face and zz==z else '3005'
                if special and (xx,zz) in special: stem=special[(xx,zz)]
                out[(xx,zz)]=self.put(stem,xx*20,bottom-24,zz*20,color)
        return out

def front(a, stem, mount, color, by=('tube',0), rot=FACE):
    return a.attach(stem,to=mount,by=by,orient=rot,color=color)

def eye(a, mount, iris='medium azure', sleepy=False):
    spacer=front(a,'6141',mount,'white')
    spacer=front(a,'6141',spacer.stud[0],'white')
    sclera=front(a,'18674',spacer.stud[0],'white')
    irispart=front(a,'6141',sclera.open[0],iris)
    front(a,'98138p0b' if sleepy else '98138',irispart.stud[0],
          'white' if sleepy else 'black',rot=FACE @ spin(UP,180) if sleepy else FACE)
    return sclera

def sponge():
    m=Mason('Sponge — sitting patiently')
    root=m.block(-3,0,6,2,0,'reddish brown',True)
    for x in (-2,1):
        m.block(x,-5,1,3,0,'black',True)
        m.block(x,-3,1,1,-8,'white')
        m.block(x,-2,1,2,-8,'reddish brown')
        m.block(x,-3,1,2,-32,'reddish brown',True)
    m.block(-3,0,6,2,-8,'reddish brown')
    m.block(-3,-1,6,3,-32,'reddish brown',True)
    shirt=m.grid(-3,-1,6,3,-40,'white',True)
    # The tiny red tie and collar sit on the shirt's forward stud row.
    front(m.a,'3070b',shirt[(-1,-1)].open[0],'red',('hole',0))
    for x in (-2,0): front(m.a,'3070b',shirt[(x,-1)].open[0],'white',('hole',0))
    shoulder=m.block(-4,0,8,1,-64,'white',True)
    m.block(-3,-1,6,1,-64,'yellow',True)
    m.block(-3,1,6,1,-64,'yellow',True)
    layers=[]
    for j in range(5):
        layers.append(m.grid(-3,-1,6,3,-72-24*j,'yellow',True))
    # Calm, round eyes, protruding nose, orange cheeks and two separate teeth.
    for x in (-2,1): eye(m.a,layers[3][(x,-1)].open[0])
    nose=front(m.a,'3062b',layers[2][(-1,-1)].open[0],'yellow')
    front(m.a,'98138',nose.open[0],'yellow')
    mouth=front(m.a,'3710',layers[1][(-2,-1)].open[0],'black',('hole',0))
    for i in (1,2): front(m.a,'3070b',mouth.stud[i],'white',('hole',0))
    for x in (-3,2): front(m.a,'98138',layers[1][(x,-1)].open[0],'orange')
    for j,x in ((0,-3),(0,2),(2,2),(4,-3),(4,2)):
        front(m.a,'98138',layers[j][(x,-1)].open[0],'bright light orange')
    for x in range(-3,3):
        for z in (-1,0,1): m.put('98138',x*20,-200,z*20,'yellow')
    # Sleeves and relaxed articulated arms, directed down into the lap.
    for side,x in ((-1,-4),(1,3)):
        sleeve=m.put('87087',x*20,-96,0,'white',spin(UP,90*side))
        ball=m.a.attach('22890',to=sleeve.stud[0],by=('hole',0),
                        orient=spin(UP,180 if side==-1 else 0),color='yellow')
        armrot=spin(Z,35*side) @ spin(UP,180 if side==1 else 0)
        arm=m.a.attach('14418',to=ball.ball[0],by=('ball',0),orient=armrot,color='yellow')
        hand=m.a.attach('6141',to=arm.open[0],by=('tube',0),orient=armrot,color='yellow')
        m.a.attach('98138',to=hand.stud[0],by=('tube',0),orient=armrot,color='yellow')
    return m.a,root.hole[0]

def starfish():
    m=Mason('Starfish — content beside the conch')
    root=m.block(-2,0,4,2,0,'lime',True)
    for x in (-2,1):
        m.block(x,-2,1,2,0,'bright pink',True)
        m.block(x,-1,1,1,-8,'bright pink')
    m.block(-2,0,4,2,-8,'lime')
    shorts=m.grid(-3,-1,6,3,-32,'lime',True)
    for x in (-3,2,-1): front(m.a,'98138',shorts[(x,-1)].open[0],'medium lavender')
    m.block(-3,-1,6,3,-56,'lime',True)
    belly=m.grid(-3,-1,6,3,-64,'bright pink',True)
    front(m.a,'98138',belly[(-1,-1)].open[0],'dark pink')
    chest=m.grid(-2,-1,4,3,-88,'bright pink',True)
    face=m.grid(-2,-1,4,3,-112,'bright pink',True)
    for x in (-2,1): eye(m.a,face[(x,-1)].open[0],'black')
    mouth=front(m.a,'3023b',chest[(-1,-1)].open[0],'dark pink',('hole',0))
    for i in (0,1): front(m.a,'98138',mouth.stud[i],'dark pink')
    m.block(-2,-1,4,2,-136,'bright pink',True)
    m.block(-1,-1,2,2,-144,'bright pink')
    cone=m.put('3942c',-10,-216,-10,'bright pink')
    m.put('98138',-10,-224,-10,'bright pink')
    # The star's side points taper into rounded, downward-swept hands.
    for side,x in ((-1,-3),(1,2)):
        mount=m.put('22890',x*20+10*side,-96,0,'bright pink',spin(UP,180 if side==-1 else 0))
        armrot=spin(Z,28*side) @ spin(UP,180 if side==1 else 0)
        arm=m.a.attach('14418',to=mount.ball[0],by=('ball',0),orient=armrot,color='bright pink')
        spacer=m.a.attach('87087',to=arm.open[0],by=('hole',0),
                          orient=armrot @ spin(UP,-90),color='bright pink')
        tip=m.a.attach('98100',to=spacer.open[0],by=('tube',0),
                       orient=armrot @ spin(Z,-90),color='bright pink')
        m.a.attach('98138',to=tip.open[0],by=('tube',0),
                   orient=armrot @ spin(Z,-90),color='bright pink')
    return m.a,root.hole[0]

def squid():
    m=Mason('Squid — both arms thrown up in frustration')
    root=m.block(-2,-1,4,3,0,'dark turquoise',True)
    # Four spreading tentacle feet, two visible upright legs.
    for x in (-2,1):
        m.block(x,-3,1,2,0,'dark turquoise',True)
        m.put('11477',x*20,-8,-50,'dark turquoise',spin(UP,180))
        m.block(x,2,1,2,0,'dark turquoise',True)
        for j in range(3): m.put('3062b',x*20,-32-24*j,0,'dark turquoise')
    m.block(-2,0,4,1,-80,'dark turquoise',True)
    m.block(-2,-1,4,2,-88,'dark orange')
    shirt=m.grid(-2,-1,4,2,-112,'dark orange',True)
    front(m.a,'3070b',shirt[(-1,-1)].open[0],'tan',('hole',0))
    shoulders=m.block(-3,0,6,1,-136,'dark orange',True)
    for x in (-1,0): m.put('3062b',x*20,-168,0,'dark turquoise')
    m.block(-2,-1,4,3,-168,'dark turquoise',True)
    chin=m.grid(-2,-1,4,3,-176,'dark turquoise',True)
    brow=m.grid(-2,-1,4,3,-200,'dark turquoise',True)
    head=m.grid(-1,-1,2,3,-224,'dark turquoise',True)
    for x,angle in ((-2,-90),(1,90)):
        for z in (-1,0,1): m.put('3040b',x*20,-248,z*20,'dark turquoise',spin(UP,angle))
    m.block(-2,-1,4,3,-248,'dark turquoise',True)
    # A high, rounded forehead, long drooping nose and heavy eyelids.
    for x in range(-2,2):
        m.put('11477',x*20,-256,-10,'dark turquoise',spin(UP,180))
        m.put('11477',x*20,-256,30,'dark turquoise')
    for x in (-2,1):
        sclera=eye(m.a,brow[(x,-1)].open[0],'black',True)
    mouth=front(m.a,'3710',chin[(-2,-1)].open[0],'black',('hole',0))
    for i in (0,3): front(m.a,'98138',mouth.stud[i],'dark turquoise')
    front(m.a,'98138',mouth.stud[2],'black')
    bridge=front(m.a,'3062b',mouth.stud[1],'dark turquoise')
    nose=front(m.a,'87087',bridge.open[0],'dark turquoise',('hole',0))
    down=spin(X,180)
    tip=m.a.attach('3062b',to=nose.open[0],by=('tube',0),orient=down,color='dark turquoise')
    tip=m.a.attach('3062b',to=tip.open[0],by=('tube',0),orient=down,color='dark turquoise')
    m.a.attach('30367c',to=tip.open[0],by=('tube',0),orient=down,color='dark turquoise')
    # Shoulder ball joints carry arms angled upward, with upturned palms.
    for side,x in ((-1,-3),(1,2)):
        mount=m.put('22890',x*20-10*side,-152,0,'dark orange',spin(UP,180 if side==-1 else 0))
        armrot=spin(Z,-(85 if side==-1 else 50)*side) @ spin(UP,180 if side==1 else 0)
        upper=m.a.attach('14419',to=mount.ball[0],by=('ball',1),orient=armrot,color='dark turquoise')
        fore=m.a.attach('14418',to=upper.ball[0],by=('ball',0),orient=armrot,color='dark turquoise')
        m.a.attach('3069b',to=upper.open[0],by=('hole',0),orient=armrot,color='dark turquoise')
        m.a.attach('98138',to=fore.open[1],by=('tube',0),orient=armrot,color='dark turquoise')
        spacer=m.a.attach('6141' if side==-1 else '3062b',to=fore.open[0],by=('tube',0),orient=armrot,color='dark turquoise')
        wrist=spacer.stud[0] if side==-1 else spacer.open[0]
        m.a.attach('4740' if side==-1 else '15395',to=wrist,by=('tube',0),orient=armrot,color='dark turquoise')
    return m.a,root.hole[0]

def conch():
    m=Mason('Purple magic conch and pull cord')
    root=m.block(-2,-2,6,4,0,'tan',True)
    m.block(-2,-2,4,4,-8,'dark purple',True)
    # Layered spiral shell: broad lower whorl, tapered lavender crown.
    m.block(-1,-2,2,4,-16,'dark purple',True)
    shell=m.put('67013',-10,-40,-10,'medium lavender')
    m.put('4032a',-10,-48,-10,'dark purple')
    m.put('3942c',-10,-96,-10,'medium lavender')
    m.put('4589',-10,-120,-10,'dark purple')
    m.put('98138',-10,-128,-10,'medium lavender')
    # Ribbed shell lip and its dark opening.
    # The fluted lower moulding gives the shell its curved lip.
    # A pale cord leads to an unmistakable little pull handle on the sand.
    knot=m.put('3024',40,-16,-40,'medium lavender')
    cord=m.a.attach('76384',to=knot.stud[0],by=('tube',0),orient=spin(UP,-20),color='white')
    handle=m.a.attach('2376',to=cord.stud[1],by=('hole',3),orient=ID,color='medium lavender')
    return m.a,root.hole[0]

def kelp(index, segments=5, bearing=0):
    m=Mason('Kelp %02d — winding stem and broad fronds'%index)
    root=m.put('3062b',0,-24,0,'dark green')
    stem=root
    for j in range(segments):
        yaw=bearing
        stem=m.a.attach('49577',to=stem.open[0],by=('post',3),orient=spin(UP,yaw),color='green' if j%2 else 'dark green')
        if j in (0,1,2,3,4):
            # Long, upright, gently curled blades alternate along the stem.
            leafrot=spin(UP,yaw) @ FACE @ spin(UP,180)
            mount=m.a.attach('3062b',to=stem.open[1 if j%2 else 2],by=('tube',0),
                             orient=spin(UP,yaw) @ FACE,color='dark green')
            m.a.attach('3565',to=mount.open[0],by=('hole',0),orient=leafrot,color='green')
    # The overhead fronds reach inward and curl down over the clearing.
    top=stem.open[0]
    for _ in range(CANOPY_LEVELS[index]):
        spacer=m.a.attach('3062b',to=top,by=('tube',0),orient=ID,color='dark green')
        top=spacer.open[0]
    branch=m.a.attach('3460',to=top,by=('hole',0),orient=spin(UP,bearing),color='dark green')
    for idx,s,angle,col in [(0,'2518',-40,'green'),(7,'2518',0,'green')]:
        support=m.a.attach('3062b',to=branch.stud[idx],by=('tube',0),orient=ID,color='dark green')
        support=m.a.attach('3062b',to=support.open[0],by=('tube',0),orient=ID,color='dark green')
        leaf=m.a.attach(s,to=support.open[0],by=('tube',0),orient=spin(UP,bearing+angle),color=col)
        m.a.attach('98138',to=leaf.open[0],by=('tube',0),orient=ID,color=col)
    return m.a,root.tube[0]

def build():
    m=Mason('THE MAGIC CONCH CLEARING — a towering kelp forest')
    # Cross-bonded three-layer foundation, with a navy display rim.
    for z in range(-16,16,4):
        for x in range(-20,20,8): m.block(x,z,8,4,40,'black',True)
    for z in range(-16,16,2):
        for x in range(-20,20,4):
            m.block(x,z,4,2,32,'dark blue' if x in (-20,16) or z in (-16,14) else 'tan')
    xs=[(-20,2)]+[(x,4) for x in range(-18,18,4)]+[(18,2)]
    zs=[(-16,2)]+[(z,4) for z in range(-14,14,4)]+[(14,2)]
    for z,d in zs:
        for x,w in xs: m.block(x,z,w,d,8,'tan',True)

    def install(unit,connector,x,z):
        target=m.studs[key((connector.at[0]+x*20,0,connector.at[2]+z*20),(0,1,0))]
        return m.a.attach(unit,to=target,by=connector,orient=ID)

    # A triangular conversation arrangement leaves the conch in the foreground.
    install(*sponge(),-8,0)
    install(*starfish(),2,3)
    install(*squid(),11,-6)
    install(*conch(),-3,-7)
    tree_sites=[(-17,-11,5,0),(-18,-3,5,-15),(-17,5,5,10),(-14,12,5,-45),
                (-7,12,5,-70),(0,13,5,-90),(7,12,5,-125),(14,12,5,-160),
                (17,6,5,180),(18,-1,5,175),(18,-11,5,190)]
    for i,(x,z,n,b) in enumerate(tree_sites): install(*kelp(i,n,b),x,z)

    # Sand ripples and small pebbles make the clearing feel like a seabed.
    # Leave the character and plant mounting footprints exposed.
    import random
    rng=random.Random(22)
    forbidden=[]
    forbidden += [(-12,-6,-5,3),(-1,-1,8,5),(8,-10,14,-2),(-6,-10,10,-4)]
    for x,z,_,_ in tree_sites: forbidden.append((x-2,z-2,x+2,z+2))
    grasses=[(-13,-12),(-14,7),(-9,9),(5,10),(14,7),(16,-14),(-17,-14)]
    for x,z in grasses: forbidden.append((x,z,x,z))
    coral_sites=[(-13,-8),(14,3)]
    shell_sites=[(-13,-6),(13,-13)]
    for x,z in coral_sites: forbidden.append((x,z,x,z))
    for x,z in shell_sites: forbidden.append((x-1,z-1,x+1,z+1))
    def free(x,z,w=1,d=1):
        return not any(x<=b and x+w-1>=a and z<=e and z+d-1>=c for a,c,b,e in forbidden)
    occupied=set()
    for z in range(-15,15):
        for x in range(-19,19):
            if (x,z) in occupied or not free(x,z): continue
            if x in (-19,18) or z in (-15,14):
                m.put('98138',x*20,-8,z*20,'dark tan')
            elif rng.random()<.34:
                if x<17 and free(x,z,2) and (x+1,z) not in occupied:
                    m.put('3069b',x*20+10,-8,z*20,'tan' if rng.random()<.8 else 'dark tan')
                    occupied.add((x+1,z))
                else: m.put('98138',x*20,-8,z*20,'tan')
    # Short grasses, tiny shells, orange coral and holdfast stones at the edge.
    for x,z in grasses:
        mount=m.studs[key((x*20,0,z*20),(0,1,0))]
        base=m.a.attach('3062b',to=mount,by=('tube',0),orient=ID,color='dark green')
        m.a.attach('30093',to=base.open[0],by=('post',0),orient=spin(UP,20*x),color='green')
    for x,z in coral_sites:
        mount=m.studs[key((x*20,0,z*20),(0,1,0))]
        m.a.attach('15279',to=mount,by=('tube',0),orient=spin(UP,30),color='orange')
    for x,z in shell_sites:
        mount=m.studs[key((x*20,0,z*20),(0,1,0))]
        m.a.attach('30218-f1',to=mount,by=('tube',0),orient=spin(UP,30),color='white')
    # Small irregular holdfast stones anchor each towering kelp at the sand.
    for i,(x,z,_,_) in enumerate(tree_sites):
        for dx,dz,angle in [(1,1,0),(-1,1,90),(1,-1,180)]:
            mount=m.studs[key(((x+dx)*20,0,(z+dz)*20),(0,1,0))]
            m.a.attach('54200',to=mount,by=('hole',0),orient=spin(UP,angle),
                       color='dark tan' if (i+dx)%3 else 'olive green')
    return m.a

if __name__ == '__main__':
    model=build()
    assert 400 <= len(parts(model)) <= 4000
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=18,el=25,width=1800,height=1300)
