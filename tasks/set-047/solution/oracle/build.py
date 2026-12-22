"""Retro CRT: a beige desktop monitor and a dimensional four-colour pipes display.

All coordinates are LDraw units. The monitor is built face-up in its own
frame, then mounted upright through the downward-facing headlight sockets.
"""
from brickagent import Assembly, Pose, ID, UP, move, spin, connectors, parts, check, view
import numpy as np
from pathlib import Path

TAN = 'tan'


def basis(x, z):
    x, z = np.array(x, dtype=float), np.array(z, dtype=float)
    return Pose(tuple(np.column_stack((x, np.cross(z, x), z)).ravel()))


def xyz(d):
    return (d[0], 0, d[1])


def rectangle(w, h):
    return {(x, z) for x in range(-w//2, w//2) for z in range(-h//2, h//2)}


def shell(w, h, thickness=2):
    return rectangle(w, h) - rectangle(w-2*thickness, h-2*thickness)


class Grid:
    """Stud-addressed construction of bonded, face-up rectangular layers."""
    def __init__(self, assembly):
        self.a = assembly
        self.studs = {}

    @staticmethod
    def key(p):
        return tuple(round(float(v), 6) for v in p)

    def register(self, p):
        for c in p.stud:
            self.studs[self.key(c.at)] = c
        return p

    def put(self, stem, pose, color=TAN):
        # Choose an exact support from the proposed part's underside.
        for c in connectors(stem, 'hole'):
            target = self.studs.get(self.key(pose(c.at)))
            if target is not None and np.allclose(pose.dir(c.axis), target.axis):
                p = self.a.attach(stem, to=target, by=c, orient=Pose(pose.rot), color=color)
                assert np.allclose(p.pose.t, pose.t)
                return self.register(p)
        return self.register(self.a.add(stem, pose=pose, color=color))

    def layer(self, cells, y, color=TAN, kind='brick', reverse=False):
        remaining = set(cells)
        if kind == 'brick':
            options = [(4,2,'3001'),(3,2,'3002'),(2,2,'3003'),(4,1,'3010'),(3,1,'3622'),(2,1,'3004'),(1,1,'3005')]
            depth = 24
        elif kind == 'plate':
            options = [(8,4,'3035'),(6,4,'3032'),(4,4,'3031'),(4,2,'3020'),(3,2,'3021'),(2,2,'3022'),(4,1,'3710'),(3,1,'3623'),(2,1,'3023'),(1,1,'3024')]
            depth = 8
        else:
            options = [(4,2,'87079'),(2,2,'3068b'),(4,1,'2431'),(2,1,'3069b'),(1,1,'3070b')]
            depth = 8
        while remaining:
            x,z = min(remaining, key=lambda p:(-p[1],-p[0]) if reverse else (p[1],p[0]))
            for w,h,stem in options:
                x0,z0 = (x-w+1,z-h+1) if reverse else (x,z)
                footprint = {(i,j) for i in range(x0,x0+w) for j in range(z0,z0+h)}
                if footprint <= remaining:
                    self.put(stem, move((x0+w/2)*20,y,(z0+h/2)*20),color)
                    remaining -= footprint
                    break


def cover_underside(a, cells, y):
    """Smooth exposed backs with male-studded inverted tiles."""
    holes = {}
    for p in a.children:
        if isinstance(p.what,str):
            for c in p.hole:
                holes[Grid.key(c.at)] = c
    remaining=set(cells)
    options=[(8,4,'83496',ID),(4,2,'3395',ID),(2,2,'11203',ID),
             (3,1,'35459',ID),(1,3,'35459',spin(UP,90)),
             (2,1,'3023',ID),(1,2,'3023',spin(UP,90)),(1,1,'3024',ID)]
    while remaining:
        x,z=min(remaining,key=lambda p:(p[1],p[0]))
        for w,h,stem,r in options:
            cells2={(i,j) for i in range(x,x+w) for j in range(z,z+h)}
            if cells2 <= remaining:
                pose=move((x+w/2)*20,y,(z+h/2)*20)@r
                kind='open' if stem in ('83496','3395','11203','35459') else 'stud'
                for source in connectors(stem,kind):
                    target=holes.get(Grid.key(pose(source.at)))
                    if target:
                        a.attach(stem,to=target,by=source,orient=r,color=TAN)
                        break
                else:
                    raise ValueError(('No underside mount',stem,x,z,y))
                remaining-=cells2
                break


def pipe_straight(a, end, direction, length, col):
    """A smooth run; a female far end includes a socket for the next elbow."""
    male = end.kind == 'stud'
    sequence = []
    if not male:
        length -= 24
        if length < 0:
            raise ValueError('Female runs require a 24 LDU socket-bearing end')
    while length >= 40:
        sequence.append('71075a')
        length -= 40
    if male and length >= 24:
        sequence.append('3062b')
        length -= 24
    if length % 8:
        raise ValueError('Straight lengths must be multiples of 8 LDU')
    sequence += ['85861'] * (length//8)
    if not male:
        sequence.append('3062b')
    d = xyz(direction)
    # Local +Y is the inward axis for male runs, the outward axis for female runs.
    local_y = tuple(-v for v in d) if male else d
    local_z = (0,-1,0)
    local_x = tuple(np.cross(local_y, local_z))
    orient = basis(local_x, local_z)
    last = None
    for stem in sequence:
        by = ('hole',0) if stem == '71075a' else ('tube',0)
        if not male:
            by = ('open',0)
        last = a.attach(stem,to=end,by=by,orient=orient,color=col)
        end = last.open[0] if male else (last.hole[0] if stem == '71075a' else last.tube[0])
    return end, last


def pipe_elbow(a, end, last, direction, next_direction, col):
    d, nd = xyz(direction), xyz(next_direction)
    orient = basis(d,nd)
    if end.kind == 'stud':
        bend = a.attach('25214',to=end,by=('hole',0),orient=orient,color=col)
    else:
        # A short hidden axle converts the butt-ended round brick to an elbow.
        axle = a.attach('32062',to=last.socket[0],by=('axle',0),
                        orient=basis(d,(0,-1,0)),slide=-10,color=col)
        bend = a.attach('25214',to=axle.axle[0],by=('cross',0),
                        orient=orient,slide=-12,color=col)
    return bend.hole[1]


SIDE = {(-1,0):1,(0,-1):2,(0,1):3,(1,0):4}


def finish_pipe(a, end, d, col):
    if end.kind == 'stud':
        a.attach('98138',to=end,by=('tube',0),color=col)
        return None
    hub = a.attach('4733',to=end,by=('open',SIDE[(-d[0],-d[1])]),orient=ID,color=col)
    a.attach('98138',to=hub.open[0],by=('tube',0),orient=ID,color=col)
    # Rounded end plugs close all unused side ports.
    for side in [d,(-d[1],d[0]),(d[1],-d[0])]:
        a.attach('98138',to=hub.open[SIDE[side]],by=('tube',0),color=col)
    return hub


def make_pipe(a, grid, start, depth, col, d, ops, branch=None):
    x,z = start
    base = grid.studs[(float(x),0.0,float(z))]
    riser = a.attach('6141',to=base,by=('tube',0),orient=ID,color='black')
    for _ in range(depth):
        riser = a.attach('3062b',to=riser.stud[0] if riser.what=='6141' else riser.open[0],
                         by=('tube',0),orient=ID,color='black')
    top = riser.stud[0] if riser.what == '6141' else riser.open[0]
    hub = a.attach('4733',to=top,by=('hole',0),orient=ID,color=col)
    a.attach('98138',to=hub.open[0],by=('tube',0),orient=ID,color=col)
    end = hub.open[SIDE[d]]
    for length, nd in ops:
        end,last = pipe_straight(a,end,d,length,col)
        if nd is not None:
            end = pipe_elbow(a,end,last,d,nd,col)
            d = nd
    finish_pipe(a,end,d,col)
    if branch:
        bd,bops = branch
        end = hub.open[SIDE[bd]]
        for length,nd in bops:
            end,last = pipe_straight(a,end,bd,length,col)
            if nd is not None:
                end = pipe_elbow(a,end,last,bd,nd,col)
                bd = nd
        finish_pipe(a,end,bd,col)
    return hub


def monitor():
    a = Assembly('CRT housing and display')
    g = Grid(a)
    # A laminated rear panel and a series of overlapping perimeter courses.
    g.layer(rectangle(24,18),248,kind='plate')
    g.layer(rectangle(24,18),240,kind='plate',reverse=True)
    layers = [(216,24,18),(192,24,18),(168,26,20),(144,26,20),
              (120,28,22),(96,28,22),(72,30,24),(48,30,24),(24,32,24),(0,32,24)]
    mounting = []
    for n,(y,w,h) in enumerate(layers):
        cells = shell(w,h)
        # Interior ribs bond the front panel to the deep housing.
        cells |= {(x,z) for x,z in rectangle(w,h) if x in (-9,-8,-1,0,7,8) or z in (-1,0)}
        if y in (24,0):
            cells = rectangle(w,h)
        # Sockets on the bottom are genuinely connected to the pedestal studs.
        if y == 72:
            for x in (-1,0):
                cells.remove((x,-12))
                p = g.put('4070',move(20*x+10,y,-230)@spin(UP,180))
                mounting.append(p.hole[0])
        if y in (216,192,168,144):
            for side in (-1,1):
                xx = -w//2 if side == -1 else w//2-1
                for zz in (2,3,5,6):
                    cells.remove((xx,zz))
                    holder = g.put('87087',move(20*xx+10,y,20*zz+10)@spin(UP,90*side))
                    if zz in (2,5):
                        # Adjacent holders share the second seating stud of the grille.
                        a.attach('2412b',to=holder.open[0],by=('hole',0),
                                 orient=basis((0,0,1),(0,-side,0)),color='dark tan')
        g.layer(cells,y,reverse=bool(n%2))
    cover_underside(a,rectangle(24,18),256)
    previous=rectangle(24,18)
    for y,w,h in layers:
        new=rectangle(w,h)-previous
        if new:
            if y in (168,120):
                new -= {(xx,zz) for xx in (-w//2,w//2-1) for zz in (2,3,5,6)}
            cover_underside(a,new,y+24)
        previous=rectangle(w,h)
    # The front screen plate spans bonded structural courses.
    front = rectangle(32,24)
    screen = {(x,z) for x in range(-13,13) for z in range(-8,10)}
    bezel = front-screen
    g.layer(screen,-8,color='black',kind='plate')
    g.layer(bezel,-8,kind='plate')
    # Screen face studs are at -8, so temporarily use that as the pipe frame zero.
    display = Assembly('Glossy red blue green yellow pipes')
    dg = Grid(display)
    # A second layer bonds the black panels across every underlying seam.
    dg.layer(screen,0,color='black',kind='plate',reverse=True)
    starts = {(-230,-110),(-170,170),(230,110),(-170,90)}
    # Tiny black tiles fill around the hidden pipe supports; the rest use larger tiles.
    remaining = screen - {((x-10)//20,(z-10)//20) for x,z in starts}
    dg.layer(remaining,-8,color='black',kind='tile')
    make_pipe(display,dg,(-230,-110),0,'red',(1,0),
              [(120,(0,1)),(160,(-1,0)),(80,(0,-1)),(80,(1,0)),(40,None)],
              branch=((0,1),[(8,(1,0)),(40,None)]))
    make_pipe(display,dg,(-170,170),1,'blue',(1,0),
              [(240,(0,-1)),(160,(-1,0)),(80,(0,1)),(80,(1,0)),(40,None)],
              branch=((-1,0),[(24,(0,-1)),(80,None)]))
    make_pipe(display,dg,(230,110),2,'green',(-1,0),
              [(120,(0,-1)),(200,(-1,0)),(200,(0,1)),(80,(1,0)),(160,None)],
              branch=((0,1),[(24,(-1,0)),(80,None)]))
    make_pipe(display,dg,(-170,90),3,'yellow',(1,0),
              [(320,(0,-1)),(160,(-1,0)),(160,(0,1)),(80,(1,0)),(120,None)],
              branch=((0,-1),[(120,(1,0)),(40,None)]))
    # Place the whole display with its plate underside on the case front studs.
    source = display.children[0].hole[0]
    sx, _, sz = source.at
    dp = a.attach(display,to=g.studs[(sx,-8.0,sz)],by=source,orient=ID)
    # Four courses give the pipes a convincingly deep black cavity.
    for n,y in enumerate((-32,-56,-80,-104)):
        g.layer(bezel,y,reverse=bool(n%2))
    # Raised flat regions and curved outer edges form the rounded beige bezel.
    raised={(x,z) for x in range(-14,14) for z in (-11,10)}
    raised|={(x,z) for x in (-15,14) for z in range(-10,10)}
    g.layer(raised,-112,kind='plate')
    curved = set()
    for z0,angle in [(-12,0),(10,180)]:
        for x0 in range(-14,14,2):
            orient=spin(UP,angle)
            p=move((x0+1)*20,-104,(z0+1)*20)@orient
            # The low row is supported by the bezel's outer course.
            g.put('15068',p)
            curved |= {(x,z) for x in range(x0,x0+2) for z in range(z0,z0+2)}
    for x0,angle in [(-16,-90),(14,90)]:
        for z0 in range(-10,10,2):
            g.put('15068',move((x0+1)*20,-104,(z0+1)*20)@spin(UP,angle))
            curved |= {(x,z) for x in range(x0,x0+2) for z in range(z0,z0+2)}
    # Corner caps are gently rounded plan-view tiles.
    for x0,z0,angle in [(-16,-12,180),(14,-12,90),(-16,10,-90),(14,10,0)]:
        cells={(x,z) for x in range(x0,x0+2) for z in range(z0,z0+2)}
        g.layer(cells,-112,kind='plate')
        # A filled corner replaces the open macaroni tile.
        g.layer(cells,-120,kind='tile')
        curved |= cells
    flats = bezel-curved
    # Leave four small inset controls and a rectangular manufacturer's badge.
    controls = {(x,-9) for x in (5,7,9,11,12)}
    badge = {(-11,-9),(-10,-9),(-9,-9),(-8,-9)}
    g.layer(flats,-112,kind='plate')
    g.layer(flats-controls-badge,-120,kind='tile')
    for x,z in controls-{(12,-9)}:
        c=g.studs[(float(20*x+10),-112.0,float(20*z+10))]
        button=a.attach('98138',to=c,by=('tube',0),color='dark tan',orient=ID)
    # A green pilot lamp, right of the adjustment buttons.
    led=a.attach('98138',to=g.studs[(250.0,-112.0,-170.0)],by=('tube',0),orient=ID,color='trans green')
    # Badge: dark inset with a short pale dash, deliberately free of typography.
    g.layer(badge,-120,color='dark tan',kind='tile')
    return a, mounting[0]


def pedestal():
    a=Assembly('Broad swivel base')
    g=Grid(a)
    footprint=rectangle(20,16)
    g.layer(footprint,0,kind='plate')
    g.layer(footprint,-8,kind='plate',reverse=True)
    # Slightly stepped, low broad plinth with rounded edging.
    g.layer(footprint,-32)
    inner=rectangle(16,12)
    g.layer(inner,-40,kind='plate')
    # Smooth tiled shoulder around the swivel bearing.
    bearing=rectangle(4,4)
    g.layer(inner-bearing,-48,kind='tile')
    turn=g.put('3403c01',move(0,-64,0),color='dark tan')
    # Curved edge slopes make the base visually broad and low.
    raised={(x,z) for x in range(-8,8) for z in (-7,6)}
    raised|={(x,z) for x in (-9,8) for z in range(-6,6)}
    g.layer(raised,-40,kind='plate')
    for z0,angle in [(-8,0),(6,180)]:
        for x0 in range(-8,8,2):
            g.put('15068',move((x0+1)*20,-32,(z0+1)*20)@spin(UP,angle))
    for x0,angle in [(-10,-90),(8,90)]:
        for z0 in range(-6,6,2):
            g.put('15068',move((x0+1)*20,-32,(z0+1)*20)@spin(UP,angle))
    corners=footprint-inner
    for x0,z0 in [(-10,-8),(8,-8),(-10,6),(8,6)]:
        cells={(x,z) for x in range(x0,x0+2) for z in range(z0,z0+2)}
        g.layer(cells,-40,kind='tile')
    # Neck and wide saddle: the body has side sockets on its lower edge.
    g.layer(rectangle(4,4),-88)
    g.layer(rectangle(8,4),-96,kind='plate',reverse=True)
    g.layer(rectangle(8,4)-{(-1,-1),(0,-1)},-104,kind='tile')
    for x in (-10,10):
        g.put('6141',move(x,-104,-10))
        g.put('6141',move(x,-112,-10))
    return a, g.studs[(-10.0,-112.0,-10.0)]


def build():
    scene=Assembly('PIPES - beige CRT monitor')
    base,top=pedestal()
    stand=scene.add(base)
    body,mount=monitor()
    scene.attach(body,to=stand.connector(top),by=mount,
                 orient=spin((1,0,0),90),color=TAN)
    return scene


if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=18,width=1600,height=1200)
