"""A calm cup of coffee — an open-front, brick-built display vignette.
Native LDraw coordinates: -Y is up; the open front faces -Z.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


class Builder:
    """Place grid work through exact stud connections, retaining exposed mounts."""
    def __init__(self, model):
        self.model = model
        self.studs = {}
        self.floor_used = set()

    @staticmethod
    def key(p):
        return tuple(round(float(v), 6) for v in p)

    def register(self, p):
        for kind in ('stud', 'open'):
            for c in p.connectors(kind):
                if abs(c.axis[1] - 1) < 1e-6:
                    self.studs[self.key(c.at)] = c
        return p

    def lay(self, stem, x, z, bottom, color, turn=0, hole=0):
        rot = spin(UP, turn) if turn else ID
        source = connectors(stem, 'hole')[hole]
        local = rot.matrix[:3,:3] @ source.at
        # First hole determines the origin; 'bottom' is the supporting top face.
        target = self.key((x + local[0], bottom, z + local[2]))
        if target not in self.studs:
            for i,c in enumerate(connectors(stem,'hole')):
                if abs(c.at[1]-source.at[1])>1e-6: continue
                v=rot.matrix[:3,:3] @ c.at
                candidate=self.key((x+v[0],bottom,z+v[2]))
                if candidate in self.studs:
                    hole=i; target=candidate; break
            else:
                raise ValueError(f'No support {stem} at {target}')
        p = self.model.attach(stem, to=self.studs[target], by=('hole', hole), orient=rot, color=color)
        self.register(p)
        if bottom == -8:
            for c in p.hole:
                if abs(c.at[1] - bottom) < 1e-6:
                    self.floor_used.add((round(c.at[0]), round(c.at[2])))
        return p

    def tube(self, stem, target, color, orient=ID):
        p = self.model.attach(stem, to=target, by=('tube',0), orient=orient, color=color)
        return self.register(p)


def build():
    m = Assembly('A calm cup of coffee')
    b = Builder(m)
    # Two interlocked plate courses make a rigid 24 x 20 stud display base.
    for x in (-180,-60,60,180):
        b.register(m.add('3027', pose=move(x,0,40) @ spin(UP,90), color='black'))
        b.register(m.add('3032', pose=move(x,0,-160), color='black'))
    for x in range(-200,201,80):
        for z in range(-160,161,80):
            b.lay('3031',x,z,0,'dark bluish gray')

    # Wallpaper, wine-red skirting, and a genuine open window.
    for row in range(14):
        bottom = -8 - row*24 - (8 if row>=4 else 0)
        for x in range(-220,221,40):
            if 4 <= row < 10 and x in (100,140):
                continue
            col = 'dark red' if row < 2 else 'tan'
            if row in (2,11): col = 'dark tan'
            if row==10 and x==-140:
                clock_mount=b.lay('11211',x,190,bottom,col)
            else:
                b.lay('3004',x,190,bottom,col)
        if row == 3:
            for xx in range(-220,221,40):
                if xx in (60,180):
                    b.lay('3022',xx,180,-104,'white')
                else:
                    b.lay('3023',xx,190,-104,'tan')
        if row == 4:
            b.lay('57894',120,190,bottom,'white')
    # Layered cornice caps the rear wall.
    for x in range(-220,221,40):
        b.lay('3023',x,190,-352,'dark tan')
        b.lay('3023',x,190,-360,'tan')
        b.lay('3069b',x,190,-368,'dark tan')
    # A domestic wall clock gives the undamaged wall a quiet everyday detail.
    clock_rot=spin((1,0,0),90)
    clock_frame=m.attach('3960',to=clock_mount.open[0],by=('tube',0),orient=clock_rot,color='reddish brown')
    m.attach('14769p0a',to=clock_frame.stud[0],by=('tube',0),orient=clock_rot,color='white')
    # Short left return: high at the rear, cut down toward the viewer.
    for z,height in ((160,14),(120,12),(80,9),(40,5),(0,2)):
        for row in range(height):
            b.lay('3004',-230,z,-8-row*24,'dark red' if row<2 else ('dark tan' if row==2 else 'tan'),turn=90)
        b.lay('3069b',-230,z,-8-height*24,'dark tan',turn=90)

    # Deep window sill, carrying the folded curtains on its projecting ends.
    # The projecting sill plates were interlocked into the wall at course four.
    # Two 2-stud-wide pleated curtains; rounded folds have a gold tie-back band.
    for x in (50,70,170,190):
        # Bridge the curtain to the wall sill with a plate running front to rear.
        b.lay('3023',x,160,-112,'dark red',turn=90)
        for row in range(8):
            y=-120-row*24
            if x in (70,190) and row in (1,5):
                p=b.lay('87087',x,150,y,'dark red')
                curtain_face=spin((1,0,0),90)
                spacer=m.attach('3024',to=p.open[0],by=('hole',0),orient=curtain_face,color='dark red')
                spacer=m.attach('3024',to=spacer.stud[0],by=('hole',0),orient=curtain_face,color='dark red')
                cp=m.attach('15712',to=spacer.stud[0],by=('hole',0),orient=curtain_face,color='orange')
                m.attach('69858',to=cp.clip[0],by=('bar',0),orient=ID,color='orange' if row==1 else 'bright light orange')
            else:
                p=b.tube('3062b',b.studs[b.key((x,y,150))],'pearl gold' if row==2 else ('dark red' if x in (50,170) else 'red'))
    # Valance stretches across the window, visibly separate from the wall.
    b.lay('3008',120,150,-312,'dark red')
    for x in (80,160):
        b.lay('2431',x,150,-336,'dark red')

    # A simple oak chair: four legs, a broad seat, and a slatted back.
    for x in (-50,50):
        for z in (30,110):
            y=-8
            for _ in range(3):
                b.lay('3005',x,z,y,'dark brown'); y-=24
    # The six-stud-wide seat bridges all four legs.
    b.lay('3958',0,80,-80,'reddish brown')
    # Back uprights run from the rear of the seat to shoulder height.
    for x in (-50,50):
        for row in range(5):
            b.lay('3005',x,130,-88-row*24,'dark brown')
    for x in (-30,-10,10,30):
        for row in range(4):
            b.lay('3005',x,130,-88-row*24,'reddish brown')
    b.lay('3666',0,130,-208,'dark brown')
    b.lay('6636',0,130,-216,'reddish brown')

    # Seated brown dog, with a compact upright torso and a large, soft muzzle.
    for z in (40,80):
        b.lay('3001',0,z,-88,'reddish brown')
    for row in range(2):
        for z in (40,80):
            b.lay('3001',0,z,-112-row*24,'medium nougat')
    for z in (40,80):
        b.lay('3020',0,z,-160,'dark red')
    collar=b.lay('87087',-10,30,-168,'dark red')
    m.attach('98138',to=collar.open[0],by=('tube',0),color='pearl gold')
    b.lay('3005',10,30,-168,'medium nougat')
    b.lay('3004',0,50,-168,'medium nougat')
    b.lay('3001',0,80,-168,'medium nougat')
    b.lay('3032',0,20,-192,'medium nougat')
    for x in (-50,50):
        b.lay('11477',x,0,-200,'medium nougat',hole=1)
    ear_holders={}
    for row in range(3):
        bottom=-200-row*24
        if row<2:
            b.lay('2456',0,40,bottom,'medium nougat')
        else:
            for x in range(-50,51,20):
                for z in (30,50):
                    if abs(x)==50 and z==30:
                        ear_holders[x//50]=b.lay('87087',x,z,bottom,'medium nougat',turn=90*(x//50))
                    else:
                        b.lay('3005',x,z,bottom,'medium nougat')
    # Front SNOT studs on a 20-LDU grid allow a clean, connected muzzle.
    muzzle_holders=[]
    for x in (-20,20):
        muzzle_holders.append(b.lay('22885',x,-10,-200,'medium nougat'))
    b.lay('3004',0,10,-200,'medium nougat')
    b.lay('3023',0,10,-224,'medium nougat')
    b.lay('3023',0,10,-232,'medium nougat')
    b.lay('3020',0,0,-240,'medium nougat')
    face_high=[]
    for x in (-30,-10,10,30):
        face_high.append(b.lay('87087',x,-10,-248,'medium nougat'))
    b.lay('3004',0,10,-248,'medium nougat')
    frot=spin((1,0,0),90)
    # A four-stud muzzle, with rounded outer cheeks, a black nose and quiet mouth.
    muzzle=m.attach('3020',to=muzzle_holders[0].open[0],by=('hole',1),orient=frot,color='tan')
    for i in (0,6):
        m.attach('11477',to=muzzle.stud[i],by=('hole',1),orient=frot,color='tan')
    nose_mount=m.attach('15573',to=muzzle.stud[3],by=('hole',0),orient=frot,color='tan')
    m.attach('98138',to=nose_mount.open[0],by=('tube',0),orient=frot,color='black')
    m.attach('3069b',to=muzzle.stud[2],by=('hole',0),orient=frot,color='tan')
    for p in (face_high[0],face_high[3]):
        m.attach('98138p0b',to=p.open[0],by=('tube',0),orient=frot,color='white')
    for p in (face_high[1],face_high[2]):
        m.attach('3070b',to=p.open[0],by=('hole',0),orient=frot,color='medium nougat')
    # Crown contour and the small hat: broad thin brim, narrow dark band, curved crown.
    b.lay('3032',0,20,-272,'medium nougat')
    for x in (-50,50):
        b.lay('11477',x,40,-280,'medium nougat',hole=1)
    b.lay('2431',0,-10,-280,'medium nougat')
    b.lay('3031',0,40,-280,'reddish brown')
    for z in (30,50):
        b.lay('3023',0,z,-288,'dark brown')
    b.lay('15068',0,40,-296,'reddish brown',hole=2)
    # The same downwards local axis is used on both sides, so both ears flop.
    for side,holder in ear_holders.items():
        er=spin((0,0,1),90*side) @ spin(UP,-90*side)
        ep=m.attach('3020',to=holder.open[0],by=('hole',1),orient=er @ spin(UP,90),color='black')
        for idx in (0,1):
            m.attach('93273',to=ep.stud[idx],by=('hole',2),orient=er,color='black')
    # Forelegs connect the seated haunches to the rounded paws on the tabletop.
    for x in (-50,50):
        for row in range(3):
            b.lay('3005',x,30,-88-row*24,'medium nougat')
        b.lay('61678',x,0,-160,'medium nougat',turn=180,hole=2)

    # Table: dark legs, a reinforced apron, and a smooth wood top.
    for x in (-70,70):
        for z in (-130,-30):
            y=-8
            for _ in range(5):
                b.lay('3005',x,z,y,'dark brown'); y-=24
    table_under=b.lay('3036',0,-80,-128,'reddish brown')
    for z in (-130,-30):
        m.attach('3009',to=table_under.hole.near((-50,-128,z)),by=('stud',0),orient=ID,color='reddish brown')
    for x in (-70,70):
        m.attach('3010',to=table_under.hole.near((x,-128,-110)),by=('stud',0),orient=spin(UP,90),color='reddish brown')
    b.lay('3036',0,-80,-136,'dark tan')
    # Top planks leave dedicated studded pads for paws and the saucer.
    used_top=set()
    for x in (-50,50):
        pad=b.lay('3022',x+(-10 if x<0 else 10),-40,-144,'medium nougat')
        for c in pad.stud: used_top.add((round(c.at[0]),round(c.at[2])))
        # Rounded paw toes face toward the viewer.
        b.lay('15068',x+(-10 if x<0 else 10),-40,-152,'medium nougat',hole=2)
    saucer=b.lay('18674',0,-100,-144,'white')
    for c in saucer.hole: used_top.add((round(c.at[0]),round(c.at[2])))
    m.attach('33054',to=saucer.open[0],by=('hole',0),orient=spin(UP,90),color='white')
    for z in range(-130,-29,20):
        x=-70
        while x<=70:
            if (x,z) in used_top:
                x+=20; continue
            n=next(n for n in (4,2,1) if x+20*(n-1)<=70 and all((x+20*j,z) not in used_top for j in range(n)))
            b.lay({4:'2431',2:'3069b',1:'3070b'}[n],x+10*(n-1),z,-144,'dark tan')
            x+=20*n
    # Fire is attached to small ember bases: several sizes, with clear negative space.
    def fire(x,z,height=0,yaw=0,col='trans orange'):
        base=b.lay('3024',x,z,-8,'dark red')
        p=b.tube('85861',base.stud[0],'trans orange')
        for _ in range(height):
            p=b.tube('3062b',p.open[0],'trans orange')
        f=m.attach('69858',to=p.open[0],by=('post',0),orient=spin(UP,yaw),color=col)
        return f
    for x,z,h,a in [(-130,30,0,-15),(-90,150,0,0),(110,130,0,15),
                    (-150,-90,0,-15),(150,-70,0,25),(-190,110,0,0)]:
        fire(x,z,h,a,col='trans orange')
    # Large flames flank the chair, with lower gold tongues and red glowing embers.
    for x,z in [(-110,70),(110,70),(-170,130),(210,70),(-190,-50),(170,-10)]:
        pad=b.lay('3022',x+10,z+10,-8,'dark red')
        mount=b.tube('85861',pad.stud[0],'orange')
        m.attach('85959',to=mount.open[0],by=('post',0),orient=ID,color='orange')
        mount2=b.tube('85861',pad.stud[3],'bright light orange')
        m.attach('6126b',to=mount2.open[0],by=('post',0),orient=frot,color='bright light orange')
    # Staggered wood planks fitted around every actual mounting footprint.
    for row,z in enumerate(range(-190,191,20)):
        x=-230
        while x<=230:
            if (x,z) in b.floor_used:
                x+=20; continue
            lengths=(2,1) if (row%2 and x==-230) else (4,2,1)
            n=next(n for n in lengths if x+20*(n-1)<=230 and all((x+20*j,z) not in b.floor_used for j in range(n)))
            stem={4:'2431',2:'3069b',1:'3070b'}[n]
            shade=['dark tan','medium nougat','tan','dark tan'][(row+(x+230)//80)%4]
            if abs(x)>180 and z>0: shade='reddish brown'
            b.lay(stem,x+10*(n-1),z,-8,shade)
            x+=20*n
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model, destination / 'preview.png', az=25, el=22, width=1600, height=1200)
    view(model, destination / 'front.png', az=0, el=15, width=1400, height=1200)
