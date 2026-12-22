"""A pixel creature and TNT cargo in two minecarts on a grass-side railway."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view


def put(a, stem, x, y, z, color, turn=0):
    """LDU placement; all horizontal offsets follow the underlying stud grid."""
    return a.add(stem, pose=move(x,y,z) @ spin(UP,turn), color=color)


def creature():
    a=Assembly('four-footed green pixel creature')
    # The four separate feet support one continuous, square body.
    for x in (-30,30):
        for z in (-30,30):
            foot=put(a,'3005',x,0,z,'green')
            a.attach('3024',to=foot.stud[0],by=('hole',0),color='lime',orient=ID)
    # Two 40-LDU layers make a true square stud mosaic on the face.
    for layer in range(2):
        for x in (-20,20):
            face=put(a,'22885',x,-48-40*layer,-30,'green')
            for connector in face.open:
                px,py,pz=connector.at
                col=round((px+30)/20)
                row=round((py+78)/20) # top row 0, bottom row 3
                black=(row==1 and col in (0,3)) or (row in (2,3) and col in (1,2))
                c='black' if black else ('lime' if (col+row)%4==0 else 'green')
                a.attach('3070b',to=connector,by=('hole',0),color=c)
    # The three rear stud rows are interlocked and reach the same top plane.
    for z in (-10,10,30):
        for level in range(3):
            put(a,'3010',0,-32-24*level,z,'green' if level!=1 else 'bright green')
        put(a,'3710',0,-88,z,'green')
    # A studded, two-tone crown keeps the silhouette unmistakably LEGO.
    crown=put(a,'3031',0,-96,0,'green')
    for x,z in [(-30,30),(10,-10),(30,10)]:
        a.attach('3070b',to=crown.stud.near((x,-96,z)),by=('hole',0),color='lime',orient=ID)
    return a


def cargo():
    a=Assembly('red and white explosive cube')
    for y,c in [(0,'red'),(-24,'white'),(-48,'red')]:
        for z in (-20,20):
            put(a,'3001',0,y,z,c)
    # A continuous white stripe and smooth red lid make the cube easy to read.
    for z in (-30,30):
        put(a,'2431',0,-56,z,'red')
    for z in (-10,10):
        put(a,'2431',0,-56,z,'red')
    return a


def cart(kind):
    a=Assembly('gray minecart '+kind)
    axles=[]
    for x in (-30,30):
        axle=put(a,'2926',x,0,0,'black',90)
        axles.append(axle)
        for end in range(2):
            a.attach('50254',to=axle.hinge[end],by=('hinge',0),color='black')
    for axle in axles:
        shim=a.attach('3710',to=axle.open[0],by=('hole',0),orient=spin(UP,90),color='black')
        a.attach('3710',to=shim.stud[0],by=('hole',0),orient=spin(UP,90),color='black')
    floor=put(a,'3958',0,-24,0,'dark bluish gray')
    # Deep bin walls, inset panels, and a continuous light gray lip.
    for z,turn in ((-50,0),(50,180)):
        center=put(a,'30414',0,-48,z,'dark bluish gray',turn)
        a.attach('2431',to=center.open[0],by=('hole',0),color='light bluish gray')
        for x in (-50,50):
            put(a,'3005',x,-48,z,'dark bluish gray')
        put(a,'6636',0,-56,z,'light bluish gray')
    for x in (-50,50):
        wall=put(a,'3010',x,-48,0,'dark bluish gray',90)
        a.attach('2431',to=wall.stud[0],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    # Interior plates raise the passenger so all four short legs clear the lip.
    for y in (-32,-40,-48):
        put(a,'3031',0,y,0,'dark bluish gray')
    if kind=='creature':
        a.add(creature(),pose=move(0,-72,0))
    else:
        a.add(cargo(),pose=move(0,-72,0))
    return a


def build():
    a=Assembly('Pixel Minecart Ride')
    # Four base modules share a level bottom and form a single terrain footprint.
    for x in (-120,120):
        put(a,'3028',x,0,0,'dark bluish gray')
        put(a,'3028',x,0,120,'reddish brown')
    # Wooden ties cross the entire track; two continuous gray rails span them.
    for x in range(-230,231,40):
        put(a,'3666',x,-8,0,'reddish brown',90)
    for z in (-50,50):
        for x in (-160,0,160):
            put(a,'4162',x,-16,z,'light bluish gray')
    # Gravel shoulder, with a few contrasting square stones.
    for x in range(-230,231,40):
        for z in (-30,30):
            if x not in (-110,-70,50,90):
                put(a,'3070b',x+20,-8,z,'dark tan' if x%3 else 'light bluish gray')
    # Layered dirt and grass form a voxel landscape alongside the railway.
    for i,x in enumerate((-200,-120,-40,40,120,200)):
        for z in (80,120,160):
            dirt=put(a,'3001',x,-24,z,'reddish brown' if (i+z//40)%3 else 'dark brown')
            a.attach('3020',to=dirt.stud[0],by=('hole',0),orient=ID,
                     color='green' if (i+z//40)%2 else 'bright green')
    # An elevated 6x4 grassy block, broken up by smaller pixel accents.
    for x in (-140,-60):
        for z in (120,160):
            put(a,'3001',x,-56,z,'reddish brown')
            put(a,'3020',x,-64,z,'green')
    for x,z in [(-170,90),(-110,90),(30,130),(170,150),(90,90),(-70,170)]:
        put(a,'3024',x,-40 if x not in (-70,) else -72,z,'lime')
    # Sparse angular grass clumps leave the block geometry visible.
    for x,z in [(-150,150),(150,130)]:
        put(a,'15279',x,-64 if x<0 else -32,z,'green')
    # The creature leads; the cargo cart follows along the same pair of rails.
    a.add(cart('creature'),pose=move(80,-39,0))
    a.add(cart('cargo'),pose=move(-80,-39,0))
    # Four studs couple the underside of the two chassis across the gap.
    put(a,'3710',0,-55,10,'black')
    return a


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=30,el=25)
