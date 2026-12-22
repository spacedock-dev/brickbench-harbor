"""The Hungry House — a haunted timber house on a debris-strewn lawn."""
import math
import random
from brickagent import Assembly, ID, UP, at, move, spin, check, view, parts

Z = (0, 0, 1)
FRONT = spin((1, 0, 0), 90)
VERTICAL_BOARD = FRONT @ spin(UP, 90)
BRICKS = {1:'3005', 2:'3004', 3:'3622', 4:'3010', 6:'3009', 8:'3008'}
PLATES = {1:'3024', 2:'3023', 3:'3623', 4:'3710', 6:'3666', 8:'3460'}
TILES = {1:'3070b', 2:'3069b', 3:'63864', 4:'2431', 6:'6636', 8:'4162'}

def roof_panel(label, seed, reverse_depth=False):
    """A bonded, three-layer roof panel with a hinge at its lower edge."""
    rng = random.Random(seed)
    depth_sign = -1 if reverse_depth else 1
    roof = Assembly(label)
    hinge = None
    # Sixteen studs across the pitch, eighteen along the ridge.
    for z in range(-5, 13):
        x = -15.5
        lengths = [6,6,2,2] if z == 0 else [6,6,4]
        for n in lengths:
            if z == 0 and x == -1.5:
                hinge = roof.add('4276a', pose=move(0,0,z*20*depth_sign), color='black')
            else:
                roof.add(PLATES[n], pose=move((x+(n-1)/2)*20,0,z*20*depth_sign), color='black')
            x += n
    # Overlapping course binds all the first-layer strips, including the hinge.
    for z in range(-5,13,2):
        for x in range(0,16,4):
            roof.add('3020', pose=move((-15.5+x+1.5)*20,-8,(z+.5)*20*depth_sign), color='dark bluish gray')
    # A third offset course crosses both the strip ends and the paired row seams.
    for z,d in [(-5,1)]+[(z,2) for z in range(-4,12,2)]+[(12,1)]:
        for x,w in [(-15.5,2),(-13.5,4),(-9.5,4),(-5.5,4),(-1.5,2)]:
            stem=PLATES[w] if d==1 else ('3020' if w==4 else '3022')
            roof.add(stem,pose=move((x+(w-1)/2)*20,-16,(z+(d-1)/2)*20*depth_sign),color='black')
    # Individually staggered shingles; some old shingles expose the studs below.
    for z in range(-5,13,2):
        for x in range(0,16,2):
            shade = rng.choices(['black','dark bluish gray','light bluish gray','dark green'],[46,43,5,6])[0]
            if rng.random() < .13:
                for dz in (0,1):
                    roof.add('3069b',pose=move((-15.5+x+.5)*20,-24,(z+dz)*20*depth_sign),color=shade)
            else:
                roof.add('3068b',pose=move((-15.5+x+.5)*20,-24,(z+.5)*20*depth_sign),color=shade)
    return roof, hinge.hinge[0]


def build():
    rng = random.Random(23)
    m = Assembly('The Hungry House')
    # All horizontal construction uses the same integer stud lattice.
    def rect(x,z,w,d,bottom,kind='plate',c='dark brown'):
        h = 3 if kind=='brick' else 1
        if d == 1:
            stem = (BRICKS if kind=='brick' else TILES if kind=='tile' else PLATES)[w]
            return m.add(stem,pose=move((x+(w-1)/2)*20,-8-8*(bottom+h),z*20),color=c)
        stem = {('plate',2,2):'3022',('plate',4,2):'3020',('plate',8,2):'3034',('plate',4,4):'3031',('tile',2,2):'3068b',('brick',2,2):'3003',('brick',4,2):'3001'}[(kind,w,d)]
        return m.add(stem,pose=move((x+(w-1)/2)*20,-8-8*(bottom+h),(z+(d-1)/2)*20),color=c)
    def line(x,z,n,bottom,kind='brick',c=None,side=False,decorate=True):
        out=[]
        while n:
            w=next(w for w in (4,3,2,1) if w<=n)
            shade=c or rng.choices(['dark brown','reddish brown','dark tan'],[5,5,1])[0]
            if side:
                stem={4:'30414',3:'3622',2:'11211',1:'87087'}[w]
                b=m.add(stem,pose=move((x+(w-1)/2)*20,-8-8*(bottom+3),z*20),color=shade)
                if w != 3 and decorate:
                    tile=m.attach(TILES[w],to=b.open[0],by=('hole',0),orient=FRONT,color=rng.choices(['dark brown','reddish brown','dark tan'],[5,5,1])[0])
            else:
                b=rect(x,z,w,1,bottom,kind,shade)
            out.append(b);x+=w;n-=w
        return out
    # Thirty base plates plus a staggered, bonded lawn skin.
    for x in range(-20,20,8):
        for z in range(-24,24,8):
            m.add('41539',pose=move((x+3.5)*20,0,(z+3.5)*20),color='black')
    # Offset lawn courses bond every base seam in both directions.
    for z,d in [(-24,1)]+[(z,2) for z in range(-23,23,2)]+[(23,1)]:
        for x,w in [(-20,2)]+[(x,4) for x in range(-18,18,4)]+[(18,2)]:
            rect(x,z,w,d,-1,c=rng.choices(['olive green','dark green','dark tan'],[8,3,1])[0])
    # Foundation: two courses and a wooden floor. Open porch has a deep black throat.
    for h in (0,3):
        for z in (-4,11): line(-10,z,20,h,c='dark bluish gray')
        for x in (-10,9):
            for z in range(-3,11): rect(x,z,1,1,h,'brick','dark bluish gray')
    for z in range(-4,12,2):
        for x in range(-10,10,4): rect(x,z,4,2,6,c='dark brown')
    for z in range(-3,11,2):
        for x in range(-8,8,4): rect(x,z,4,2,7,c='dark brown')
        for x in (-10,8): rect(x,z,2,2,7,c='dark brown')
    for z in (-4,11): line(-10,z,20,7,kind='plate',c='dark brown')
    # Main wall perimeter; horizontal weathered planks on the front and rear.
    for h in range(8,38,3):
        for z in (11,): line(-10,z,20,h,side=False)
        for x in (-10,9):
            facing=spin(UP,90 if x==9 else -90)
            for z in range(-3,11):
                if z in (-2,2,6,10):
                    b=m.add('87087',pose=move(x*20,-8-8*(h+3),z*20) @ facing,color='dark brown')
                    m.attach('2431',to=b.open[0],by=('hole',1 if x==9 else 2),orient=facing @ FRONT,color=rng.choices(['dark brown','reddish brown','dark tan'],[5,5,1])[0])
                else: rect(x,z,1,1,h,'brick',rng.choice(['dark brown','reddish brown','dark brown']))
        if h < 26:
            line(-10,-4,4,h,side=True)
            line(6,-4,4,h,side=True)
        elif h == 26:
            line(-10,-4,20,h,side=True)
        else:
            # Leave two four-stud openings for the three-brick-high eye windows.
            line(-10,-4,2,h)
            line(-4,-4,8,h)
            line(8,-4,2,h)
    # The mouth's interior is deliberately shadow-black, slightly recessed.
    for h in range(8,26,3): line(-6,-1,12,h,c='black')
    # Full-height hidden supports under the eye backing and pupils.
    for x in (-8,4):
        for h in range(8,29,3):
            line(x,-2,4,h,c='dark brown')
            rect(x+1,-3,1,1,h,'brick','black')
    # Window glass is hinged into real window frames. A black bar behind each pane is the pupil.
    for x in (-8,4):
        f=m.add('3853',pose=move((x+1.5)*20,-8-38*8,-4*20),color='dark tan')
        m.attach('3855b',to=f.hinge[6],by=('hinge',0),orient=ID,color='trans yellow')
        for h in (29,32,35):
            rect(x+1,-3,1,1,h,'brick','black')
            line(x,-2,4,h,c='bright light orange')
    # Substantial porch deck and three broad steps.
    for z in range(-9,-4):
        for x in range(-8,8,4):
            rect(x,z,4,1,0,'brick','dark bluish gray')
            
            if z==-9 and x in (-4,0):
                b=m.add('30414',pose=move((x+1.5)*20,-8-6*8,z*20),color='dark brown')
                m.attach('3068b',to=b.open[2 if x==-4 else 0],by=('hole',0),orient=FRONT,color='red')
            else: rect(x,z,4,1,3,'brick','dark brown')
            rect(x,z,4,1,6,'plate',rng.choice(['dark brown','reddish brown','dark tan']))
    for z,h in [(-13,1),(-12,1),(-11,3),(-10,3)]:
        for x in range(-6,6,4):
            if x==-2 and z in (-10,-12): continue
            if z==-11 and x==-2:
                b=m.add('30414',pose=move(-10,-8-3*8,z*20),color='dark bluish gray')
                for i in (0,2): m.attach('3068b',to=b.open[i],by=('hole',0),orient=FRONT,color='red')
            else:
                for bh in range(h): rect(x,z,4,1,bh,c='dark bluish gray')
            rect(x,z,4,1,h,'plate' if x==-2 else 'tile','dark tan')
    # Paired porch uprights are the sides of the mouth.
    for x in (-8,7):
        for h in range(7,25,3): rect(x,-8,1,1,h,'brick',rng.choice(['dark tan','tan','reddish brown']))
    # Two offset porch canopy layers bond the upright columns.
    for z in (-8,-7): line(-8,z,16,25,kind='plate',c='dark brown')
    for x,w in [(-8,2),(-6,4),(-2,4),(2,4),(6,2)]: rect(x,-8,w,2,26,c='dark brown')
    lip=[]
    for x in (-8,-4,0,4):
        b=m.add('30414',pose=move((x+1.5)*20,-8-30*8,-8*20),color='reddish brown')
        lip.append(b)
    # Broken white porch boards hang from the upper jaw at different lengths and angles.
    teeth=[(-6,4,-8),(-4,3,8),(-2,4,-5),(1,3,-10),(3,4,6),(5,3,-6)]
    for x,n,angle in teeth:
        b=lip[(x+8)//4]
        stud=b.open[(x+8)%4]
        m.attach(TILES[n],to=stud,by=('hole',n-1),orient=spin(Z,angle) @ VERTICAL_BOARD,color='white')
    # Lower broken railing boards; middle four studs remain clear for the tongue.
    for x,n,angle in [(-6,3,-12),(-4,2,9),(4,3,13),(6,2,-8)]:
        b=m.add('87087',pose=move(x*20,-8-10*8,-9*20),color='dark brown')
        m.attach(TILES[n],to=b.open[0],by=('hole',0),orient=spin(Z,angle) @ VERTICAL_BOARD,color='white')
    # Carpet tongue: a red runner with a dark red central crease over each tread.
    tongue_tip=[]
    for z in range(-21,-3):
        if z in (-10,-12): continue
        for x in range(-2,2):
            # Invisible plate risers seat the runner against the steps and deck.
            base=7 if z>=-9 else 4 if z>=-11 else 2 if z>=-13 else 0
            if z==-4: base=7
            p=rect(x,z,1,1,base if z!=-4 else 8,'plate' if z in (-21,-14) else 'tile','dark red' if x==0 else 'red')
            if z==-21 and x in (-2,0): tongue_tip.append(p)
            if z==-14: m.attach('54200',to=p.stud[0],by=('hole',0),orient=spin(UP,180),color='red')
    # Tip of the tongue curls gently; the smooth curved bricks are supported by the lawn.
    for p in tongue_tip:
        m.attach('15068',to=p.stud[0],by=('hole',0),orient=ID,color='red')
    # Flat cornice binds the house perimeter and forms roof seats.
    for z in (-4,11): line(-10,z,20,38,kind='plate',c='dark brown')
    for x in (-10,9):
        for z in range(-3,11): rect(x,z,1,1,38,c='dark brown')
    # Interior posts carry the long ridge from the bonded floor.
    for h in range(8,38,3):
        for z in range(0,11): rect(-1,z,2,1,h,'brick','dark brown')
    for z in range(0,11): rect(-1,z,2,1,38,c='dark brown')
    # Gables retain irregular horizontal timber siding. The spine carries the ridge.
    brow_mounts=[]
    for h in range(39,75,3):
        rise=8*(h+3)-332
        k=max(0,math.floor((210-rise/math.tan(math.radians(56))-12)/20))
        if k:
            for z in (-4,11):
                row=line(-k,z,2*k,h,side=(z==-4),decorate=(h!=39))
                if z==-4 and h==39: brow_mounts=row
        if h<=69:
            for z in range(-3,11): rect(-1,z,2,1,h,'brick','dark brown')
            if not k:
                for z in (-4,11): rect(-1,z,2,1,h,'brick','dark brown')
    # Use the gable itself for brow anchors, with spacers ahead of the siding.
    for x,angle in [(-6,14),(5,-14)]:
        candidates=[c for b in brow_mounts for c in b.open]
        target=min(candidates,key=lambda c: abs(c.at[0]-x*20))
        spacer=m.attach('3024',to=target,by=('hole',0),orient=FRONT,color='dark brown')
        m.attach('6636',to=spacer.stud[0],by=('hole',2),orient=spin(Z,angle) @ FRONT,color='dark brown')
    # Eave corbels connect to the cornice, leaving clearance beneath the hinge arms.
    rect(-13,0,4,1,39,c='dark brown')
    rect(9,0,4,1,39,c='dark brown')
    rect(-13,0,2,1,40,c='dark brown')
    rect(11,0,2,1,40,c='dark brown')
    left=m.add('4275a',pose=move(-250,-8-42*8,0),color='black')
    right=m.add('4275a',pose=move(230,-8-42*8,0) @ spin(UP,180),color='black')
    panel,end=roof_panel('Left shingled roof',11,reverse_depth=True)
    m.attach(panel,to=left.hinge[0],by=end,orient=spin(Z,-56) @ spin(UP,180))
    panel,end=roof_panel('Right shingled roof',31)
    m.attach(panel,to=right.hinge[0],by=end,orient=spin(Z,56))
    # Jumpers move the centerline half a stud for a slim ridge beneath the two roof edges.
    for z in range(-4,12):
        j=m.add('3794b',pose=move(-10,-8-73*8,z*20),color='dark brown')
        for h in (73,74): m.add('3024',pose=move(-10,-8-8*(h+1),z*20),color='black')
    for z in range(-4,12,4):
        m.add('3010',pose=move(-10,-8-78*8,(z+1.5)*20) @ spin(UP,90),color='black')
        m.add('2431',pose=move(-10,-8-79*8,(z+1.5)*20) @ spin(UP,90),color='dark bluish gray')
    # Scattered snapped timbers are attached to small lawn studs but turned at casual angles.
    debris=[(-15,-16,4,23),(-11,-20,3,-19),(9,-19,6,32),(14,-13,4,-32),(-16,-5,6,71),(15,-3,3,12),(-14,9,4,-16),(14,15,6,33),(-5,18,4,19),(6,19,3,-24),(-16,18,3,66),(16,4,4,68)]
    for x,z,n,angle in debris:
        pad=rect(x,z,1,1,0,c='olive green')
        m.attach(TILES[n],to=pad.stud[0],by=('hole',n//2),orient=spin(UP,angle),color=rng.choice(['reddish brown','dark brown','dark tan']))
    # Smaller splinters, fallen white railing fragments, and overgrown tufts.
    for x,z in [(-13,-12),(11,-15),(-8,-18),(7,-16),(-17,3),(16,10),(-12,15),(2,21)]:
        pad=rect(x,z,1,1,0,c='olive green')
        m.attach('3069b',to=pad.stud[0],by=('hole',0),yaw=rng.choice([15,35,75,120]),color='tan' if x%2 else 'white')
    for x,z in [(-18,-20),(-14,-22),(13,-21),(18,-15),(-17,-9),(17,-7),(-15,0),(14,7),(-17,12),(17,18),(-8,21),(9,22),(-12,-16),(11,-11)]:
        pad=rect(x,z,1,1,0,c='dark green')
        m.attach('15279',to=pad.stud[0],by=('tube',0),yaw=rng.randrange(360),color=rng.choice(['dark green','olive green']))
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=25,el=18,width=1600,height=1200)
