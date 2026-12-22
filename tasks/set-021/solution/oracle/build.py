"""The Unexpected Arrival: a giant toy engine bursts out of a suburban home."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

Y90 = spin(UP, 90)
Y180 = spin(UP, 180)
FRONT = spin((1, 0, 0), -90)

# All architectural coordinates are stud-cell edges. Heights are LDraw units.
RECT = {
    (1,1,24):'3005', (2,1,24):'3004', (3,1,24):'3622', (4,1,24):'3010',
    (6,1,24):'3009', (8,1,24):'3008', (2,2,24):'3003', (3,2,24):'3002', (4,2,24):'3001',
    (1,1,8):'3024', (2,1,8):'3023', (3,1,8):'3623', (4,1,8):'3710', (6,1,8):'3666',
    (8,1,8):'3460', (2,2,8):'3022', (4,2,8):'3020', (4,4,8):'3031',
    (8,6,8):'3036', (12,6,8):'3028', (16,8,8):'92438',
}

def rect(a,x,z,w,d,bottom,h,c,stem=None):
    rot=Y90 if stem=='87079' and w==2 and d==4 else ID
    if stem is None:
        if (w,d,h) in RECT: stem=RECT[w,d,h]
        else: stem=RECT[d,w,h]; rot=Y90
    return a.add(stem, color=c, pose=move(20*(x+w/2),bottom-h,20*(z+d/2)) @ rot)

def fill(a,x,z,w,d,bottom,h,c):
    # Small interlocking bricks give the boiler genuine LEGO texture.
    for zz in range(z,z+d,2):
        dd=min(2,z+d-zz)
        xx=x
        while xx<x+w:
            ww=min(4,x+w-xx)
            if dd==2 and ww in (1,3): ww=2 if ww>1 else 1
            rect(a,xx,zz,ww,dd,bottom,h,c)
            xx+=ww


def wall_run(a,cells,fixed,axis,bottom,c,stagger=0,h=24):
    cells=set(cells)
    while cells:
        start=min(cells); end=start
        while end+1 in cells: end+=1
        n=end-start+1
        pos=start
        while n:
            take=3 if n==5 else min(4,n)
            if stagger and pos==start and n>1: take=1
            if axis=='x': rect(a,pos,fixed,take,1,bottom,h,c)
            else: rect(a,fixed,pos,1,take,bottom,h,c)
            cells.difference_update(range(pos,pos+take)); pos+=take; n-=take


def window(a,x,z,bottom,side=False):
    # Four studs, three bricks high, with working glass insert.
    rot=Y90 if side else Y180
    wx=20*(x+.5) if side else 20*(x+2)
    wz=20*(z+2) if side else 20*(z+.5)
    f=a.add('3853',color='white',pose=move(wx,bottom-72,wz) @ rot)
    a.attach('3855b',to=f.hinge[6],by=('hinge',0),color='trans light blue',orient=rot)
    return f


def make_house():
    h=Assembly('Suburban house with shattered side wall')
    # A low gray foundation and warm tan brickwork.
    for k in range(16):
        bottom=-24*k
        c='light bluish gray' if k==0 else ('white' if k in (7,15) else 'tan')
        front=set(range(-22,10))
        if k<15:
            if k<5: lo,hi=-19,2
            else:
                lo=[-18,-17,-18,-17,-18,-17,-16,-17,-16,-15][k-5]
                hi=[0,1,0,0,-1,0,-1,0,-1,0][k-5]
            front.difference_update(range(lo,hi))
        if k in (3,4,5,11,12,13): front.difference_update(range(4,8))
        wall_run(h,front,-1,'x',bottom,c)
        wall_run(h,range(-22,10),-19,'x',bottom,c,k%2)
        wall_run(h,range(-18,-1),-22,'z',bottom,c,k%2)
        right=set(range(-18,-1))
        if k<6: right.difference_update(range(-12,-8))
        if k in (3,4,5): right.difference_update(range(-6,-2))
        if k in (11,12,13):
            right.difference_update(range(-17,-13)); right.difference_update(range(-6,-2))
        wall_run(h,right,9,'z',bottom,c,k%2)
    for b in (-72,-264): window(h,4,-1,b)
    window(h,9,-6,-72,True)
    for zz in (-17,-6): window(h,9,zz,-264,True)
    # Intact front door on the perpendicular facade.
    door=h.add('60596',color='white',pose=move(190,-144,-200) @ Y90)
    d=h.attach('60623',to=door.hinge[0],by=('hinge',0),color='dark turquoise',orient=Y90)
    h.attach('6141',to=d.open[1],by=('tube',0),color='pearl gold')
    # Continuous roof deck ties all four walls together.
    fill(h,-23,-21,36,22,-384,8,'white')
    # An offset second deck layer locks every ceiling plate together.
    for xx in (-21,-13,-5,3):
        for zz in (-20,-14,-8): rect(h,xx,zz,8,6,-392,8,'white')
    fill(h,-23,-2,36,3,-392,8,'white')
    for xx in (-23,11): fill(h,xx,-20,2,18,-392,8,'white')
    # Stepped gables fill the space below the pitched roof.
    for k in range(4):
        for xx in (-23,12):
            wall_run(h,range(-18+2*k,-2-2*k),xx,'z',-400-24*k,'tan',k%2)
    # Two pitched tiled roof planes. Each slope row seats on the previous one.
    for row in range(5):
        for xx in range(-23,13,2):
            h.add('3298',color='dark red',pose=move(20*(xx+1),-424-24*row,-30-40*row) @ Y180)
            if not (xx==3 and row in (2,3)):
                h.add('3298',color='dark red',pose=move(20*(xx+1),-424-24*row,-370+40*row))
    # Ridge caps and neat eaves.
    for xx in range(-23,13,4): rect(h,xx,-11,4,2,-520,8,'dark red')
    # A small brick chimney well behind the locomotive's funnel.
    for k in range(7): rect(h,3,-16,2,2,-400-24*k,24,'dark bluish gray')
    rect(h,2,-17,4,4,-568,8,'light bluish gray')
    return h


def make_face():
    a=Assembly('Kind smiling gray face')
    dish=a.add('50990b',color='light bluish gray')
    plate=a.attach('3958',to=dish.stud[0],by=('hole',14),orient=ID,color='light bluish gray')
    for sx in (-20,20):
        eye=a.attach('18674',to=plate.stud.near((sx-10,-8,-30)),by=('hole',0),orient=ID,color='white')
        a.attach('98138',to=eye.open[0],by=('tube',0),orient=ID,color='black')
    nose=a.attach('18674',to=plate.stud.near((-10,-8,10)),by=('hole',0),orient=ID,color='light bluish gray')
    a.attach('98138',to=nose.open[0],by=('tube',0),orient=ID,color='light bluish gray')
    for x in (-30,30):
        for z in (30,50):
            a.attach('25269',to=plate.stud.near((x,-8,z)),by=('hole',0),orient=spin(UP,90 if x>0 else 0),color='black')
    a.attach('3069b',to=plate.stud.near((-10,-8,50)),by=('hole',0),orient=ID,color='black')
    # Two short eyebrows complete the friendly expression.
    for x in (-30,10):
        a.attach('3069b',to=plate.stud.near((x,-8,-50)),by=('hole',0),orient=ID,color='dark bluish gray')
    occupied=set()
    for x in (-30,-10,10,30):
        for z in (-50,-30,-10): occupied.add((x,z))
    for x in (-10,10):
        for z in (10,30): occupied.add((x,z))
    occupied.update((x,z) for x in (-30,30) for z in (30,50))
    occupied.update((x,50) for x in (-10,10))
    for x in (-50,-30,-10,10,30,50):
        for z in (-50,-30,-10,10,30,50):
            if (x,z) not in occupied:
                a.attach('3070b',to=plate.stud.near((x,-8,z)),by=('hole',0),orient=ID,color='light bluish gray')
    return a,dish.hole[0]


def make_badge():
    b=Assembly('Yellow number one on blue side tank')
    plate=b.add('3031',color='blue')
    b.attach('63864',to=plate.stud.near((-30,0,-10)),by=('hole',0),orient=ID,color='yellow')
    b.attach('63864',to=plate.stud.near((30,0,-30)),by=('hole',0),orient=Y90,color='yellow')
    b.attach('3070b',to=plate.stud.near((-30,0,10)),by=('hole',0),orient=ID,color='yellow')
    return b,plate.tube[4]


def make_rod():
    rod=Assembly('Silver driving wheel connecting rod')
    plate=rod.add('4282',color='light bluish gray')
    for x in (-150,-70,10,90):
        rod.attach('87079',to=plate.stud.near((x,0,-10)),by=('hole',0),orient=ID,color='light bluish gray')
    return rod,plate.tube[0]


def make_engine():
    e=Assembly('Gigantic blue toy locomotive')
    cx=-180
    # Hidden, stud-connected underframe anchors the oversized toy to the lawn.
    for k in range(2): fill(e,-13,-14,8,24,-24*k,24,'black')
    fill(e,-17,-14,16,22,-48,8,'black')
    # Side wheel supports, and a continuous deck above them.
    for side in (-1,1):
        hubs=[]
        for zz in (-180,-40,100):
            # The outward-facing studs mount six large blue driving wheels.
            rot=spin(UP,90 if side==1 else -90)
            holder=e.add('87087',color='black',pose=move(cx+side*150,-80,zz+10) @ rot)
            orient=spin((0,0,1),90 if side==1 else -90)
            spacer=e.attach('4032a',to=holder.open[0],by=('tube',0),color='black',orient=orient)
            wheel=e.attach('44375b',to=spacer.stud[0],by=('hole',0),color='blue',orient=orient)
            hub=e.attach('18674',to=wheel.stud[0],by=('hole',0),color='blue',orient=orient)
            hubs.append(hub)
        rod,rod_anchor=make_rod()
        e.attach(rod,to=hubs[0].open[0],by=rod_anchor,orient=spin((0,0,1),90 if side==1 else -90) @ Y90)
    for zz in range(-14,8):
        omit={-17,-2} if zz in (-9,-2,5) else set()
        wall_run(e,[xx for xx in range(-17,-1) if xx not in omit],zz,'x',-56,'black',zz%2)
    fill(e,-17,-14,16,22,-80,8,'blue')
    fill(e,-17,-14,16,22,-88,24,'blue')
    # Red running-board line, kept visible beside the blue tanks.
    fill(e,-17,-14,16,22,-112,8,'red')
    fill(e,-17,-14,16,22,-120,8,'blue')
    fill(e,-15,-7,12,14,-128,8,'blue')
    wall_run(e,[x for x in range(-15,-3) if x not in (-10,-9)],7,'x',-128,'blue',h=8)
    rect(e,-10,7,2,2,-128,8,'blue')
    # Horizontal boiler with an octagonal cross-section.
    for k,width in enumerate((6,10,12,12,12,12,10)):
        fill(e,-9-width//2,-6,width,12,-136-24*k,24,'blue')
    fill(e,-11,-6,4,12,-304,24,'blue')
    for zz in range(-6,6,2):
        e.add('93606',color='blue',pose=move(cx-80,-328,20*(zz+1)) @ Y90)
        e.add('93606',color='blue',pose=move(cx+80,-328,20*(zz+1)) @ spin(UP,-90))
    # Black front collar / smoke box, and SNOT connection for the face.
    for k,width in enumerate((6,10,12,12,12,12,10,6)):
        fill(e,-9-width//2,6,width,2,-136-24*k,24,'black')
    # A hidden tower and a four-plate spacer support the face ahead of the boiler.
    for k in range(5): rect(e,-10,8,2,1,-136-24*k,24,'black')
    holder=e.add('11211',color='black',pose=move(cx,-280,170) @ Y180)
    face,anchor=make_face()
    mount=holder
    for _ in range(4):
        if mount is holder:
            mount=e.attach('4032a',to=holder.open[1],by=('hole',0),orient=FRONT,color='black')
        else:
            mount=e.attach('4032a',to=mount.stud[0],by=('hole',0),orient=FRONT,color='black')
    e.attach(face,to=mount.stud[0],by=anchor,orient=FRONT)
    # Side tanks rise beside the boiler and carry the familiar yellow number 1.
    for xx in (-17,-3):
        for k in range(5):
            if k==3:
                outer=xx if xx==-17 else xx+1
                for xc in (xx,xx+1):
                    wall_run(e,[z for z in range(-10,6) if not (xc==outer and z==3)],xc,'z',-200,'blue')
                orient=spin(UP,-90 if xx==-17 else 90)
                holder=e.add('87087',color='blue',pose=move(20*(outer+.5),-224,70) @ orient)
                badge,anchor=make_badge()
                e.attach(badge,to=holder.open[0],by=anchor,orient=spin((0,0,1),-90 if xx==-17 else 90) @ (Y180 if xx==-17 else ID))
            else: fill(e,xx,-10,2,16,-128-24*k,24,'blue')
        for zz in range(-10,6,4):
            top=rect(e,xx,zz,2,4,-248,8,'blue')
            rect(e,xx,zz,2,4,-256,8,'blue',stem='87079')
    # The oversized cab sits within the broken house.
    for xx in (-16,-3):
        for k in range(10): rect(e,xx,-14,1,4,-136-24*k,24,'blue')
    for k in range(10): rect(e,-15,-14,4,1,-136-24*k,24,'blue')
    fill(e,-17,-15,16,6,-376,8,'black')
    # Funnel nearly meets the house's ridge.
    last=None
    for k in range(7):
        last=e.add('87081',color='black',pose=move(cx,-352-24*k,100))
    e.add('11213',color='black',pose=move(cx,-504,100))
    e.add('7212',color='black',pose=move(cx,-512,100))
    # A small blue steam dome.
    e.add('3941',color='blue',pose=move(cx,-352,-60))
    e.add('4150',color='blue',pose=move(cx,-360,-60))
    # The projecting red buffer beam and chunky round black buffers.
    rect(e,-11,9,4,1,-48,24,'black')
    rect(e,-11,9,4,1,-72,8,'black')
    rect(e,-11,9,4,1,-80,8,'black')
    fill(e,-18,9,18,2,-88,24,'red')
    wall_run(e,range(-18,0),9,'x',-112,'red',1)
    wall_run(e,[x for x in range(-18,0) if x not in (-16,-3)],10,'x',-112,'red')
    for bx in (-310,-50):
        mount=e.add('87087',color='red',pose=move(bx,-136,210) @ Y180)
        e.attach('3960',to=mount.open[0],by=('tube',0),orient=FRONT,color='black')
    for xx in range(-18,0,2): rect(e,xx,10,2,1,-136,8,'red',stem='3069b')
    for xx in range(-18,0,3): rect(e,xx,9,3,1,-136,8,'red',stem='63864')
    return e


def make_person(name,shirt,legs,hair,armangles):
    f=Assembly(name)
    hips=f.add('3815b',color=legs)
    for s,i in (('3816',0),('3817',1)):
        f.attach(s,to=hips.hinge[i],by=('hinge',0),color=legs)
    torso=f.attach('973p28' if shirt=='dark orange' else '973p03',to=hips.fixed[1],by=('fixed',0),color=shirt)
    for s,i in (('3818',0),('3819',1)):
        arm=f.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=armangles[i],color=shirt)
        f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=f.attach('3626cp80',to=torso.pin[0],by=('socket',0),yaw=180,color='yellow')
    f.attach(hair,to=head.open[0],by=('tube',0),color='reddish brown' if hair=='3901' else 'dark brown')
    return f


def make_car():
    a=Assembly('Small parked yellow hatchback')
    # The tyre treads rest on the smooth driveway at y=-8.
    axles=[]
    for zz in (-50,50):
        axle=a.add('2926',color='black',pose=move(0,-38,zz))
        axles.append(axle)
        for i in range(2):
            rim=a.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='light bluish gray')
            a.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
    # Bed underside y=-38; wheel plates seat to its bottom.
    a.add('3035',color='black',pose=move(0,-46,0) @ Y90) # plate 4x8
    for zz in (-3,-1,1): rect(a,-2,zz,4,2,-46,8,'yellow')
    rect(a,-2,-4,4,1,-46,8,'yellow')
    rect(a,-2,3,4,1,-46,8,'yellow')
    # Cabin side pillars around clear windscreen and back window.
    for xx in (-2,1): rect(a,xx,-1,1,3,-54,24,'yellow')
    # A brick-built glass cabin is easy to read even at diorama scale.
    rect(a,-1,-1,2,3,-54,24,'trans light blue')
    rect(a,-2,-1,4,2,-78,8,'black')
    rect(a,-2,1,4,1,-78,8,'black')
    for xx in (-2,1):
        rect(a,xx,3,1,1,-54,8,'trans clear',stem='3070b')
        rect(a,xx,-4,1,1,-54,8,'trans red',stem='3070b')
    rect(a,-1,3,2,1,-54,8,'black',stem='2412b')
    rect(a,-2,2,4,1,-54,8,'yellow',stem='2431')
    return a


def build():
    s=Assembly('The Unexpected Arrival')
    # Twelve base modules, joined by the path and discrete plates over their seams.
    for x in (-480,-160,160,480):
        for z in (-320,0,320):
            s.add('91405',color='green',pose=move(x,0,z))
    # Lock the base modules together where they meet.
    for x in (-320,0,320):
        for z in (-440,440): rect(s,x//20-2,z//20-1,4,2,0,8,'green')
    for z in (-160,160):
        for x in (-600,600): rect(s,x//20-1,z//20-2,2,4,0,8,'green')
    # Trimmed lawns and a paved driveway / front-door path.
    for xx in range(14,24,2):
        for zz in range(6,19,2): rect(s,xx,zz,2,2,0,8,'light bluish gray',stem='3068b')
    for xx in range(10,14,2):
        for zz in range(-12,7,2): rect(s,xx,zz,2,2,0,8,'light bluish gray',stem='3068b')
    for xx in range(10,14,2):
        for zz in range(8,20,2): rect(s,xx,zz,2,2,0,8,'light bluish gray',stem='3068b')
    s.add(make_house())
    s.add(make_engine())
    car=make_car(); s.add(car,pose=move(350,0,240))
    # Two onlookers turn toward the enormous face with arms raised.
    for name,x,z,shirt,legs,hair,ang,turn in (
        ('Resident pointing at the locomotive',230,250,'dark orange','dark blue','3901',(245,120),-50),
        ('Resident astonished beside the car',230,350,'medium blue','dark bluish gray','20877',(235,120),-70),
    ):
        fig=make_person(name,shirt,legs,hair,ang)
        # Feet reach the paving at y=-8.
        s.add(fig,pose=move(x,-48,z) @ spin(UP,turn))
    # Four fallen jagged wall panels spread across the lawn below the buffers.
    for x,z,w,d in ((-17,13,6,3),(-8,15,4,3),(-21,8,3,4),(-13,19,5,2)):
        fill(s,x,z,w,d,0,8,'tan')
        for xx in range(x,x+w,2):
            rect(s,xx,z,min(2,x+w-xx),1,-8,8,'white' if z==13 else 'tan')
    for x,z in ((-19,15),(-3,12),(-10,12),(-23,12),(-6,20),(-16,17)):
        rect(s,x,z,1,1,0,24,'tan')
    for x,z in ((-20,17),(-4,19),(-22,6),(-9,21)):
        rect(s,x,z,2,2,0,8,'dark red')
        s.add('3039',color='dark red',pose=move(20*(x+1),-32,20*(z+1.5)))
    # Flower beds at the undamaged side and along the left garden boundary.
    for x,z in ((-27,-14),(-27,-8),(-27,-2),(17,-16),(20,-16),(23,-16)):
        p=rect(s,x,z,2,2,0,8,'reddish brown')
        shrub=s.attach('4728',to=p.stud[0],by=('tube',0),color='dark green')
        s.attach('33291',to=shrub.open[0],by=('tube',0),color='yellow' if x<0 else 'red')
    # A low picket fence and gateposts reinforce the suburban setting.
    for z in range(-18,3,3):
        rect(s,-29,z,1,1,0,24,'white')
        rect(s,-29,z,1,1,-24,24,'white')
    for z in range(-18,2,3): rect(s,-29,z,1,3,-48,8,'white')
    return s


if __name__ == '__main__':
    model=build()
    check(model)
    folder=Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model,folder / 'preview.png',az=148,el=24,width=1600,height=1100)
