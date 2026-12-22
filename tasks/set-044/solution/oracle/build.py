"""KNOCKOUT! A brick-built tabletop robot boxing toy."""
from functools import lru_cache
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, parts, view

RY = lambda a: spin(UP, a)
FACE = spin((1, 0, 0), 90)
BACK = spin((1, 0, 0), -90)

@lru_cache(None)
def native(stem, typ):
    return tuple(connectors(stem, typ))

class Builder:
    """Place on exact existing studs, retaining authored joints for validation."""
    def __init__(self, title):
        self.model = Assembly(title)
        self.studs = {}
    @staticmethod
    def key(p, axis):
        return tuple(round(v, 6) for v in (*p, *axis))
    def remember(self, part):
        for typ in ('stud', 'open'):
            for c in getattr(part, typ):
                self.studs[self.key(c.at, c.axis)] = c
        return part
    def put(self, stem, x=0, y=0, z=0, color='yellow', rot=ID, free=False):
        pose = move(x, y, z) @ rot
        for typ in ('hole', 'tube'):
            for c in native(stem, typ):
                k = self.key(pose(c.at), rot.dir(c.axis))
                if k in self.studs:
                    p = self.model.attach(stem, to=self.studs[k], by=(typ, c.index), orient=rot, color=color)
                    return self.remember(p)
        if not free:
            raise ValueError(f'No stud under {stem} at {(x,y,z)}')
        return self.remember(self.model.add(stem, pose=pose, color=color))
    def attach(self, stem, **kwargs):
        return self.remember(self.model.attach(stem, **kwargs))


def robot(body_color, popped=False):
    b = Builder(('Blue: sprung head' if popped else 'Red: straight punch'))
    foot = None
    for x in (-40,40):
        p = b.put('3020', x,-8,0,'black',RY(90),free=True)
        if foot is None: foot = p.hole[0]
        b.put('3001',x,-32,0,body_color,RY(90))  # broad 2x4 boot
        for z in (-30,30):
            b.put('3069b',x,-40,z,body_color)
        b.put('6143',x,-56,0,'dark bluish gray')
        b.put('4032a',x,-64,0,'light bluish gray')
        b.put('6143',x,-88,0,body_color)
    b.put('3032',0,-96,0,'black')
    for z in (-20,20):
        b.put('2456',0,-120,z,body_color)
    # A belt with a front grille, and a SNOT instrument panel.
    for x in (-40,0,40):
        b.put('11211',x,-144,-30,body_color)
    b.put('3009',0,-144,-10,body_color)
    b.put('3009',0,-144,10,body_color)
    for x in (-40,0,40):
        b.put('11211',x,-144,30,body_color,RY(180))
    for z in (-20,20):
        b.put('2456',0,-168,z,body_color)
    b.put('3035',0,-176,0,body_color)
    # Chest panel, raised buttons, and cooling slots.
    b.put('3031',0,-144,-48,'black',FACE)
    for x in (-30,30):
        for yy in (-174,-154,-134,-114):
            b.put('3070b',x,yy,-56,'dark bluish gray',FACE)
    b.put('3069b',0,-174,-56,body_color,FACE)
    b.put('2412b',0,-114,-56,'light bluish gray',FACE)
    b.put('3069b',0,-134,-56,'light bluish gray',FACE)
    for x,col in [(-10,'trans yellow'),(10,'trans bright green')]:
        b.put('98138',x,-154,-56,col,FACE)
    b.put('3020',0,-144,48,'black',BACK)
    for x in (-20,20):
        for yy in (-154,-134):
            b.put('2412b',x,yy,56,'light bluish gray',BACK)
    # Broad shoulders. One blue guard is lowered to clear the incoming punch.
    for x in (-60,60):
        low = popped and x == 60
        if low:
            # The lower guard mounts to the outer front chest stud.
            holder = next(c for c in b.studs.values() if c.type == 'open' and c.at == (50.0,-134.0,-40.0))
        else:
            b.put('3003',x,-200,0,body_color)
            holderpart = b.put('11211',x,-200,-30,body_color)
            b.put('3021',x,-208,-10,body_color,RY(90))
            b.put('26603',x,-216,-10,body_color,RY(90))
            holder = holderpart.open[0]
        disk = b.attach('4032a',to=holder,by=('hole',0),orient=FACE,color='light bluish gray')
        # All arm pieces follow the outward stud axis of the shoulder disc.
        lengths = 3 if (not popped and x == -60) else 1
        arm = disk
        for n in range(lengths):
            arm = b.attach('6143',to=arm.stud[0],by=('hole',0),orient=FACE,
                           color=('dark bluish gray' if n == 0 else body_color))
        cuff = b.attach('3022',to=arm.stud[0],by=('hole',0),orient=FACE,color='black')
        glove = b.attach('3002',to=cuff.stud[0],by=('hole',0),orient=FACE,color=body_color)
        cap = b.attach('3021',to=glove.stud[0],by=('hole',0),orient=FACE,color=body_color)
        # Six smooth knuckle tiles make the fists read as padded blocks.
        for stud in cap.stud:
            b.attach('3070b',to=stud,by=('hole',0),orient=FACE,color=body_color)
    for xx in (-30,30):
        for zz in (-30,-10,10,30):
            b.put('3070b',xx,-184,zz,body_color)
    for xx in (-10,10,-70,-50,50,70):
        for zz in ((-30,30) if abs(xx)==10 else (30,)):
            b.put('3070b',xx,-184,zz,body_color)
    if popped:
        for xx in (50,70):
            for zz in (-30,-10,10):
                b.put('3070b',xx,-184,zz,body_color)
    # Collar and either a compressed or extended piston.
    b.put('6143',0,-200,0,'dark bluish gray')
    b.put('4032a',0,-208,0,'light bluish gray')
    jumper=b.put('87580',0,-216,0,'light bluish gray')
    tip=jumper.open[0]
    if popped:
        for yy in (-240,-264,-288,-312):
            rod=b.put('3062b',0,yy,0,'light bluish gray')
            tip=rod.open[0]
    helmet, mount=robot_head(body_color)
    b.model.attach(helmet,to=tip,by=mount,orient=RY(20 if popped else -20))
    return b.model, foot


def robot_head(body_color):
    b=Builder(body_color+' helmet')
    plate=b.put('3031',0,-8,0,body_color,free=True)
    headbase = -8
    for yy in (headbase-24,headbase-48):
        for x in (-20,20):
            b.put('11211',x,yy,-30,body_color)
        if yy == headbase-24:
            b.put('3003',0,yy,0,body_color)
            for sx in (-1,1):
                b.put('11211',sx*30,yy,0,body_color,RY(sx*90))
        else:
            b.put('3001',0,yy,0,body_color)
        b.put('3010',0,yy,30,body_color)
    b.put('3031',0,headbase-56,0,body_color)
    for x in (-20,20):
        for z in (-20,20):
            b.put('3068b',x,headbase-64,z,body_color)
    eye_y = headbase-48
    for x in (-20,20):
        eye = b.put('3022',x,eye_y,-48,'white',FACE)
        b.put('3069b',x,eye_y-10,-56,body_color,FACE)
        pupil_x = x + (10 if x < 0 else -10)
        b.put('98138',pupil_x,eye_y+10,-56,'black',FACE)
        b.put('3070b',x + (-10 if x < 0 else 10),eye_y+10,-56,'white',FACE)
    mouth_y = headbase-14
    b.put('3710',0,mouth_y,-48,'black',FACE)
    for x in (-20,20):
        b.put('2412b',x,mouth_y,-56,'light bluish gray',FACE)
    # Round ear discs and dark screw centres articulate the helmet silhouette.
    for sx in (-1,1):
        er=spin((0,0,1),sx*90)
        b.put('4032a',sx*48,headbase-24,0,'light bluish gray',er)
        b.put('15535',sx*56,headbase-24,0,'dark bluish gray',er)
    return b.model, plate.tube.near((0,0,0))


def ring_posts(b):
    clips = {}
    for sx in (-1,1):
        for sz in (-1,1):
            x,z = sx*180,sz*180
            b.put('3022',x,-8,z,'black')
            y=-8
            for tier in range(3):
                # Each tier is two bricks tall, with real 3 mm hose clips.
                for _ in range(2):
                    y -= 24
                    b.put('3003',x,y,z,'yellow')
                y -= 8
                # Horizontal rope anchor on the outside Z face.
                a = b.put('61252',sx*170,y,sz*190,'yellow',RY(180 if sz>0 else 0))
                # Vertical rope anchor on the outside X face, on a separate corner stud.
                c = b.put('61252',sx*190,y,sz*170,'yellow',RY(-90 if sx<0 else 90))
                clips[sx,sz,tier,'x']=a.clip[0]
                clips[sx,sz,tier,'z']=c.clip[0]
                # Fill the two remaining stud positions to make a complete post course.
                b.put('3024',sx*170,y,sz*170,'yellow')
                b.put('3024',sx*190,y,sz*190,'yellow')
            b.put('3068b',x,y-8,z,'yellow')
    for tier in range(3):
        for sz in (-1,1):
            target = clips[-1,sz,tier,'x']
            # 17L rigid hoses have a full-length bar connector.
            # Each corner clip grips an end of the slender red rope.
            rope = b.attach('76270',to=target,by=('bar',0),orient=spin((0,0,1),-90),
                            slide=(-170 if sz<0 else 170),color='red')
        for sx in (-1,1):
            target = clips[sx,-1,tier,'z']
            b.attach('76270',to=target,by=('bar',0),orient=FACE,
                     slide=(-170 if sx>0 else 170),color='red')


def control_pod(b, side, col):
    xc = side*340
    b.put('3035',side*320,32,0,'black',RY(90),free=True)
    b.put('3034',side*380,32,0,'black',RY(90),free=True)
    for x in (side*300,side*340,side*380):
        for z in (-60,-20,20,60):
            b.put('3003',x,8,z,'yellow')
    # Two long plates overlap the main deck by two studs, anchoring the pod.
    for z in (-60,60):
        b.put('3020',side*280,-8,z,'yellow')
        for xx in (250,270,290):
            for zz in (z-10,z+10):
                b.put('3070b',side*xx,-16,zz,'yellow')
    b.put('3036',xc,0,0,'yellow',RY(90))
    for z in (-40,40):
        b.put('3022',xc,-8,z,'black')
        b.put('60474',xc,-16,z,'black')
        b.put('6143',xc,-40,z,col)
        b.put('87580',xc,-48,z,col)
        b.put('3960',xc,-64,z,col)
        b.put('98138',xc,-72,z,col)
    for x in (side*290,side*390):
        for z in (-70,-50,-30,-10,10,30,50,70):
            if abs(x)==290 and abs(z) in (50,70): continue
            b.put('3070b',x,-8,z,'yellow')


def build():
    b=Builder('KNOCKOUT! Robot Boxing')
    # 28x24 deck; bottom plates, staggered brick courses and crosswise top
    # plates interlock the chassis in both horizontal directions.
    left=-280
    for width,stem in [(8,'41539'),(8,'41539'),(8,'41539'),(4,'3035')]:
        for z in (-160,0,160):
            b.put(stem,left+width*10,32,z,'black', ID if width==8 else RY(90),free=True)
        left+=width*20
    left=-280
    for width in [2]+[4]*6+[2]:
        for z in range(-220,221,40):
            if abs(z)==220 and left+width*10 in (-40,40):
                centre=left+width*10
                b.put('3010',centre,8,210 if z>0 else -210,'yellow')
                for off in (-20,20):
                    b.put('11211',centre+off,8,230 if z>0 else -230,'yellow',RY(180 if z>0 else 0))
            else:
                b.put('3003' if width==2 else '3001',left+width*10,8,z,'yellow')
        left+=width*20
    zz=-240
    for length in [2]+[4]*5+[2]:
        for x in range(-260,261,40):
            b.put('3022' if length==2 else '3020',x,0,zz+length*10,'yellow',RY(90))
        zz+=length*20
    # Silver printed letters form a compact two-line fascia on both sides.
    for side in (-1,1):
        panelrot=FACE if side<0 else BACK
        lettersrot=FACE if side<0 else BACK @ RY(180)
        b.put('3034',0,8,side*248,'black',panelrot)
        for xx,letter in zip(range(-70,71,20),'knockout'):
            b.put('3070bpt'+letter,xx*(-side),-2,side*256,'black',lettersrot)
        for xx,letter in zip(range(-50,51,20),'robots'):
            b.put('3070bpt'+letter,xx*(-side),18,side*256,'black',lettersrot)
        b.put('3070b',-70*(-side),18,side*256,'red',lettersrot)
        b.put('3070b',70*(-side),18,side*256,'blue',lettersrot)
    # Leave the exact stud footprints of the boots and corner posts exposed.
    for x in range(-260,261,40):
        for z in range(-220,221,40):
            post=abs(x)==180 and abs(z)==180
            boot=abs(x) in (100,140) and abs(z) in (20,60)
            if post or boot or (abs(x)==260 and abs(z)==60): continue
            c='yellow'
            if abs(x)<=140 and abs(z)<=140: c='bright light yellow'
            if (abs(x)==140 and abs(z)<=140) or (abs(z)==140 and abs(x)<=140): c='white'
            b.put('3068b',x,-8,z,c)
    for sx in (-1,1):
        for xx in (90,110,130,150):
            for zz in (-70,-10,10,70):
                b.put('3070b',sx*xx,-8,zz,'bright light yellow')
    ring_posts(b)
    control_pod(b,-1,'red')
    control_pod(b,1,'blue')
    for col,xx,angle,popped in [('red',-120,90,False),('blue',120,-90,True)]:
        unit,root=robot(col,popped)
        # Seat a whole robot on its boot's underside connector.
        desired=move(xx,0,0) @ RY(angle)
        p=desired(root.at)
        target=b.studs[b.key(p,desired.dir(root.axis))]
        b.model.attach(unit,to=target,by=root,orient=RY(angle))
    return b.model

if __name__ == '__main__':
    model=build()
    assert 400 <= len(parts(model)) <= 4000
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=10,el=24)
