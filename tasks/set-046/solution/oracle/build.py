"""Slice of sole: a red high-top sneaker cake on an oak cutting board.

All dimensions are on the stud/plate grid. Objects are separate MPD
subassemblies, mounted on concealed studs in the board's tiled surface.
"""
from functools import lru_cache
from pathlib import Path
from brickagent import Assembly, UP, move, spin, connectors, check, view


@lru_cache(None)
def rect_info(stem, quarter=0):
    orient = spin(UP, quarter * 90)
    holes = connectors(stem, 'hole')
    transformed = [orient(c.at) for c in holes]
    xmin = min(p[0] for p in transformed)
    zmin = min(p[2] for p in transformed)
    index = min(range(len(holes)), key=lambda i: (transformed[i][2], transformed[i][0]))
    # Standard rectangular parts, addressed through their lower-left hole.
    xmax = max(p[0] for p in transformed)
    zmax = max(p[2] for p in transformed)
    return orient, index, transformed[index], int(round((xmax-xmin)/20))+1, int(round((zmax-zmin)/20))+1


class Grid:
    def __init__(self, title):
        self.model = Assembly(title)
        self.studs = {}
        self.first_hole = None

    def remember(self, obj):
        for kind in ('stud', 'open'):
            for conn in obj.connectors(kind):
                x, y, z = conn.at
                if abs(conn.axis[1]) > .99:
                    key = (round(x/20, 6), round(z/20, 6), round(-y/8, 6))
                    self.studs[key] = conn
        return obj

    def rect(self, stem, x, z, bottom, color, quarter=0):
        if stem in ('6141','98138'):
            target=self.studs[(x,z,bottom)]
            obj=self.model.attach(stem,to=target,by=('tube',0),orient=spin(UP,quarter*90),color=color)
            return self.remember(obj)
        orient, index, hole, w, d = rect_info(stem, quarter)
        target = self.studs.get((x, z, bottom))
        if target is None:
            if bottom != 0:
                raise ValueError(f'Missing support for {stem}: {(x,z,bottom)}')
            obj = self.model.add(stem, pose=move(x*20-hole[0], -bottom*8-hole[1], z*20-hole[2]) @ orient, color=color)
        else:
            obj = self.model.attach(stem, to=target, by=('hole', index), orient=orient, color=color)
        if self.first_hole is None:
            self.first_hole = obj.hole[index]
        return self.remember(obj)

    def fill(self, cells, bottom, color=None, thickness=1, quarter=0, large=False):
        # Pack connected regions into overlapping courses of ordinary LEGO plates/bricks.
        if isinstance(cells, set):
            cells = {p: color for p in cells}
        todo = dict(cells)
        if thickness == 3:
            choices = ['3001','3002','3003','3010','3622','3004','3005']
        elif large:
            choices = ['3035','3031','3020','3021','3022','3710','3623','3023b','3024']
        else:
            choices = ['3020','3021','3022','3710','3623','3023b','3024']
        infos = [(s, *rect_info(s, quarter)) for s in choices]
        infos.sort(key=lambda v: -v[-2]*v[-1])
        while todo:
            x,z = min(todo, key=lambda p: (p[1],p[0]))
            col = todo[(x,z)]
            for stem, orient, index, hole, w,d in infos:
                footprint = [(x+i,z+j) for i in range(w) for j in range(d)]
                if all(todo.get(p)==col for p in footprint):
                    self.rect(stem,x,z,bottom,col,quarter)
                    for p in footprint:
                        del todo[p]
                    break


def shoe_footprint():
    cells=set()
    for x in range(-7,12):
        radius = 4 if x <= 9 else (3 if x == 10 else 2)
        cells.update((x,z) for z in range(-radius,radius+1))
    return cells


def slice_footprint():
    return {(x,z) for x,r in [(-3,2),(-2,3),(-1,4),(0,4)] for z in range(-r,r+1)}


def sole(g, footprint):
    g.fill(footprint,0,'light bluish gray',large=True)
    # The ribbed moulded sidewalls are actual grille bricks, not painted marks.
    remaining=set(footprint)
    for z, quarter in [(-4,0),(4,2)]:
        xs=sorted(x for x,zz in footprint if zz==z)
        for x in xs:
            if (x,z) in remaining and (x+1,z) in remaining:
                g.rect('2877',x,z,1,'white',quarter)
                remaining.remove((x,z)); remaining.remove((x+1,z))
    g.fill(remaining,1,'white',thickness=3,quarter=1)


def cake_color(x,z,bottom,cut):
    if bottom in (6,9): return 'white'
    if cut:
        band = 4 if bottom<6 else (7 if bottom<9 else 10)
        seed=(z*7+band*3)%13
        return 'dark brown' if seed in (0,1,5) else ('medium nougat' if seed==8 else 'reddish brown')
    return 'reddish brown'


def profile(x, z=0):
    if x==11: return 12
    if abs(z)>=3:
        if x<=0: return 12
        if x<=2: return 18
        if x<=4: return 24
        return 30
    if x<=0: return 12
    if x<=2: return 12
    if x<=4: return 15
    if x<=6: return 18
    if x<=9: return 21
    return 30


def skin_color(x,z,bottom):
    if abs(z)==4:
        if -3<=x<=5 and 7<=bottom<18 and x >= -4 + max(0,(bottom-12)//3):
            return 'white'
        if 5<=x<=8 and 21<=bottom<27:
            return 'white'
    return 'red'


def curved_edge(g, x, z, h, far=False, color='red'):
    # One smooth curved 1x2 shoulder, low at the outside and high inside.
    quarter=2 if far else 0
    orient=spin(UP,quarter*90)
    # The low edge hole is hole[1] (native z=-10, y=0).
    target=g.studs[(x,z,h)]
    return g.model.attach('11477',to=target,by=('hole',1),orient=orient,color=color)


def make_tongue():
    g=Grid('01a Smooth hinged tongue and white laces')
    footprint={(x,z) for x in range(11) for z in range(-2,3) if x>0 or abs(z)<=1}
    socket=g.rect('14418',0,0,0,'red',2)
    g.fill(footprint-{(0,0),(1,0)},0,'red')
    g.rect('3623',0,-1,1,'red',1)
    for x in range(1,11):
        g.rect('3024',x,-2,1,'red')
        g.rect('3710',x,-1,1,'red',1)
    for x,z in sorted(footprint):
        if x in (1,3,5,7,9) and z==0:
            clip=g.rect('15712',x,z,2,'white')
            g.model.attach('30374',to=clip.clip[0],by=('bar',0),
                orient=spin((1,0,0),90),color='white')
        elif x in (1,3,5,7,9) and abs(z)==2:
            g.rect('98138',x,z,2,'light bluish gray')
        elif x==10:
            g.rect('3070b',x,z,2,'white' if abs(z)<=1 else 'red')
        else:
            g.rect('3070b',x,z,2,'red')
    return g,socket.ball[0]


def make_sneaker():
    g=Grid('01 Red velvet high top - exposed chocolate cake')
    footprint=shoe_footprint()
    sole(g,footprint)
    # Three thin cake courses separated by two generous white frosting seams.
    for bottom in range(4,12):
        cells={}
        for x,z in footprint:
            if bottom==11 and x in (-1,0) and z==0: continue
            exterior=abs(z)>=3 or x>=10
            if x==-7 and abs(z)<=3:
                c=cake_color(x,z,bottom,True)
            elif not exterior:
                c=cake_color(x,z,bottom,False)
            else:
                c=skin_color(x,z,bottom)
            cells[(x,z)]=c
        g.fill(cells,bottom,quarter=bottom%2)
    # White side leather and red overlays surround a recessed black ankle opening.
    for bottom in (12,15,18,21,24,27):
        cells={}
        rear_holders=[]
        for x,z in sorted(footprint):
            if profile(x,z)<bottom+3: continue
            c=skin_color(x,z,bottom)
            if x==9 and abs(z)<=2 and bottom==18: c='black'
            if abs(z)==3 and 5<=x<=9 and bottom>=21:
                c='black'
            if x==10 and abs(z)<=2 and bottom>=21:
                holder=g.rect('87087',x,z,bottom,'red',3)
                rear_holders.append(holder)
                continue
            if bottom==24 and x==7 and abs(z)==4:
                holder=g.rect('87087',x,z,bottom,c,2 if z>0 else 0)
                disk=g.model.attach('4740',to=holder.open[0],by=('tube',0),color='white')
                g.model.attach('98138',to=disk.open[0],by=('tube',0),color='red')
                continue
            cells[(x,z)]=c
        g.fill(cells,bottom,thickness=3,quarter=1 if bottom in (15,24) else 0)
        if rear_holders:
            lining_orient=spin((0,0,1),-90) @ spin(UP,90)
            g.model.attach('2431',to=rear_holders[0].open[0],by=('hole',0),orient=lining_orient,color='black')
            g.model.attach('3070b',to=rear_holders[-1].open[0],by=('hole',0),orient=lining_orient,color='black')

    # Black floor and lining inside the ankle, under the angled tongue.
    for x in range(5,9):
        for z in range(-2,3):
            g.rect('3070b',x,z,profile(x,z),'black')

    # The outer ankle flaps have a continuous steep slope, not terraced edges.
    for start,h in [(-1,12),(1,18),(3,24)]:
        for z in (-4,-3,3,4):
            high=g.model.attach('60481a',to=g.studs[(start,z,h)],by=('hole',0),
                orient=spin(UP,-90),color='red')
            g.remember(high)
            g.model.attach('3070b',to=high.stud[0],by=('hole',0),color='red')

    # Rounded toe shoulders; low smooth vamp with subtle perforations.
    for x in range(-7,-1):
        for z in (-4,4): curved_edge(g,x,z,12,z>0)
        for z in range(-2,3):
            if x in (-3,-2) and z==0: continue
            g.rect('3024',x,z,12,'red')
            g.rect('98138' if x in (-6,-4) and z in (-1,1) else '3070b',
                x,z,13,'dark red' if x in (-6,-4) and z in (-1,1) else 'red')

    # A concealed ball joint holds the long, genuinely inclined tongue.
    mount=g.rect('22890',-3,0,12,'red')
    for x in (-3,-2): g.rect('3070b',x,0,13,'red')
    tongue,ball=make_tongue()
    g.model.attach(tongue.model,to=mount.ball[0],by=ball,
        orient=spin((0,0,1),-30),color='red')

    # Padded collar: curved red outside, black inner rim, and a back pull loop.
    for x in range(5,10):
        for z in (-4,4): curved_edge(g,x,z,30,z>0)
        for z in (-3,3): g.rect('3024',x,z,30,'black')
    for z in range(-3,4):
        g.rect('3024',10,z,30,'black' if abs(z)<=2 else 'red')
        g.rect('3024' if z in (-1,1) else '3070b',10,z,31,'red' if z in (-1,1) else 'black')
    for z in (-1,1): g.rect('3005',10,z,32,'red')
    g.rect('3623',10,-1,35,'red',1)
    for z in (-1,0,1): g.rect('3070b',10,z,36,'red')
    # Low red heel bumper extends just beyond the high-top shaft.
    for z in range(-2,3):
        g.rect('3024',11,z,12,'red')
        g.rect('3070b',11,z,13,'red')
    return g


def make_slice():
    g=Grid('02 Detached toe slice - three chocolate layers')
    footprint=slice_footprint()
    sole(g,footprint)
    for bottom in range(4,12):
        cells={}
        for x,z in footprint:
            edge=(x==-3 or (x==-2 and abs(z)>=3) or abs(z)==4)
            c=('white' if bottom<9 else 'red') if edge else cake_color(x,z,bottom,x==0)
            cells[(x,z)]=c
        g.fill(cells,bottom,quarter=bottom%2)
    for x,z in footprint:
        if x==-3:
            g.model.attach('11477',to=g.studs[(x,z,12)],by=('hole',1),orient=spin(UP,-90),color='red')
        elif x==-2 and abs(z)<=2:
            g.rect('3024',x,z,12,'red')
        elif abs(z)==4:
            curved_edge(g,x,z,12,z>0)
        elif abs(z)==3 and x>=-1:
            continue
        else:
            g.rect('3024',x,z,12,'red')
            g.rect('3070b',x,z,13,'red')
    return g


def make_knife():
    g=Grid('03 Cake knife - polished blade and riveted walnut handle')
    # Broad flat blade with a pointed triangular tip.
    g.fill({(x,z) for x in range(0,9) for z in range(2)},0,'light bluish gray')
    for x in range(0,8,2):
        g.rect('3068b',x,0,1,'light bluish gray')
    for z in range(2):
        g.rect('3070b',8,z,1,'light bluish gray')
    # A narrow projecting point joins the blade through the plate course.
    g.rect('3023b',-1,0,0,'light bluish gray',1)
    g.model.attach('35787',to=g.studs[(-1,0,1)],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    # Handle starts at the squared heel of the blade.
    g.fill({(x,z) for x in range(9,14) for z in range(2)},0,'dark brown')
    g.fill({(x,z) for x in range(9,14) for z in range(2)},1,'dark brown')
    for x in (9,12):
        rivet_base=g.rect('18674',x,0,2,'dark brown')
        g.model.attach('98138',to=rivet_base.open[0],by=('tube',0),color='flat silver')
    for z in range(2): g.rect('3070b',11,z,2,'dark brown')
    return g


# Each corner is a convex 3x3 plate, with a 2-stud radius on the outside.
BOARD_CORNERS=((14,9,0),(-15,9,1),(-15,-10,2),(14,-10,3))


def corner_point(cx,cz,quarter,x,z):
    px,_,pz=spin(UP,quarter*90)((20*x,0,20*z))
    return (cx+round(px/20),cz+round(pz/20))


def board_footprint():
    cells={(x,z) for x in range(-17,17) for z in range(-12,12)}
    cells-={(-17,-12),(-17,11),(16,-12),(16,11)}
    cells|={(x,z) for x in range(17,22) for z in range(-2,2)}
    cells|={(22,z) for z in (-1,0)}
    cells-={(x,z) for x in (19,20) for z in (-1,0)}
    return cells


def add_board_corners(board):
    corner_cells=set()
    for cx,cz,quarter in BOARD_CORNERS:
        orient=spin(UP,quarter*90)
        low=board.model.add('30357',pose=move(cx*20,-8,cz*20) @ orient,color='dark tan')
        board.remember(low)
        upper=board.model.attach('30357',to=low.stud[0],by=('hole',0),orient=orient,color='tan')
        board.remember(upper)
        corner_cells|={corner_point(cx,cz,quarter,x,z) for x in range(3) for z in range(3) if (x,z)!=(2,2)}
    return corner_cells


def tile_board_corners(board):
    reserved=set()
    for cx,cz,quarter in BOARD_CORNERS:
        orient=spin(UP,quarter*90)
        def target(x,z):
            xx,zz=corner_point(cx,cz,quarter,x,z)
            return board.studs[(xx,zz,2)]
        # An outer curved tile and a small curved insert form the full quarter disk.
        board.model.attach('27925',to=target(2,1),by=('hole',0),orient=orient @ spin(UP,90),color='tan')
        board.model.attach('25269',to=target(1,1),by=('hole',0),orient=orient @ spin(UP,90),color='tan')
        # This long plank crosses the seam to bind the corner into the main board.
        start=-3 if quarter==1 else -1
        board.model.attach('6636' if quarter==1 else '2431',to=target(start,0),by=('hole',0),orient=orient,color='tan')
        board.model.attach('3069b',to=target(0,1),by=('hole',0),orient=orient @ spin(UP,90),color='tan')
        reserved|={corner_point(cx,cz,quarter,x,z) for x in range(3) for z in range(3) if (x,z)!=(2,2)}
        reserved|={corner_point(cx,cz,quarter,x,0) for x in range(start,0)}
    return reserved


def build():
    sneaker=make_sneaker()
    toe=make_slice()
    knife=make_knife()
    board=Grid('00 Oak cutting board with concealed display mounts')
    footprint=board_footprint()
    corner_cells=add_board_corners(board)
    board.fill(footprint-corner_cells,0,'dark tan',large=True)
    board.fill(footprint-corner_cells,1,'tan',quarter=1,large=True)
    corner_tiles=tile_board_corners(board)
    main_cells={(x,z+3) for x,z in shoe_footprint()}
    toe_cells={(-10+z,-7-x) for x,z in slice_footprint()}
    knife_cells={(x,z-8) for x in range(-1,14) for z in range(2)}
    crumbs=[(-5,-4),(-5,-5),(-5,-6),(-9,-11),(-6,-9),(-4,-5),(-2,-6),(14,-5),(12,-10),(-13,-11)]
    hidden=main_cells|toe_cells|knife_cells|set(crumbs)
    board.fill(hidden,2,'tan')
    # Vary plank lengths and shades, with staggered joints and restrained oak grain.
    todo=footprint-hidden-corner_tiles
    tile_stems={1:'3070b',2:'3069b',3:'63864',4:'2431',6:'6636',8:'4162'}
    for z in range(-12,12):
        xs=sorted(x for x,zz in todo if zz==z)
        i=0
        while i<len(xs):
            x=xs[i]
            run=1
            while i+run<len(xs) and xs[i+run]==x+run:run+=1
            preferred=[4,6,3,8][(z+x)%4]
            n=max(k for k in tile_stems if k<=min(run,preferred))
            seed=(x*3+z*13)%19
            shade='tan' if seed<11 else ('dark tan' if seed<16 else 'medium nougat')
            board.rect(tile_stems[n],x,z,2,shade)
            i+=n
    scene=Assembly('SLICE OF SOLE - sneaker cake on an oak cutting board')
    b=scene.add(board.model)
    # Attach whole modules through hidden studs, preserving MPD subassemblies.
    def mount(unit, delta_x,delta_z,quarter=0):
        orient=spin(UP,quarter*90)
        sx,sy,sz=orient(unit.first_hole.at)
        x=round(sx/20+delta_x); z=round(sz/20+delta_z)
        return scene.attach(unit.model,to=b.connector(board.studs[(x,z,3)]),by=unit.first_hole,orient=orient)
    mount(sneaker,0,3)
    mount(toe,-10,-7,3)
    mount(knife,0,-8)
    for i,(x,z) in enumerate(crumbs):
        if i in (1,3,6):
            scene.attach('54200',to=b.connector(board.studs[(x,z,3)]),by=('hole',0),
                orient=spin(UP,(i%4)*90),color='reddish brown' if i%2 else 'dark brown')
            continue
        base=scene.attach('6141',to=b.connector(board.studs[(x,z,3)]),by=('tube',0),color='reddish brown' if i%3 else 'dark brown')
        if i in (0,2,4):
            scene.attach('98138',to=base.stud[0],by=('tube',0),color='medium nougat' if i==2 else 'reddish brown')
    # Face the cake cross sections toward the conventional automatic camera.
    display=Assembly('Slice of Sole - high-top sneaker cake')
    display.add(scene,pose=spin(UP,90))
    return display


if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=48,el=28,width=1600,height=1100)
