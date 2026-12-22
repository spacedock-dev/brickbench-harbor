"""Bronto Bites: a roadside stone-age diner and the infamous rib delivery."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

# Every conventional course uses the same 20 LDU stud lattice.
def block(a, stem, nx, nz, x, z, bottom, height, colour):
    return a.add(stem, pose=move(20*x+10*nx, bottom-height, 20*z+10*nz), color=colour)

def figure(label, torso_colour, head, hair, hair_colour, swings=(240,230), seated=False, wrist=0):
    f=Assembly(label)
    hips=f.add('3815b',color=torso_colour)
    legs=[]
    for s,i in [('3816c',0),('3817c',1)]:
        legs.append(f.attach(s,to=hips.hinge[i],by=('hinge',0),yaw=(-90 if i==0 else 90) if seated else 0,color='yellow' if seated else 'white'))
    torso=f.attach('973',to=hips.fixed[1],by=('fixed',0),color=torso_colour)
    hands=[]
    for s,i,w in [('3818',0,swings[0]),('3819',1,swings[1])]:
        arm=f.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=w,color='yellow' if seated else torso_colour)
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),yaw=wrist if i==0 else 0,color='yellow'))
    hd=f.attach(head,to=torso.pin[0],by=('socket',0),color='yellow')
    f.attach(hair,to=hd.open[0],color=hair_colour)
    return f,hips,legs,hands,torso

def car():
    c=Assembly('Timber car - overloaded')
    # Broad timber floor; reinforced underside carries the stone axle blocks.
    for z in [-3,-1,1]: block(c,'3034',8,2,-4,z,8,8,'reddish brown')
    
    for x in [-80,80]:
        p=c.add('3004',pose=move(x,16,10),color='dark brown')
        c.add('3023',pose=move(x,40,10),color='dark brown')
        holder=c.add('32064',pose=move(x,48,10),color='dark brown')
        axle=c.attach('3737',to=holder.cross[0],by=('axle',0),orient=spin(UP,90),color='light bluish gray')
        # Six connected drum courses, three on each side of the bearing.
        for side in [-1,1]:
            previous=None
            orient=spin((1,0,0),90 if side==1 else -90)
            for j in range(3):
                r=c.attach('6222',to=axle.axle[0],by=('cross',0),orient=orient,slide=side*(34+24*j),color='light bluish gray' if j!=1 else 'dark bluish gray')
                previous=r
            cap=c.attach('60474',to=previous.open[0],by=('hole',0),orient=orient,color='light bluish gray')
            # Raised pale hubs in the end faces read as carved stone.
            c.attach('4150',to=cap.stud[3],by=('hole',0),orient=orient,color='dark bluish gray')
    for x in [-4,3]:
        c.add('3666',pose=move(20*x+10,8,0)@spin(UP,90),color='reddish brown')
    # Wooden side sills, with alternating log grain and rounded canopy uprights.
    for z in [-3,2]:
        for x in [-4,0]:block(c,'30137',4,1,x,z,0,24,'reddish brown')
        for x in [-4,3]:
            for k in range(5):block(c,'3005',1,1,x,z,-24-24*k,24,'tan' if k==4 else 'reddish brown')
    # Bench and dashboard leave the front open so the driver can be seen.
    block(c,'3004',2,1,-1,-1,0,24,'dark orange')
    bench=block(c,'3022',2,2,-1,-1,-24,8,'tan')
    driver,hips,legs,hands,torso=figure('Panicked orange-tunic driver','orange','3626cp8w','3901','black',swings=(235,120),seated=True)
    # The seated figure locks onto the bench through its rear leg holes.
    placed=c.attach(driver,to=bench.stud[0],by=legs[0].hole[1],orient=spin(UP,-90))
    # Raise the steering column to the seated driver's outstretched hands.
    c.add('3004',pose=move(-30,-24,-20)@spin(UP,90),color='reddish brown')
    for y in [-32,-40]:c.add('3023',pose=move(-30,y,-20)@spin(UP,90),color='tan')
    c.add('3829c01',pose=move(-30,-48,-20)@spin(UP,-90),color='black')
    # Smooth white canopy; studded edge strips carry transverse finishing tiles.
    for z in [-3,-1,1]:block(c,'3034',8,2,-4,z,-144,8,'white')
    for z in [-3,-1,1]:
        for x in [-4,-2,0,2]:block(c,'3022' if x in [-4,2] else '3068b',2,2,x,z,-152,8,'white')
    for x in [-4,3]:
        c.add('6636',pose=move(20*x+10,-168,0)@spin(UP,90),color='white')
    # Front overhang: two cross-braced timber arms carry the serving tray.
    for x in [-3,2]:
        c.add('3710',pose=move(20*x+10,-32,80)@spin(UP,90),color='dark brown')
    
    tray=block(c,'3036',8,6,-4,4,-32,8,'white')
    # Raised rim, dark red roasted meat, four spectacular curved pale ribs.
    for x in [-4,2]:block(c,'2431',4,1,x,9,-40,8,'white')
    for z in [4,8]:
        block(c,'3024',1,1,-4,z,-40,8,'white')
        block(c,'3024',1,1,3,z,-40,8,'white')
    for x in [-4,-2,0,2]:block(c,'3003',2,2,x,5,-40,24,'dark red')
    for x in [-4,-2,0,2]:block(c,'3003',2,2,x,5,-64,24,'reddish brown')
    # Tall, single-sided curved arches are excellent brick-built dinosaur ribs.
    for x in [-3,-1,1,3]:
        root=block(c,'3005',1,1,x,5,-88,24,'tan')
        if x in [-1,1]:root=c.attach('3024',to=root.stud[0],by=('hole',0),color='tan')
        rib=c.attach('2339',to=root.stud[0],by=('hole',0),orient=ID,color='tan')
        for idx in [0,1,2]:
            c.attach('6141',to=rib.stud[idx],by=('tube',0),color='tan')
    socket=c.add('14418',pose=move(40,16,10)@spin(UP,180),color='dark bluish gray')
    # One plate bridges the socket and the underside floor.
    block(c,'3022',2,2,1,-1,16,8,'dark brown')
    return c,socket.ball[0]

def diner_sign():
    sign=Assembly('RIBS - roadside diner sign')
    panels=[block(sign,'3036',8,6,x,0,8,8,'medium azure') for x in [0,8]]
    letters=['111101111110101','111010010010111','110101110101110','111100111001111']
    for n,glyph in enumerate(letters):
        for row in range(5):
            for col in range(3):
                if glyph[3*row+col]=='1':block(sign,'3070b',1,1,14-(4*n+col),row,0,8,'white')
    # An orange lower rail both borders the sign and locks its two halves together.
    for x in [0,4,12]:block(sign,'3460' if x==4 else '3710',8 if x==4 else 4,1,x,5,0,8,'orange')
    return sign,panels[0].hole.near((70,8,90))

def diner():
    d=Assembly('Bronto Bites - stone diner')
    # 16 x 10 footprint, open rear for access to the kitchen.
    for x in [0,8]:
        for z in [0,4]:block(d,'3035',8,4,x,z,0,8,'dark tan')
    for x in [0,8]:block(d,'3034',8,2,x,8,0,8,'dark tan')
    # Checkerboard kitchen and stone counter plinth.
    for x in range(2,14,2):
        for z in range(0,8,2):
            if (x,z) not in [(2,0),(4,0),(2,2),(4,2),(10,0),(12,0),(10,2),(12,2),(10,4),(6,4),(6,6)]:
                block(d,'3068b',2,2,x,z,-8,8,'tan' if (x+z)%4 else 'dark tan')
    for level in range(3):
        y=-8-24*level
        for x in range(0,16,2):block(d,'3003',2,2,x,8,y,24,['dark tan','light bluish gray','tan'][(x//2+level)%3])
        for x in [0,14]:
            for z in range(0,8,2):block(d,'3003',2,2,x,z,y,24,'dark tan' if (z+level)%3 else 'light bluish gray')
    # Serving ledge broad enough for an eight-stud dinner plate.
    for x in [2,8]:block(d,'3795',6,2,x,9,-80,8,'reddish brown')
    
    # Deep, irregular stone jambs and open serving window.
    for level in range(5):
        y=-80-24*level
        for x in [0,14]:
            for z in [6,8]:block(d,'3003',2,2,x,z,y,24,'light bluish gray' if level%2 else 'dark tan')
        # Short return walls keep the diner readable from either side.
        for x in [0,14]:
            for z in [0,2,4]:block(d,'3003',2,2,x,z,y,24,'dark tan')
    for x in [0,8]:block(d,'3001',4,2,x,8,-200,24,'light bluish gray')
    for x in [4,12]:block(d,'3001',4,2,x,8,-200,24,'dark tan')
    for x in [0,14]:
        for z in [0,2,4,6]:block(d,'3003',2,2,x,z,-200,24,'dark tan')
    # Stone roof platform, with a projecting, jagged scalloped eave.
    for x in [0,8]:
        for z in [0,4,8]:block(d,'3035',8,4,x,z,-224,8,'dark bluish gray')
    for x in range(0,16,2):
        for z in [0,10]:
            # Exact hole placement accommodates slopes' asymmetric native origin.
            p=d.add('3039',pose=move(20*x+20,-256,20*z+30)@(spin(UP,180) if z==10 else ID),color='light bluish gray' if x%4 else 'dark tan')
    # A broken-looking mineral crown has a varied silhouette, without loose rocks.
    for x in range(0,16,2):
        for z in [2,4,6,8]:
            b=block(d,'3003',2,2,x,z,-232,24,'light bluish gray' if (x+z)%4 else 'dark bluish gray')
            if (x+z)%6==0 and (x,z) not in [(2,6),(12,6)]:
                d.attach('3039',to=b.stud[0],by=('hole',0),orient=ID,color='dark tan')
            elif (x,z) not in [(2,6),(12,6)]:
                block(d,'3068b',2,2,x,z,-256,8,'light bluish gray')
    # Twin studded stone posts support the vertically built diner sign.
    mounts=[]
    for x in [3,13]:
        for level in range(2):block(d,'3005',1,1,x,7,-256-24*level,24,'dark bluish gray')
        mount=d.add('87087',pose=move(20*x+10,-328,150)@spin(UP,180),color='dark bluish gray')
        mounts.append(mount)
    sign,sign_hole=diner_sign()
    # Select the left post; both align with holes in the same sign panel grid.
    d.attach(sign,to=mounts[0].open[0],by=sign_hole,orient=spin((1,0,0),-90))
    # Kitchen, glowing stone stove, mugs, and condiment jars.
    for x in [3,11]:block(d,'3003',2,2,x,1,-8,24,'reddish brown')
    for x in [3,11]:block(d,'3022',2,2,x,1,-32,8,'tan')
    block(d,'3003',2,2,10,4,-8,24,'dark bluish gray')
    stove=block(d,'3003',2,2,10,4,-32,24,'dark bluish gray')
    d.attach('4032',to=stove.stud[0],by=('hole',0),color='black')
    for x,col in [(3,'trans orange'),(4,'trans red'),(11,'white')]:
        p=block(d,'6141',1,1,x,1,-40,8,col)
        d.attach('6141',to=p.stud[0],by=('tube',0),color=col)
    # Waitress stands on a low stone step, visible above the counter.
    for level in range(3):step=block(d,'3003',2,2,6,5,-8-24*level,24,'dark tan')
    waitress,hips,legs,hands,torso=figure('Waitress with giant platter','medium azure','3626bp8a','13251','dark orange',swings=(270,220),wrist=-90)
    # Place by foot connector for exact seating.
    wf=d.attach(waitress,to=step.stud[0],by=legs[0].hole[2],orient=spin(UP,180))
    # A discreet rim handle binds the great plate to her hand.
    handle=d.attach('79194',to=wf.connector(hands[0].clip[0]),by=('bar',0),yaw=75,color='white')
    dish=d.attach('6177',to=handle.open[0],by=('hole',0),color='white')
    # Smooth center hub finishes the oversized white plate.
    d.attach('4150',to=dish.stud[0],by=('hole',0),color='white')
    return d

def build():
    scene=Assembly('BRONTO BITES - prehistoric roadside disaster')
    # Low display plinth, 40 x 28 studs, bound together by a staggered second layer.
    for x in range(0,40,8):
        for z in range(0,28,4):block(scene,'3035',8,4,x,z,8,8,'dark brown')
    for z in range(0,28,4):
        for x,n,stem in [(0,4,'3031'),(4,8,'3035'),(12,8,'3035'),(20,8,'3035'),(28,8,'3035'),(36,4,'3031')]:
            block(scene,stem,n,4,x,z,0,8,'tan' if z<12 else 'dark tan')
    for seam in range(4,28,4):
        scene.add('3020',pose=move(400,8,seam*20)@spin(UP,90),color='dark brown')
    for x in [0,36]:
        for z in [0,26]:block(scene,'3020',4,2,x,z,16,8,'dark brown')
    # Roadside gravel: an organized cobbled road and scattered desert pebbles.
    for x in range(0,40,4):
        for z in [12,14,16,18,20,22,24,26]:
            block(scene,'3020',4,2,x,z,-8,8,'dark tan' if (x+z)%8 else 'tan')
    # Stone bar stools and a little path make the serving frontage usable.
    for x in [29,32,35]:
        stool=block(scene,'3941',2,2,x,14,-16,24,'dark tan')
        cap=scene.attach('4032',to=stool.stud[0],by=('hole',0),color='light bluish gray')
        scene.attach('4150',to=cap.stud[0],by=('hole',0),color='tan')
    for x,z in [(27,18),(30,19),(33,20),(37,22)]:
        block(scene,'3068b',2,2,x,z,-16,8,'light bluish gray')
    # Diner attaches to the raised base behind the car.
    scene.add(diner(),pose=move(460,-8,40))
    # Studded pedestal under the chassis. Its ball joint locks the displayed lean.
    for i in range(4): pedestal=block(scene,'3003',2,2,10,17,-16-24*i,24,'trans clear')
    pedestal=scene.attach('3003',to=pedestal.stud[0],by=('hole',0),color='trans clear')
    ball=scene.attach('22890',to=pedestal.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    vehicle,joint=car()
    scene.attach(vehicle,to=ball.ball[0],by=joint,orient=spin(UP,-35)@spin((1,0,0),-17))
    # Sparse pebble texture and little desert plants around the driveway.
    for x,z in [(1,1),(3,2),(5,4),(8,2),(11,1),(16,3),(19,2),(1,8),(4,9),(8,7),(15,7),(20,7),(18,10),(21,11),(37,24),(34,26),(29,25),(25,22),(2,25),(3,23)]:
        b=block(scene,'6141',1,1,x,z,-8 if z<12 else -16,8,'dark tan' if x%2 else 'light bluish gray')
        if x%3==0:scene.attach('6141',to=b.stud[0],by=('tube',0),color='tan')
    # Three stylized prehistoric cacti made from genuine connected round bricks.
    for x,z in [(2,5),(19,5),(36,20)]:
        bottom=-8 if z<12 else -16
        b=block(scene,'3941',2,2,x,z,bottom,24,'olive green')
        for k in range(2):b=scene.attach('3941',to=b.stud[0],by=('hole',0),color='olive green')
        scene.attach('98100',to=b.stud[0],by=('hole',0),color='olive green')
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=210,el=18)
    view(model,out/'back.png',az=30,el=26)
