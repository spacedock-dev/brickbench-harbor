"""STREETBREAKER — a diesel locomotive loose in a rain-wet city.
Coordinates are LDraw units, with a stud grid used for all masonry.
The four office blocks, six cars, and locomotive are reusable submodels.
"""
from brickagent import Assembly, ID, UP, at, move, spin, measure, check, view, parts
from pathlib import Path

# A rectangular footprint on a half-stud-centered grid. h is the top face
# height in LDU; native origin offsets (notably slopes) are accounted for.
def rect(a, stem, x, z, h, c, turn=0):
    rot = spin(UP, turn)
    lo, hi = measure(stem)
    if stem == '87087': lo, hi = (-10, -4, -10), (10, 24, 10)
    corners = [(xx,0,zz) for xx in (lo[0],hi[0]) for zz in (lo[2],hi[2])]
    m = rot.matrix
    pts = [(m[0][0]*p[0]+m[0][2]*p[2],m[2][0]*p[0]+m[2][2]*p[2]) for p in corners]
    dx, dz = min(p[0] for p in pts),min(p[1] for p in pts)
    return a.add(stem,pose=move(x*20-dx,-h,z*20-dz)@rot,color=c)


def car(label, paint, damaged=False):
    a=Assembly(label)
    # Four small rubber tyres, on real snap-on wheel pins.
    for zz in (-3.5,3.5):
        axle=a.add('2926',pose=move(0,-23,zz*20),color='black')
        for side in range(2):
            rim=a.attach('4624',to=axle.hinge[side],by=('hinge',0),color='light bluish gray')
            a.attach('3641',to=rim.fixed[0],by=('fixed',0),color='black')
    rect(a,'3029',-2,-6,31,'black',90) # 4 x 12 chassis
    for zz in range(-4,4,2):
        rect(a,'3001',-2,zz,55,paint)
    for zz in (-5,4): rect(a,'3010',-2,zz,55,paint)
    # Wide body belt bridges the narrower chassis, clearing the wheels.
    for zz in (-6,0):
        rect(a,'3958',-3,zz,63,paint) # 6 x 6 body belt
    # Hood and trunk slopes, including a dented contrasting nose corner.
    for xx in (-3,-1,1):
        rect(a,'3039',xx,-6,87,'dark bluish gray' if damaged and xx==-3 else paint)
        rect(a,'3039',xx,4,87,paint,180)
        rect(a,'3023',xx,-4,71,paint)
        rect(a,'3069b',xx,-4,79,paint)
        rect(a,'3023',xx,3,71,paint)
        rect(a,'3069b',xx,3,79,paint)
    rect(a,'4176',-3,-3,111,'trans black')
    rect(a,'4176',-3,1,111,'trans black',180)
    for xx in (-3,2):
        for hh in (87,111):
            rect(a,'3004',xx,-1,hh,'trans black',90)
    rect(a,'3958',-3,-3,119,paint) # plate 6x6
    for xx in (-3,-1,1):
        for zz in (-3,-1,1):
            rect(a,'3068b',xx,zz,127,paint)
    # Lamps and bumper are mounted to front/rear side studs.
    for zz,turn in ((-6,0),(5,180)):
        for xx in (-2,1):
            s=rect(a,'87087',xx,zz,55,paint,turn)
            a.attach('3070b',to=s.open[0],by=('hole',0),color='trans clear' if zz<0 else 'trans red')
        for xx in (-1,0):
            s=rect(a,'87087',xx,zz,55,paint,turn)
            a.attach('2412b',to=s.open[0],by=('hole',0 if zz<0 else 1),color='dark bluish gray') if xx==-1 else None
    return a


def tower(label, floors, frame, stripe):
    a=Assembly(label)
    # 12x12 podium, with a perimeter ring and glazed curtain walls.
    for xx in (0,6):
        for zz in (0,6):
            rect(a,'3958',xx,zz,8,'dark bluish gray')
    h=8
    for f in range(floors):
        # 1-stud columns are deliberately staggered with the floor bands.
        for xx in range(12):
            for zz in (0,11):
                if xx in (0,3,6,9,11):
                    for k in range(3): rect(a,'3005',xx,zz,h+24*(k+1),frame)
        for zz in range(1,11):
            for xx in (0,11):
                if zz in (1,4,7,10):
                    for k in range(3): rect(a,'3005',xx,zz,h+24*(k+1),frame)
        # Each bay is a native window with its own glass insert.
        for xx in (1,4,7):
            for zz in (0,11): rect(a,'60593c01',xx,zz,h+72,'black')
        for zz in (2,5,8):
            for xx in (0,11): rect(a,'60593c01',xx,zz,h+72,'black',90)
        # The last front bay is a narrow blue-glass vertical accent.
        for zz in (0,11):
            for k in range(3): rect(a,'3005',10,zz,h+24*(k+1),'trans light blue')
        h+=72
        # Projecting continuous spandrel bands.
        for zz in (0,11):
            for xx in (0,6): rect(a,'3666',xx,zz,h+8,stripe)
        for xx in (0,11):
            rect(a,'3460',xx,1,h+8,stripe,90) # 1x8
            rect(a,'3023',xx,9,h+8,stripe,90)
        h+=8
        # Black infill creates a dark office floor behind the transparent glass.
        # The ring remains open inside, like a modular building.
    # Roof slab, parapet, and rooftop mechanical plant.
    for xx in (0,6):
        for zz in (0,6): rect(a,'3958',xx,zz,h+8,'dark bluish gray')
    h+=8
    for zz in (0,11):
        for xx in (0,6): rect(a,'3009',xx,zz,h+24,frame)
    for xx in (0,11):
        rect(a,'3008',xx,1,h+24,frame,90)
        rect(a,'3004',xx,9,h+24,frame,90)
    for zz in (0,11):
        for xx in (0,6): rect(a,'6636',xx,zz,h+32,'light bluish gray')
    for xx in (0,11):
        rect(a,'4162',xx,1,h+32,'light bluish gray',90)
        rect(a,'3069b',xx,9,h+32,'light bluish gray',90)
    for zz in (3,7):
        rect(a,'3001',3,zz,h+24,'light bluish gray')
        for xx in (3,5): rect(a,'2412b',xx,zz,h+32,'dark bluish gray')
    return a


def locomotive():
    a=Assembly('01 STREETBREAKER diesel locomotive')
    # Two three-axle trucks; the steel flanges touch asphalt, never rails.
    for zz in (-13.5,-9.5,-5.5,7.5,11.5,15.5):
        a.add('2878c01',pose=move(0,-63,zz*20),color='black')
    for xx in (-6,0):
        for zz in (-18,-2): rect(a,'3027',xx,zz,71,'black',90)
        rect(a,'3032',xx,14,71,'black')
    for xx in (-6,0):
        rect(a,'3795',xx,-20,71,'black')
        for zz in (-20,-12,-4,4): rect(a,'3036',xx,zz,79,'dark bluish gray',90)
        rect(a,'3958',xx,12,79,'dark bluish gray')
    # A suspended diesel fuel tank in the gap between the trucks.
    for zz in (-2,0): rect(a,'3007',-4,zz,63,'dark bluish gray')
    for zz in (-2,0): rect(a,'3034',-4,zz,39,'black')
    # Battered full-width short nose, with a yellow warning belt.
    for layer in range(5):
        h=103+24*layer
        for zz in (-18,-16,-14):
            for xx in (-5,-1,3):
                if xx==3:
                    rect(a,'3003',xx,zz,h,'yellow' if layer>=2 else 'dark bluish gray')
                else:
                    rect(a,'3001',xx,zz,h,'yellow' if layer>=2 else 'dark bluish gray')
    # Slanted top of the nose, slopes face forward.
    for xx in (-5,-3,-1,1,3):
        rect(a,'3039',xx,-18,223,'yellow')
        for zz in (-16,-14): rect(a,'3003',xx,zz,223,'yellow')
        for zz in (-16,-14): rect(a,'3022' if zz==-14 and xx in (-3,1) else '3068b',xx,zz,231,'yellow')
    # Cab and engine hood masonry; a continuous dark-teal skin.
    for layer in range(7):
        h=103+24*layer
        for zz in (-12,-10,-8,-6):
            rect(a,'3001',-5,zz,h,'dark turquoise')
            rect(a,'3001',-1,zz,h,'dark turquoise')
            rect(a,'3003',3,zz,h,'dark turquoise')
        for zz in range(-4,18,2):
            for xx in (-4,0): rect(a,'3001',xx,zz,h,'dark turquoise')
    # Glazed cab: paired windscreens, side windows and solid back wall.
    for xx in (-5,4):
        for k in range(3): rect(a,'3005',xx,-12,271+24*k,'dark turquoise')
    for xx in (-4,0): rect(a,'4033c01',xx,-12,319,'black')
    for xx in (-5,4):
        for zz in (-11,-8):
            for k in range(3): rect(a,'3005',xx,zz,271+24*k,'dark turquoise')
        for zz in (-10,-7): rect(a,'60593c01',xx,zz,319,'black',90)
    for k in range(3):
        rect(a,'3008',-4,-5,271+24*k,'dark turquoise')
        for xx in (-5,4): rect(a,'3005',xx,-5,271+24*k,'dark turquoise')
    # Broad visor and roof, its overhang accentuates the immense front.
    for xx in (-6,0):
        rect(a,'3036',xx,-13,327,'black',90)
        rect(a,'3795',xx,-5,327,'black')
    for xx in range(-6,6,2):
        rect(a,'3039',xx,-13,351,'dark turquoise')
        rect(a,'3039',xx,-5,351,'dark turquoise',180)
    for xx in (-6,0): rect(a,'3958',xx,-11,335,'dark turquoise')
    for xx in (-6,-2,2):
        for zz in (-11,-9,-7): rect(a,'87079',xx,zz,343,'dark turquoise')
    # Long hood with bevelled shoulders and three radiator fan dishes.
    for zz in range(-4,18):
        rect(a,'3040b',-4,zz,271,'dark turquoise',90)
        rect(a,'3040b',2,zz,271,'dark turquoise',-90)
    for zz in range(-4,18,2):
        rect(a,'3001',-2,zz,271,'dark turquoise')
        rect(a,'3020' if zz in (0,6,12) else '87079',-2,zz,279,'dark turquoise')
    for zz in (0,6,12):
        p=a.add('18674',pose=move(0,-287,(zz+1)*20),color='black')
        a.attach('3960',to=p.open[0],by=('tube',0),color='dark bluish gray')
    # Three rows of black radiator grilles along each hood side.
    for side in (-1,1):
        turn=-90 if side==-1 else 90
        xx=-5 if side==-1 else 4
        for zz in (0,3,6,9,12,15):
            for hh in (103,127,151): rect(a,'3005',xx,zz,hh,'dark turquoise')
            for hh in (175,199,223):
                holder=rect(a,'87087',xx,zz,hh,'dark turquoise',turn)
                a.attach('2412b',to=holder.open[0],by=('hole',0),color='black')
    # Headlights above the scarred yellow nose.
    for xx in (-3,2):
        # holders are on the nose's aftmost row, atop its flat upper deck
        s=rect(a,'87087',xx,-13,255,'dark turquoise')
        lamp=a.attach('6141',to=s.open[0],by=('tube',0),color='light bluish gray')
        a.attach('6141',to=lamp.stud[0],by=('tube',0),color='trans yellow')
    # Nose face layered plates form scuffs, grilles, and a coupler block.
    for xx in (-4,-1,2):
        s=rect(a,'87087',xx,-19,175,'yellow')
        a.attach('2412b',to=s.open[0],by=('hole',0),color='dark bluish gray')
        rect(a,'3005',xx,-19,151,'yellow')
    for xx in (-4,-1,2):
        s=rect(a,'87087',xx,-19,199,'yellow')
        a.attach('3070b',to=s.open[0],by=('hole',0),color='light bluish gray' if xx!=-1 else 'black')
    # Front plough, broad and close to the tarmac.
    for xx in (-6,-2,2):
        rect(a,'3001',xx,-20,103,'dark bluish gray')
        rect(a,'3037',xx,-20,127,'dark bluish gray')
    # Yellow edge stripes and open side walkways.
    for xx in (-6,5):
        for zz in range(-12,18,2):
            rect(a,'3069b',xx,zz,87,'yellow',90)
    return a


def traffic_signal(label):
    a=Assembly(label)
    foot=rect(a,'3022',0,0,8,'dark bluish gray')
    cone=a.attach('3942c',to=foot.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    post=cone
    for _ in range(2):
        post=a.attach('3062b',to=post.open[0],by=('tube',0),orient=ID,color='black')
    for col in ('trans green','trans yellow','trans red'):
        post=a.attach('87087',to=post.open[0] if post.what=='3062b' else post.stud[0],by=('hole',0),orient=ID,color='black')
        a.attach('6141',to=post.open[0],by=('tube',0),color=col)
    a.attach('3070b',to=post.stud[0],by=('hole',0),color='black')
    return a


def build():
    scene=Assembly('STREETBREAKER | No rails. No brakes.')
    W,D=56,64
    # Deep black presentation plinth: two crossed plate courses.
    for col,xx in enumerate(range(0,W,8)):
        if col%2:
            for zz in (0,56): rect(scene,'41539',xx,zz,0,'black')
            for zz in (8,24,40): rect(scene,'92438',xx,zz,0,'black',90)
        else:
            for zz in (0,16,32,48): rect(scene,'92438',xx,zz,0,'black',90)
    for row,zz in enumerate(range(0,D,8)):
        if row%2:
            rect(scene,'41539',0,zz,8,'black')
            for xx in (8,24,40): rect(scene,'92438',xx,zz,8,'black')
        else:
            for xx in (0,16,32): rect(scene,'92438',xx,zz,8,'black')
            rect(scene,'41539',48,zz,8,'black')
    buildings=[(0,20,4,'light bluish gray','dark bluish gray','02 Exchange House'),
               (0,48,6,'tan','dark tan','03 Mason Tower'),
               (44,24,5,'light bluish gray','sand blue','04 Pacific offices'),
               (44,48,8,'light bluish gray','dark bluish gray','05 Metro Plaza')]
    footprints=[(x,z) for x,z,*_ in buildings]
    signal_sites={(6,10),(48,10)}
    curb_sites={(x,z) for x in (10,44) for z in range(0,D,4)
                if not (12<=z<=20 or 36<=z<=44)
                and not any(bx<=x<bx+12 and bz<=z<bz+12 for bx,bz in footprints)}
    curb_supports={(x,z+dz) for x,z in curb_sites for dz in (0,2)}
    splash_sites={(22,10),(24,10),(30,10),(32,10)}
    # Rain pavement: mostly glossy dark tiles, with elongated blue reflections.
    for xx in range(0,W,2):
        for zz in range(0,D,2):
            if any(x<=xx<x+12 and z<=zz<z+12 for x,z in footprints): continue
            sidewalk=xx<12 or xx>=44
            col='light bluish gray' if sidewalk else 'dark bluish gray'
            if not sidewalk:
                # Directional puddles follow the asphalt texture, not track lines.
                if ((xx*17+zz*11)%37<5 and xx not in (26,28)) or (xx in (14,40) and zz%14<8): col='trans light blue' if xx in (14,40) else 'trans clear'
                elif (xx*7+zz*13)%31==0: col='black'
            if not sidewalk and zz in (4,6,8) and xx%4==0: col='white'
            rect(scene,'3022' if (xx,zz) in signal_sites|splash_sites|curb_supports else '3068b',xx,zz,16,col)
    # Sidewalk curbs and gutter grates.
    for xx,zz in sorted(curb_sites):
        for dx in (0,1): rect(scene,'2431',xx+dx,zz,24,'dark bluish gray',90)
    for x,z,n,frame,stripe,label in buildings:
        scene.add(tower(label,n,frame,stripe),pose=move(x*20,-8,z*20))
    for i,(x,z) in enumerate(sorted(signal_sites)):
        scene.add(traffic_signal(f'12{i} traffic signal'),pose=move(x*20,-16,z*20))
    # Translucent crests of spray curling away from the broad pilot.
    for i,(x,z) in enumerate(sorted(splash_sites)):
        for dx,dz in ((.5,.5),(1.5,.5),(.5,1.5)):
            drop=scene.add('6141',pose=move((x+dx)*20,-24,(z+dz)*20),color='trans clear')
            scene.attach('54200',to=drop.stud[0],by=('hole',0),yaw=90*i,color='trans clear')
    loco=locomotive()
    scene.add(loco,pose=move(28*20,-16,32*20))
    # Traffic is pressed sideways against its neighbours on both sides.
    poses=[(15.3,14,-55,'red',True),(17.3,25.9,16,'white',True),
           (16.8,39.15,-18,'blue',False),(40.7,14,58,'yellow',True),
           (38.5,25.7,-15,'dark red',True),(39.8,38.9,-24,'light bluish gray',False)]
    for i,(x,z,yaw,paint,damaged) in enumerate(poses):
        scene.add(car(f'{6+i:02d} displaced {paint} sedan',paint,damaged),pose=move(x*20,-16,z*20)@spin(UP,yaw))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    folder=Path(__file__).resolve().parent
    model.write(folder/'model.mpd')
    view(model,folder/'preview.png',az=25,el=28,width=1800,height=1400)
