"""Birthday cake: vanilla sponge, strawberry filling, and a plated quarter slice."""
from brickagent import Assembly, ID, UP, at, spin, check, view


def tile_regions(regions, palette):
    """Exact-cover footprints with the available rectangular elements."""
    stock = [n for _, _, _, _, n in palette]
    answer = []
    def solve(region_index, remaining):
        if not remaining:
            if region_index + 1 == len(regions):
                return True
            return solve(region_index + 1, set(regions[region_index + 1]))
        x, z = min(remaining, key=lambda q: (q[1], q[0]))
        for i, (stem, col, w, d, count) in enumerate(palette):
            if not stock[i]:
                continue
            for rw, rd in dict.fromkeys(((w, d), (d, w))):
                cells = {(x + dx, z + dz) for dx in range(rw) for dz in range(rd)}
                if not cells <= remaining:
                    continue
                stock[i] -= 1
                answer.append((region_index, stem, col, x, z, rw, rd, rw != w))
                if solve(region_index, remaining - cells):
                    return True
                answer.pop()
                stock[i] += 1
        return False
    if not solve(0, set(regions[0])):
        raise RuntimeError('No tiling within the palette')
    return answer


def rect(assembly, stem, col, x, z, w, d, rotated=False, supports=None):
    """Stud cells are integer indices, with their centers at (index + .5)."""
    orientation = spin(UP, 90) if rotated else ID
    cx, cz = x + w / 2, z + d / 2
    if supports is None:
        p = assembly.add(stem, color=col, pose=at(x=cx, z=cz) @ orientation)
    else:
        from brickagent import connectors
        source = connectors(stem, 'hole')[0]
        # Find the cell under the first underside connector, after rotation.
        v = orientation.matrix
        sx, sy, sz = source.at
        px = v[0][0]*sx + v[0][2]*sz + cx*20
        pz = v[2][0]*sx + v[2][2]*sz + cz*20
        target = supports[(round(px/20-.5), round(pz/20-.5))]
        p = assembly.attach(stem, to=target, by=('hole', 0), orient=orientation, color=col)
    studs = {}
    for c in p.stud:
        px, py, pz = c.at
        studs[(round(px/20-.5), round(pz/20-.5))] = c
    return p, studs


def build():
    cake = Assembly('Cake and silver serving board')
    base = {}
    # An oblong silver board, with a charcoal center beneath the cake.
    for spec in [('3029','dark bluish gray',-6,-2,12,4,False),
                 ('3034','light bluish gray',-4,-4,8,2,False),
                 ('3034','light bluish gray',-4,2,8,2,False)]:
        _, studs = rect(cake,*spec)
        base.update(studs)
    # 2x4 tiles are rotated to span each complete end of the board.
    for x in (-6,4):
        rect(cake,'87079','light bluish gray',x,-2,2,4,True,supports=base)

    # Eight stud round silhouette, with a quarter removed at the front right.
    widths = [4,6,8,8,8,8,6,4]
    whole = {(x,z) for z,w in zip(range(-4,4),widths) for x in range(-w//2,w//2)}
    cut = {(x,z) for x,z in whole if x >= 0 and z >= 0}
    body = whole-cut
    # The slice uses the exact same outline, recentered on its own dish.
    slice_cells = {(x-2,z-2) for x,z in cut}
    regions = [body,slice_cells]
    lower = tile_regions(regions,[('3003','medium nougat',2,2,8),('3004','medium nougat',2,1,8),('3005','medium nougat',1,1,8)])
    filling = tile_regions(regions,[('3001','bright pink',4,2,4),('3003','bright pink',2,2,8),('3010','bright pink',4,1,4),('3004','bright pink',2,1,8),('3005','bright pink',1,1,6)])
    # Hide the four white support bricks beneath the white icing, preserving
    # a consistent vanilla color on every exposed sponge face.
    hidden_white = [{(-3,-2),(0,-3),(-2,2)}, {(-1,-1)}]
    sponge = tile_regions([r-h for r,h in zip(regions,hidden_white)],
        [('3010','bright light yellow',4,1,8),('3004','bright light yellow',2,1,8)])
    for region,cells in enumerate(hidden_white):
        for x,z in sorted(cells):
            sponge.append((region,'3005','white',x,z,1,1,False))

    dish = Assembly('Quarter slice on a small biscuit colored plate')
    dish_cells = {(x,z) for z,w in zip(range(-3,3),[4,6,6,6,6,4]) for x in range(-w//2,w//2)}
    dishes = tile_regions([dish_cells],[('3020','tan',4,2,2),('3022','tan',2,2,2),('3023b','tan',2,1,4)])
    dish_base = {}
    for _,stem,col,x,z,w,d,r in dishes:
        _,studs = rect(dish,stem,col,x,z,w,d,r)
        dish_base.update(studs)
    support_maps = [base,dish_base]
    assemblies = [cake,dish]
    for layer in (lower,filling,sponge):
        next_maps = [{},{}]
        for region,stem,col,x,z,w,d,r in layer:
            _,studs=rect(assemblies[region],stem,col,x,z,w,d,r,supports=support_maps[region])
            next_maps[region].update(studs)
        support_maps = next_maps

    # Four broad dollops of white icing; the curved ends follow the outer rim.
    # These 2x3 elements have an asymmetric local origin.
    frosting = []
    for region, target, angle in [(0,(-2,-1),180),(0,(0,-2),270),(0,(-1,1),90),(1,(-1,-2),0)]:
        p=assemblies[region].attach('6215',to=support_maps[region][target],by=('hole',0),orient=spin(UP,angle),color='white')
        frosting.append(p)

    # Slender candles and three separate flames, distributed across the cake.
    for cream, point, col in zip(frosting[:3],[(-30,-96,-30),(30,-96,-30),(-30,-96,30)],['blue','blue','light bluish gray']):
        socket=cake.attach('33291',to=cream.stud.near(point),by=('tube',0),color='dark pink')
        candle=cake.attach('3957b',to=socket.open[0],by=('tube',0),orient=ID,color=col)
        flame=cake.attach('59900',to=candle.bar[0],by=('cross',0),orient=ID,slide=40,color='trans orange')
        cake.attach('54200',to=flame.open[0],by=('hole',0),orient=ID,color='trans red')

    # Smooth white icing along the cut edges.
    rect(cake,'3069b','white',-1,-1,1,2,True,supports=support_maps[0])
    rect(cake,'3069b','white',0,-1,2,1,False,supports=support_maps[0])
    rect(dish,'3069b','white',-2,-2,1,2,True,supports=support_maps[1])

    # Two rounded cream rosettes, each topped with a tiny strawberry.
    for target in [(-4,0),(2,-2)]:
        cream=cake.attach('30367c',to=support_maps[0][target],by=('hole',0),orient=ID,color='white')
        leaf=cake.attach('33291',to=cream.open[0],by=('tube',0),color='bright green')
        cake.attach('54200',to=leaf.open[0],by=('hole',0),color='red')
    leaf=dish.attach('33291',to=frosting[3].stud[0],by=('tube',0),color='bright green')
    dish.attach('54200',to=leaf.open[0],by=('hole',0),color='red')

    # The empty wedge reveals a smooth silver surface on the cake board.
    rect(cake,'87079','light bluish gray',0,0,4,2,False,supports=base)
    for z in (2,3):
        rect(cake,'2431','light bluish gray',0,z,4,1,False,supports=base)

    arrangement=Assembly('Cake with its plated slice')
    arrangement.add(cake)
    arrangement.add(dish,pose=at(x=3,z=9) @ spin(UP,180))
    scene=Assembly('Strawberry birthday cake')
    # Present the cut faces toward the usual three-quarter viewing direction.
    scene.add(arrangement,pose=spin(UP,270))
    return scene


if __name__ == '__main__':
    from pathlib import Path
    output_dir = Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output_dir / 'model.mpd')
    view(model,output_dir / 'preview.png',az=30,el=30,width=1600,height=1100)
