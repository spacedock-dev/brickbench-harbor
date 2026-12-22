"""The battle of wits — a brick-built hillside tableau.

Coordinates used by Grid are stud centres and heights in plates. All masonry
is seated by its underside connectors, with SNOT details attached explicitly.
"""
from pathlib import Path
import random

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

class Grid:
    def __init__(self, model):
        self.model = model
        self.tops = {}

    def put(self, part, x, z, h, color, yaw=0):
        orient = spin(UP, yaw)
        holes = connectors(part, 'hole')
        if not holes:
            holes = connectors(part, 'tube')
        transformed = [orient(c.at) for c in holes]
        minx = min(p[0] for p in transformed)
        minz = min(p[2] for p in transformed)
        bottom = max(p[1] for p in transformed)
        pose = move(20*x-minx, -8*h-bottom, 20*z-minz) @ orient
        found = None
        for c in holes:
            p = pose(c.at)
            key = tuple(round(v, 6) for v in p)
            if key in self.tops:
                found = (self.tops[key], c)
                break
        if found:
            target, source = found
            placed = self.model.attach(part, to=target, by=source, orient=orient, color=color)
            assert max(abs(a-b) for a,b in zip(placed.pose.t, pose.t)) < 1e-7
        else:
            placed = self.model.add(part, pose=pose, color=color)
        for typ in ('stud', 'open'):
            for c in placed.connectors(typ):
                if c.axis == (0.0, 1.0, 0.0):
                    self.tops[tuple(round(v, 6) for v in c.at)] = c
        return placed

    def top(self, x, z, h):
        return self.tops[(20*x, -8*h, 20*z)]


def face_tile(model, support, part, color, by=('hole', 0)):
    return model.attach(part, to=support.open[0], by=by,
                        orient=spin((1,0,0),90), color=color)


def head(kind):
    if kind == 'balding man': return small_head()
    m = Assembly(kind + ' sculpted head')
    g = Grid(m)
    skin = 'light nougat'
    black = kind == 'swordsman'
    blonde = kind == 'woman'
    base = g.put('3031', -2, -2, 0, 'black' if black else 'bright light yellow')
    for h in (1,4,7):
        for z in (-2,-1,0,1):
            for x in (-2,-1,0,1):
                col = 'black' if black else skin
                if blonde and (x in (-2,1) or z == 1): col='bright light yellow'
                snot = z == -2
                rear_knot = black and h==7 and z==1 and x==-1
                p = g.put('87087' if snot or rear_knot else '3005', x,z,h,col,180 if rear_knot else 0)
                if rear_knot:
                    m.attach('15068',to=p.open[0],by=('hole',2),orient=spin((1,0,0),-90),color='black')
                if snot:
                    if black:
                        if h == 4 and x in (-1,0):
                            eyeplate = face_tile(m,p,'3024',skin)
                            m.attach('98138pz0', to=eyeplate.stud[0], by=('tube',0), color='black')
                        else: face_tile(m,p,'3070b','black')
                    elif blonde:
                        if h == 4:
                            face_tile(m,p,'3070b','black')
                        else:
                            face_tile(m,p,'3070b',col)
                    else:
                        if h == 4 and x in (-1,0):
                            m.attach('98138pz0',to=p.open[0],by=('tube',0),
                                     orient=spin((1,0,0),90),color='black')
                        else: face_tile(m,p,'3070b',col if h != 7 else skin)
    g.put('3031',-2,-2,10,'black' if black else ('bright light yellow' if blonde else skin))
    if black:
        for x in (-2,0):
            g.put('15068',x,-2,11,'black')
            g.put('15068',x,0,11,'black',180)
    elif blonde:
        for x in (-2,0): g.put('15068',x,-2,11,'bright light yellow')
        for x in (-2,0): g.put('15068',x,0,11,'bright light yellow',180)
    else:
        # Exposed flesh crown, surrounded by a horseshoe of dark hair.
        g.put('3068b',-1,-1,11,skin)
        for x in (-2,1):
            for z in (-2,-1,0,1): g.put('3070b',x,z,11,'dark brown')
        for x in (-1,0):
            g.put('3070b',x,-2,11,skin)
            g.put('3070b',x,1,11,'dark brown')
    return m, base.hole[5]


def small_head():
    m=Assembly('bald crown and horseshoe hair')
    g=Grid(m)
    skin='light nougat'
    base=g.put('11212',-1,-1,0,skin)
    for h in (1,4):
        for z in (-1,0,1):
            for x in (-1,0,1):
                col='dark brown' if z==1 or (h==4 and x in (-1,1) and z==0) else skin
                p=g.put('87087' if z==-1 else '3005',x,z,h,col)
                if z==-1:
                    if h==4 and x in (-1,1):
                        m.attach('98138pz0',to=p.open[0],by=('tube',0),orient=spin((1,0,0),90),color='black')
                    elif h==4:
                        m.attach('6141',to=p.open[0],by=('tube',0),orient=spin((1,0,0),90),color=skin)
                    else: face_tile(m,p,'3070b',skin)
    g.put('11212',-1,-1,7,skin)
    for z in (-1,0,1):
        for x in (-1,0,1):
            g.put('3070b',x,z,8,skin if (z==-1 or x==0 and z==0) else 'dark brown')
    # Inner tube sits exactly on the turntable's first stud.
    return m,base.tube[0]


def seated_figure(kind):
    m = Assembly(kind + ' seated figure')
    g = Grid(m)
    woman = kind == 'woman'
    small = kind == 'balding man'
    clothing = 'red' if woman else ('dark tan' if small else 'black')
    skin = 'light nougat'
    # Low rugged stone seat, integrated under the hips.
    for h in (0,3): g.put('3003',-1,0,h,'dark bluish gray')
    if not woman:
        for x in (-2,1):
            g.put('3004',x,-4,0,'black',90)
            g.put('3004',x,-3,3,clothing,90)
        for x in (-2,0): g.put('3001',x,-3,6,clothing,90)
    else:
        g.put('3003',-1,0,6,'dark bluish gray')
        for x in (-2,0):
            for h in (0,3): g.put('3003',x,-3,h,'red')
            g.put('3039',x,-3,6,'red')
    g.put('3032',-2,-3,9,clothing,90)
    top = 18
    for h in range(10,top,3):
        for z in (0,1):
            if not woman and not small and h==13 and z==1:
                swordmount=g.put('87087',-2,z,h,clothing,-90)
                for x in (-1,0,1): g.put('3005',x,z,h,clothing)
            elif woman and h==16 and z==0:
                for x in (-2,-1,0,1):
                    chest=g.put('87087',x,z,h,clothing)
                    if x in (-2,1): face_tile(m,chest,'3070b','red')
                    elif x==-1: face_tile(m,chest,'3069b',skin)
            else: g.put('3010',-2,z,h,clothing)
    # A broad shoulder course ties the arms into the torso.
    for z in (0,1): g.put('3666',-3,z,top+1,clothing)
    if woman:
        # Hanging red skirt slopes and gathered lap.
        for x in (-3,2):
            for h in (0,3,6): g.put('3004',x,1,h,'dark bluish gray',90)
            g.put('3069b',x,1,9,'light bluish gray',90)
        for x in (-3,2):
            g.put('3005',x,0,10,'red')
            g.put('3005',x,0,13,'red')
            for h in (16,17,18): g.put('3024',x,0,h,'red')
        g.put('3010',-2,-2,10,'red')
        wrists=[]
        for x in (-1,0): wrists.append(g.put('87087',x,-2,13,skin))
        centre=g.put('3794b',-1,-2,16,skin)
        restraint=m.attach('61252',to=centre.open[0],by=('hole',0),orient=ID,color='dark tan')
        m.attach('61482',to=restraint.clip[0],by=('bar',0),orient=spin((0,0,1),180),color='dark tan')
        # Long locks continue below the oversized head along her shoulders.
        for x in (-2,1):
            g.put('3005',x,2,10,'bright light yellow')
            g.put('3005',x,2,13,'bright light yellow')
            g.put('3005',x,2,16,'bright light yellow')
            g.put('3005',x,2,19,'bright light yellow')
    else:
        for x in (-3,2):
            # Long forearm on the viewing side; the other arm rests at the knee.
            long = x == (2 if small else -3)
            g.put('3005',x,0,12,clothing)
            for h in (16,17,18): g.put('3024',x,0,h,clothing)
            g.put('3004',x,-2,12,clothing,90)
            g.put('3005',x,-3,12,clothing)
            g.put('3666' if long else '3710',x,-5 if long else -3,15,clothing,90)
            for z in range(-5 if long else -3,1):
                if z <= -4:
                    g.put('3005',x,z,12,'black' if not small else skin)
                if z < 0: g.put('3070b',x,z,16,'black' if not small else (skin if z <= -4 else clothing))
        if not small:
            # Black cloak folds drape behind the stone seat.
            for x in (-2,0): g.put('3039',x,2,6,'black',180)
            # A silver rapier attached beside his hip.
            clip=m.attach('61252',to=swordmount.open[0],by=('hole',0),orient=spin((0,0,1),-90) @ spin(UP,180),color='black')
            m.attach('93550',to=clip.clip[0],by=('bar',0),orient=spin((0,0,1),180),slide=-5,color='flat silver')
        else:
            # Waistcoat front, a gold button, and the smaller man's bare hands.
            g.put('3010',-2,-1,10,'dark tan')
            front = g.put('11211',-1,-1,13,'dark brown')
            face_tile(m,front,'3070b','dark brown')
            m.attach('98138',to=front.open[1],by=('tube',0),orient=spin((1,0,0),90),color='pearl gold')
    # Neck and a rotating head; the slight inward turn shows both masks and expressions.
    neck = g.put('3022',-1,0,top+2,'black' if not woman and not small else skin)
    turnbase = g.put('3680',-1,0,top+3,'black' if not woman else 'red')
    rel = -40 if kind == 'swordsman' else (40 if small else 0)
    turntop = m.attach('3679',to=turnbase.hinge[0],by=('hinge',0),yaw=rel,color='black' if kind=='swordsman' else skin)
    hm, bottom = head(kind)
    m.attach(hm,to=turntop.stud[0],by=bottom,orient=spin(UP,rel))
    return m


def terrain():
    m = Assembly('rocky hillside and black display plinth')
    g = Grid(m)
    rng=random.Random(17)
    # A crossing bond of plates ties every section of the plinth together.
    for z in range(-12,12,4):
        for x in range(-20,20,8): g.put('3035',x,z,0,'black')
    for z in range(-11,10,2):
        for x in (-20,16): g.put('3020',x,z,1,'black')
        for x in (-16,-8,0,8): g.put('3034',x,z,1,'black')
    for z in (-12,11):
        for x in (-20,16): g.put('3710',x,z,1,'black')
        for x in (-16,-8,0,8): g.put('3460',x,z,1,'black')
    for z in range(-12,12,2):
        for x in range(-20,20,4): g.put('3001',x,z,2,'black')
    # Two receding strata form a low, irregular, mineral-coloured hillside.
    for h, xmin,xmax,zmin,zmax in [(5,-18,18,-10,10),(8,-16,18,-8,8)]:
        for z in range(zmin,zmax,2):
            for x in range(xmin,xmax,2):
                edge=x in (xmin,xmax-2) or z in (zmin,zmax-2)
                col=rng.choices(['dark bluish gray','light bluish gray','dark tan'],[5,5,1])[0]
                yaw=0 if z==zmin else (180 if z==zmax-2 else (90 if x==xmin else -90))
                g.put(('3045' if rng.random()<0.25 else '3039') if edge else '3003',x,z,h,col,yaw if edge else 0)
    # The level stone shelf carries the cast and table. Broad plates bridge the bond below.
    for z in range(-6,6,2):
        for x in range(-14,18,2):
            g.put('3022',x,z,11,rng.choice(['light bluish gray','light bluish gray','dark tan']))
    # Exposed ledges retain some studs; flat chips and sparse grass soften the cliff.
    for z in (-11,10):
        for x in range(-19,20,2):
            g.put('3070b' if x==19 else '3069b',x,z,5,'dark bluish gray')
    for x in (-19,18):
        for z in range(-9,8,2): g.put('3069b',x,z,5,'dark bluish gray',90)
    for x,z in [(-17,-9),(-15,8),(-9,8),(17,8)]:
        # Little tufts grow in the top studs of the low ledges.
        available=[(key,c) for key,c in g.tops.items() if key[0]==20*x and key[2]==20*z]
        if available:
            key,c=min(available,key=lambda t:t[0][1])
            m.attach('15279',to=c,by=('tube',0),color='olive green')
    # Fractured outcrops rise above the receding layers, with off-centre caps.
    for i,(x,z) in enumerate([(-14,4),(-6,4),(2,4),(16,-6)]):
        g.put('3031',x,z,12,'dark bluish gray')
        for dx,dz in [(0,0),(2,0),(0,2)]:
            g.put('3003',x+dx,z+dz,13,'dark bluish gray')
        g.put('3039',x,z,16,'light bluish gray')
        g.put('3045',x+2,z,16,'dark bluish gray',90)
        g.put('3045',x,z+2,16,'light bluish gray',180)
        if i==0:
            g.put('3003',x,z+1,19,'dark bluish gray')
            g.put('3039',x,z+1,22,'light bluish gray',90)
        elif i==2:
            g.put('3039',x+1,z+1,19,'light bluish gray',270)
        elif i==3:
            g.put('3004',x,z+1,19,'dark bluish gray')
            g.put('54200',x,z+1,22,'light bluish gray',90)
            g.put('54200',x+1,z+1,22,'dark bluish gray',270)
    # Scattered flat fragments and small angular chips leave the central acting space clear.
    for x,z in [(-13,-5),(-11,-5),(-8,-5),(-6,-5),(-2,-5),(1,-5),(4,-5),(7,-5),(10,-5),(13,-5),
                (-13,3),(-8,3),(6,3),(9,4)]:
        g.put('54200',x,z,12,rng.choice(['light bluish gray','dark bluish gray','dark tan']),rng.choice([0,90,180,270]))
    return m,g


def build():
    scene,g = terrain()
    ground=12
    # Table: two craggy piers and a thick uneven slab, with alternating surface stones.
    for x in (-4,2):
        for h in (ground,ground+3,ground+6):
            g.put('3003',x,-2,h,'dark bluish gray')
    for z in (-3,-1,1): g.put('3034',-4,z,ground+9,'dark bluish gray')
    g.put('3036',-4,-3,ground+10,'light bluish gray')
    # Tiled rough stone surface; two cup mounts keep the real goblets seated.
    for z in range(-3,3):
        for x in range(-4,4):
            if (x,z) in [(-3,-2),(2,-2)]:
                mount=g.put('6141',x,z,ground+11,'light bluish gray')
                scene.attach('2343',to=mount.stud[0],by=('tube',0),color='chrome silver')
            else: g.put('3070b',x,z,ground+11,'light bluish gray' if (x+2*z)%7 else 'dark bluish gray')
    # Seated men oppose one another; the prisoner is uphill, behind the smaller man.
    scene.add(seated_figure('swordsman'),pose=move(-180,-8*ground,0) @ spin(UP,90))
    scene.add(seated_figure('balding man'),pose=move(160,-8*ground,0) @ spin(UP,-90))
    scene.add(seated_figure('woman'),pose=move(300,-8*ground,60))
    return scene

if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=15, el=25, width=1800, height=1200)
    view(model, output / 'back.png', az=210, el=25, width=1800, height=1200)
