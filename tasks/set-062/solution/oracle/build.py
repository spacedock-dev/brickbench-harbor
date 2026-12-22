"""Truffula Grove: a connected, brick-built storybook display.

Run this file to validate, export model.mpd and render preview.png.
All dimensions use LDraw units; negative Y is up.
"""
from brickagent import *

def crown(shade="bright pink"):
    """A hollow globe, with two hemispheres and a petal-fringed equator."""
    a=Assembly(f"{shade} tufted crown")
    top=a.add('11213',pose=move(0,-8,-10),color=shade)
    # Upper quadrants: native quadrant points +X and -Z.
    domes=[]
    for angle in [0,90,180,270]:
        rot=spin(UP,angle)
        # origin is inward stud at +/-10 around center
        local=rot @ move(10,0,-10)
        ox,_,oz=local.matrix[:3,3]
        d=a.attach('88293',to=top.stud.near((ox,-8,oz-10)),by=('hole',2),orient=rot,color=shade);domes.append(d)
        f=a.attach('24866',to=d.stud[0],by=('tube',0),color=shade)
        a.attach('6908',to=f.open[0],by=('hole',0),color=shade)
    # Ring of side studs, beneath the plate
    side=[]
    for x,z,ang in [(-20,-60,0),(20,-60,0),(-20,40,180),(20,40,180),(-50,-30,270),(-50,10,270),(50,-30,90),(50,10,90)]:
        b=a.add('11211',pose=move(x,0,z)@spin(UP,ang),color=shade);side.append(b)
        for s in b.open:
            f=a.attach('24866',to=s,by=('tube',0),color=shade)
            tip=a.attach('24866',to=f.open[0],by=('tube',0),yaw=36,color=shade)
            a.attach('6908',to=tip.open[0],by=('hole',0),color=shade)
    # downward stud bracket clips onto front row and hangs lower plate
    inner=a.add('11211',color=shade)
    br=a.attach('99207',to=inner.open[0],by=('hole',0),orient=spin((1,0,0),90),color=shade)
    # Inverted lower plate: its hole at (-10, 8, 30) seats on the bracket.
    low=a.attach('11213',to=br.open[0],by=('hole',12),orient=spin((1,0,0),180),color=shade)
    
    # four inverted quadrants at bottom
    for angle in [0,90,180,270]:
        orient=spin((1,0,0),180)@spin(UP,angle)
        # find plate stud by source transformed mounting coordinate consistent with top
        ox,_,oz=(spin(UP,angle)@move(10,0,-10)).matrix[:3,3]
        d=a.attach('88293',to=low.stud.near((ox,32,-oz-10)),by=('hole',2),orient=orient,color=shade)
        if angle==0:
            mount=a.attach('85861',to=d.stud[0],by=('tube',0),color=shade)
        else:
            f=a.attach('24866',to=d.stud[0],by=('tube',0),color=shade)
            a.attach('6908',to=f.open[0],by=('hole',0),color=shade)
    return a,mount.clip[0]


def character():
    a=Assembly('Keeper of the grove')
    feet=[a.add('3941',pose=move(x,0,0),color='orange') for x in [-20,20]]
    bridge=a.attach('3031',to=feet[0].stud.near((-10,0,-10)),by=('hole',5),orient=ID,color='orange')
    b=a.attach('87081',to=bridge.stud.near((-10,-8,-10)),by=('hole',3),orient=ID,color='orange')
    b=a.attach('87081',to=b.stud[3],by=('hole',3),orient=ID,color='orange')
    sh=[]
    for x,ang in [(-20,180),(20,0)]:
        p=a.attach('22890',to=b.stud.near((x-10,-56,10)),by=('hole',0 if ang==0 else 1),orient=spin(UP,ang),color='orange')
        sh.append(p)
    front=a.attach('3710',to=b.stud[3],by=('hole',1),orient=ID,color='orange')
    # first head row
    heads=[]
    for x in [-20,20]:
        h=a.attach('11211',to=front.stud.near((x-10,-64,-30)),by=('hole',0),orient=ID,color='orange');heads.append(h)
    # bridge rear row with normal brick
    rear=a.attach('3010',to=sh[0].open.near((-30,-64,10)),by=('hole',0),orient=ID,color='orange')
    mid=a.attach('3020',to=heads[0].stud[0],by=('hole',0),orient=ID,color='orange')
    upper=[]
    for h in heads:
        u=a.attach('11211',to=mid.stud.near(h.stud[0].at),by=('hole',0),orient=ID,color='orange');upper.append(u)
    rear2=a.attach('3010',to=mid.stud.near((-30,-96,10)),by=('hole',0),orient=ID,color='orange')
    top=a.attach('3020',to=upper[0].stud[0],by=('hole',0),orient=ID,color='orange')
    # The curved cap has a recessed rear underside, supported one plate higher.
    a.attach('3710',to=top.stud.near((-30,-128,10)),by=('hole',0),orient=ID,color='orange')
    for x in [-20,20]:
        a.attach('15068',to=top.stud.near((x-10,-128,-30)),by=('hole',2),orient=ID,color='orange')
    # Rounded cheeks soften the face.
    for h in upper:
        cheek=h.open[0] if h==upper[0] else h.open[1]
        a.attach('6908',to=cheek,by=('hole',0),color='orange')
    # Eyes and magnificent moustache.
    for h in upper:
        eye=h.open[1] if h==upper[0] else h.open[0]
        a.attach('98138p07',to=eye,by=('tube',0),color='white')
    # tapered moustache halves and fringes
    for i,h in enumerate(heads):
        inner=h.open[1] if i==0 else h.open[0]
        outer=h.open[0] if i==0 else h.open[1]
        a.attach('15208',to=outer,by=('hole',1 if i==0 else 0),orient=spin((1,0,0),90),color='yellow')
        ext=a.attach('6141',to=inner,by=('tube',0),color='yellow')
        ext=a.attach('6141',to=ext.stud[0],by=('tube',0),color='yellow')
        a.attach('50950',to=ext.stud[0],by=('hole',0),orient=spin((1,0,0),90)@spin(UP,-90 if i==0 else 90),color='yellow')
    # Arms use small ball joints; one gestures upward.
    for i,p in enumerate(sh):
        limb=a.attach('14418',to=p.ball[0],by=('ball',0),orient=spin((0,0,1),315 if i==0 else 135),color='orange')
        a.attach('3070b',to=limb.open[1],by=('hole',0),color='orange')
        a.attach('33176',to=limb.open[0],by=('tube',0),color='orange')
    return a,feet[0].hole[0]

def tree(shade, bands):
    a = Assembly(f'{shade} mature tree {bands}')
    root = a.add('3062b', color='yellow')
    tip = root
    for _ in range(bands):
        stripe = a.attach('85861', to=tip.open[0], by=('tube', 0), orient=ID, color='black')
        tip = a.attach('3062b', to=stripe.open[0], by=('tube', 0), orient=ID, color='yellow')
    # A bar reverses the direction of the studs under the globe.
    bar = a.attach('30374', to=tip.clip[0], by=('bar', 0), orient=ID, slide=-12, color='black')
    collar = a.attach('85861', to=tip.open[0], by=('tube', 0), orient=ID, color='black')
    a.attach('85861', to=collar.open[0], by=('tube', 0), orient=ID, color='black')
    globe, mount = crown(shade)
    a.attach(globe, to=bar.bar[0], by=mount, orient=ID, slide=36.5)
    return a, root.tube[0]


def sapling():
    a = Assembly('The young tree')
    root = a.add('3062b', color='yellow')
    stripe = a.attach('85861', to=root.open[0], by=('tube', 0), color='black')
    stem = a.attach('3062b', to=stripe.open[0], by=('tube', 0), color='yellow')
    stripe = a.attach('85861', to=stem.open[0], by=('tube', 0), color='black')
    lower = a.attach('20953', to=stripe.open[0], by=('tube', 0), color='bright pink')
    core = a.attach('4733', to=lower.stud[0], by=('hole', 0), orient=ID, color='bright pink')
    for s in core.open:
        a.attach('33176', to=s, by=('tube', 0), color='bright pink')
    return a, root.tube[0]


def build():
    scene = Assembly('TRUFFULA GROVE — Keeper and the new tree')
    # Two crossed plate courses create a rigid display base.
    for x in (-160, 160):
        for z in (-160, 0, 160):
            scene.add('92438', pose=move(x, 0, z), color='black')
    floor = []
    for x in (-240, -80, 80, 240):
        for z in (-180, -60, 60, 180):
            floor.append(scene.add('3036', pose=move(x, -8, z), color='bright green'))

    def ground(x, z):
        p = min(floor, key=lambda p: (p.pose.matrix[0, 3]-x)**2 + (p.pose.matrix[2, 3]-z)**2)
        return p.stud.near((x, -8, z))

    cells = [(x, z) for x in range(-310, 311, 20) for z in range(-230, 231, 20)]
    used = set()

    # One-stud black trim gives the vignette a crisp, finished edge.
    for x, z in cells:
        if abs(x) == 310 or abs(z) == 230:
            scene.attach('3070b', to=ground(x, z), by=('hole', 0), orient=ID, color='black')
            used.add((x,z))

    def reserve(cx, cz, radius):
        for x,z in cells:
            if (x-cx)**2 + (z-cz)**2 < radius**2:
                used.add((x,z))

    # The raised circular clearing bridges both halves of the base.
    mound = scene.attach('11213', to=ground(-10, -90), by=('hole', 10), orient=ID, color='dark tan')
    reserve(0, -80, 75)
    stump = scene.attach('87081', to=mound.stud.near((-10, -16, -90)), by=('hole', 3), orient=ID, color='reddish brown')
    stump = scene.attach('87081', to=stump.stud[3], by=('hole', 3), orient=ID, color='reddish brown')
    cut = scene.attach('60474', to=stump.stud[3], by=('hole', 3), orient=ID, color='tan')
    keeper, feet = character()
    scene.attach(keeper, to=cut.stud[0], by=feet, orient=ID)
    # The exposed cut surface has light wood around the keeper's feet.
    for s in cut.stud:
        x, y, z = s.at
        if abs(z+80) >= 29:
            scene.attach('98138', to=s, by=('tube', 0), color='dark tan')

    specs = [(-230,170,'bright pink',12), (-70,170,'orange',14),
             (90,170,'yellow',11), (230,110,'bright pink',13),
             (-250,-30,'orange',10), (210,-110,'yellow',10)]
    for x,z,shade,bands in specs:
        unit, root = tree(shade, bands)
        scene.attach(unit, to=ground(x,z), by=root, orient=ID)
        used.add((x,z))
    young, root = sapling()
    scene.attach(young, to=ground(90,-130), by=root, orient=ID)
    reserve(90,-130,28)

    # A small handful of rolling grass patches provides low relief.
    for cx,cz in [(-160,-140),(-180,60),(140,40),(240,-180)]:
        patch = scene.attach('60474', to=ground(cx-10,cz-10), by=('hole',3), orient=ID, color='lime')
        reserve(cx,cz,52)
        for i in [0,1,2,5,6,9,10,11]:
            scene.attach('24866', to=patch.stud[i], by=('tube',0), color='lime')

    # A gently winding path, built from small warm-toned pavers.
    for x,z in cells:
        if (x,z) in used:
            continue
        center = -25 + (z+200)*0.17
        in_path = (-220 <= z <= 110 and abs(x-center) < (35 if z< -130 else 45))
        if in_path:
            shade = ['tan','dark tan','tan','nougat'][(x//20 + z//20) % 4]
            scene.attach('98138' if (x//20+z//20)%3==0 else '3070b',
                         to=ground(x,z), by=('tube',0) if (x//20+z//20)%3==0 else ('hole',0),
                         orient=ID, color=shade)
            used.add((x,z))

    # Grass blades and small blossoms are kept low around the focal clearing.
    grasses = [(-290,-190),(-270,90),(-190,190),(-130,110),
               (-170,-30),(-110,-190),(170,-210),(270,-50),
               (270,190),(130,110),(-290,190),(190,30)]
    for i,(x,z) in enumerate(grasses):
        if (x,z) not in used:
            scene.attach('15279', to=ground(x,z), by=('tube',0), orient=spin(UP,90*(i%2)), color='green')
            reserve(x,z,27)

    for x,z in [(-210,-190),(-150,-210),(-270,-130),(170,-170),
                (250,-150),(250,30),(-190,130),(50,90),(-90,70)]:
        if (x,z) not in used:
            stem = scene.attach('3062b', to=ground(x,z), by=('tube',0), color='white')
            cap = scene.attach('4740p01', to=stem.open[0], by=('tube',0), orient=ID, color='red')
            scene.attach('98138', to=cap.open[0], by=('tube',0), color='red')
            reserve(x,z,34)

    # Scattered tufts and fallen colored florets soften the studded lawn.
    for x,z in cells:
        if (x,z) in used:
            continue
        key = (x//20*17 + z//20*13) % 29
        if key in (0,1,3,5,8,13):
            part = '24866' if key in (0,5,13) else '98138'
            if key == 0:
                shade = ['bright pink','yellow','orange'][(x//20-z//20)%3]
            else:
                shade = ['lime','green','bright green'][key%3]
            scene.attach(part, to=ground(x,z), by=('tube',0), orient=ID, color=shade)
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('model.mpd')
    view(model, 'preview.png', az=20, el=22, width=1600, height=1200)
