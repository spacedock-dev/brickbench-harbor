"""The Cow-tapult Gatehouse — an open-backed medieval LEGO vignette."""
from brickagent import Assembly, ID, UP, at, move, spin, check, view
from pathlib import Path
import random

GRAY='light bluish gray'
DARK='dark bluish gray'
WOOD='reddish brown'

class Grid:
    """A stud-addressed building surface. Every course is seated using connectors."""
    def __init__(self, model):
        self.m=model
        self.s={}
    def register(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                x,y,z=c.at
                if abs(x/20-round(x/20))<1e-7 and abs(z/20-round(z/20))<1e-7:
                    self.s[(round(x/20),round(z/20))]=c
        return p
    def rect(self,stem,x,z,nx,nz,color=GRAY,turn=0):
        orient=spin(UP,turn)
        from brickagent import connectors
        hs=connectors(stem,'hole')
        vertical=[h for h in hs if orient.dir(h.axis)==(0.0,1.0,0.0)]
        # Choose the lower-left hole after turning. Rectangular footprints use this hole as the grid anchor.
        h=min(vertical,key=lambda h:(round(orient(h.at)[0],6),round(orient(h.at)[2],6)))
        target=self.s[(x,z)]
        p=self.m.attach(stem,to=target,by=('hole',hs.index(h)),orient=orient,color=color)
        return self.register(p)
    def tile(self,stem,x,z,nx,nz,color,turn=0):
        return self.rect(stem,x,z,nx,nz,color,turn)


def seated_cow():
    """A white and black cow sitting on folded haunches with its hooves forward."""
    m=Assembly('Bessie sitting in the sling');g=Grid(m)
    base=m.add('3020',pose=move(30,0,10),color='white');g.register(base)
    g.rect('3003',0,0,2,2,'white')
    g.rect('3003',2,0,2,2,'black')
    g.rect('3020',0,0,4,2,'white')
    for x in (0,3):g.rect('3070b',x,1,1,1,'black')
    g.rect('3004',1,0,2,1,'white')
    g.rect('3004',1,1,2,1,'white')
    cap=g.rect('3022',1,0,2,2,'white')
    holder=m.attach('99781',to=cap.stud[1],by=('hole',1),orient=spin(UP,180),color='white');g.register(holder)
    for x,col in [(1,'white'),(2,'black')]:
        b=g.rect('87087',x,1,1,1,col,180)
        m.attach('98138p07',to=b.open[0],by=('tube',0),color='white')
    muzzle=m.attach('3023',to=holder.open[1],by=('hole',0),color='light pink',orient=spin((1,0,0),-90))
    for c in muzzle.stud:m.attach('98138',to=c,by=('tube',0),color='dark pink')
    skull=g.rect('3023',1,1,2,1,'white')
    for idx,col,by in [(0,'black',1),(1,'white',0)]:
        ear=m.attach('3023',to=skull.stud[idx],by=('hole',by),orient=ID,color=col)
        mount=m.attach('85861',to=ear.stud[by],by=('tube',0),color='white')
        m.attach('53451',to=mount.open[0],by=('post',0),color='tan')
    return m,base.hole[0]


def cow_sling():
    m=Assembly('Leather sling and seated cow')
    g=Grid(m)
    bottom=m.add('3958',pose=move(50,0,50),color='dark brown');g.register(bottom)
    # A tan padded rim frames the sling.
    for x in (0,5):
        g.rect('3009',x,0,1,6,WOOD,90)
        g.rect('6636',x,0,1,6,'dark tan',90)
    for z in (0,5):
        g.rect('3010',1,z,4,1,WOOD)
        g.rect('2431',1,z,4,1,'dark tan')
    # central sling floor
    floor=g.rect('3020',1,2,4,2,'tan')
    cow,foot=seated_cow()
    m.attach(cow,to=floor.stud[0],by=foot,orient=ID)
    return m,bottom.hole.near((40,8,100))


def wall_torch(m,target):
    clip=m.attach('15712',to=target,by=('hole',0),orient=spin((1,0,0),-90),color='black')
    shaft=m.attach('30374',to=clip.clip[0],by=('bar',0),orient=ID,slide=12,color='dark brown')
    cup=m.attach('4589',to=shaft.bar[0],by=('clip',0),orient=ID,slide=43,color='black')
    m.attach('37775',to=cup.open[0],by=('post',0),orient=ID,color='trans orange')


def catapult():
    m=Assembly('Oak cow-tapult with release lever')
    g=Grid(m)
    b=m.add('3036',pose=move(50,0,70)@spin(UP,90),color=WOOD);g.register(b)
    for x in (0,5):
        g.rect('3008',x,0,1,8,'dark brown',90)
        g.rect('3460',x,0,1,8,WOOD,90)
    # Cross rails connect both long runners.
    for z in (0,7):
        g.rect('3666',0,z,6,1,WOOD)
    # Two robust pivot uprights, separated by the central throwing arm.
    supports=[]
    for x in (0,5):
        for _ in range(2):g.rect('3004',x,3,1,2,WOOD,90)
        supports.append(g.rect('3700',x,3,1,2,WOOD,90))
    axle=m.attach('3706',to=supports[0].socket[0],by=('axle',0),orient=ID,color='black',slide=50)
    # Pinning the brown wooden beam gives a convincingly cocked throwing arm.
    arm=m.attach('3702',to=axle.axle[0],by=('socket',3),orient=spin((1,0,0),-18)@spin(UP,90),color=WOOD)
    sling,anchor=cow_sling()
    saddle=m.attach('3022',to=arm.open[0],by=('hole',0),orient=spin((1,0,0),-18),color='dark brown')
    m.attach(sling,to=saddle.stud[1],by=anchor,orient=spin((1,0,0),-18))
    # Short end with stone counterweight.
    weight=m.attach('3003',to=arm.open[-1],by=('hole',0),orient=spin((1,0,0),-18),color=DARK)
    m.attach('3068b',to=weight.stud[0],by=('hole',0),orient=spin((1,0,0),-18),color='black')
    # Release lever beside the guard's station.
    leverbase=m.attach('4592',to=g.s[(5,2)],by=('tube',0),color='black')
    m.attach('4593',to=leverbase.hinge[0],by=('hinge',0),yaw=25,color='red')
    return m,b.hole.near((0,8,0))


def knight(index=0,guard=False):
    m=Assembly('Release guard' if guard else 'Shield knight '+str(index+1))
    hips=m.add('3815b',color='dark blue' if guard else ['blue','dark blue','red'][index])
    legs=[]
    for stem,c in [('3816c',hips.hinge[0]),('3817c',hips.hinge[1])]:
        legs.append(m.attach(stem,to=c,by=('hinge',0),yaw=0 if guard else (12 if stem=='3816c' else -12),color='black'))
    t=m.attach('973p41' if guard else '973p45',to=hips.fixed[1],by=('fixed',0),color='light bluish gray')
    hands=[]
    for stem,shoulder,swing in [('3818',0,180 if guard else 245),('3819',1,130 if guard else 230)]:
        arm=m.attach(stem,to=t.hinge[shoulder],by=('hinge',0),yaw=swing,color='dark blue' if guard else GRAY)
        hands.append(m.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    h=m.attach('3626bp01' if guard else ['3626cp03','3626cp80','3626cpxf'][index],to=t.pin[0],by=('socket',0),color='yellow',yaw=0)
    m.attach('30273' if guard else ['3844','3896','3844'][index],to=h.open[0],by=('tube',0),color='dark bluish gray')
    if not guard:
        m.attach('3846p4d',to=hands[0].clip[0],by=('bar',1),color='white',yaw=0)
        m.attach('3847',to=hands[1].clip[0],by=('bar',1),color='flat silver',yaw=0)
    return m,legs[0].hole[2]


def wooden_gate():
    m=Assembly('Closed double oak gate')
    plate=m.add('3958',color='dark brown')
    # Upright oak planks between raised black iron bands.
    bands={}
    for x in (-50,-30,-10,10,30,50):
        c=plate.stud.near((x,0,-30))
        m.attach('2431p03',to=c,by=('hole',0),orient=spin(UP,90),color=WOOD)
        for z in (-50,50):
            stud=m.attach('3024',to=plate.stud.near((x,0,z)),by=('hole',0),color='black')
            bands[(x,z)]=stud.stud[0]
    for z in (-50,50):
        m.attach('6636',to=bands[(-50,z)],by=('hole',0),orient=ID,color='black')
    return m,plate.hole[-1]


def build():
    m=Assembly('The Cow-tapult Gatehouse')
    g=Grid(m)
    # Forty by thirty-two stud dark display plinth.
    for x in range(-19,21,8):
        for z in range(-15,17,8):
            p=m.add('41539',pose=at(x=x+3.5,z=z+3.5),color='black');g.register(p)
    # Landscape plates sit one course over the plinth.
    for x in range(-19,21,8):
        for z in range(-15,17,4):
            g.rect('3035',x,z,8,4,'olive green' if z<1 else 'dark tan')
    floor=dict(g.s)
    # Hollow eight-stud tower, with alternating masonry courses and a dark footing.
    rng=random.Random(14)
    torch_mounts=[]
    crest_mount=None
    for level in range(13):
        col=DARK if level in (0,6,12) else GRAY
        # front and back walls, with an arrow slit in the upper front face
        for z in (-5,2):
            if z==2 and level==10:
                g.rect('3622',-13,z,3,1,GRAY)
                g.rect('3659',-10,z,4,1,GRAY)
                g.rect('3005',-6,z,1,1,GRAY)
                continue
            for x in range(-13,-5,2):
                if z==2 and x==-9 and level in (8,9):continue
                if z==2 and x==-13 and level==4:
                    mount=g.rect('11211',x,z,2,1,col,180);torch_mounts.append(mount.open[0])
                elif z==2 and x==-9 and level==6:
                    crest_mount=g.rect('11211',x,z,2,1,col,180)
                else:g.rect('98283' if level%3==1 else '3004',x,z,2,1,col)
        for x in (-13,-6):
            for z in range(-4,2,2):g.rect('3004',x,z,1,2,col,90)
    # stone cap and crenellations
    for z in (-5,2):g.rect('3460',-13,z,8,1,DARK)
    for x in (-13,-6):g.rect('3666',x,-4,1,6,DARK,90)
    for z in (-5,2):
        for x in (-13,-10,-7):
            g.rect('3004',x,z,2,1,GRAY);g.rect('3069b',x,z,2,1,DARK)
    for x in (-13,-6):
        for z in (-3,0):
            g.rect('3004',x,z,1,2,GRAY,90);g.rect('3069b',x,z,1,2,DARK,90)
    # The monumental arch makes the gatehouse's closed entrance legible.
    arch=m.attach('30528',to=floor[(-4,2)],by=('hole',8),orient=ID,color=GRAY)
    g.register(arch)
    # Jambs outside the arch flank a narrower wooden door.
    for x in (-5,4):
        for lev in range(6):g.rect('3005',x,2,1,1,DARK if lev==0 else GRAY)
    # Door mounting hidden behind its lower left corner.
    holder=m.attach('87087',to=floor[(2,-1)],by=('hole',0),orient=spin(UP,180),color='dark brown')
    door,anchor=wooden_gate()
    # plate.hole[-1] is top/right in native frame; quarter turn aims its planks upright
    m.attach(door,to=holder.open[0],by=anchor,orient=spin((1,0,0),-90))
    # Cutaway right-hand tower: front and left wall only, six courses.
    for level in range(6):
        for x in (5,7,9):
            if level==4 and x==9:
                mount=g.rect('11211',x,2,2,1,GRAY,180);torch_mounts.append(mount.open[0])
            else:g.rect('98283' if level%2 else '3004',x,2,2,1,DARK if level==0 else GRAY)
        for z in (-4,-2,0):g.rect('3004',5,z,1,2,GRAY,90)
    # Capped projecting buttresses give the facade depth.
    for x in (-13,-7,5,9):
        for lev in range(2):g.rect('3003',x,3,2,2,DARK if lev==0 else GRAY)
        g.rect('3039',x,3,2,2,GRAY,180)
    for target in torch_mounts:wall_torch(m,target)
    m.attach('3846p4d',to=crest_mount.open[1],by=('post',0),orient=spin(UP,180),color='white')
    # Rear pillars and crossbeams support the open catapult chamber.
    for x in (-5,9):
        for z in (-13,-5):
            for level in range(6):g.rect('3003',x,z,2,2,DARK if level in(0,5) else GRAY)
    # Front piers level with the arch support the room's timber deck.
    for x in (-5,9):
        for z in (0,):
            # right pier sits inside the front wall, left inside the arch jamb
            for level in range(6):g.rect('3003',x,z,2,2,GRAY)
    # Wooden upper floor is exactly 152 LDU above the courtyard's stud seats.
    # Add plates on exact grid: pillars and the arch carry their stud holes.
    deck=Assembly('Open timber fighting floor')
    dg=Grid(deck)
    for x in (-5,3):
        for z in (-13,-9,-5,-1):
            p=deck.add('3035',pose=at(x=x+3.5,z=z+1.5),color=WOOD);dg.register(p)
    # plank tiling leaves mounting studs for the catapult and guard
    for x in range(-5,11):
        for z in range(-13,3,4):
            if -2<=x<=3 and -9<=z<=-1:continue
            if x==5 and z in (-9,-5):continue
            if 7<=x<=10 and z==-1:continue
            dg.rect('2431p03',x,z,1,4,WOOD,90)
    floorcopy=m.add(deck,pose=move(0,-160,0))
    # Bind available deck connectors as an upper building surface.
    ds={}
    for key,c in dg.s.items():ds[key]=floorcopy.connector(c)
    # Catapult is seated towards the back; the throwing arm points through the gateway.
    cat,anchor=catapult()
    m.attach(cat,to=ds[(-2,-8)],by=anchor,orient=ID)
    guard,foot=knight(guard=True)
    m.attach(guard,to=ds[(5,-5)],by=foot,orient=spin(UP,270))
    # Short cutaway parapet at the right corner of the fighting floor.
    for x in (7,9):
        p=m.attach('3004',to=ds[(x,1)],by=('hole',0),orient=ID,color=GRAY)
        m.attach('3069b',to=p.stud[0],by=('hole',0),orient=ID,color=DARK)
    # External stair gives the platform an understandable route from the courtyard.
    for n in range(6):
        z=-13+n*2
        for level in range(n+1):g.rect('3002',11,z,3,2,DARK)
        g.rect('3068b',11,z,2,2,GRAY)
        g.rect('3069b',13,z,1,2,GRAY,90)
    # Second cow beside its hay bale, attached by its feet to the courtyard.
    cow=m.attach('64452p02',to=floor[(18,-5)],by=('hole',0),orient=spin(UP,180),color='white')
    for i in (0,1):
        m.attach('64847',to=cow.clip[i],by=('bar',0),orient=ID if i else spin(UP,180),color='tan')
    # Bound sheaves of golden hay, with narrow brown bindings.
    for x in (15,17):
        g.rect('71752',x,-12,2,2,'yellow')
        g.rect('71752',x,-12,2,2,'yellow')
        g.rect('3069b',x,-12,1,2,'tan',90)
        g.rect('3069b',x+1,-12,1,2,'dark tan',90)
    # Interior supplies underneath the open floor.
    for x,z in [(-2,-11),(2,-11)]:
        barrel=m.attach('2489',to=floor[(x,z)],by=('hole',0),orient=ID,color=WOOD)
    # Three knights bunch behind raised shields outside the shut gate.
    for i,(x,z,angle) in enumerate([(-4,9,0),(0,11,0),(4,9,0)]):
        fig,foot=knight(i)
        m.attach(fig,to=floor[(x,z)],by=foot,orient=spin(UP,angle)@spin((1,0,0),-12))
    # Cobblestones approach the gate and continue into the courtyard.
    reserved={(xx,zz) for x in (-13,-7,5,9) for xx in (x,x+1) for zz in (3,4)}
    for x,z in [(-4,9),(0,11),(4,9)]:
        reserved.update((xx,z) for xx in (x,x+1))
    for z in range(4,16,2):
        for x in range(-8,9,2):
            if any((xx,zz) in reserved for xx in range(x,x+2) for zz in range(z,z+2)):continue
            p=m.attach('3068b',to=floor[(x,z)],by=('hole',0),orient=ID,color=rng.choice([GRAY,GRAY,'dark tan',DARK]))
    for x,z in [(-4,9),(0,11),(4,9)]:
        m.attach('3069b',to=floor[(x,z-1)],by=('hole',0),orient=ID,color=GRAY)
    # Cobblestones in the visible room below the fighting floor.
    for z in (-9,-7,-3,-1):
        for x in (-2,0,2,6):
            if z==-1 and x<4:continue
            m.attach('3068b',to=floor[(x,z)],by=('hole',0),orient=ID,color=rng.choice([GRAY,'dark tan',DARK]))
    # Irregular moss and scattered stones around the tower's foundation.
    for x,z in [(-16,0),(-16,2),(-15,5),(-11,6),(-10,4),(14,8),(15,9),(17,6),(-16,-7),(-14,-10),(-10,-8),(-8,-10),(11,6)]:
        m.attach('98138',to=floor[(x,z)],by=('tube',0),color=rng.choice(['sand green','dark tan',GRAY]))
    # Lichen and plant clusters break up the otherwise crisp stone/wood forms.
    for x,z in [(-17,-11),(-16,7),(-12,12),(16,12),(18,3),(7,-14)]:
        m.attach('6255',to=floor[(x,z)],by=('tube',0),color='dark green')
    # A staggered black border ties the landscape modules into one display base.
    for z in (-15,16):
        for x,n,stem in [(-19,4,'2431'),(-15,8,'4162'),(-7,8,'4162'),(1,8,'4162'),(9,8,'4162'),(17,4,'2431')]:
            m.attach(stem,to=floor[(x,z)],by=('hole',0),orient=ID,color='black')
    for x in (-19,20):
        for z,n,stem in [(-14,8,'4162'),(-6,8,'4162'),(2,8,'4162'),(10,6,'6636')]:
            m.attach(stem,to=floor[(x,z)],by=('hole',0),orient=spin(UP,90),color='black')
    # A red pennant on the intact tower identifies the defenders.
    pole=m.attach('3957a',to=g.s[(-11,-5)],by=('tube',0),color='black')
    m.attach('2335',to=pole.bar[0],by=('clip',0),slide=20,orient=spin(UP,90),color='red')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=150,el=32,width=1800,height=1200)
    view(model,output/'courtyard.png',az=35,el=32,width=1800,height=1200)
