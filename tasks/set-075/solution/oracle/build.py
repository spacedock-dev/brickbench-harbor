"""Midnight Snack Brigade — a brick-built kitchen caper.
Coordinates use a common one-stud lattice; heights are plate courses.
"""
from brickagent import Assembly, UP, move, spin, check, view
import numpy as np
from pathlib import Path

# Standard rectangles, listed with their native X by Z footprint.
BRICKS = {(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(2,2):'3003',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
PLATES = {(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(4,4):'3031',(6,4):'3032',(8,4):'3035',(8,8):'41539',(16,6):'3027'}
TILES = {(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(6,1):'6636',(8,1):'4162',(2,2):'3068b'}


def grid(a, stem, x, z, h, color, rot=0):
    """Seat the lowest horizontal underside connectors exactly on the lattice."""
    r = spin(UP, rot)
    probe = Assembly('probe').add(stem, pose=r)
    cc = [c for c in (*probe.hole, *probe.tube) if np.allclose(c.axis,(0,1,0))]
    bottom = max(c.at[1] for c in cc)
    low = [c for c in cc if abs(c.at[1]-bottom)<1e-5]
    px, pz = min(c.at[0] for c in low), min(c.at[2] for c in low)
    return a.add(stem, pose=move(20*x-px,-8*h-bottom,20*z-pz) @ r, color=color)


def rect(a, x,z,h,w,d,t,color,kind=None):
    table = TILES if kind=='tile' else (BRICKS if t==3 else PLATES)
    if (w,d) in table: stem,rot=table[w,d],0
    elif (d,w) in table: stem,rot=table[d,w],90
    else: return fill(a,x,z,h,w,d,t,color,kind)
    return grid(a,stem,x,z,h,color,rot)


def fill(a,x,z,h,w,d,t,color,kind=None):
    """Tile a rectangular course with standard parts, largest first."""
    table = TILES if kind=='tile' else (BRICKS if t==3 else PLATES)
    occupied=set()
    sizes=sorted(set(table)|{(d,w) for w,d in table},key=lambda s:s[0]*s[1],reverse=True)
    for zz in range(z,z+d):
        for xx in range(x,x+w):
            if (xx,zz) in occupied: continue
            for ww,dd in sizes:
                cells={(i,j) for i in range(xx,xx+ww) for j in range(zz,zz+dd)}
                if xx+ww<=x+w and zz+dd<=z+d and not cells & occupied:
                    rect(a,xx,zz,h,ww,dd,t,color,kind)
                    occupied |= cells
                    break


def snot(a,x,z,h,color,face='front'):
    return grid(a,'87087',x,z,h,color,{'front':180,'right':90,'left':270,'back':0}[face])


def face_tile(a,holder,stem,color):
    return a.attach(stem,to=holder.open[0],by=('tube',0) if stem.startswith('98138') or stem=='6141' else ('hole',0),color=color)


def build():
    scene=Assembly('Midnight Snack Brigade')
    floor=Assembly('checkerboard kitchen stage')
    # Interlocked, two-course foundation. The staggered upper layer crosses every seam.
    for x in (0,16):
        for z in (0,6,12,18): rect(floor,x,z,-1,16,6,1,'dark bluish gray')
    for x,w in ((0,4),(4,8),(12,8),(20,8),(28,4)):
        for z in range(0,24,4): rect(floor,x,z,0,w,4,1,'dark bluish gray')
    cookies=[(20,20),(21,18),(22,16),(22,13),(22,11),(24,9),(25,7),(26,5),(26,3),(26,1)]
    used={(x,z) for x in range(4,16) for z in range(1,8)}
    used|={(3,z) for z in range(8,18)}
    used|={(x,z) for x in (12,13,20,21) for z in (13,14,16,17)}
    used|={(x,z) for x in range(24,29) for z in range(13,17)}
    used|={(23,17),(29,18),(25,18)}
    used|={(x,0) for x in range(32)}|set(cookies)
    done=set()
    for z in range(24):
        for x in range(32):
            if (x,z) in done: continue
            c='tan' if ((x//2+z//2)%2==0) else 'light nougat'
            if x in (0,31) or z in (0,23): c='dark tan'
            block={(x+i,z+j) for i in (0,1) for j in (0,1)}
            if x%2==0 and z%2==0 and x+1<32 and z+1<24 and not(block & used) and not(block & done):
                rect(floor,x,z,1,2,2,1,c,'tile'); done|=block
            else:
                rect(floor,x,z,1,1,1,1,c,None if (x,z) in used else 'tile'); done.add((x,z))
    for x,z in cookies: grid(floor,'98138p0a',x,z,2,'tan')
    for x,z in ((23,17),(29,18),(25,18)): grid(floor,'54200',x,z,2,'bright light yellow')
    scene.add(floor)

    wall=Assembly('teal kitchen wall with mouse hole')
    # Actual open arch: no black panel seals the tunnel.
    for h in (2,5,8):
        fill(wall,0,0,h,24,1,3,'dark turquoise')
        fill(wall,28,0,h,4,1,3,'dark turquoise')
    # Arch's outer studs land on the two jambs.
    grid(wall,'3455',23,0,11,'dark tan')
    fill(wall,0,0,11,23,1,3,'dark turquoise'); fill(wall,29,0,11,3,1,3,'dark turquoise')
    for h,c in ((14,'dark turquoise'),(17,'tan'),(20,'dark turquoise'),(23,'dark turquoise')):
        fill(wall,0,0,h,32,1,3,c)
    fill(wall,0,0,26,32,1,1,'dark tan','tile')
    scene.add(wall)

    fridge=Assembly('towering refrigerator and four stocked shelves')
    fill(fridge,4,1,2,12,7,1,'white')
    shelf_levels=[]
    h=3
    for bay in range(5):
        for step in range(3):
            y=h+step*3
            fill(fridge,4,1,y,12,1,3,'white')
            fill(fridge,4,2,y,1,6,3,'white')
            fill(fridge,15,2,y,1,6,3,'white')
        h+=9
        fill(fridge,4,1,h,12,7,1,'white' if bay==4 else 'light bluish gray')
        if bay<4: shelf_levels.append(h+1)
        h+=1
    fill(fridge,4,1,h,12,7,1,'white')
    fill(fridge,4,1,h+1,12,7,1,'white','tile')
    # Bottle collection: round bodies, necks and contrasting screw caps.
    for idx,(x,z,c) in enumerate(((6,3,'trans green'),(9,3,'trans orange'),(12,3,'trans red'))):
        y=shelf_levels[2]
        grid(fridge,'3941',x,z,y,c)
        p=grid(fridge,'4032a',x,z,y+3,c)
        neck=fridge.attach('3062b',to=p.stud[0],by=('tube',0),color=c)
        fridge.attach('98138',to=neck.open[0],by=('tube',0),color='white')
    # Milk cartons on the top shelf, with roof-shaped tops.
    for x,c in ((6,'white'),(10,'medium azure')):
        y=shelf_levels[3]
        rect(fridge,x,3,y,2,2,3,c)
        rect(fridge,x,3,y+3,2,2,3,c)
        grid(fridge,'3043',x,3,y+6,'white')
    # Bottom: red apples, green produce, and a large cheese wedge.
    y=shelf_levels[0]
    for x in (6,8,10):
        grid(fridge,'4032a',x,3,y,'lime')
        grid(fridge,'3941',x,3,y+1,'red' if x!=10 else 'bright green')
        grid(fridge,'4032a',x,3,y+4,'red' if x!=10 else 'bright green')
    grid(fridge,'3039',12,3,y,'yellow')
    # Second shelf: bright food-storage boxes and a cookie jar.
    y=shelf_levels[1]
    for x,c in ((6,'coral'),(10,'medium azure')):
        rect(fridge,x,3,y,3,2,3,c); rect(fridge,x,3,y+3,3,2,1,'white','tile')
    grid(fridge,'3941',13,5,y,'trans clear'); grid(fridge,'4032a',13,5,y+3,'dark tan')
    for y in shelf_levels: fill(fridge,5,7,y,10,1,1,'white','tile')
    # Fine lower vent visible beneath the first shelf.
    for x in (6,8,10,12):
        b=snot(fridge,x,7,3,'white')
        face_tile(fridge,b,'2412b','dark bluish gray')
    scene.add(fridge)

    door=Assembly('open refrigerator door and silver handle')
    h=3
    fill(door,3,8,2,1,10,1,'white')
    # The door is held at ninety degrees on the studded stage.
    for bay in range(5):
        for step in range(3):
            hh=h+3*step
            if hh in (26,43):
                fill(door,3,8,hh,1,5,3,'white')
                rect(door,3,13,hh,3,1,3,'light bluish gray')
                fill(door,3,14,hh,1,4,3,'white')
            else: fill(door,3,8,hh,1,10,3,'white')
        h+=9
        if bay==0:
            rect(door,3,8,h,3,2,1,'light aqua')
            rect(door,3,10,h,3,2,1,'light aqua')
            fill(door,3,12,h,1,6,1,'white')
        else: fill(door,3,8,h,1,10,1,'white')
        h+=1
    fill(door,3,8,h,1,10,1,'white','tile')
    # Handle standoffs, with a genuine gap between grip and door.
    rect(door,5,13,35,1,1,1,'light bluish gray')
    for hh in (29,32,37,40): grid(door,'3062b',5,13,hh,'light bluish gray')

    # Horizontal cantilever grips and door attachment are authored as stud joins.


    # Door's shelf-like lower interior bin.
    fill(door,5,8,13,1,4,3,'light aqua')
    scene.add(door)

    rac=Assembly('raccoon hanging by both forepaws')
    # Ringed tail drops freely behind the hanging body.
    for hh,c in ((9,'black'),(12,'light bluish gray'),(15,'black')):
        rect(rac,11,14,hh,2,2,3,c)
    grid(rac,'3039',11,14,6,'dark bluish gray',180)
    rect(rac,9,14,18,4,2,1,'dark bluish gray')
    grid(rac,'3039',11,14,19,'dark bluish gray',180)
    rect(rac,11,14,22,2,1,1,'dark bluish gray','tile')
    # Dangling toes, torso, and lighter belly.
    for x in (7,10):
        rect(rac,x,14,12,1,2,3,'black')
    fill(rac,7,13,15,4,3,3,'dark bluish gray')
    rect(rac,7,13,18,4,1,3,'light bluish gray')
    rect(rac,7,14,18,2,2,3,'light bluish gray')
    for hh in (19,20): rect(rac,9,14,hh,2,2,1,'light bluish gray')
    fill(rac,7,13,21,4,2,3,'light bluish gray')
    for x in range(7,11):
        b=snot(rac,x,15,21,'light bluish gray')
        face_tile(rac,b,'3070b','white' if x in (8,9) else 'light bluish gray')
    fill(rac,7,13,24,4,3,3,'dark bluish gray')
    # Long forearms reach above the head toward the refrigerator grip.
    for hh in (27,30,33):
        for x in (7,10): rect(rac,x,13,hh,1,2,3,'dark bluish gray')
    rect(rac,5,13,36,6,1,1,'black')
    rect(rac,7,14,36,4,1,1,'black')
    # Oversized mask-faced head, separate from the raised arms behind it.
    fill(rac,7,15,27,4,3,3,'light bluish gray')
    fill(rac,7,15,30,4,2,3,'light bluish gray')
    for x in range(7,11):
        b=snot(rac,x,17,30,'black')
        face_tile(rac,b,'98138p07' if x in (7,10) else '3070b','white' if x in (7,10) else 'black')
    # A central nose on a white jumper makes a compact, symmetrical muzzle.
    chin=[]
    for x in (8,9): chin.append(snot(rac,x,18,27,'white'))
    muzzle=rac.attach('15573',to=chin[0].open[0],by=('hole',0),orient=spin((1,0,0),-90),color='white')
    rac.attach('98138',to=muzzle.open[0],by=('tube',0),color='black')
    # Snout seats on a two-stud cantilever from the chin.
    rect(rac,8,16,26,2,3,1,'white')
    for x in (7,9): grid(rac,'3039',x,15,33,'light bluish gray',180)
    for x in (7,10):
        ear=snot(rac,x,15,36,'black')
        face_tile(rac,ear,'25269','light bluish gray')
        grid(rac,'54200',x,15,39,'black')
    scene.add(rac)

    turtle=Assembly('turtle freight carrier')
    for x in (13,20):
        for z in (13,16):
            rect(turtle,12 if x==13 else 20,z,2,2,2,1,'olive green')
            rect(turtle,x,z,3,1,2,1,'olive green')
            rect(turtle,12 if x==13 else 21,z,3,1,2,1,'olive green','tile')
    # Wide belly is supported by the four feet; the shell covers its center.
    fill(turtle,13,12,4,8,4,1,'dark tan')
    fill(turtle,13,16,4,8,1,1,'dark tan')
    fill(turtle,13,17,4,3,1,1,'dark tan')
    fill(turtle,18,17,4,3,1,1,'dark tan')
    fill(turtle,14,12,5,6,6,1,'dark green')
    # A six-stud dome, with sloped edges and patterned scutes.
    fill(turtle,16,14,6,2,2,3,'olive green')
    for x in (14,16,18):
        grid(turtle,'3039',x,12,6,'dark green')
        grid(turtle,'3039',x,16,6,'dark green',180)
    grid(turtle,'3039',14,14,6,'dark green',270)
    grid(turtle,'3039',18,14,6,'dark green',90)
    # Neck and a rounded, alert face project well past the shell.
    rect(turtle,16,17,4,2,4,1,'olive green')
    rect(turtle,16,19,5,2,1,3,'olive green')
    for x in (16,17):
        b=snot(turtle,x,20,5,'olive green')
        face_tile(turtle,b,'98138p07','white')
    grid(turtle,'15068',16,19,8,'olive green',180)
    # A stack of clearly separate snack cartons rests on the shell summit.
    snack_specs=[(15,14,9,4,3,'medium azure'),(15,14,13,4,2,'bright light orange'),(16,14,17,3,2,'coral')]
    for k,(x,z,y,w,d,c) in enumerate(snack_specs):
        # Front panel contains two side studs for a bold graphic label.
        fill(turtle,x,z,y,w,d-1,3,c)
        for xx in range(x,x+w):
            b=snot(turtle,xx,z+d-1,y,c)
            face_tile(turtle,b,('98138p0a','98138p39','98138p80')[k] if xx in (x+1,x+2) else '3070b','tan' if k==0 and xx in (x+1,x+2) else ('white' if xx in (x+1,x+2) else c))
        fill(turtle,x,z,y+3,w,d,1,'white','tile' if k==2 else None)
    scene.add(turtle)

    squirrel=Assembly('squirrel headfirst in a crinkled chip bag')
    # Bag has an open dark cavity, folded shoulders and a bright snack label.
    fill(squirrel,24,13,2,5,4,1,'medium azure')
    for hh in (3,6,9):
        fill(squirrel,24,13,hh,5,1,3,'medium azure')
        fill(squirrel,24,14,hh,1,2,3,'medium azure')
        fill(squirrel,28,14,hh,1,2,3,'medium azure')
        for xx in range(24,29):
            b=snot(squirrel,xx,16,hh,'medium azure')
            face_tile(squirrel,b,('3070bpts','3070bptp','3070bpti','3070bpth','3070bptc')[xx-24] if hh==6 else '3070b','dark blue' if hh==6 else 'medium azure')
    # Golden crimped rim stays open around the squirrel's haunches.
    for x in range(24,29):
        rect(squirrel,x,13,12,1,1,1,'yellow'); rect(squirrel,x,16,12,1,1,1,'yellow')
    for x in (24,28): rect(squirrel,x,14,12,1,2,1,'yellow')
    # Hidden head and upper body are inside the bag; the rump rises through its mouth.
    rect(squirrel,25,14,3,3,2,3,'reddish brown')
    rect(squirrel,25,14,6,3,2,3,'reddish brown')
    rect(squirrel,25,14,9,3,2,3,'reddish brown')
    rect(squirrel,25,14,12,3,2,3,'dark orange')
    # Two little hind paws stick out beside the tail root.
    rect(squirrel,24,14,13,1,1,1,'reddish brown')
    rect(squirrel,28,14,13,1,1,1,'reddish brown')
    # Bushy tail sweeps backwards, swells, and curls over at its tip.
    rect(squirrel,25,14,15,3,2,1,'reddish brown')
    rect(squirrel,26,14,16,2,2,3,'dark orange')
    rect(squirrel,26,14,19,3,2,1,'dark orange')
    rect(squirrel,27,14,20,2,2,3,'dark orange')
    rect(squirrel,26,13,23,3,4,1,'dark orange')
    fill(squirrel,26,13,24,3,4,3,'dark orange')
    fill(squirrel,26,13,27,3,3,1,'dark orange')
    rect(squirrel,26,16,27,3,2,1,'dark orange')
    fill(squirrel,26,13,28,3,4,3,'dark orange')
    for x in range(26,29): grid(squirrel,'3040b',x,13,31,'dark orange')
    for x in range(26,29): grid(squirrel,'3040b',x,15,31,'dark orange',180)
    # The pale inner curl highlights its recognizable squirrel silhouette.
    for xx in (26,27,28):
        b=snot(squirrel,xx,17,24,'reddish brown')
        if xx in (26,28):
            squirrel.attach('93606',to=b.open[0],by=('hole',4),orient=spin((1,0,0),-90),color='dark orange' if xx==28 else 'reddish brown')
    rect(squirrel,26,17,23,3,1,1,'dark orange')
    scene.add(squirrel)
    # Present the open kitchen to the toolkit's default three-quarter camera.
    display=Assembly('Midnight Snack Brigade display')
    display.add(scene,pose=move(310,0,230) @ spin(UP,180) @ move(-310,0,-230))
    return display

if __name__ == '__main__':
    model=build()
    check(model)
    destination=Path(__file__).resolve().parent
    model.write(destination/'model.mpd')
    view(model,destination/'preview.png',az=25,el=28,width=1800,height=1300)
