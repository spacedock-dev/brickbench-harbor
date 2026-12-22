"""The Dread Giant at the Gate — a castle escape display set."""
from brickagent import Assembly, Pose, ID, UP, at, move, spin, connectors, measure, parts, check, view
import random

class Grid:
    """Seat grid-built masonry using actual source and receiving connectors."""
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}
    def register(self, p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                if tuple(round(v,6) for v in c.axis) == (0,1,0):
                    self.studs[tuple(round(v,6) for v in c.at)] = c
        return p
    def put(self, stem, x, z, bottom, color, turn=0):
        orient = spin(UP, turn)
        holes = [c for c in connectors(stem, 'hole') if tuple(c.axis)==(0,1,0)]
        if not holes:
            holes = [c for c in connectors(stem, 'tube') if tuple(c.axis)==(0,1,0)]
        h = max(holes, key=lambda c:c.at[1])
        pose = move(x*20, bottom-h.at[1], z*20) @ orient
        for c in holes:
            pt = tuple(round(v,6) for v in pose(c.at))
            if pt in self.studs:
                p = self.a.attach(stem, to=self.studs[pt], by=(c.type, c.index), orient=orient, color=color)
                return self.register(p)
        return self.register(self.a.add(stem, pose=pose, color=color))


def tower():
    a=Assembly('square watchtower')
    g=Grid(a)
    # Footprint is 8 x 8; alternating bonds and masonry courses.
    g.put('41539',0,0,0,'dark bluish gray') # plate 8x8
    rng=random.Random(52)
    for course in range(17):
        bottom=-8-course*24
        col='light bluish gray' if course not in (0,5,12,16) else 'dark bluish gray'
        if course<10: g.put('3004',0,2.5,bottom,'black')
        # Front and back; a deep arrow slit interrupts three front courses.
        for z in (-3.5,3.5):
            if z==3.5 and course in (7,8,9):
                for x in (-2.5,2.5): g.put('3622',x,z,bottom,col)
                # recessed shadow with an actual rear wall

            elif z==3.5 and course==10:
                for x in (-3,3): g.put('3004',x,z,bottom,col)
                g.put('3659',0,z,bottom,'light bluish gray')
            elif z==3.5 and course==13:
                for x in (-3,3):g.put('98283',x,z,bottom,col,180)
                for x in (-1,1):
                    b=g.put('11211',x,z,bottom,col,180)
                    if x==-1:
                        a.attach('3846p4d',to=b.open[1],by=('post',0),orient=spin(UP,180),color='blue')
            elif course%2:
                for x,stem in [(-3.5,'3005'),(-2,'3004'),(0,'3004'),(2,'3004'),(3.5,'3005')]:
                    g.put(stem,x,z,bottom,col)
            else:
                for x in (-3,-1,1,3):
                    c=col if rng.random()>.12 else 'sand green'
                    g.put('98283',x,z,bottom,c,180 if z==3.5 else 0)
        for x in (-3.5,3.5):
            for z in (-2,0,2):
                g.put('98283' if course%3!=1 else '3004',x,z,bottom,col,90 if x>0 else 270)
    # Overhanging cornice and paved fighting platform.
    g.put('41539',0,0,-416,'light bluish gray')
    for z in (-3.5,3.5):
        for x in (-3,-1,1,3): g.put('3004',x,z,-424,'light bluish gray')
    for x in (-3.5,3.5):
        for z in (-2,0,2):g.put('3004',x,z,-424,'light bluish gray',90)
    # Merlons: wide corners, distinct gaps, smooth stone caps.
    for x,z in [(-3,-3),(3,-3),(-3,3),(3,3)]:
        g.put('3003',x,z,-448,'light bluish gray')
        g.put('3068b',x,z,-472,'dark bluish gray')
    for x,z,turn in [(0,-3.5,0),(0,3.5,0),(-3.5,0,90),(3.5,0,90)]:
        g.put('3004',x,z,-448,'light bluish gray',turn)
        g.put('3069b',x,z,-472,'dark bluish gray',turn)
    # Tiled center of battlements.
    for x in (-2,0,2):
        for z in (-2,0,2):
            if x==0 and z==0:
                p=g.put('87580',x,z,-424,'dark bluish gray')
                pole=a.attach('3957a',to=p.open[0],by=('tube',0),color='dark brown')
                a.attach('2335p45',to=pole.bar[0],by=('clip',1),orient=spin(UP,90),slide=16,color='blue')
            else:g.put('3068b',x,z,-424,'dark bluish gray')
    return a


def minifigure(title, guard=False, swings=(240,200), legs=(0,0), look=0):
    a=Assembly(title)
    hips=a.add('3815b',color='dark bluish gray' if guard else 'dark brown')
    ll=[]
    for stem,i,yaw in [('3816c',0,legs[0]),('3817c',1,legs[1])]:
        ll.append(a.attach(stem,to=hips.hinge[i],by=('hinge',0),yaw=yaw,color='dark bluish gray' if guard else 'dark brown'))
    torso=a.attach('973p41' if guard else '973p40',to=hips.fixed[1],by=('fixed',0),color='blue' if guard else 'black')
    hands=[]
    for stem,i,yaw in [('3818',0,swings[0]),('3819',1,swings[1])]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=yaw,color='blue' if guard else 'black')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=a.attach('3626cp80' if guard else '3626bpa5',to=torso.pin[0],by=('socket',0),yaw=look,color='yellow')
    a.attach('3844' if guard else '3901',to=head.open[0],by=('tube',0),color='dark bluish gray' if guard else 'black')
    return a,ll,hands


def giant():
    a=Assembly('giant in the flame-edged black cloak')
    g=Grid(a)
    for x in (-1,1):
        g.put('3003',x,0,0,'dark brown')
        g.put('3003',x,0,-24,'dark tan')
    g.put('3032',0,0,-48,'black')
    # Cloak has a broad flame hem, black folds and a tapered shoulder line.
    for lev in range(2):
        bottom=-56-lev*24
        g.put('3001',0,0,bottom,'black')
        for x in (-2.5,2.5):g.put('3004',x,0,bottom,'orange' if lev==0 else 'black',90)
        for z in (-1.5,1.5):
            if lev==1 and z==1.5:
                g.put('3010',0,z,bottom,'black')
                for x in (-2.5,2.5):
                    p=g.put('87087',x,z,bottom,'black',180)
                    clip=a.attach('15712',to=p.open[0],by=('hole',0),color='black')
                    a.attach('69858',to=clip.clip[0],by=('bar',0),orient=ID,color='orange')
            else:g.put('3009',0,z,bottom,'orange' if lev==0 else 'black')
    for lev in range(3):
        g.put('3003',0,0,-104-lev*24,'black')
        for z in (-1.5,1.5):g.put('3004',0,z,-104-lev*24,'black')
    for x,turn in [(-1.5,270),(1.5,90)]:
        g.put('3684',x,0,-104,'black',turn)
        for z in (-1.5,1.5):g.put('4460b',x,z,-104,'black',turn)
    # Wide shoulders and hanging sleeves give the giant a human silhouette.
    for x in (-3.5,3.5):
        g.put('3062b',x,.5,-104,'tan')
        g.put('3005',x,.5,-128,'black')
        g.put('3005',x,.5,-152,'black')
    g.put('3034',0,0,-176,'black')
    for x in (-3,3):g.put('3039',x,.5,-184,'black')
    g.put('3001',0,0,-184,'black')
    g.put('3031',0,0,-208,'black')
    for z in (-1.5,1.5):
        g.put('3010',0,z,-216,'black')
        g.put('3710',0,z,-240,'black')
    for x in (-1.5,1.5):
        g.put('3004',x,0,-216,'black',90)
        g.put('3023',x,0,-240,'black',90)
    neck=g.put('87580',0,0,-216,'black')
    peg=a.attach('20482',to=neck.open[0],by=('hole',0),color='tan')
    head=a.attach('685p03',to=peg.bar[0],by=('clip',0),orient=spin(UP,180),slide=5,color='tan')
    for i in (1,2):a.attach('6141',to=head.stud[i],by=('tube',0),color='tan')
    hair=Assembly('giant shaggy hair')
    hg=Grid(hair)
    hp=hg.put('11212',0,0,0,'dark brown')
    for x in (-1,0,1):
        hg.put('3040b',x,0,-8,'dark brown')
        hg.put('54200',x,1,-8,'dark brown',180)
    a.attach(hair,to=head.stud[0],by=hp.hole[4],orient=ID)
    return a


def wheelbarrow():
    a=Assembly('oversize wooden wheelbarrow')
    g=Grid(a)
    for x in (-2.5,2.5):
        g.put('3005',x,1.5,0,'reddish brown')
        g.put('3005',x,1.5,-24,'reddish brown')
        g.put('3024',x,1.5,-48,'reddish brown')
        g.put('3024',x,1.5,-56,'reddish brown')
    floor=g.put('3032',0,0,-64,'reddish brown')
    g.put('3666',-.5,-2,-56,'dark brown',90)
    g.put('3666',-.5,-2,-48,'dark brown',90)
    fork=g.put('21445',-.5,-4,-40,'dark brown',90)
    a.attach('4489a',to=fork.hinge[0],by=('hinge',0),color='dark brown')
    for x in (-2.5,2.5):
        for z in (-1,1):g.put('30136',x,z,-72,'reddish brown',90)
        g.put('30136',x,-1,-96,'dark brown',90)
        g.put('3023',x,1,-96,'dark brown',90)
        g.put('3023',x,1,-104,'dark brown',90)

    for x in (-1,1):g.put('30136',x,-1.5,-72,'reddish brown')
    a.add(giant(),pose=move(0,-72,0))
    for x in (-1.5,1.5):
        g.put('3023',x,1,-56,'dark brown',90)
        g.put('3023',x,1,-48,'dark brown',90)
        g.put('3666',x,3,-40,'reddish brown',90)
        g.put('3623',x,3.5,-48,'dark brown',90)
        grip=g.put('85861',x,5.5,-48,'dark brown')
        rod=a.attach('87994',to=grip.open[0],by=('post',1),orient=ID,color='dark brown')
        if x<0: push_bar=rod.bar[0]
    # The swordsman leans forward into a handle, with a planted foot on the street.
    from scipy.spatial.transform import Rotation
    fig,ll,hands=minifigure('dark-haired swordsman pushing',swings=(260,200))
    fig.attach('3847',to=hands[1].clip[0],by=('bar',1),flip=False,color='light bluish gray')
    r=Rotation.align_vectors([UP],[hands[0].clip[0].axis])[0].as_matrix()
    orient=Pose(tuple(r.ravel()))
    temp=Assembly('posed swordsman')
    temp.add(fig,pose=orient)
    floor=measure(temp)[1][1]
    source=orient(hands[0].clip[0].at)
    desired_y=-floor+source[1]
    a.attach(fig,to=push_bar,by=hands[0].clip[0],orient=orient,slide=push_bar.at[1]-desired_y)
    return a


def build():
    scene=Assembly('The Dread Giant at the Gate')
    g=Grid(scene)
    rng=random.Random(17)
    # Two-layer 40 x 32 foundation; plates across seams make one rigid display base.
    for x in (-12,4):
        for z in (-8,8):g.put('91405',x,z,8,'black')
    for z in (-8,8):g.put('92438',16,z,8,'black',90)
    for z in (-12,-4,4,12):
        for x in (-12,4):g.put('92438',x,z,0,'dark bluish gray')
        g.put('41539',16,z,0,'dark bluish gray')
    # Tower bases meet the same half-stud grid as the street.
    t=tower()
    for x in (-12,12):scene.add(t,pose=at(x=x,z=-8,y=-1))
    # Piers between the towers and the arch, double skin leaves a grille channel.
    for course in range(9):
        bottom=-8-course*24
        for x in (-6.5,6.5):
            for z in (-2.5,-4.5):
                g.put('3622',x,z,bottom,'light bluish gray' if course%3 else 'dark bluish gray')
        # extra returns bind pier skins together
        for x in (-7.5,7.5):g.put('3005',x,-3.5,bottom,'dark bluish gray')
    for z in (-2.5,-4.5):
        arch=g.put('6108',0,z,-224,'light bluish gray')
        # Fill the stepped shoulders of the arch.
        for x in (-5.5,5.5):g.put('3005',x,z,-248,'light bluish gray')
        for x in (-5,5):g.put('3004',x,z,-272,'light bluish gray')
        for level in range(3):
            for x in (-6,-2,2,6):g.put('3010',x,z,-296-level*24,'dark bluish gray' if level==0 else 'light bluish gray')

    # Portcullis held raised in the slot by two vertical clips on the rear wall.
    holder=g.put('4085c',-2.5,-4.5,-368,'black',180)
    gate=scene.attach('89513',to=holder.clip[0],by=('bar',7),orient=ID,color='black')
    # Crenellated gatehouse crown.
    for x in (-7,-3,1,5):
        g.put('3004',x,-2.5,-368,'light bluish gray')
        g.put('3069b',x,-2.5,-392,'dark bluish gray')
    # Courtyard paving: staggered 1 x 2 cobbles, quieter grass at the outer edges.
    mounts={(-3.5,-.5),(.5,-3.5),(2.5,-1.5),(-14.5,9.5),(-9.5,9.5),(4.5,4.5),(5.5,.5),(-18.5,1.5),(-17.5,4.5),(17.5,1.5),(18.5,6.5)}
    def blocked(x,z):
        return ((abs(x+12)<4 or abs(x-12)<4) and -12<=z<-4) or (5<=abs(x)<8 and -5<=z<-2)
    for row in range(32):
        z=-15.5+row
        x=-19.5
        if row%2:
            g.put('3070b',x,z,-8,'dark bluish gray'); x+=1
        while x<20:
            # reserve tower footprint and wall bases
            if (abs(x+12)<4 and -12<=z<-4) or (abs(x-12)<4 and -12<=z<-4) or (5<=abs(x)<8 and -5<=z<-2):
                x+=1;continue
            if (x,z) in mounts:
                g.put('85861' if (x,z)==(5.5,.5) else '3024',x,z,-8,'dark bluish gray'); x+=1; continue
            wide = x<19 and (x+1,z) not in mounts and not blocked(x+1,z)
            if wide:
                col=rng.choices(['light bluish gray','dark bluish gray','dark tan'],[60,33,7])[0]
                g.put('3069b',x+.5,z,-8,col)
                x+=2
            else:
                g.put('3070b',x,z,-8,'dark bluish gray');x+=1
    # Small tufts break up the outer cobbles without obscuring the chase.
    for x,z,yaw in [(-18.5,1.5,15),(-17.5,4.5,70),(17.5,1.5,20),(18.5,6.5,-30)]:
        scene.attach('15279',to=g.studs[(x*20,-16,z*20)],by=('tube',0),yaw=yaw,color='dark green')
    # Offset the giant so the three fleeing guards remain visible through the gate.
    cart=wheelbarrow()
    scene.attach(cart,to=g.studs[(-290,-16,190)],by=cart.children[0].hole[0],orient=ID)
    # Three guards turn away from the giant and run into the gateway.
    for i,(x,z,turn,swings,legs) in enumerate([
        (-3,-.5,0,(240,130),(0,35)),
        (0,-3.5,0,(250,120),(-35,0)),
        (3,-1.5,0,(245,140),(0,40)),
    ]):
        f,ll,hh=minifigure('fleeing guard '+str(i+1),True,swings,legs,look=30 if i!=1 else -25)
        # The planted foot is seated on a small studded paving insert.
        foot=ll[0] if legs[0]==0 else ll[1]
        cx,cy,cz=foot.hole[2].at
        target=g.studs[(x*20+cx,-16,z*20)]
        scene.attach(f,to=target,by=foot.hole[2],orient=spin(UP,turn))
    # Equipment is visibly abandoned on the stones; discrete clips hold the display poses.
    spearclip=g.put('15712',4.5,4.5,-16,'dark bluish gray',-25)
    scene.attach('4497',to=spearclip.clip[0],by=('bar',0),orient=spin(UP,-25) @ spin((1,0,0),90),color='reddish brown')
    scene.attach('3846p4d',to=g.studs[(110,-16,10)],by=('post',0),orient=spin(UP,-20) @ spin((1,0,0),-90),color='blue')
    display=Assembly('The Dread Giant — Castle Escape')
    display.add(scene,pose=spin(UP,180))
    return display

if __name__=='__main__':
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=25)
