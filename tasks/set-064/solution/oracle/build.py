"""The Sporewood Expedition: a connected LEGO display diorama.

Coordinates are native LDraw (negative Y is up). All organic modules expose
an underside connector so their copies are positively connected to the terrain.
"""
from brickagent import Assembly, ID, UP, at, move, spin, check, view
import random
from pathlib import Path


def giant_fungus(label, height, palette, seed):
    stem, rim, crown, fleck = palette
    m = Assembly(label)
    base = m.add('3958', color='dark green')
    p = m.attach('6222', to=base.stud[14], by=('hole', 3), orient=ID, color=stem)
    feet=[p]
    for _ in range(2):
        p = m.attach('6222', to=p.open[3], by=('hole', 3), orient=ID, color=stem)
        feet.append(p)
    for level, foot in enumerate(feet[1:]):
        for side in range(4):
            pin=m.attach('4274',to=foot.socket[side],by=('pin',0),orient=spin(UP,(180,270,90,0)[side]),color=stem)
            nodule=m.attach('6141',to=pin.open[0],by=('tube',0),color=stem)
            m.attach('98138',to=nodule.stud[0],by=('tube',0),
                     color='sand green' if (level+side)%3 else 'white')
    p = m.attach('3943b', to=p.open[3], by=('hole', 3), orient=ID, color=stem)
    for i in range(height):
        # Ribbed bands break up the long taper without a regular striped pattern.
        p = m.attach('92947' if i in (1, height-2) else '3941',
                     to=p.stud[0], by=('hole', 0), orient=ID,
                     color=stem if i != height-2 else 'sand green')
    disk = m.attach('3958', to=p.stud[0], by=('hole', 14), orient=ID, color='very light bluish gray')
    for j in range(4):
        rot = spin(UP, j*90)
        target = (rot @ move(30, 0, -50)).matrix
        ring = m.attach('95188', to=disk.stud.near((target[0][3], disk.stud[0].at[1], target[2][3])),
                        by=('hole', 5), orient=rot, color=rim)
        for k in (0, 4):
            m.attach('98138', to=ring.stud[k], by=('tube', 0), color=fleck)
        # White / ivory sporangia hang directly from the skirt's antistuds.
        for index, k in enumerate((3, 7, 11, 14, 17)):
            g = m.attach('3062b', to=ring.hole[k], by=('open', 0), orient=ID, color='white')
            if (index+j+seed) % 3 == 0:
                g = m.attach('6141', to=g.tube[0], by=('stud', 0), orient=ID, color='white')
            g = m.attach('59900', to=g.tube[0], by=('open', 0), orient=ID,
                         color='very light bluish gray' if index%2 else 'tan')
            m.attach('6141', to=g.tube[0], by=('stud', 0), orient=ID, color='white')
    p = m.attach('3003', to=disk.stud[14], by=('hole', 0), orient=ID, color=crown)
    for _ in range(2):
        p = m.attach('3022', to=p.stud[0], by=('hole', 0), orient=ID, color=crown)
    cap = m.attach('44375b', to=p.stud[0], by=('hole', 0), orient=ID, color=crown)
    cap = m.attach('3960', to=cap.stud[0], by=('tube', 0), orient=ID, color=rim)
    m.attach('98138', to=cap.stud[0], by=('tube', 0), color=fleck)
    # Buttress roots blend each foot into its moss-covered six-stud root mat.
    for x, z, a in ((-50,-30,0),(-50,10,0),(50,30,180),(50,-10,180),
                    (-30,50,90),(10,50,90),(30,-50,270),(-10,-50,270)):
        m.attach('11477', to=base.stud.near((x,0,z)), by=('hole',1),
                 orient=spin(UP,a), color='dark tan' if seed%2 else 'olive green')
    for x,z in ((-50,-50),(50,50),(-30,-50),(30,50)):
        q=m.attach('6141',to=base.stud.near((x,0,z)),by=('tube',0),color='olive green')
        m.attach('98138',to=q.stud[0],by=('tube',0),color='white' if x==z else 'sand green')
    return m, base.hole[0]


def explorer():
    f = Assembly('Explorer - blue environmental suit and respirator')
    hips = f.add('3815b', color='blue')
    right = f.attach('3816', to=hips.hinge[0], by=('hinge',0), color='blue')
    f.attach('3817', to=hips.hinge[1], by=('hinge',0), color='blue')
    torso = f.attach('973p6f', to=hips.fixed[1], by=('fixed',0), color='blue')
    f.attach('39796', to=torso.fixed[2], by=('fixed',0), color='dark bluish gray')
    for arm, shoulder, angle in (('3818',0,240),('3819',1,220)):
        limb=f.attach(arm,to=torso.hinge[shoulder],by=('hinge',0),yaw=angle,color='blue')
        hand=f.attach('3820',to=limb.hinge[1],by=('hinge',0),color='black')
    head=f.attach('3626bp01',to=torso.pin[0],by=('socket',0),color='yellow')
    f.attach('30171b',to=head.open[0],by=('hole',0),color='blue')
    return f, right.hole[2]


def build():
    scene=Assembly('SPOREWOOD - a fungal forest expedition')
    # Sixteen lower slabs, covered with offset upper slabs that cross every seam.
    for x in (-12,-4,4,12):
        for z in (-12,-4,4,12):
            scene.add('41539',pose=at(x=x,z=z),color='black')
    floors=[]
    for x in (-8,0,8):
        for z in (-8,0,8):
            floors.append(scene.add('41539',pose=at(x=x,y=-1,z=z),color='dark green'))
    for v in (-8,0,8):
        for side in (-14,14):
            floors.append(scene.add('3035',pose=at(x=v,y=-1,z=side),color='dark green'))
            floors.append(scene.add('3035',pose=at(x=side,y=-1,z=v)@spin(UP,90),color='dark green'))
    for x in (-14,14):
        for z in (-14,14):
            floors.append(scene.add('3031',pose=at(x=x,y=-1,z=z),color='dark green'))
    grid={}
    for slab in floors:
        for c in slab.stud:
            grid[(round(c.at[0]/20+15.5),round(c.at[2]/20+15.5))]=c
    occupied=set()
    def reserve(cells):
        occupied.update(cells)
    def free(cells):
        return all(1<=i<=30 and 1<=j<=30 and (i,j) not in occupied for i,j in cells)
    def block(cx,cz,size=6):
        return [(i,j) for i in range(cx+16-size//2,cx+16+size//2)
                      for j in range(cz+16-size//2,cz+16+size//2)]
    # Restrained black frame. It leaves the green soil recessed inside the edge.
    for i in range(32):
        for j in (0,31):
            scene.attach('3070b',to=grid[i,j],by=('hole',0),color='black'); reserve([(i,j)])
    for j in range(1,31):
        for i in (0,31):
            scene.attach('3070b',to=grid[i,j],by=('hole',0),color='black'); reserve([(i,j)])
    giants=[
        (-8,6,11,('dark turquoise','dark azure','blue','medium azure'),11,'Azure elder'),
        (3,6,5,('sand green','green','dark green','lime'),22,'Emerald parasol'),
        (10,-3,13,('dark turquoise','dark turquoise','green','lime'),33,'Verdigris giant'),
        (-10,-6,2,('sand green','green','dark green','lime'),44,'Low green canopy'),
        (0,-3,9,('dark azure','blue','dark azure','medium azure'),55,'Blue spore umbrella'),
    ]
    for x,z,h,pal,s,label in giants:
        unit,mount=giant_fungus(label,h,pal,s)
        scene.attach(unit,to=grid[x+13,z+13],by=mount,orient=ID)
        reserve(block(x,z))
    low_soil=[]
    # A second canopy tier closes the forest between the elders and the floor.
    for x,z,n,hue in [(-5,-11,3,'dark azure'),(-12,1,3,'dark turquoise'),
                       (-3,12,6,'green'),(10,10,5,'dark azure'),
                       (-12,12,5,'green'),(13,-11,5,'dark turquoise'),
                       (6,0,5,'green')]:
        i,j=x+15,z+15
        p=scene.attach('4032a',to=grid[i,j],by=('hole',0),orient=ID,color='olive green')
        for k in range(n):
            p=scene.attach('3941',to=p.stud[0],by=('hole',0),orient=ID,
                           color='sand green' if k<n-1 else 'white')
        cap=scene.attach('44375b',to=p.stud[0],by=('hole',0),orient=ID,color=hue)
        for k in range(4):scene.attach('98138',to=cap.stud[k],by=('tube',0),color='white')
        reserve(block(x,z,4))
        if n==3:
            low_soil.extend(c for c in block(x,z,8) if free([c]))
            reserve(block(x,z,8))
    # The explorer is framed by a narrow mineral-coloured opening in the undergrowth.
    reserve([(i,j) for i in range(15,21) for j in range(4,11)])
    for i,j in [(17,5),(18,5),(17,6),(18,6),(18,8),(19,8),(18,9)]:
        scene.attach('98138',to=grid[i,j],by=('tube',0),color='dark tan')
    fig,foot=explorer()
    scene.attach(fig,to=grid[17,7],by=foot,orient=ID)
    rng=random.Random(73921)
    # Meandering surface roots. Each run twists across two-stud curved elements.
    for cx,cz,*_ in giants:
        for dx,dz in ((1,0),(-1,0),(0,1),(0,-1)):
            i,j=cx+16+dx*4,cz+16+dz*4
            for step in range(4):
                direction=rng.choice(((dx,dz),(dz,dx),(dx,dz)))
                di,dj=direction
                cells=[(i,j),(i+di,j+dj)]
                if free(cells):
                    # Native curved slopes run along Z, high end at +Z.
                    a={(0,1):0,(0,-1):180,(1,0):270,(-1,0):90}[(di,dj)]
                    scene.attach('11477',to=grid[i,j],by=('hole',1),orient=spin(UP,a),
                                 color=rng.choice(['dark tan','olive green','reddish brown']))
                    reserve(cells)
                i+=di*2;j+=dj*2
    # Low bulb colonies, medium parasols, and slender white-tipped spore stalks.
    candidates=[(i,j) for i in range(2,29) for j in range(2,29)]
    rng.shuffle(candidates)
    bulbs=0
    for i,j in candidates:
        cells=[(i,j),(i+1,j),(i,j+1),(i+1,j+1)]
        if bulbs>=44:break
        if not free(cells):continue
        p=scene.attach('4032a',to=grid[i,j],by=('hole',0),orient=ID,color='olive green')
        hue=rng.choice(['medium azure','dark turquoise','sand green','lime','green'])
        if bulbs%3==0:p=scene.attach('3941',to=p.stud[0],by=('hole',0),orient=ID,color=hue)
        p=scene.attach('30367',to=p.stud[0],by=('hole',0),orient=ID,color=hue)
        scene.attach('98138',to=p.open[0],by=('tube',0),color='white')
        reserve(cells);bulbs+=1
    parasols=0
    for i,j in candidates:
        cells=[(u,v) for u in range(i-1,i+3) for v in range(j-1,j+3)]
        if parasols>=12:break
        if not free(cells):continue
        p=scene.attach('3062b',to=grid[i,j],by=('tube',0),color='sand green')
        for _ in range(2+parasols%3):p=scene.attach('3062b',to=p.open[0],by=('tube',0),color='sand green')
        p=scene.attach('3960',to=p.open[0],by=('tube',0),orient=ID,
                       color='green' if parasols%2 else 'dark azure')
        scene.attach('98138',to=p.stud[0],by=('tube',0),color='white')
        reserve(cells);parasols+=1
    stalks=0
    for i,j in candidates:
        cells=[(i,j),(i+1,j),(i,j+1),(i+1,j+1)]
        if stalks>=26:break
        if not free(cells):continue
        p=scene.attach('85861',to=grid[i,j],by=('tube',0),color='olive green')
        rod=scene.attach('30374',to=p.clip[0],by=('bar',0),orient=ID,slide=36,color='sand green')
        scene.attach('4740',to=rod.bar[0],by=('clip',0),orient=ID,slide=36,color='white')
        reserve(cells);stalks+=1
    shoots=0
    for i,j in candidates:
        cells=[(i,j-1),(i,j),(i,j+1)]
        if shoots>=16:break
        if not free(cells):continue
        scene.attach('15279',to=grid[i,j],by=('tube',0),orient=ID,
                     color='white' if shoots%4==0 else 'sand green')
        reserve(cells);shoots+=1
    # Fine texture: spores, small nodules, moss and occasional shoots.
    for i,j in candidates:
        if not free([(i,j)]):continue
        if rng.random()<0.66:
            p=scene.attach('6141',to=grid[i,j],by=('tube',0),
                         color=rng.choice(['olive green','dark green','sand green','dark turquoise']))
            if rng.random()<0.45:
                scene.attach('98138',to=p.stud[0],by=('tube',0),
                             color='white' if rng.random()<0.32 else 'sand green')
            reserve([(i,j)])
    for i,j in low_soil:
        if rng.random()<0.72:
            p=scene.attach('6141',to=grid[i,j],by=('tube',0),color='olive green')
            if rng.random()<0.55:
                scene.attach('98138',to=p.stud[0],by=('tube',0),
                             color='white' if rng.random()<0.25 else 'sand green')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=25,el=22,width=1600,height=1200)
    view(model,Path(__file__).with_name('back.png'),az=205,el=25,width=1600,height=1200)
