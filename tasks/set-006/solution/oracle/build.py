"""The Emerald Skull Keep — an articulated fantasy fortress display/play set."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, check, view, parts
from functools import lru_cache
from pathlib import Path

SAGE='sand green'
DEEP='dark green'
MOSS='olive green'
ROCK='dark bluish gray'

@lru_cache(None)
def cs(stem):
    return connectors(stem)

def key(p): return tuple(round(v,6) for v in p)

class Builder:
    """Place footprints by their actual underside connectors, retaining exact joins."""
    def __init__(self, model): self.m=model; self.studs={}
    def register(self, occ):
        for c in occ.connectors():
            if c.type in ('stud','open') and key(c.axis)==(0.,1.,0.):
                self.studs[key(c.at)]=c
        return occ
    def put(self, stem, x, z, level, color, rot=0):
        orient=spin(UP,rot) if rot else ID
        holes=[c for c in cs(stem) if c.type in ('hole','tube') and key(c.axis)==(0.,1.,0.)]
        bottom=max(c.at[1] for c in holes)
        grid=[c for c in holes if abs(c.at[1]-bottom)<1e-5]
        pts=[orient(c.at) for c in grid]
        delta=(20*x+10-min(p[0] for p in pts),-8*level-bottom,20*z+10-min(p[2] for p in pts))
        pose=move(*delta)@orient
        mounts=[(c,self.studs.get(key(pose(c.at)))) for c in grid]
        mounted=next(((c,t) for c,t in mounts if t is not None),None)
        if mounted:
            c,t=mounted
            occ=self.m.attach(stem,to=t,by=(c.type,c.index),orient=orient,color=color)
        else: occ=self.m.add(stem,pose=pose,color=color)
        return self.register(occ)
    def rect(self,x,z,w,d,level,color,kind='brick'):
        # Use economical standard rectangular parts; seams are staggered by callers.
        table={'brick':{(4,2):'3001',(3,2):'3002',(2,2):'3003',(1,2):'3004',(4,1):'3010',(3,1):'3622',(2,1):'3004',(1,1):'3005'},
               'plate':{(8,4):'3035',(8,2):'3034',(6,2):'3795',(4,2):'3020',(3,2):'3021',(2,2):'3022',(1,2):'3023',(8,1):'3460',(6,1):'3666',(4,1):'3710',(3,1):'3623',(2,1):'3023',(1,1):'3024'},
               'tile':{(4,2):'87079',(2,2):'3068b',(1,2):'3069b',(4,1):'2431',(2,1):'3069b',(1,1):'3070b'}}[kind]
        zz=z
        while zz<z+d:
            dd=2 if z+d-zz>=2 else 1
            xx=x
            while xx<x+w:
                width=next(n for n in (8,6,4,3,2,1) if n<=x+w-xx and (n,dd) in table)
                stem=table[width,dd]
                # 1x2 is intrinsically lengthwise in X.
                tone=color
                if color==ROCK and kind=='brick':
                    n=(xx*13+zz*7+level*3)%29
                    tone='light bluish gray' if n==0 else ('dark tan' if n==1 else color)
                self.put(stem,xx,zz,level,tone,90 if width==1 and dd==2 else 0)
                xx+=width
            zz+=dd


def warrior():
    f=Assembly('Blond champion with raised power sword')
    hips=f.add('3815b',color='reddish brown')
    legs=[]
    for p,i in [('3816c',0),('3817c',1)]:
        legs.append(f.attach(p,to=hips.hinge[i],by=('hinge',0),color='reddish brown'))
    torso=f.attach('973pmb',to=hips.fixed[1],by=('fixed',0),color='light nougat')
    hands=[]
    for p,i,angle in [('3818',0,10),('3819',1,225)]:
        arm=f.attach(p,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='light nougat')
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),yaw=135 if i==0 else 0,color='light nougat'))
    head=f.attach('3626bpc6a',to=torso.pin[0],by=('socket',0),color='light nougat')
    f.attach('3901',to=head.open[0],by=('tube',0),color='bright light yellow')
    f.attach('59',to=hands[0].clip[0],by=('bar',0),flip=True,color='flat silver')
    return f,legs[0].hole[2]


def sorcerer():
    f=Assembly('Azure skeleton sorcerer and ram staff')
    torso=f.add('60115',color='blue')
    legs=[]
    for i in range(2):
        legs.append(f.attach('6266',to=torso.bar[2+i],by=('clip',0),orient=ID,color='blue'))
    arms=[]
    for i in range(2):
        arms.append(f.attach('93061',to=torso.bar[i],by=('clip',0),yaw=210 if i==0 else -10,color='blue'))
    head=f.attach('3626bpa8',to=torso.open[0],by=('hole',0),orient=ID,color='yellow')
    f.attach('30381',to=head.open[0],by=('tube',0),color='purple')
    staff=f.attach('63965a',to=arms[0].clip[1],by=('bar',0),flip=False,slide=44,color='dark tan')
    # A tiny ram head with paired hooked horns and an ivory muzzle.
    core=f.attach('4733',to=staff.bar[0],by=('clip',0),slide=44,color='tan')
    for i,rotation in [(1,0),(4,180)]:
        f.attach('64847',to=core.clip[i],by=('bar',0),orient=core.pose@spin(UP,rotation)@spin((1,0,0),180),color='tan')
    face=f.attach('3022',to=core.open[2],by=('tube',0),color='tan')
    for eye in (1,3): f.attach('98138',to=face.stud[eye],by=('tube',0),color='black')
    f.attach('3069b',to=face.stud[0],by=('hole',0),color='tan')
    return f,legs[0].tube[0]


def build():
    m=Assembly('THE EMERALD SKULL KEEP')
    b=Builder(m)
    # Continuous black plinth, interlocked by a second layer; the chasm is a true gap in the rock.
    for x in range(-24,24,8):
        for z in range(-16,24,8): b.put('41539',x,z,0,'black')
    for z in range(-14,22,4):
        b.put('3031',-24,z,1,'black')
        for x in range(-20,20,8): b.put('3035',x,z,1,'black')
        b.put('3031',20,z,1,'black')
    for z in (-16,22): b.rect(-24,z,48,2,1,'black','plate')
    for x in range(-24,24,2):
        b.rect(x,-16,2,1,2,'black','tile')
        if not -12<=x<16: b.rect(x,23,2,1,2,'black','tile')
    # Bed of the deep fissure, with luminous water and loose rocky outcrops.
    for x in range(-22,22,2):
        for z in range(8,14,2):
            if (x,z) in [(-20,8),(-18,12),(18,10),(20,12)]: continue
            b.put('3068b',x,z,2,'dark blue' if (x+z)%4 else 'trans dark blue')
    for x,z in [(-20,8),(-18,12),(18,10),(20,12)]:
        b.put('3003',x,z,2,ROCK)
        b.put('3039',x,z,5,'light bluish gray' if x<0 else ROCK,180)
    # Fortress bedrock: three staggered structural courses.
    for r in range(3):
        b.rect(-22,-12,44,18,2+3*r,ROCK)
    b.rect(-22,-12,44,18,11,ROCK,'plate')
    # Broken cliff slopes lean into the chasm. Tall ridges create an irregular rock profile.
    for x in range(-22,22,2):
        b.put('3678b',x,6,2,ROCK,180)
        b.put('3039',x,6,8,'light bluish gray' if x%6==0 else ROCK,180)
    for x in (-24,22):
        for z in range(-12,6,2):
            b.put('3684a',x,z,2,ROCK,90 if x<0 else 270)
    # The outer bank is smaller and uneven, giving the approach its own silhouette.
    for r in range(3): b.rect(-12,16,28,6,2+3*r,ROCK)
    b.rect(-12,16,28,6,11,'dark tan','plate')
    for x in range(-12,16,2):
        b.put('3678b',x,14,2,ROCK)
        b.put('3039',x,14,8,ROCK)
    for x in range(-12,16,2):
        b.put('3678b',x,22,2,ROCK,180)
        b.put('3039',x,22,8,'light bluish gray' if x%6==0 else ROCK,180)
    for x,z in [(-20,17)]:
        b.put('3003',x,z,2,ROCK)
        b.put('3039',x,z,5,'light bluish gray',180)
    # Paving at the entry level, with support for the articulated jaw.
    b.rect(-4,1,8,4,12,DEEP)
    b.rect(-4,1,8,4,15,'dark tan','tile')
    for x in (-3,1):
        base=b.put('3937',x,5,12,DEEP)
        top=m.attach('3938',to=base.hinge[0],by=('hinge',0),orient=ID,color=SAGE)
        b.register(top)
    b.put('3036',-4,5,15,SAGE)
    b.put('3035',-4,11,15,SAGE)
    # The jaw's reinforced rim stitches the two spans; a tongue-like tiled walkway lies inside.
    for xx in (-4,3):
        b.put('3024',xx,5,16,SAGE)
        b.put('3460',xx,6,16,SAGE,90)
    b.rect(-3,6,6,4,16,'dark tan','tile')
    b.rect(-3,11,6,3,16,'dark tan','tile')
    b.rect(-3,10,1,1,16,'dark tan','tile')
    b.rect(1,10,2,1,16,'dark tan','tile')
    b.rect(-4,14,8,1,16,SAGE,'plate')
    for x in (-4,3):
        for z in (7,10,13): b.put('4589',x,z,17,'tan')
    for x in (-3,-1,1): b.put('4589',x,14,17,'tan')
    # Shallow exterior steps meet the end of the lowered jaw.
    b.put('3008',-4,15,11,ROCK)
    b.put('3460',-4,15,14,'dark tan')
    b.put('2431',-4,15,15,'dark tan')
    b.put('2431',0,15,15,'dark tan')
    for zz in (16,17):
        b.put('3008',-4,zz,12,ROCK)
        b.rect(-4,zz,8,1,15,'dark tan','tile')
    # Upper jaw and skull: the openings are sculpted into a two-stud-thick green shell.
    for r in range(13):
        lev=12+3*r+(1 if r>=5 else 0)
        if r<5: spans=[(-10,6),(4,6)]
        elif r==5: spans=[(-11,7),(4,7)]
        elif r in (6,7,8): spans=[(-11,3),(8,3)]+([] if r==6 else [(-2,4)])
        elif r==9: spans=[(-11,22)]
        elif r==10: spans=[(-10,20)]
        elif r==11: spans=[(-9,18)]
        else: spans=[(-7,14)]
        for start,w in spans:
            if r==3:
                b.rect(start,4,w,1,lev,SAGE)
                for xx in range(start,start+w):
                    b.put('3665a' if xx in range(-10,-6) or xx in range(6,10) else '3005',xx,5,lev,SAGE,180)
            elif r>=9:
                b.rect(start,4,w,1,lev,SAGE)
                for xx in range(start,start+w,2):
                    holder=b.put('11211',xx,5,lev,SAGE,180)
                    if r==9:
                        brow=m.attach('3039',to=holder.open[0],by=('hole',1),color=SAGE)
                        m.attach('3069b',to=brow.stud[0],by=('hole',0),color=SAGE)
                    elif r in (10,12):
                        m.attach('15068',to=holder.open[0],by=('hole',2),color=SAGE)
                    else:
                        m.attach('3069b',to=holder.open[0],by=('hole',0),color=SAGE)
            else: b.rect(start,4,w,2,lev,SAGE)
    b.rect(-11,4,22,2,27,SAGE,'plate')
    b.rect(-4,4,8,1,28,SAGE)
    for x in (-4,-2,0,2): b.put('3005',x,5,28,SAGE)
    b.rect(-2,4,4,1,31,SAGE)
    # Black socket floors are recessed by two studs, so the skull reads in shadow from any view.
    for x in (-8,2):
        for r in range(6): b.rect(x if x<0 else x+2,2,4,2,12+3*r,DEEP)
        b.rect(x,2,6,2,30,DEEP,'plate')
        for r in range(6,9): b.rect(x,2,6,1,13+3*r,'black')
        b.rect(x,2,6,2,40,SAGE,'plate')
    # Temple slopes and projecting cheekbones.
    for x in (-10,6):
        b.rect(x,6,4,1,24,SAGE)
        b.rect(x,6,4,1,27,SAGE,'plate')
    # Broad brow/forehead with a gently receding top profile.
    for x in range(-6,6,2): b.put('3039',x,4,52,SAGE,180)
    # Nose is a deep, dark triangular cleft framed by two bone-green slopes.
    for x in (-2,0):
        mount=b.put('11211',x,5,31,SAGE,180)
        if x==-2: m.attach('3039',to=mount.open[0],by=('hole',2),color='black')
    # Four ivory incisors hang from inverted brackets on the upper lip.
    for x in (-3,-1,1,3):
        mount=b.put('87087',x,5,28,SAGE,180)
        bracket=m.attach('36840',to=mount.open[0],by=('hole',0),color=SAGE)
        # The bracket's side stud points down after the right-angle mounting.
        m.attach('4589',to=bracket.open[0],by=('tube',0),color='tan')
    # West watchtower: reinforced corners, recessed arrow slit and a crenellated crown.
    for r in range(16):
        level=12+3*r
        c=DEEP if r in (0,7,14) else (MOSS if r%5==0 else SAGE)
        for z in (-6,4):
            for x in range(-22,-14,2):
                # A narrow black arrow loop interrupts the outer masonry.
                p='3004' if r in (0,7,14) else '98283'
                b.put(p,x,z,level,c)
        for x in (-24,-14):
            for z in range(-4,4,2): b.put('98283',x,z,level,c,90)
        for x,z in [(-24,-6),(-14,-6),(-24,4),(-14,4)]: b.put('3003',x,z,level,c)
    # Buttresses and slits sit proud of the tower face.
    for x in (-22,-16):
        for r in range(12): b.put('3004',x,5,12+3*r,DEEP if r%4==0 else MOSS)
        b.put('3039',x,5,48,MOSS,180)
    b.rect(-20,5,2,1,24,'black')
    b.rect(-20,5,2,1,27,'black')
    b.rect(-20,5,2,1,30,'black')
    b.put('4490',-20,5,33,DEEP)
    # Tower crown is an inset paved platform with overhanging lips.
    b.rect(-24,-6,12,12,60,DEEP,'plate')
    b.rect(-23,-5,10,10,61,SAGE,'plate')
    for x in range(-24,-12,3):
        for z in (-6,4):
            b.rect(x,z,2,2,62,SAGE)
            b.rect(x,z,2,2,65,DEEP,'tile')
    for z in (-3,0):
        for x in (-24,-14):
            b.rect(x,z,2,2,62,SAGE)
            b.rect(x,z,2,2,65,DEEP,'tile')
    # Cutaway east tower, its two open sides displaying both stories.
    for r in range(16):
        level=12+3*r+(1 if r>=7 else 0)
        c=DEEP if r in (0,7,14) else SAGE
        for x in range(12,22,2): b.put('98283',x,-8,level,c)
        for z in range(-7,5,2): b.put('3003',12,z,level,c)
        # A narrow outer column frames the open section.
        b.rect(21,3,1,2,level,MOSS)
    b.put('3023',21,3,33,MOSS,90)
    for zz in (-7,-5,-3,-1):
        for r in range(7): b.put('3004',21,zz,12+3*r,DEEP,90)
    # Dungeon: contrasting flagstones, barred inner cell and a gold hoard.
    b.rect(14,-6,7,9,12,'light bluish gray','plate')
    for x in (15,17,19):
        foot=b.put('3062b',x,-5,13,DEEP)
        rod=m.attach('63965a',to=foot.clip[0],by=('bar',1),orient=ID,slide=8,color='black')
    for x in (16,18):
        b.put('4032a',x,-3,13,'pearl gold')
        b.put('6141',x,-3,14,'pearl gold')
    b.put('3626bpa8',19,0,13,'white')
    for xx,zz in [(20,1),(20,3),(20,4)]:
        for r in range(6): b.put('3062b',xx,zz,13+3*r,DEEP)
        b.put('6141',xx,zz,31,DEEP)
        b.put('6141',xx,zz,32,DEEP)
    # Floor ring leaves a genuine 4x4 dungeon opening beneath the throne room.
    b.rect(13,-8,9,8,33,'dark tan','plate')
    b.rect(13,0,3,4,33,'dark tan','plate')
    b.rect(20,0,1,4,33,'dark tan','plate')
    b.put('3023',13,4,33,'dark tan')
    b.put('3666',15,4,33,'dark tan')
    # The dungeon trapdoor is shown standing open on its hinge.
    hatchbase=b.put('3937',17,-1,34,'black')
    hatch=m.attach('3938',to=hatchbase.hinge[0],by=('hinge',0),yaw=-90,color='reddish brown')
    panel=m.attach('3020',to=hatch.open[0],by=('hole',2),color='reddish brown')
    m.attach('2412b',to=panel.stud[0],by=('hole',0),color='black')
    # Throne, centered on a raised dais behind the dungeon hatch.
    b.rect(15,-7,4,4,34,DEEP,'plate')
    b.rect(15,-7,4,4,35,'pearl gold','plate')
    b.rect(16,-6,2,2,36,'purple','plate')
    b.rect(15,-7,4,1,36,'pearl gold')
    b.rect(15,-7,4,1,39,'pearl gold')
    b.rect(15,-7,4,1,42,'pearl gold')
    for x in (15,18):
        b.put('3062b',x,-5,36,'pearl gold')
        b.put('6141',x,-5,39,'pearl gold')
        b.put('4589',x,-7,45,'pearl gold')
    crest=b.put('87087',16,-7,45,'pearl gold',180)
    m.attach('98138',to=crest.open[0],by=('tube',0),color='trans red')
    # Parapets only follow the surviving walls, keeping the tower's interior visible.
    b.rect(12,-8,10,2,61,DEEP,'plate')
    b.rect(12,-6,2,10,61,DEEP,'plate')
    for x in (12,15,18,20):
        b.rect(x,-8,2,2,62,SAGE)
        b.rect(x,-8,2,2,65,DEEP,'tile')
    for z in (-4,0,3):
        b.rect(12,z,2,2,62,SAGE)
        b.rect(12,z,2,2,65,DEEP,'tile')
    # A connecting curtain wall and accessible courtyard behind the skull.
    for r in range(10):
        b.rect(-10,-9,22,1,12+3*r,DEEP if r%4==0 else SAGE)
    b.rect(-10,-9,22,1,42,DEEP,'plate')
    for x in range(-10,12,3): b.rect(x,-9,2,1,43,SAGE)
    # Scenic sparse moss and tiled approach, never obscuring the figures.
    b.rect(-4,18,10,2,12,'dark tan','tile')
    for x,z in [(-10,19),(12,20),(-19,0),(19,-10)]:
        b.put('3022',x,z,12,MOSS)
        b.put('32607' if z in (19,20) else '6141',x,z,13,'dark green')
    for xx in (-12,11):
        b.put('3023',xx,6,11,ROCK,90)
        base=b.put('3062b',xx,7,12,'pearl gold')
        pole=m.attach('30374',to=base.clip[0],by=('bar',0),orient=ID,slide=40,color='reddish brown')
        bowl=m.attach('3941',to=pole.bar[0],by=('cross',0),orient=ID,slide=40,color='pearl gold')
        ember=m.attach('85861',to=bowl.stud[3],by=('tube',0),color='pearl gold')
        m.attach('6126a',to=ember.open[0],by=('post',0),orient=spin((1,0,0),90),color='trans orange')
    standard=b.put('3062b',-19,-2,62,'pearl gold')
    pole=m.attach('30374',to=standard.clip[0],by=('bar',0),orient=ID,slide=40,color='pearl gold')
    m.attach('4495a',to=pole.bar[0],by=('clip',0),orient=spin(UP,90),slide=25,color='purple')
    for xx,zz,lev,rot in [(-20,6,11,180),(18,6,11,180)]:
        b.put('32607',xx,zz,lev,DEEP,rot)
    # The minifigures are attached to the bridge and the exterior bank, respectively.
    hero,foot=warrior()
    m.attach(hero,to=b.studs[key((-10,-128,210))],by=foot,orient=spin(UP,180))
    villain,foot=sorcerer()
    m.attach(villain,to=b.studs[key((190,-96,390))],by=foot,orient=spin(UP,90))
    return m

if __name__=='__main__':
    output_dir=Path(__file__).resolve().parent
    model=build()
    assert 400 <= len(parts(model)) <= 4000
    check(model)
    model.write(output_dir/'model.mpd')
    view(model,output_dir/'preview.png',az=155,el=24,width=1600,height=1200)
    view(model,output_dir/'cutaway.png',az=175,el=32,width=1600,height=1200)
