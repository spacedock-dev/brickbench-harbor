"""Skyfang Fortress: a hovering turtle-headed castle display model."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, parts, check, view
import random

FRONT = spin((1, 0, 0), 90)

def key(p):
    return tuple(round(float(v), 6) for v in p)

class Grid:
    """Place grid-aligned pieces by an actual receiving stud, retaining authored joins."""
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}

    def register(self, p):
        for t in ('stud', 'open'):
            for c in p.connectors(t):
                if abs(c.axis[1] - 1) < 1e-7:
                    self.studs[key(c.at)] = c
        return p

    def put(self, stem, x, y, z, color, rot=ID, foundation=False):
        pose = move(x * 20, y, z * 20) @ rot
        for t in ('hole', 'tube'):
            for i, c in enumerate(connectors(stem, t)):
                q = pose(c.at)
                target = self.studs.get(key(q))
                if target is not None:
                    p = self.a.attach(stem, to=target, by=(t, i), orient=rot, color=color)
                    if max(abs(a-b) for a,b in zip(p.pose.t, pose.t)) > 1e-6:
                        raise ValueError(f'Unexpected seating of {stem}: {p.pose.t} vs {pose.t}')
                    return self.register(p)
        if not foundation:
            raise ValueError(f'No support for {stem} at {(x,y,z)}')
        return self.register(self.a.add(stem, pose=pose, color=color))

    def stud(self, x, y, z):
        return self.studs[key((20*x, y, 20*z))]

    def lawn(self, x, z):
        return self.studs.get(key((20*x,-40,20*z)),self.stud(x,-32,z))

    def layer(self, cells, y, kind, colors, alternate=False, foundation=False):
        # Alternating long-brick directions tie the seams of the previous course.
        shapes = ([(2,3),(2,2),(1,2),(1,1)] if alternate else
                  [(3,2),(2,2),(2,1),(1,1)])
        ids = {'plate': {(3,2):'3021',(2,3):'3021',(4,2):'3020',(2,4):'3020',(2,2):'3022',
                         (2,1):'3023',(1,2):'3023',(1,1):'3024'},
               'brick': {(3,2):'3002',(2,3):'3002',(4,2):'3001',(2,4):'3001',(2,2):'3003',
                         (2,1):'3004',(1,2):'3004',(1,1):'3005'}}
        todo = set(cells)
        n = 0
        while todo:
            x,z = min(todo, key=lambda p:(p[1],p[0]))
            for w,d in shapes:
                block = {(xx,zz) for xx in range(x,x+w) for zz in range(z,z+d)}
                if block <= todo:
                    rot = spin(UP,90) if d>w else ID
                    col = colors[(n*7 + x*3 + z) % len(colors)] if isinstance(colors,(list,tuple)) else colors
                    self.put(ids[kind][(w,d)],x+w/2,y,z+d/2,col,rot,foundation)
                    todo -= block
                    n += 1
                    break


def rect(x0,x1,z0,z1):
    return {(x,z) for x in range(x0,x1) for z in range(z0,z1)}


def make_plumber():
    fig = Assembly('Plumber looking skyward')
    hips = fig.add('3815b', pose=spin((1,0,0),-14), color='blue')
    right = fig.attach('3816c',to=hips.hinge[0],by=('hinge',0),orient=ID,color='blue')
    fig.attach('3817c',to=hips.hinge[1],by=('hinge',0),orient=ID,color='blue')
    torso = fig.attach('973p7w',to=hips.fixed[1],by=('fixed',0),color='red')
    for arm,side,angle in [('3818',0,205),('3819',1,125)]:
        a = fig.attach(arm,to=torso.hinge[side],by=('hinge',0),yaw=angle,color='red')
        fig.attach('3820',to=a.hinge[1],by=('hinge',0),color='white')
    head = fig.attach('3626bpa3',to=torso.pin[0],by=('socket',0),yaw=-30,color='light nougat')
    fig.attach('93219',to=head.open[0],by=('tube',0),color='red')
    return fig, right.hole[2]


def make_tower(height=6):
    a = Assembly('Spiked round tower '+str(height))
    g = Grid(a)
    base = g.put('60474',0,0,0,'dark bluish gray',foundation=True)
    y = 0
    for j in range(height):
        y -= 24
        g.put('6222',0,y,0,'black')
        if j in (1,height-2):
            y -= 8
            g.put('60474',0,y,0,'dark bluish gray')
    y -= 8
    rim = g.put('60474',0,y,0,'dark bluish gray')
    crown = g.put('3942c',0,y-48,0,'black')
    a.attach('24482',to=crown.open[0],by=('post',0),color='flat silver')
    for x,z in [(-1.5,-.5),(1.5,.5),(-.5,1.5),(.5,-1.5)]:
        point = a.attach('4589',to=g.stud(x,y,z),by=('tube',0),color='black')
        a.attach('88695',to=point.open[0],by=('post',0),color='flat silver')
    return a, base.hole[0]


def build():
    scene = Assembly('SKYFANG FORTRESS')
    g = Grid(scene)
    rng = random.Random(27)

    # Small, irregular island, with staggered rock and grass courses.
    island = set()
    rows = [(-12,-8,8),(-10,-10,10),(-8,-12,12),(-6,-12,12),
            (-4,-12,12),(-2,-12,12),(0,-12,12),(2,-10,10),(4,-10,10),(6,-6,6)]
    for z,lo,hi in rows:
        island |= rect(lo,hi,z,z+2)
    g.layer(island,0,'plate','dark brown',foundation=True)
    g.layer(island,-24,'brick',['dark tan','dark brown','reddish brown'],alternate=True)
    g.layer(island,-32,'plate',['green','green','green','bright green'],alternate=False)

    # Shallow grass terraces also tie the staggered island courses together.
    g.put('3031',0,-40,-3,'green')
    g.put('3031',8,-40,3,'green')
    g.put('3034',0,-40,6,'green')

    # Rearward transparent columns leave the silhouette suspended above the lawn.
    for x in (-2,2):
        for y in range(-56,-177,-24):
            g.put('3003',x,y,4,'trans clear')
    # Continuous raft under the head; overhung jaw and rounded stepped cheeks.
    outline = rect(-7,7,-3,7) | rect(-4,4,-7,-3)
    outline -= rect(-7,-5,5,7) | rect(5,7,5,7)
    g.layer(outline,-184,'plate','dark green',alternate=True,foundation=True)
    g.layer(outline,-192,'plate','green',alternate=False)

    # Five sculptural courses. Green crown is behind the yellow muzzle.
    for layer,y in enumerate((-216,-240,-264,-288,-312)):
        body = rect(-7,7,-3,5)|rect(-5,5,5,7)
        if layer in (0,4):
            body -= rect(-7,-5,5,7)|rect(5,7,5,7)
        if layer == 0:
            body &= rect(-6,6,-3,7)
        if layer == 3:
            body -= rect(-7,-5,-3,5)|rect(5,7,-3,5)
        if layer == 4:
            body = rect(-5,5,-3,7)|rect(-6,-5,-2,0)|rect(5,6,-2,0)
        # Front two eye mounting studs occupy existing brick-grid cells.
        eye_cells = {(-4,-3),(3,-3)} if layer==3 else set()
        # Side cheek shaping uses slopes on the outer rows.
        g.layer(body-eye_cells,y,'brick','green',alternate=layer%2==0)
        if layer==3:
            for side in (-1,1):
                for zz in (-2,0,2,4):
                    g.put('3039',side*5.5,y,zz,'green',spin(UP,side*90))
        for x,z in eye_cells:
            holder = g.put('87087',x+.5,y,z+.5,'green')
            eye = scene.attach('3022',to=holder.open[0],by=('hole',0 if x<0 else 2),orient=FRONT,color='white')
            pupil = min(eye.stud,key=lambda c:abs(c.at[0] - (-50 if x<0 else 50))+abs(c.at[1]+278))
            scene.attach('98138',to=pupil,by=('tube',0),orient=FRONT,color='black')
            top = min(eye.stud,key=lambda c:abs(c.at[0] - (-70 if x<0 else 70))+abs(c.at[1]+298))
            spacer=scene.attach('6141',to=top,by=('tube',0),orient=FRONT,color='red')
            scene.attach('63864',to=spacer.stud[0],by=('hole',1),yaw=(-14 if x<0 else 14),color='red')
        if layer <= 2:
            muzzle = rect(-4,4,-7,-3) if layer==0 else (rect(-5,5,-6,-3) if layer==1 else rect(-4,4,-7,-3))
            if layer == 1:
                g.layer(muzzle,-224,'plate','black',alternate=True)
                g.layer(muzzle,-232,'plate','black',alternate=False)
                g.layer(rect(-6,6,-7,-3),-240,'plate','black',alternate=False)
            else:
                mounts = ({(-4,-7),(3,-7),(-2,-7),(1,-7)} if layer==2 else
                          {(-4,-7),(-2,-7),(0,-7),(3,-7)} if layer==0 else set())
                g.layer(muzzle-mounts,y,'brick','yellow',alternate=layer==0)
                for x,z in mounts:
                    holder=g.put('87087',x+.5,y,z+.5,'yellow')
                    if layer==0:
                        if x in (-4,3):
                            scene.attach('11477',to=holder.open[0],by=('hole',1),
                                         orient=FRONT @ spin(UP,90 if x>0 else -90),color='yellow')
                        else:
                            scene.attach('3069b',to=holder.open[0],by=('hole',0),orient=FRONT,color='yellow')
                    else:
                        scene.attach('49668' if x in (-4,3) else '98138',to=holder.open[0],
                                     by=('hole',0) if x in (-4,3) else ('tube',0),orient=FRONT,
                                     color='white' if x in (-4,3) else 'black')
    for side in (-1,1):
        for zz in (-6,-4):
            g.put('3039',side*4.5,-264,zz,'yellow',spin(UP,side*90))
    # Curving brow of the snout: shallow curves slope away towards the lip.
    for x in range(-4,4,2):
        g.put('15068',x+1,-264,-5,'yellow')
    # Organic horns stand in front of the castle, their pointed ends curving out.
    for side in (-1,1):
        x=side*6
        base=g.put('3941',x,-336,-1,'lime')
        taper=scene.attach('3942c',to=base.stud[0],by=('hole',0),orient=ID,color='lime')
        cone=scene.attach('4589',to=taper.open[0],by=('tube',0),color='lime')
        scene.attach('13564',to=cone.open[0],by=('post',0),
                     orient=spin((0,0,1),90) @ spin((1,0,0),side*65),color='lime')

    # Interlocking black castle raft, offset behind the forehead.
    platform=rect(-10,10,1,13)
    g.layer(platform,-320,'plate','black',alternate=False,foundation=True)
    g.layer(platform,-328,'plate','dark bluish gray',alternate=True)
    g.layer(platform,-336,'plate','black',alternate=False)

    # Four corner towers, rear pair taller to frame the central face.
    tower_cells=set()
    for x,z,h in [(-8,3,5),(8,3,5),(-8,11,7),(8,11,7)]:
        tower,foot=make_tower(h)
        target=g.stud(x-1.5,-336,z-.5)
        scene.attach(tower,to=target,by=foot,orient=ID)
        tower_cells |= rect(x-2,x+2,z-2,z+2)

    for x in (-4.5,4.5):
        g.put('3460',x,-344,7,'black',spin(UP,90))

    # Curtain walls: embossed brick texture, lava slit windows, gray coping.
    walls=(rect(-6,6,1,2)|rect(-6,6,12,13)|rect(-10,-9,5,9)|rect(9,10,5,9))
    for j in range(3):
        y=-360-24*j
        for x in range(-6,6,2):
            g.put('98283',x+1,y,12.5,'black')
        if j<2:
            for xx in (-5,-3,3,5):
                g.put('98283',xx,y,1.5,'black')
        else:
            for xx in (-5,5):
                g.put('98283',xx,y,1.5,'black')
            for xx in (-3.5,3.5):
                g.put('3005',xx,y,1.5,'black')
        if j<2:
            for x in (-1.5,.5):
                holder=g.put('87087',x,y,2.5,'dark red')
                scene.attach('2412b',to=holder.open[0],by=('hole',0),orient=FRONT,color='dark bluish gray')
                g.put('3005',x+1,y,2.5,'dark red')
        else:
            g.put('3455',0,y,1.5,'dark bluish gray')
        for x in (-9.5,9.5):
            for z in (6,8):
                g.put('98283',x,y,z,'black',spin(UP,90))
    g.layer(walls,-416,'plate','dark bluish gray')
    for x in range(-6,6,2):
        for z in (1.5,12.5):
            b=g.put('3005',x+.5,-440,z,'black')
            spike=scene.attach('4589',to=b.stud[0],by=('tube',0),color='flat silver')
    for x in (-9.5,9.5):
        for z in (5.5,7.5):
            b=g.put('3005',x,-440,z,'black')
            scene.attach('4589',to=b.stud[0],by=('tube',0),color='flat silver')

    # Raised central keep. Its facade becomes a second snarling, horned face.
    keep=rect(-4,4,4,10)
    for j in range(9):
        y=-360-j*24
        mounts=set()
        if j==7: mounts={(-3,4),(2,4)}
        if j==6: mounts={(x,4) for x in range(-3,3)}
        g.layer(keep-mounts,y,'brick','black',alternate=j%2==1)
        for x,z in sorted(mounts):
            holder=g.put('87087',x+.5,y,z+.5,'black')
            if j==6:
                plate=scene.attach('3024',to=holder.open[0],by=('hole',0),orient=FRONT,color='dark red')
                scene.attach('49668' if x in (-3,-2,1,2) else '3070b',
                             to=plate.stud[0],by=('hole',0),orient=FRONT,
                             color='white' if x in (-3,-2,1,2) else 'black')
            elif j==7:
                eye=scene.attach('3022',to=holder.open[0],by=('hole',0 if x<0 else 2),orient=FRONT,color='yellow')
                inward = min(eye.stud,key=lambda c:abs(c.at[0]-(-30 if x<0 else 30))+abs(c.at[1]+518))
                scene.attach('98138',to=inward,by=('tube',0),orient=FRONT,color='black')
                upper = min(eye.stud,key=lambda c:abs(c.at[0]-(-50 if x<0 else 50))+abs(c.at[1]+538))
                spacer=scene.attach('6141',to=upper,by=('tube',0),orient=FRONT,color='red')
                scene.attach('63864',to=spacer.stud[0],by=('hole',1),yaw=(-17 if x<0 else 17),color='red')
    g.layer(keep,-560,'plate','dark bluish gray',alternate=True)
    # A crown of silver thorns and lime fangs emphasizes the monster silhouette.
    for x in (-3,3):
        cone=g.put('3942c',x,-608,5,'lime')
        scene.attach('13564',to=cone.open[0],by=('post',0),
                     orient=spin((0,0,1),90) @ spin((1,0,0),(-1 if x<0 else 1)*50),color='lime')
    for x in (-1.5,.5):
        b=g.put('3062b',x,-584,8.5,'black')
        scene.attach('24482',to=b.open[0],by=('post',0),color='flat silver')
    # Rear spire completes the skyline.
    for y in range(-360,-553,-24):
        g.put('3941',0,y,11,'black')
    mast=g.put('3942c',0,-600,11,'black')
    scene.attach('24482',to=mast.open[0],by=('post',0),color='flat silver')

    # Lawn details: a winding path, flowers, rocks, mushrooms and a green pipe.
    reserved=rect(-8,-3,-11,-6)|rect(-4,4,1,5)|rect(3,7,-9,-5)
    for x,z in [(1,-11),(1,-9),(2,-7),(2,-5),(3,-3)]:
        level=min(g.lawn(x+dx,z+dz).at[1] for dx in (-.5,.5) for dz in (-.5,.5))
        g.put('3068b',x,level-8,z,'tan')
        reserved |= rect(x-1,x+1,z-1,z+1)
    for x,z in [(-9.5,-6.5),(8.5,-7.5),(-8.5,.5),(8.5,3.5),(4.5,-9.5)]:
        stem=scene.attach('3062b',to=g.lawn(x,z),by=('tube',0),color='white')
        cap=scene.attach('4740',to=stem.open[0],by=('tube',0),color='red')
        scene.attach('98138',to=cap.open[0],by=('tube',0),color='white')
        reserved |= rect(int(x)-1,int(x)+2,int(z)-1,int(z)+2)
    for x,z in [(-10.5,-2.5),(10.5,-4.5),(-4.5,6.5),(6.5,4.5)]:
        scene.attach('15279',to=g.lawn(x,z),by=('tube',0),color='green')
        reserved.add((int(x-.5),int(z-.5)))
    for x,z in [(-10,-10),(8,-4),(-8,4),(6,0)]:
        rock=g.put('3039',x,-56,z+.5,'dark bluish gray')
        reserved |= rect(x-1,x+1,z-2,z+1)
    for x,z in rng.sample(sorted(island-reserved),50):
        s=g.lawn(x+.5,z+.5)
        p=scene.attach('6141',to=s,by=('tube',0),color=rng.choice(['green','lime','bright green']))
        if rng.random()<.22:
            scene.attach('6141',to=p.stud[0],by=('tube',0),color=rng.choice(['yellow','white','red']))
    for y in (-56,-80):
        pipe=g.put('3941',5,y,-7,'green')
    rim=g.put('3941',5,-104,-7,'bright green')
    g.put('14769',5,-112,-7,'black')
    plumber,foot=make_plumber()
    scene.attach(plumber,to=g.stud(-5.5,-32,-9.5),by=foot,orient=spin(UP,90))
    return scene

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=24,el=20,width=1500,height=1500)
