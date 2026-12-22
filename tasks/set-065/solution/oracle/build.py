"""A Quiet Voice in the Clover — a connected, brick-built elephant meadow."""
from math import exp
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, parts, check, view

GRAY = 'light bluish gray'


def key(v):
    return tuple(round(float(t), 6) for t in v)


class Builder:
    """Seat authored poses on actual existing connectors, keeping grid offsets exact."""
    def __init__(self, model):
        self.model = model
        self.studs = {}

    def register(self, occurrence):
        for kind in ('stud', 'open'):
            for c in getattr(occurrence, kind):
                self.studs[key(c.at)] = c
        return occurrence

    def put(self, stem, x=0, y=0, z=0, color=GRAY, rotation=ID, foundation=False):
        desired = move(x, y, z) @ rotation
        source = None
        target = None
        for kind in ('hole', 'tube'):
            for c in connectors(stem, kind):
                candidate = self.studs.get(key(desired(c.at)))
                if candidate is not None and key(candidate.axis) == key(desired.dir(c.axis)):
                    source, target = (kind, c.index), candidate
                    break
            if target is not None:
                break
        if target is None:
            if not foundation:
                raise ValueError(f'No support for {stem} at {(x,y,z)}')
            p = self.model.add(stem, pose=desired, color=color)
        else:
            p = self.model.attach(stem, to=target, by=source, orient=rotation, color=color)
            assert key(p.pose.t) == key(desired.t), (stem, p.pose.t, desired.t)
        return self.register(p)


def flower():
    f = Assembly('Clover — slender stem and layered pink florets')
    root = f.add('85861', color='dark green')
    rod = f.attach('87994', to=root.clip[0], by=('bar', 0), orient=ID, slide=25.5, color='green')
    cap = f.attach('85861', to=rod.bar[0], by=('clip', 0), orient=ID, slide=26.5, color='green')
    a = f.attach('5904', to=cap.open[0], by=('tube', 0), color='dark pink')
    b = f.attach('24866', to=a.open[0], by=('tube', 0), yaw=18, color='bright pink')
    f.attach('5904', to=b.open[0], by=('tube', 0), yaw=15, color='light pink')
    return f, root.tube[0]


def picked_flower():
    f = Assembly('One precious clover blossom')
    rod = f.add('87994', color='green')
    cap = f.attach('85861', to=rod.bar[0], by=('clip', 0), orient=ID, slide=26.5, color='green')
    a = f.attach('5904', to=cap.open[0], by=('tube', 0), color='dark pink')
    b = f.attach('24866', to=a.open[0], by=('tube', 0), yaw=18, color='bright pink')
    f.attach('5904', to=b.open[0], by=('tube', 0), yaw=15, color='light pink')
    return f, rod.bar[0]


def flank():
    f = Assembly('Rounded elephant flank')
    g = Builder(f)
    root = g.put('3032', foundation=True)
    for x in (-40, 0, 40):
        g.put('93606', x, -24, 0)
    return f, root.hole[0], next(c for c in root.hole if key(c.at)==(-50.0,8.0,30.0))


def ear():
    e = Assembly('Enormous soft round ear')
    disk = e.add('6177', color=GRAY)
    spacer = e.attach('3022', to=disk.stud[0], by=('hole',0), orient=ID, color=GRAY)
    inner = e.attach('44375a', to=spacer.stud[0], by=('hole', 0), orient=ID, color=GRAY)
    e.attach('14769', to=inner.open[0], by=('hole', 0), orient=ID, color=GRAY)
    # Centre-near underside socket keeps the disk supported close to its centre.
    mate = next(c for c in disk.hole if key(c.at) == (10.0, 8.0, -10.0))
    return e, mate


def trunk():
    """Smooth quarter-circle bricks form the downward bend and inward curl."""
    t=Assembly('Curled trunk holding a clover')
    g=Builder(t)
    root=g.put('3004',0,0,10,rotation=spin(UP,90),foundation=True)
    g.put('5152',50,0,-10,rotation=spin(UP,-90),foundation=True)
    g.put('5152',50,0,-10,foundation=True)
    g.put('3622',100,0,20,rotation=spin(UP,90),foundation=True)
    g.put('85080',80,0,60,rotation=spin(UP,90),foundation=True)
    g.put('78329',40,-8,80)
    g.put('3069b',50,-16,80)
    g.put('98138',80,-16,80)
    for x,z,rot in ((0,-10,spin(UP,90)),(50,-60,ID),(100,-10,spin(UP,90)),
                    (100,50,spin(UP,90))):
        g.put('3023',x,-8,z,rotation=rot)
        g.put('3069b',x,-16,z,rotation=rot)
    for x,z in ((0,20),(100,20)):
        g.put('98138',x,-8,z)
    g.put('6141',0,-16,80)
    g.put('6141',0,-24,80)
    clip=g.put('15712',0,-32,80,rotation=spin(UP,55))
    held,bar=picked_flower()
    t.attach(held,to=clip.clip[0],by=bar,
             orient=spin(UP,55) @ spin((1,0,0),-90))
    anchor=next(c for c in root.hole if key(c.at)==(0.0,24.0,0.0))
    return t,anchor


def elephant():
    e = Assembly('The gentle gray elephant')
    g = Builder(e)
    feet = []
    for x in (-100,100):
        for z in (-40,40):
            foot = g.put('60474', x,-8,z,foundation=True)
            feet.append(foot)
            for y in (-32,-56,-80,-104,-128):
                g.put('87081',x,y,z)
    # A bonded floor spans all four legs.
    for x in (-80,80):
        for z in (-40,40):
            g.put('3035',x,-136,z)
    holders = {}
    # Solid core, with deliberate side-stud bricks at the mounting points.
    for y in (-160,-184,-208,-232):
        for x in range(-150,80,20):
            for z in range(-50,60,20):
                slot = None
                if y == -184 and x in (-130,-10) and abs(z)==50:
                    slot = 'flank'
                if y == -232 and x==-150 and z==10:
                    slot = 'tail'
                if slot:
                    rotation = spin(UP,180) if z>0 else ID
                    if slot=='tail': rotation = spin(UP,-90)
                    p=g.put('87087',x,y,z,rotation=rotation)
                    holders[(slot,x,z)]=p
                else:
                    g.put('3005',x,y,z)
    # Smooth the small rim of the load-bearing belly plate.
    for x in (-80,80):
        for z in (-70,70):g.put('4162',x,-144,z)
    # A double curved roof follows the broad elephant back.
    for x in (-120,-40,40):
        g.put('3020',x,-240,0)
        g.put('78522',x,-256,0)
    # Narrow neck under the head; a bonded plate carries the rounded chin.
    for y in (-160,-184):
        for x in (90,110,130,150):
            for z in range(-50,60,20):g.put('3005',x,y,z)
    g.put('3958',140,-192,0)
    head_holders={}
    for y in (-216,-240,-264,-288):
        for x in range(90,200,20):
            for z in range(-50,60,20):
                role=None
                if y==-216 and x==190 and z==-50:role='trunk'
                if y==-264 and x==90 and abs(z)==50:role='ear'
                if y==-264 and x==170 and abs(z)==50:role='eye'
                if y==-264 and x==190 and z==-10:role='forehead'
                if role:
                    rot=ID if z<0 else spin(UP,180)
                    if role=='forehead':rot=spin(UP,90)
                    p=g.put('87087',x,y,z,rotation=rot)
                    head_holders[(role,z)]=p
                else:g.put('3005',x,y,z)
    # Three narrow curved strips meet at a raised central ridge.
    for x in (100,140,180):
        g.put('3022',x,-296,0)
        for z in (-30,30):
            g.put('50950',x-10,-312,z,rotation=ID if z<0 else spin(UP,180))
            g.put('50950',x+10,-312,z,rotation=ID if z<0 else spin(UP,180))
    # The front forehead is smooth in both the front and three-quarter views.
    holder=head_holders[('forehead',-10)]
    front=Assembly('Soft rounded forehead')
    fg=Builder(front)
    plate=fg.put('3031',foundation=True)
    for x in (-20,20):fg.put('93606',x,-24,0)
    mate=next(c for c in plate.hole if key(c.at)==(-10.0,8.0,-10.0))
    e.attach(front,to=holder.open[0],by=mate,orient=spin((0,0,1),90))
    panel, anchor, far_anchor = flank()
    for x in (-130,-10):
        for z in (-50,50):
            holder=holders[('flank',x,z)]
            rotation=spin((1,0,0),90 if z<0 else -90)
            # Use the opposite underside row for the mirrored mounting plane.
            e.attach(panel,to=holder.open[0],by=anchor if z<0 else far_anchor,orient=rotation)
    ear_model, anchor=ear()
    for z in (-50,50):
        holder=head_holders[('ear',z)]
        rot=spin((1,0,0),90 if z<0 else -90)
        # A short stack of round plates clears the broad rim from the shoulder.
        target=holder.open[0]
        for _ in range(4):
            spacer=e.attach('6141',to=target,by=('tube',0),orient=rot,color=GRAY)
            target=spacer.stud[0]
        e.attach(ear_model,to=target,by=anchor,orient=rot)
    for z in (-50,50):
        holder=head_holders[('eye',z)]
        rot=spin((1,0,0),90 if z<0 else -90)
        white=e.attach('18674',to=holder.open[0],by=('tube',0),orient=rot,color='white')
        e.attach('6908',to=white.open[0],by=('hole',0),orient=rot,color='black')
    curled,anchor=trunk()
    e.attach(curled,to=head_holders[('trunk',-50)].open[0],by=anchor,
             orient=spin((1,0,0),90))
    # A hanging tail with a charcoal tuft, connected at the rear.
    holder=holders[('tail',-150,10)]
    rot=spin((0,0,1),-90) @ spin(UP,-90)
    base=e.attach('15712',to=holder.open[0],by=('hole',0),orient=rot,color=GRAY)
    tail=e.attach('87994',to=base.clip[0],by=('bar',0),align=((0,1,0),(0,1,0)),slide=15,color=GRAY)
    tuft=e.attach('85861',to=tail.bar[0],by=('clip',0),orient=ID,slide=-26.5,color='dark bluish gray')
    e.attach('3062b',to=tuft.open[0],by=('tube',0),orient=ID,color='dark bluish gray')
    return e, feet[0].hole[0]


def build():
    scene=Assembly('A Quiet Voice in the Clover')
    g=Builder(scene)
    # Earth foundation; the upper course crosses every seam in both directions.
    for x in range(-400,401,160):
        for z in range(-320,321,160):
            g.put('41539',x,8,z,color='dark brown',foundation=True)
    xs=[(-440,4)]+[(x,8) for x in range(-320,321,160)]+[(440,4)]
    zs=[(-360,4)]+[(z,8) for z in range(-240,241,160)]+[(360,4)]
    for x,w in xs:
        for z,d in zs:
            if w==d==8: stem,rot='41539',ID
            elif w==d==4:stem,rot='3031',ID
            elif w==8:stem,rot='3035',ID
            else:stem,rot='3035',spin(UP,90)
            g.put(stem,x,0,z,color='dark green',rotation=rot)
    # Low rolling hills made from bonded four-stud turf modules.
    height={}
    for x in range(-440,441,80):
        for z in range(-360,361,80):
            hill=6.5*exp(-((x+290)/190)**2-((z-190)/170)**2)
            hill+=5.5*exp(-((x-310)/170)**2-((z-240)/180)**2)
            hill+=4.2*exp(-((x+330)/170)**2-((z+250)/150)**2)
            h=int(hill)
            if -220<x<300 and abs(z)<160:h=0
            for layer in range(h):
                g.put('3031',x,-8*(layer+1),z,color='green' if layer==h-1 else 'dark green')
            for dx in (-30,-10,10,30):
                for dz in (-30,-10,10,30):height[(x+dx,z+dz)]=-8*h
    ele,anchor=elephant()
    target=g.studs[key((-130,0,-50))]
    scene.attach(ele,to=target,by=anchor,orient=ID)
    clover,anchor=flower()
    # The rhythmic, nearly identical blossoms stretch to every horizon of the base.
    for iz,z in enumerate(range(-370,391,40)):
        for ix,base_x in enumerate(range(-450,431,40)):
            x=base_x+20*(iz%2)
            # An oval, visibly cleared pocket around the elephant's feet.
            if ((x-25)/280)**2+(z/190)**2<1:continue
            y=height[(x,z)]
            target=g.studs[key((x,y,z))]
            scene.attach(clover,to=target,by=anchor,orient=spin(UP,((ix*7+iz*11)%4)*90))
    # Short, scattered cut blossoms collect in three small mounds beside his feet.
    for cx,cz in ((-170,-90),(130,-110),(230,50)):
        for dx,dz,n in ((0,0,3),(-20,0,2),(20,0,2),(0,-20,2),(0,20,1),(-20,-20,1),(20,20,1)):
            x,z=cx+dx,cz+dz
            support=g.studs[key((x,0,z))]
            for level in range(n):
                a=scene.attach('24866',to=support,by=('tube',0),yaw=(level*24+dx)%90,color='dark pink' if level==0 else 'bright pink')
                support=a.open[0]
            scene.attach('24866',to=support,by=('tube',0),yaw=18,color='light pink')
    # A few clover leaves remain in the picked patch.
    for x,z in ((-210,10),(-190,70),(210,-50),(250,-90),(-70,-130),(50,130)):
        scene.attach('32607',to=g.studs[key((x,0,z))],by=('tube',0),orient=ID,color='green')
    return scene


if __name__ == '__main__':
    destination = Path(__file__).resolve().parent
    model = build()
    assert 400 <= len(parts(model)) <= 4000
    check(model)
    model.write(str(destination / 'model.mpd'))
    view(model, str(destination / 'preview.png'), az=35, el=30)
