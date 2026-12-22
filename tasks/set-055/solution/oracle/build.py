"""A suburban cutaway: lunch in the dining room, a kitchen fire beyond.
All dimensions use the real LDraw connector frames; no custom geometry.
"""
from brickagent import Assembly, ID, UP, move, spin, check, view


def seated_man(label, suit, head, hair):
    fig = Assembly(label)
    hips = fig.add('3815b', color=suit)
    legs = []
    for stem, i, angle in [('3816c', 0, 270), ('3817c', 1, 90)]:
        legs.append(fig.attach(stem, to=hips.hinge[i], by=('hinge', 0), yaw=angle, color=suit))
    torso = fig.attach('973p18', to=hips.fixed[1], by=('fixed', 0), color=suit)
    for stem, i, angle in [('3818', 0, 225), ('3819', 1, 135)]:
        arm = fig.attach(stem, to=torso.hinge[i], by=('hinge', 0), yaw=angle, color=suit)
        fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='yellow')
    face = fig.attach(head, to=torso.pin[0], by=('socket', 0), color='yellow', yaw=0)
    fig.attach(hair, to=face.open[0], by=('tube', 0), color='reddish brown' if suit == 'blue' else 'black')
    return fig, legs[0].hole[0]


def hamburger():
    unit = Assembly('Hamburger — bun, beef, lettuce and toasted crown')
    bun = unit.add('4032a', color='tan')
    beef = unit.attach('4032a', to=bun.stud[0], by=('hole', 0), orient=ID, color='reddish brown')
    salad = unit.attach('18674', to=beef.stud[0], by=('hole', 0), orient=ID, color='lime')
    unit.attach('4740', to=salad.open[0], by=('tube', 0), orient=ID, color='tan')
    return unit, bun.hole[0]


def fries():
    unit = Assembly('Golden fries in a red carton')
    base = unit.add('3022', color='red')
    unit.attach('4865a', to=base.stud[1], by=('hole',0), orient=ID, color='red')
    for i in (0,2):
        holder=unit.attach('85861',to=base.stud[i],by=('tube',0),color='red')
        unit.attach('68211',to=holder.open[0],by=('post',0),orient=ID,color='yellow')
    return unit, base.hole[0]


class Builder:
    """Keep exact world stud positions for structural spanning placements."""
    def __init__(self):
        self.model = Assembly('Lunch at the suburban house')
        self.studs = {}
    def remember(self, p):
        for kind in ('stud', 'open'):
            for c in getattr(p, kind):
                self.studs[tuple(round(v, 5) for v in c.at)] = c
        return p
    def rect(self, stem, x, z, bottom, color, rotation=0):
        orient = spin(UP, rotation) if rotation else ID
        # x,z give the native part origin, in studs. Choose a supported underside hole.
        probe = Assembly('probe').add(stem, pose=move(x*20, 0, z*20) @ orient)
        for c in (*probe.hole, *probe.tube):
            key = (round(c.at[0], 5), round(bottom, 5), round(c.at[2], 5))
            if key in self.studs:
                p = self.model.attach(stem, to=self.studs[key], by=(c.address.split('[')[0], int(c.address.split('[')[1][:-1])), orient=orient, color=color)
                return self.remember(p)
        raise ValueError(f'No support for {stem} at {x}, {z}, bottom {bottom}; candidates={[(k,c.stem) for k,c in self.studs.items() if abs(k[0]-x*20)<1 and abs(k[2]-z*20)<1]}')
    def one(self, x, z, bottom, color, stem='3005', rotation=0):
        return self.rect(stem, x, z, bottom, color, rotation)


def build():
    b = Builder()
    m = b.model
    # A rigid 40 x 32-stud display plinth, with staggered seams in its second layer.
    for x in range(0, 40, 8):
        for z in range(0, 32, 8):
            b.remember(m.add('41539', pose=move((x+3.5)*20, 0, (z+3.5)*20), color='black'))
    for x, w in [(0,4),(4,8),(12,8),(20,8),(28,8),(36,4)]:
        for z,h in [(0,2)]+[(a,4) for a in range(2,30,4)]+[(30,2)]:
            stem={ (8,4):'3035', (4,4):'3031', (8,2):'3034', (4,2):'3020'}[(w,h)]
            b.rect(stem, x+(w-1)/2, z+(h-1)/2, 0, 'dark bluish gray')

    mounts = set()
    def footprint(x0,x1,z0,z1):
        mounts.update((x,z) for x in range(x0,x1+1) for z in range(z0,z1+1))
    footprint(3,36,3,3)
    footprint(3,3,4,22)
    footprint(36,36,4,25)
    footprint(21,21,4,10)
    footprint(21,21,19,25)
    footprint(24,34,5,8)           # fitted kitchen
    footprint(32,34,11,14)        # refrigerator
    for x in (7,16): footprint(x,x+1,10,11)
    for x in (7,16):
        for z in (14,19): footprint(x,x+1,z,z+1)
    footprint(6,11,5,6)           # sideboard
    footprint(5,6,24,25)         # indoor plant
    footprint(24,26,23,25)       # kitchen island
    footprint(1,1,27,27)
    footprint(37,38,27,28)

    # Finished flooring, wood planks in the dining room, checker tiles in the kitchen.
    for x in range(0,40,2):
        for z in range(0,32,2):
            cells = [(xx,zz) for xx in (x,x+1) for zz in (z,z+1)]
            if all(4<=xx<=35 and 4<=zz<=25 for xx,zz in cells):
                col = ('tan' if (z//2)%3 else 'dark tan') if x<21 else ('white' if ((x//2+z//2)%2) else 'light bluish gray')
            elif z>=28 and 10<=x<=28:
                col='light bluish gray'
            else:
                col='olive green'
            if any(c in mounts for c in cells):
                for xx,zz in cells:
                    ccol = col
                    if (xx,zz) in mounts: stem='3024'
                    else: stem='3070b'
                    b.one(xx,zz,-8,ccol,stem)
            else:
                b.rect('3068b',x+.5,z+.5,-8,col)

    # Back elevation, with two recessed white sash windows.
    windows = [(7,10),(14,17)]
    for course in range(8):
        y=-16-course*24
        if course == 2:
            for a,c in windows:
                w=b.rect('3853',(a+c)/2,3,-64,'white')
                m.attach('3854',to=w.hinge[1],by=('hinge',0),orient=spin(UP,90),color='trans light blue')
                m.attach('3854',to=w.hinge[4],by=('hinge',0),orient=spin(UP,270),color='trans light blue')
        x=3
        while x<=36:
            skip=next(((a,c) for a,c in windows if a<=x<=c and 2<=course<5),None)
            if skip:
                x=skip[1]+1
                continue
            # Deliberately varied brick lengths and overlapping course seams.
            end=21 if x<=21 else 36
            upcoming=[a-1 for a,c in windows if a>x and 2<=course<5]
            if upcoming: end=min(end,min(upcoming))
            n=1 if (course==7 and x>=22) or (course==6 and 11<=x<=13) else min(4 if course%2==0 else 3,end-x+1)
            stem={1:'3005',2:'3004',3:'3622',4:'3010'}[n]
            if course==6 and x==12:
                holder=b.rect('87087',x,3,y,'tan',180)
                m.attach('4150p03',to=holder.open[0],by=('hole',1),orient=spin((1,0,0),-90),color='white')
            elif course==7 and x in (22,26,28,32,35):
                p=b.rect('87087',x,3,y,'sand green',180)
                m.attach('6126b',to=p.open[0],by=('post',0),orient=ID,color='orange')
            else:
                b.rect(stem,x+(n-1)/2,3,y,'tan' if x<=21 else 'sand green')
            x+=n
    # Crown moulding and a red, deliberately incomplete roof at the cut line.
    for x in range(3,35,4):
        b.rect('3031' if x>=23 else '3020',x+1.5,3.5 if x>=23 else 2.5,-208,'white')
        roof=b.rect('3037',x+1.5,2,-216,'dark red',180)
        b.rect('2431',x+1.5,2,-240,'dark red')
    b.rect('3022',35.5,2.5,-208,'white')
    b.rect('3039',35.5,2,-216,'dark red',180)
    b.rect('3069b',35.5,2,-240,'dark red')

    # Stepped outer walls preserve the cutaway sightlines.
    for z in range(4,23):
        h = 8 if z<7 else 6 if z<11 else 3 if z<16 else 2
        for course in range(h):
            b.one(3,z,-16-course*24,'tan' if course else 'reddish brown')
        b.one(3,z,-16-h*24,'white','3070b')
    for z in range(4,26):
        h=8 if z<6 else 3 if z<10 else 2
        for course in range(h):
            b.one(36,z,-16-course*24,'sand green' if course else 'white')
        b.one(36,z,-16-h*24,'white','3070b')

    # Partition: a generous doorway connects the two rooms.
    for z in list(range(4,11))+list(range(19,26)):
        h=8 if z<=10 or z==19 else 2
        for course in range(h):
            b.one(21,z,-16-course*24,'white' if z in (10,19) else 'tan')
        if h==2: b.one(21,z,-64,'white','3070b')
    # Ten-stud lintel spanning the two full-height jambs.
    b.rect('4477',21,14.5,-208,'white',90)
    b.rect('4477',21,14.5,-216,'tan',90)

    # Dining sideboard: two cabinet fronts and a narrow polished counter.
    for x in range(6,12):
        for z in (5,6):
            b.one(x,z,-16,'reddish brown')
            p=b.one(x,z,-40,'reddish brown','87087' if z==6 else '3005',180 if z==6 else 0)
            if z==6:
                m.attach('3070b',to=p.open[0],by=('hole',0),color='dark tan')
    b.rect('6636',8.5,5,-64,'dark brown')
    b.rect('6636',8.5,6,-64,'dark brown')

    # Two comfortably seated men, both turned towards the open dining-room view.
    for x,label,suit,head,hair in [(7,'Man in a blue suit','blue','3626bpa3','3901'),(16,'Man in a dark suit','black','3626bp7g','43751')]:
        b.rect('3003',x+.5,10.5,-16,'reddish brown')
        chair=b.rect('4079',x+.5,10.5,-40,'reddish brown',180)
        fig,seat=seated_man(label,suit,head,hair)
        m.attach(fig,to=chair.stud[0],by=seat,orient=spin(UP,180))

    # Broad dining table; its four legs rise to the same connected top.
    for x in (7,16):
        for z in (14,19):
            leg=b.rect('3003',x+.5,z+.5,-16,'dark brown')
            b.rect('3003',x+.5,z+.5,-40,'dark brown')
    b.rect('3033',11.5,16.5,-64,'reddish brown')
    # Tiled table with intentional stud islands for each serving.
    burger_positions=[(8,15),(12,15),(15,15)]
    fry_positions=[(10,18),(14,18)]
    serving={(7,18),(16,18)}
    for x,z in burger_positions+fry_positions:
        serving.update((x+dx,z+dz) for dx in (0,1) for dz in (0,1))
    for x in range(7,17):
        for z in range(14,20):
            b.one(x,z,-72,'dark tan','3024' if (x,z) in serving else '3070b')
    # Each serving connects to the table through its own stud island.
    for x,z in burger_positions:
        burger,anchor=hamburger()
        key=(x*20,-80,z*20)
        m.attach(burger,to=b.studs[key],by=anchor,orient=ID)
    for x,z in fry_positions:
        unit,anchor=fries()
        m.attach(unit,to=b.studs[(x*20,-80,z*20)],by=anchor,orient=ID)
    for x,z,col in [(7,18,'white'),(16,18,'trans clear')]:
        # A coaster also provides the central connection for the mug.
        coaster=b.one(x,z,-80,'white','85861')
        m.attach('3899',to=coaster.open[0],by=('tube',0),color=col,orient=spin(UP,90 if x==7 else 270))

    # Kitchen cabinetry and cooker. The stove is behind the broad doorway.
    # Counter units at either side of the range are pale blue, with inset fronts.
    for x in range(24,35):
        for z in range(6,9):
            for course in range(3):
                stem='87087' if z==8 and course in (1,2) else '3005'
                p=b.one(x,z,-16-course*24,'light bluish gray' if 26<=x<=29 else 'medium blue',stem,180 if stem=='87087' else 0)
                if stem=='87087':
                    if course==2 and 26<=x<=29:
                        m.attach('98138',to=p.open[0],by=('tube',0),color='light bluish gray')
                    else:
                        m.attach('3070b',to=p.open[0],by=('hole',0),color='black' if 26<=x<=29 else 'white')
    for x in range(24,35):
        for z in range(6,9):
            b.one(x,z,-88,'black' if 26<=x<=29 else 'white','3024')
    # Four clearly outlined round burners on the stove top.
    for x,z in [(26,6),(28,6),(26,8),(28,8)]:
        burner=b.one(x,z,-96,'dark bluish gray','85861' if (x,z)==(28,6) else '98138')
        if (x,z)==(28,6):
            m.attach('4528',to=burner.open[0],by=('tube',0),orient=spin(UP,270),color='black')
    # Sink: a depressed dark basin set into the white countertop, and a chrome tap.
    for x in (31,32):
        for z in (6,7): b.one(x,z,-96,'dark bluish gray','3070b')
    for x in (30,33):
        for z in (6,7):
            if (x,z)!=(33,6): b.one(x,z,-96,'white','3070b')
    for x in (31,32): b.one(x,8,-96,'white','3070b')
    b.one(33,6,-96,'light bluish gray','4599b')
    # Tall refrigerator with a separate freezer, a magnet and a silver handle.
    for course in range(6):
        b.rect('3002',33,11.5,-16-course*24,'white')
        for x in (32,33,34):
            for z in (13,14):
                y=-16-course*24
                if course==4:
                    for j,col in enumerate(('white','light bluish gray','white')):
                        b.one(x,z,y-j*8,col,'3024')
                else:
                    side=(z==14 and course in (1,2,5))
                    p=b.one(x,z,y,'white','87087' if side else '3005',180 if side else 0)
                    if side:
                        if x==34 and course==2:
                            clip=m.attach('15712',to=p.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='white')
                            m.attach('87994',to=clip.clip[0],by=('bar',0),orient=ID,color='light bluish gray')
                        elif x==34 and course==5:
                            m.attach('98138',to=p.open[0],by=('tube',0),color='light bluish gray')
                        else:
                            m.attach('3070b',to=p.open[0],by=('hole',0),color='red' if x==32 and course==2 else 'white')
    for x in (32,33,34):
        for z in (11,12,13,14): b.one(x,z,-160,'white','3070b')

    # Orange tongues climb behind the cooker; charcoal embers remain at its base.
    for x in range(24,31):
        b.one(x,5,-16,'dark bluish gray')
        b.one(x,5,-40,'black')
        b.one(x,5,-64,'trans orange','3062b')
        y=-88
        if x in (24,27,30):
            b.one(x,5,y,'black','3024')
            b.one(x,5,y-8,'black','3024')
            y-=16
        holder=b.one(x,5,y,'black','85861')
        m.attach('69858',to=holder.open[0],by=('post',0),orient=spin(UP,0 if x%2 else 15),color='orange')
    # Small kitchen island in the foreground, with a wooden chopping surface.
    for x in range(24,27):
        for z in range(23,26):
            for course in range(2):
                side=z==25 and course==1
                p=b.one(x,z,-16-course*24,'medium blue','87087' if side else '3005',180 if side else 0)
                if side: m.attach('3070b',to=p.open[0],by=('hole',0),color='white')
            b.one(x,z,-64,'tan','3024' if (x,z)==(25,24) else '3070b')
    b.one(25,24,-72,'white','3899')

    # Potted plant and front garden add the domestic suburban setting.
    pot=b.rect('3941',5.5,24.5,-16,'reddish brown')
    soil=b.rect('18674',5.5,24.5,-40,'dark brown')
    leaves=m.attach('4727',to=soil.open[0],by=('tube',0),color='green')
    leaves=m.attach('4727',to=leaves.open[0],by=('tube',0),color='green')
    m.attach('24866',to=leaves.open[0],by=('tube',0),color='white')
    # Garden box on the lawn beside the path.
    pot=b.rect('3941',37.5,27.5,-16,'dark tan')
    soil=b.rect('18674',37.5,27.5,-40,'dark brown')
    m.attach('6064b',to=soil.open[0],by=('tube',0),color='dark green')
    # A low boundary post and enamel address marker.
    post=b.one(1,27,-16,'white')
    post=b.one(1,27,-40,'white','87087',180)
    m.attach('3070b',to=post.open[0],by=('hole',0),color='dark blue')
    presentation = Assembly('Suburban lunch — kitchen inferno')
    presentation.add(m, pose=spin(UP,180))
    return presentation


if __name__ == '__main__':
    model = build()
    check(model)
    from pathlib import Path
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=27, width=1600, height=1100)
    view(model, output / 'front.png', az=0, el=18, width=1600, height=1100)
