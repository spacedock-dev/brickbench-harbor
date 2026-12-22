"""Formicarium: a framed, glazed cross-section of a living ant colony."""
from math import sin, hypot
from brickagent import Assembly, ID, UP, move, spin, check, view

FACE = spin((1, 0, 0), 90)


def queen():
    q = Assembly('queen_ant')
    core = q.add('3795', color='reddish brown')
    # The earth-colored mounting plate blends into the chamber floor.
    # Six individually posed legs fan out around the narrow thorax; their
    # mounting pins seat on the insert's surrounding studs.
    for z, heading in [(-30,90),(30,-90)]:
        for x, fan in [(-30,-32),(-10,0),(10,32)]:
            pin=q.add('20482',pose=move(x,0,z),color='black')
            q.attach('30377',to=pin.bar[0],by=('clip',0),
                     orient=spin(UP,heading + (fan if z<0 else -fan)) @ spin((0,0,1),90),color='black')
    thorax=q.attach('4032a',to=core.stud.near((-10,0,-10)),by=('hole',0),orient=ID,color='black')
    q.attach('14769',to=thorax.stud[0],by=('hole',0),orient=ID,color='black')
    head = q.attach('4032a', to=core.stud.near((-50, 0, -10)), by=('hole', 0), color='black', orient=ID)
    for z in (-10, 10):
        base = q.attach('4592', to=head.stud.near((-50, -8, z)), by=('tube', 0),
                        orient=spin(UP, 90), color='black')
        q.attach('4593', to=base.hinge[0], by=('hinge', 0), yaw=72, color='black')
        q.attach('98138', to=head.stud.near((-30, -8, z)), by=('tube', 0), color='dark red')
    # A larger domed abdomen makes the queen distinct from the workers.
    abdomen=q.attach('3794b',to=core.stud.near((50,0,-10)),by=('hole',0),
                      color='black',orient=spin(UP,90))
    bulb=q.attach('18674',to=abdomen.open[0],by=('tube',0),color='black',orient=ID)
    q.attach('43898',to=bulb.open[0],by=('tube',0),color='black',orient=ID)
    return q, core.hole[0]


# Paths are in mosaic coordinates: column, row, with row zero at the surface.
PATHS = [
    [(12, -1), (12, 2), (15, 5), (14, 8), (18, 10), (21, 11)],
    [(13, 4), (8, 4), (5, 7), (6, 11), (9, 14)],
    [(14, 7), (19, 6), (23, 3), (28, 3), (29, 6)],
    [(18, 10), (16, 14), (13, 15)],
    [(6, 10), (3, 12), (3, 15)],
]


def distance_to_path(c, r, path):
    best = 999
    for (ax, ay), (bx, by) in zip(path, path[1:]):
        dx, dy = bx-ax, by-ay
        t = max(0, min(1, ((c-ax)*dx + (r-ay)*dy)/(dx*dx+dy*dy)))
        best = min(best, hypot(c-ax-t*dx, r-ay-t*dy))
    return best


def is_tunnel(c, r):
    chamber = ((c-24)/5.1)**2 + ((r-11.8)/4.7)**2 < 1
    ant_pockets = any(hypot(c-a, r-b) < 1.85 for a,b in [(8,4),(15,7),(6,10),(16,14),(27,3)])
    queen_pockets = hypot(c-20,r-8) < 1.7 or hypot(c-20,r-15) < 1.4
    return chamber or ant_pockets or queen_pockets or min(distance_to_path(c, r, p) for p in PATHS) < 1.35


def sand_color(c, r):
    wave = .65*sin(c*.30) + .3*sin(c*.72)
    depth = r + wave
    if depth < 3.4: return 'tan'
    if depth < 5.5: return 'medium nougat'
    if depth < 9.0: return 'tan'
    if depth < 11.0: return 'dark orange'
    if depth < 14.2: return 'tan'
    if depth < 15.8: return 'medium nougat'
    return 'tan'


def sand_insert():
    m = Assembly('sand_and_tunnel_cross_section')
    backing = []
    studs = {}
    for bx in (-160, 160):
        for bz in (50, 170, 290):
            p = m.add('3027', pose=move(bx, 0, bz), color='reddish brown')
            backing.append(p)
            for s in p.stud:
                x, _, z = s.at
                studs[(round((x+310)/20), 17-round(z/20))] = s
    sand = {(c,r): sand_color(c,r) for c in range(32) for r in range(18) if not is_tunnel(c,r)}
    used = set()
    # These plates span every backing seam, making the insert one rigid unit.
    for seam in (5, 11):
        for c in (1, 10, 18, 30):
            a, b = (c,seam), (c,seam+1)
            if a in sand and b in sand:
                p = m.attach('3023', to=studs[b], by=('hole',0), orient=spin(UP,90), color=sand[a])
                for cell in (a,b):
                    s = p.stud.near(studs[cell].at)
                    m.attach('3070b', to=s, by=('hole',0), color=sand[cell], orient=ID)
                used.update((a,b))
    for r in (1, 9, 17):
        a,b=(15,r),(16,r)
        if a in sand and b in sand and a not in used and b not in used:
            p=m.attach('3023',to=studs[a],by=('hole',0),orient=ID,color=sand[a])
            for cell in (a,b):
                m.attach('3070b',to=p.stud.near(studs[cell].at),by=('hole',0),color=sand[cell],orient=ID)
            used.update((a,b))
    for r in range(18):
        for c in range(32):
            cell=(c,r)
            if cell in used: continue
            if cell in sand:
                # Quarter-round tiles soften convex corners of the excavated sand.
                rounded=None
                for dx,dy,ang in [(1,1,0),(1,-1,90),(-1,-1,180),(-1,1,270)]:
                    if (c+dx,r) not in sand and (c,r+dy) not in sand and 0<c<31 and 0<r<17:
                        rounded=ang
                        break
                p=m.attach('6141' if rounded is not None else '3024',to=studs[cell],
                           by=('tube',0) if rounded is not None else ('hole',0),color=sand[cell],orient=ID)
                m.attach('25269' if rounded is not None else '3070b',to=p.stud[0],by=('hole',0),
                         color=sand[cell],orient=spin(UP,rounded or 0))
            else:
                # Leave the mounting sites open for ants and the queen.
                if cell not in {(8,4),(15,7),(6,10),(16,14),(27,3),(26,14),(27,14),(28,13),(28,12),(22,15),(21,10),(22,10),(23,10),(21,13),(22,13),(23,13)} and not (20 <= c <= 25 and 11 <= r <= 12):
                    m.attach('3070b',to=studs[cell],by=('hole',0),color='reddish brown',orient=ID)
    for c,r,angle in [(8,4,90),(15,7,20),(6,10,180),(16,14,115),(27,3,-90)]:
        mount=m.attach('6141',to=studs[(c,r)],by=('tube',0),color='reddish brown',orient=ID)
        m.attach('23714',to=mount.stud[0],by=('tube',0),orient=spin(UP,angle),color='black')
    q, socket = queen()
    m.attach(q,to=studs[(20,12)],by=socket,orient=ID)
    # Brood tucked into the chamber, away from the queen's six legs.
    for c,r in [(26,14),(27,14),(28,13),(28,12),(22,15)]:
        m.attach('98138',to=studs[(c,r)],by=('tube',0),color='white',orient=ID)
    return m, backing[0].hole[0]


def build():
    model = Assembly('FORMICARIUM - The Hidden Colony')
    # Three staggered layers of black plates form the continuous low plinth.
    base=[]
    for x in (-240,0,240):
        base.append(model.add('3028',pose=move(x,16,0),color='black'))
    top=[]
    for x,w,stem in [(-280,8,'3036'),(-80,12,'3028'),(160,12,'3028'),(320,4,'3032')]:
        # 3032 is 4x6, rotated so that its long side supplies the six-stud depth.
        orient=spin(UP,90) if w==4 else ID
        pose=move(x,8,0)@orient
        top.append(model.add(stem,pose=pose,color='black'))
    upper=[]
    for x in (-240,0,240):
        upper.append(model.add('3028',pose=move(x,0,0),color='black'))
    def base_stud(x,z):
        return min((s for p in upper for s in p.stud),key=lambda s:(s.at[0]-x)**2+(s.at[2]-z)**2)
    # Full-height edge posts, only four studs deep.
    posts=[]
    for x in (-330,330):
        p=model.attach('3010',to=base_stud(x,-50),by=('hole',0),orient=spin(UP,90),color='black')
        for _ in range(15):
            p=model.attach('3010',to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='black')
        posts.append(p)
    # One hidden row of side-stud bricks seats the upright sand insert.
    holders=[]
    for x in range(-310,311,20):
        holders.append(model.attach('87087',to=base_stud(x,30),by=('hole',0),color='black',orient=ID))
    insert, hole=sand_insert()
    model.attach(insert,to=holders[0].open[0],by=hole,orient=FACE)
    # Twelve clear panels form the glass front with fine transparent mullions.
    panes=[]
    for x in (-240,-80,80,240):
        p=model.attach('7567',to=base_stud(x-70,-50),by=('hole',0),orient=ID,color='trans clear')
        for _ in range(2):
            p=model.attach('7567',to=p.open[0],by=('hole',0),orient=ID,color='trans clear')
        panes.append(p)
    # The black top rail locks glazing and side posts together.
    rails=[]
    for x in (-240,-80,80,240):
        p=model.attach('3008',to=panes[(-240,-80,80,240).index(x)].open[0],by=('hole',0),color='black',orient=ID)
        rails.append(p)
    # A full-width cap bridges glazing seams and locks onto both side posts.
    caps=[]
    for x,stem in [(-260,'3035'),(-100,'3035'),(60,'3035'),(220,'3035'),(320,'3020')]:
        orientation=spin(UP,90) if x==320 else ID
        caps.append(model.add(stem,pose=move(x,-392,-20)@orientation,color='black'))
    for z in (-50,-30,-10,10):
        for x,stem in [(-280,'6636'),(-140,'4162'),(20,'4162'),(180,'4162'),(300,'2431')]:
            model.add(stem,pose=move(x,-400,z),color='black')
    # Tiled plinth margins keep the frame clean and furniture-like.
    for z in (-50,-30,-10,10,30,50):
        for x in (-350,350):
            model.attach('3070b',to=base_stud(x,z),by=('hole',0),color='black',orient=ID)
    # Slim feet project a single stud beyond the front and back of the plinth.
    for x in (-240,240):
        foot=model.add('3034',pose=move(x,24,0)@spin(UP,90),color='black')
        for z in (-70,70):
            model.attach('3069b',to=foot.stud.near((x-10,24,z)),by=('hole',0),orient=ID,color='black')
    return model


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=12,el=12,width=1600,height=1000)
