"""The Impossible Crossing — a striped cat-bus rescue above a river.
All dimensions are in LDraw units; the stud-grid helper authors exact joins.
"""
from brickagent import Assembly, ID, UP, move, spin, connectors, placement, parts, check, view
import numpy as np

BROWN = 'reddish brown'
FUR = 'medium nougat'
STRIPE = 'dark brown'
FACE = spin((0, 0, 1), 90)  # studs face +X
TURN = spin(UP, 90)

class Grid:
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}
    @staticmethod
    def key(p, axis):
        return tuple(round(float(v), 5) for v in (*p, *axis))
    def register(self, obj):
        for typ in ('stud', 'open'):
            for c in obj.connectors(typ):
                self.studs[self.key(c.at, c.axis)] = c
        return obj
    def put(self, stem, x, y, z, color, orient=ID):
        pose = move(x, y, z) @ orient
        rot = np.array(pose.matrix)[:3, :3]
        pos = np.array((x, y, z))
        for h in connectors(stem):
            if h.type not in ('hole', 'tube'):
                continue
            target = self.studs.get(self.key(rot @ np.array(h.at) + pos, rot @ np.array(h.axis)))
            if target is not None:
                try:
                    exact = placement(target, h, orient=orient)
                    if np.max(np.abs(np.array(exact.matrix)-np.array(pose.matrix))) < 1e-6:
                        return self.register(self.a.attach(stem, to=target, by=h, orient=orient, color=color))
                except ValueError:
                    continue
        return self.register(self.a.add(stem, pose=pose, color=color))
    def rect(self, stem, x, y, z, color, orient=ID):
        return self.put(stem, 20*x, y, 20*z, color, orient)


def figure(label, shirt, trousers, head='3626bp01', hat=None, sitting=False, arms=(240, 120), look_up=0, head_yaw=0):
    f = Assembly(label)
    hips = f.add('3815b', pose=spin((1,0,0),-look_up), color=trousers)
    legs = []
    for stem, idx in [('3816c', 0), ('3817c', 1)]:
        legs.append(f.attach(stem, to=hips.hinge[idx], by=('hinge', 0), orient=spin((1,0,0), -90) if sitting else ID, color=trousers))
    torso = f.attach('973', to=hips.fixed[1], by=('fixed',0), color=shirt)
    hands=[]
    for stem, idx, angle in [('3818',0,arms[0]),('3819',1,arms[1])]:
        arm=f.attach(stem,to=torso.hinge[idx],by=('hinge',0),yaw=angle,color=shirt)
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    face=f.attach(head,to=torso.pin[0],by=('socket',0),yaw=head_yaw,color='yellow')
    if hat:
        f.attach(hat,to=face.open[0],color=BROWN if hat=='61506' else 'dark blue')
    return f, legs[0].hole[0 if sitting else 2], hands


def base(g):
    # Two staggered plate layers bind the entire long display plinth.
    for x in (-32,-16,0,16,32):
        for z in (-12,-4,4,12):
            g.rect('92438',x,0,z,'black')
    for x in range(-34,35,8):
        for z in range(-12,13,4):
            g.rect('3035',x,-8,z,'dark azure')
        for z in (-15,15):
            g.rect('3034',x,-8,z,'black')
    for x,stem in [(-39,'3020'),(37,'3032')]:
        for z in range(-12,13,4):
            g.rect(stem,x,-8,z,'dark azure',TURN if x<0 else ID)
        for z in (-15,15):
            g.rect('3022' if x<0 else '3795',x,-8,z,'black')
    for x in range(-36,37,8):
        for z in (-15.5,15.5):
            g.rect('4162',x,-16,z,'black')
    for x in (-39.5,39.5):
        for z in (-11,-3,5):
            g.rect('4162',x,-16,z,'black',TURN)
        g.rect('6636',x,-16,12,'black',TURN)


def landscape(g):
    import random
    rng=random.Random(18)
    for x in range(-36,37,4):
        for z in (-12,-8,8,12):
            if abs(x)<28 and not (-14<x<6 and z>=8):
                c=rng.choice(['dark azure','dark azure','medium azure','blue'])
                if (x,z) in [(-20,12),(12,-12),(16,8)]: c='white'
                g.rect('87079',x,-16,z,c)
    for x,z in [(-14,6.5),(-10,14.5),(10,6.5),(14,14.5),(2,-6.5),(-6,-14.5),(6,-6.5),(-18,-14.5)]:
        g.rect('3069b',x,-16,z,'white')
    for x,z in [(-22,6.5),(-14,-6.5),(14,-14.5),(22,14.5),(4,6.5)]:
        g.rect('2431',x,-16,z,'medium azure')
    for side in (-1,1):
        for xx in (31,35):
            for zz in (-11,-7,7,11):
                g.rect('3020',side*xx,-16,zz,'olive green')
                if abs(zz)==11:
                    g.rect('3039',side*xx,-40,zz+(.5 if zz<0 else -.5),'dark tan',ID if zz<0 else spin(UP,180))
    for side in (-1,1):
        for xx,zz in [(32.5,6.5),(36.5,-6.5)]:
            stem=g.rect('3005',side*xx,-40,zz,'dark green')
            g.a.attach('2423',to=stem.stud[0],by=('tube',1),orient=spin(UP,180) if zz>0 else ID,color='dark green')


def bridge(g):
    for side in (-1,1):
        # Separate masonry piers, with wide footings and narrow shafts.
        for cx in (21,35):
            for xx in (cx-2,cx,cx+2):
                for zz in (-4,-2,0,2,4):
                    g.rect('3022',side*xx,-16,zz,'dark bluish gray')
            for course in range(7):
                yy=-40-24*course
                for xx in (cx-1,cx+1):
                    for zz in (-3,-1,1,3):
                        c='light bluish gray' if (course+int(zz))%3 else 'dark bluish gray'
                        g.rect('3003',side*xx,yy,zz,c)
        # Upper beams and the deck stop at a genuine open middle.
        for zz in (-6,-4,-2,0,2,4,6):
            for cx,stem in [(18,'3001'),(25,'3006'),(35,'3006')]:
                g.rect(stem,side*cx,-208,zz,'dark bluish gray')
            for cx,stem in [(17,'3795'),(25,'3832'),(35,'3832')]:
                deck=g.rect(stem,side*cx,-216,zz,'light bluish gray')
                if cx==17 and zz in (-6,0,6):
                    edge=deck.hole.near((side*290,-208,20*(zz+.5)))
                    g.a.attach('3665',to=edge,by=('stud',0),orient=spin(UP,90 if side>0 else -90),color='dark bluish gray')
        # Asphalt, lane dashes, curb, and a clear paw anchoring zone.
        for xx in range(21,40,2):
            for zz in (-5,-3,3,5):
                g.rect('3068b',side*xx,-224,zz,'dark bluish gray')
            for zz in (-1.5,-.5,.5,1.5):
                c='white' if zz==.5 and xx in (23,29,35) else 'dark bluish gray'
                piece='3023' if side<0 and xx==21 and abs(zz)==1.5 else '3069b'
                g.rect(piece,side*xx,-224,zz,c)
        for zz in (-6.5,6.5):
            for xx in range(16,40,4):
                g.rect('3710',side*xx,-224,zz,'light bluish gray')
            for xx in (22.5,26.5,30.5,34.5,38.5):
                g.rect('3005',side*xx,-248,zz,'light bluish gray')
            g.rect('3023',side*39,-224,zz,'light bluish gray')
            for xx in (25,31,37):
                g.rect('3666',side*xx,-256,zz,'light bluish gray')
                g.rect('6636',side*xx,-264,zz,'light bluish gray')
        # Uneven slabs and exposed dark reinforcement at the torn ends.
        for xx,zz,stem in [(14,-.5,'3023')]:
            g.rect(stem,side*xx,-224,zz,'light bluish gray')
        for zz in (-6.5,6.5):
            g.rect('3005',side*14.5,-248,zz,'dark bluish gray')
            g.rect('54200',side*14.5,-248,zz,'light bluish gray')
    # A striped safety barrier explains why the ordinary bus is waiting.
    for zz in (-1.5,1.5):
        g.rect('3005',-20.5,-248,zz,'dark bluish gray')
    bar=g.rect('3710',-20.5,-256,0,'white',TURN)
    for i,zz in enumerate((-1.5,-.5,.5,1.5)):
        g.rect('3070b',-20.5,-264,zz,'red' if i%2 else 'white')


def paws(g):
    for side in (-1,1):
        for z in (-3,3):
            g.rect('3032',side*17,-224,z,FUR)
            # Four rounded toes on each paw; claws curl over the broken edge.
            for zz in (z-1.5,z-.5,z+.5,z+1.5):
                mount=g.rect('87087',side*14.5,-248,zz,FUR,spin(UP,-90 if side>0 else 90))
                g.a.attach('3070b',to=mount.open[0],by=('hole',0),color='tan')
                g.rect('54200',side*14.5,-248,zz,FUR,spin(UP,-90 if side>0 else 90))
            for xx in (16,18):
                g.rect('3001',side*xx,-248,z,FUR,TURN)
            g.rect('3010',side*19.5,-248,z,FUR,TURN)
            g.rect('3001',side*16,-272,z,BROWN,TURN)
            g.rect('3020',side*16,-280,z,FUR,TURN)


def cat(g):
    # Strong two-layer chassis; seats sit below the generous window openings.
    for xx in (-12,-4,4,12):
        for zz in (-4,-2,0,2,4):
            g.rect('3034',xx,-288,zz,FUR)
    for zz in (-3,3):
        g.rect('3031',18,-288,zz,FUR)
    g.rect('3020',18,-288,0,FUR)
    for xx,stem in [(-14,'3020'),(-8,'3035'),(0,'3035'),(8,'3035'),(16,'3035')]:
        if xx==-14:
            for zz in (-4,-2,0,2,4):
                g.rect(stem,xx,-296,zz,FUR)
        else:
            for zz in (-3,1):
                g.rect(stem,xx,-296,zz,FUR)
            g.rect('3034',xx,-296,4,FUR)
    # Complete lower belly and two rows of five large, unglazed windows.
    for zz in (-4.5,4.5):
        for xx in (-12,-4,4,12):
            g.rect('3008',xx,-320,zz,FUR)
        for xx in (-12,-6,0,6,12):
            g.rect('60594',xx,-392,zz,'tan')
        for xx in (-15,-9,-3,3,9,15):
            for yy in (-344,-368,-392):
                if xx==-15 and zz==4.5 and yy==-368:
                    for x1 in (-15.5,-14.5):
                        g.rect('87087',x1,yy,zz,STRIPE,spin(UP,180))
                else:
                    g.rect('3004',xx,yy,zz,STRIPE)
    # Rear wall and the head connection.
    for xx in (-15.5,15.5):
        for yy in (-320,-344,-368,-392):
            for zz in (-3,-1,1,3):
                g.rect('3004',xx,yy,zz,FUR,TURN)
    palette=[('red','dark blue'),('medium blue','dark tan'),('lime','dark bluish gray'),('white','dark blue'),('orange','black')]
    for side in (-1,1):
        for i,xx in enumerate((-12,-6,0,6,12)):
            seat=g.rect('3022',xx,-304,side*1,'dark red',ID if side<0 else spin(UP,180))
            for yy in (-328,-352):
                g.rect('3004',xx,yy,side*.5,'dark red')
            shirt,pants=palette[i]
            f,sole,_=figure('Passenger_%s_%s'%(side,i),shirt,pants,sitting=True,arms=(180,180),head_yaw=-25 if side>0 else 25)
            g.a.attach(f,to=seat.stud[0],by=sole,orient=ID if side<0 else spin(UP,180))
    # Eaves bind the frame, and repeated curved shells make the striped back.
    for xx in (-12,-4,4,12):
        for zz in (-4,-2,0,2,4):
            g.rect('3034',xx,-400,zz,FUR)
    for xx in range(-15,16,2):
        c=BROWN if xx%6==3 else FUR
        for zz,rot in [(-3,spin(UP,180)),(3,ID)]:
            g.rect('93606',xx,-424,zz,c,rot)
        for yy in (-408,-416,-424):
            g.rect('3022',xx,yy,0,c)
        g.rect('3068b',xx,-432,0,c)
    # Big head, upright on the front quarter of the chassis.
    for yy in (-320,-344,-368,-392,-416,-440):
        for xx in (17,19):
            for zz in (-3,-1,1,3):
                if xx==19 and yy in (-320,-440):
                    # Outer face studs; leave inner columns for plain bricks.
                    for z1 in (zz-.5,zz+.5):
                        g.rect('87087',19.5,yy,z1,FUR,TURN)
                        g.rect('3005',18.5,yy,z1,FUR)
                else:
                    g.rect('3003',xx,yy,zz,BROWN if xx==17 and abs(zz)==3 and yy in (-344,-368,-392,-416) else FUR)
    # Native 8x8 plate turned upright, attached to the lower-right face stud.
    anchor=g.studs[Grid.key((400,-310,70),(-1,0,0))]
    panel=g.a.attach('41539',to=anchor,by=('hole',55),orient=FACE,color=FUR)
    # Find panel studs by position, so all decoration remains exactly seated.
    def front(stem, y, z, col, orient=FACE, by=None):
        t=panel.stud.near((408,y,z))
        return g.a.attach(stem,to=t,by=by or ('hole',0),orient=orient,color=col)
    for z in (-50,50):
        stalk=front('6141',-410,z,FUR,by=('tube',0))
        stalk=g.a.attach('6141',to=stalk.stud[0],by=('tube',0),orient=FACE,color=FUR)
        eye=g.a.attach('43898',to=stalk.stud[0],by=('tube',0),orient=FACE,color='yellow')
        g.a.attach('3069b',to=eye.open[0],by=('hole',1),orient=FACE,color='black')
    # Nose and moustache; the mouth is a broad curved mosaic of individual teeth.
    front('3069b',-370,-10,'black',FACE@TURN)
    for z in (-60,40):
        front('63864',-370,z,STRIPE,FACE@TURN)
    for yy in (-350,-330,-310):
        for zz in (-70,-50,-30,-10,10,30,50,70):
            if yy==-350:
                col='black' if abs(zz)==70 else 'white'
            elif yy==-330:
                col='black' if abs(zz)==70 else 'white'
            else:
                col=FUR if abs(zz)==70 else ('black' if abs(zz)==50 else 'white')
            front('3070b',yy,zz,col)
    # Tall pointed ears, with warm pink inset faces.
    for zz in (-3,3):
        g.rect('3004',18.5,-464,zz,BROWN,TURN)
        for z1 in (zz-.5,zz+.5):
            ear=g.rect('87087',19.5,-464,z1,BROWN,TURN)
            g.a.attach('54200',to=ear.open[0],by=('hole',0),color='dark pink')
        g.rect('3688',19,-512,zz,BROWN)
    # A curled tail built with sideways plates, braced onto the rear pillar.
    horizontal=spin((1,0,0),-90)
    vertical=horizontal@TURN
    root=g.studs[Grid.key((-310,-358,100),(0,0,-1))]
    stem=g.a.attach('3034',to=root,by=('hole',13),orient=horizontal,color=FUR)
    shaft=g.a.attach('3020',to=stem.stud[0],by=('hole',6),orient=vertical,color=STRIPE)
    bend=g.a.attach('4032a',to=shaft.stud.near((-450,-438,116)),by=('hole',1),orient=horizontal,color=FUR)
    crown=g.a.attach('4032a',to=bend.stud.near((-430,-458,124)),by=('hole',1),orient=horizontal,color=BROWN)
    tip=g.a.attach('4032a',to=crown.stud.near((-410,-458,132)),by=('hole',0),orient=horizontal,color=FUR)
    g.a.attach('15535',to=tip.stud[0],by=('hole',0),orient=horizontal,color=FUR)
    for xx,c in [(-19,BROWN),(-17,FUR),(-15,FUR)]:
        g.a.attach('3068b',to=stem.stud.near((xx*20-10,-378,108)),by=('hole',0),orient=horizontal,color=c)
    g.a.attach('3068b',to=shaft.stud.near((-450,-418,116)),by=('hole',0),orient=horizontal,color=BROWN)
    g.a.attach('3069b',to=shaft.stud.near((-450,-378,116)),by=('hole',0),orient=horizontal,color=FUR)


def road_bus(g):
    # A conventional bus has wheel arches and a smaller passenger cabin.
    for x in (-31.5,-24.5):
        axle=g.rect('2926',x,-254,0,'black',TURN)
        for idx in (0,1):
            wheel=g.a.attach('6014b',to=axle.hinge[idx],by=('hinge',0),color='light bluish gray')
            g.a.attach('6015',to=wheel.fixed[0],by=('fixed',0),color='black')
    g.rect('3029',-28,-262,0,'black')
    for x in (-31,-25):
        for z in (-1,1):
            for y in (-270,-278):
                g.rect('3795',x,y,z,'black')
    for x in (-31,-25):
        for z in (-2.5,2.5):
            g.rect('3666',x,-286,z,'dark turquoise')
    for x in (-33.5,-22.5):
        g.rect('3710',x,-286,0,'dark turquoise',TURN)
    driver,sole,_=figure('Road_bus_driver','medium blue','dark blue',sitting=True,arms=(240,120))
    g.a.attach(driver,to=g.studs[Grid.key((-510,-278,-10),(0,1,0))],by=sole,orient=TURN)
    for z in (-2.5,2.5):
        for x in (-32,-28,-24):
            g.rect('3010',x,-310,z,'dark turquoise')
        for x in (-32,-30,-28,-26,-24):
            g.rect('60592',x,-358,z,'white')
    for x in (-33.5,-22.5):
        for z in (-1,1):
            if x != -22.5:
                g.rect('3004',x,-310,z,'dark turquoise',TURN)
            for y in (-334,-358):
                g.rect('3004',x,y,z,'trans light blue',TURN)
        for z in (-2.5,2.5):
            for y in (-334,-358):
                g.rect('3005',x,y,z,'white')
    g.rect('3028',-28,-366,0,'white')
    for x in (-32,-28,-24):
        for z in (-2,0,2):
            g.rect('87079',x,-374,z,'white')
    for z in (.5,):
        g.rect('3005',-22.5,-310,z,'dark turquoise')
    for z in (-1.5,1.5):
        h=g.rect('87087',-22.5,-310,z,'dark turquoise',TURN)
        g.a.attach('6141',to=h.open[0],by=('tube',0),color='trans yellow')
    h=g.rect('87087',-22.5,-310,-.5,'dark turquoise',TURN)
    g.a.attach('3069b',to=h.open[0],by=('hole',0),orient=FACE@TURN,color='light bluish gray')


def fishermen(g):
    # The hull is fastened discreetly to a blue stud at the waterline.
    for x in (-13.5,-7.5):
        g.rect('3024',x,-16,10.5,'dark azure')
    boat=g.rect('2551',-10,-32,12,'dark red',TURN)
    for i,x in enumerate((-13,-7)):
        seat=g.rect('4079',x,-40,12,'dark tan',TURN)
        f,sole,hands=figure('Fisherman_%d'%i,'dark blue' if i==0 else 'sand green','dark tan',head='3626bpa3' if i==0 else '3626bp01',hat='61506',sitting=True,arms=(240,120) if i==0 else (280,80),look_up=20)
        if i==0:
            f.attach('2614',to=hands[0].clip[0],by=('bar',1),flip=False,color='black')
        # The second fisherman raises both hands toward the impossible sight.
        g.a.attach(f,to=seat.stud[0],by=sole,orient=TURN)


def build():
    model=Assembly('The_Impossible_Crossing')
    g=Grid(model)
    base(g)
    landscape(g)
    bridge(g)
    paws(g)
    cat(g)
    road_bus(g)
    fishermen(g)
    return model

if __name__=='__main__':
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=35,el=12,width=1800,height=1100)
