"""Desert Delivery: a cinematic LEGO roadside encounter."""
from brickagent import Assembly, ID, UP, Pose, move, spin, check, view
from pathlib import Path
import math

PINK='bright pink'
DARKPINK='dark pink'
SAND='tan'
CAR='dark bluish gray'

def put(a, stem, x, y, z, color, rotation=0):
    return a.add(stem, pose=move(x,y,z) @ spin(UP,rotation), color=color)

def figure(label, driver=False, hanging=False):
    a=Assembly(label)
    hips=a.add('3815b',color='black' if not driver else 'dark blue')
    legs=[]
    for stem,i in [('3816c',0),('3817c',1)]:
        legs.append(a.attach(stem,to=hips.hinge[i],by=('hinge',0),yaw=(18 if hanging and i==1 else 0),color='black' if not driver else 'dark blue'))
    torso=a.attach('973p18' if not driver else '973',to=hips.fixed[1],by=('fixed',0),color='black' if not driver else 'medium blue')
    hands=[]
    angles=(75,285) if hanging else ((255,105) if driver else (270,245))
    for stem,i,yaw in [('3818',0,angles[0]),('3819',1,angles[1])]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=yaw,color='black' if not driver else 'medium blue')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat'))
    head=a.attach('3626cp80' if driver or hanging else '3626bp04',to=torso.pin[0],by=('socket',0),yaw=180 if driver or hanging else 0,color='light nougat')
    a.attach('3901',to=head.open[0],yaw=180 if driver or hanging else 0,color='black' if not driver else 'reddish brown')
    return a,legs[0].hole[2],hands

def towel_agent():
    a,foot,hands=figure('Agent with emergency towel')
    # A broad folded white textile with a blue stitched edge, held by a concealed handle.
    handle=a.attach('48336',to=hands[0].clip[0],by=('bar',0),yaw=270,color='medium blue')
    orient=handle.pose @ spin(UP,90)
    # Only the orientation of the held handle is used here.
    orient=Pose(orient.rot,(0,0,0))
    plate=a.attach('3021',to=handle.stud[0],by=('hole',1),orient=orient,color='white')
    tiles=Pose((plate.pose @ spin(UP,90)).rot,(0,0,0))
    for i in range(3):
        a.attach('3069b',to=plate.stud[2*i],by=('hole',0),orient=tiles,color='medium blue' if i==0 else 'white')
    return a,foot

def sedan():
    a=Assembly('Federal sedan • open rear door')
    for x in [-100,60]: put(a,'3035',x,0,0,'black')
    put(a,'3020',160,0,0,'black',90)
    put(a,'3020',140,-8,0,'black')
    for x in [-110,130]:
        mount=put(a,'2926',x,8,0,'black',90)
        for pin in mount.hinge:
            rim=a.attach('6014b',to=pin,by=('hinge',0),color='light bluish gray')
            a.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    for x in [-190,-150,-50,90,190]: put(a,'3666',x,8,0,'black',90)
    for z in [-50,50]:
        for x in [-170,-150,-50,90]: put(a,'3024',x,0,z,'black')
        for x in [-100,140]: put(a,'92950',x,-24,z,CAR)
        put(a,'3004',-180,-24,z,CAR)
        for xx in [-30,-10]:
            holder=put(a,'87087',xx,-32,z,CAR,180 if z>0 else 0)
            if xx==-30: a.attach('3069b',to=holder.open[0],by=('hole',0),orient=spin((1,0,0),-90 if z>0 else 90),color='light bluish gray')
        if z<0: put(a,'3004',20,-32,z,CAR)
    for x in [-170]: put(a,'3666',x,8,0,'black',90)
    for x in [-120,120]:
        put(a,'3036',x,-32,0,CAR)
        for dx in [-60,-20] if x<0 else [20,60]:
            for z in [-40,0,40]: put(a,'3068b',x+dx,-40,z,CAR)
    put(a,'3032',0,-8,0,'black',90)
    for x in [-20,20]:
        for z in [-20,20]:
            put(a,'3022',x,-16,z,'dark tan')
            if not (x==20 and z==20): put(a,'3004',x+10,-40,z,'dark tan',90)
    put(a,'62360',-70,-56,0,'trans light blue',270)
    put(a,'62360',70,-56,0,'trans light blue',90)
    for z in [-50,50]:
        for y in [-56]: put(a,'3005',-30,y,z,CAR)
    put(a,'3036',0,-64,0,CAR)
    for x in [-60,-20,20,60]:
        for z in [-40,0,40]: put(a,'3068b',x,-72,z,CAR)
    pivot=put(a,'3023b',10,-16,60,CAR,90)
    door=a.attach('3822',to=pivot.stud[1],by=('hole',0),orient=ID,color=CAR)
    pillar=a.attach('3005',to=door.stud[0],by=('hole',0),color=CAR)
    beam=a.attach('3623',to=pillar.stud[0],by=('hole',0),orient=spin(UP,90),color=CAR)
    a.attach('3005',to=beam.hole[-1],by=('stud',0),orient=ID,color=CAR)
    for x,rotation in [(-190,270),(190,90)]:
        center=None
        for z in [-30,-10,10,30]:
            holder=put(a,'87087',x,-24,z,CAR,rotation)
            if abs(z)==30:
                a.attach('3070b',to=holder.open[0],by=('hole',0),color='trans clear' if x<0 else 'trans red')
            if z==-10: center=holder
        a.attach('2412b' if x<0 else '3069bd0j',to=center.open[0],by=('hole',0),orient=spin((0,0,1),270 if x<0 else 90) @ spin(UP,90),color='light bluish gray' if x<0 else 'white')
        put(a,'3666',x,0,0,'black',90)
    return a

def terrain(a):
    # A third layer bonds every seam into a rigid black display plinth.
    for x in [-240,-80,80,240]:
        for z in [-240,-160,-80,0,80,160,240]: put(a,'3035',x,16,z,'black')
    # Black backing and a tan terrain skin sit above the seam-binding plates.
    for x in range(-320,321,160):
        for z in range(-280,281,80): put(a,'3035',x,8,z,'black')
    for x in range(-360,361,80):
        for z in range(-300,301,40): put(a,'3020',x,0,z,SAND)
    # Road surface uses fitted tiles, with lines integrated into the same layer.
    for x in range(-360,361,40):
        for z in range(-290,0,20):
            if (x in [-80,0] and z in [-110,-90]) or (x==-80 and z in [-210,-190]): continue
            c='white' if z in [-290,-10] else ('yellow' if z==-230 and x%80==40 else 'dark bluish gray')
            put(a,'3069b',x,-8,z,c)
    # Black gallery plinth trim.
    for x in range(-360,361,80):
        for z in [-310,310]: put(a,'2431',x,-8,z,'black')
    for z in range(-260,261,80):
        for x in [-390,390]: put(a,'2431',x,-8,z,'black',90)
    # Windblown sand texture, mostly open so that the narrative remains clean.
    import random
    rng=random.Random(19)
    for x in range(-350,351,40):
        for z in range(30,291,40):
            if ((-170<x<350 and z<210) or (-230<x<-130 and 40<z<140) or (x<-270 and 30<z<130) or (x<-250 and z>170) or (x>270 and z>190)): continue
            if rng.random()<.52: put(a,'3068b',x+10,-8,z+10,'dark tan' if rng.random()<.3 else SAND)
            else: put(a,'98138',x,-8,z,'dark tan')


def cactus(a,x,z,height):
    c=Assembly('Saguaro cactus')
    root=put(c,'4032a',0,-8,0,'dark tan')
    trunk=c.attach('3941',to=root.stud[0],by=('hole',0),color='dark green')
    if height>2:
        holders={}
        for xx in [-10,10]:
            for zz in [-10,10]:
                holders[xx,zz]=put(c,'87087' if zz==-10 else '3005',xx,-56,zz,'dark green',90 if xx>0 else 270)
        trunk=c.attach('3941',to=holders[-10,-10].stud[0],by=('hole',0),color='dark green')
        for i in range(height-3): trunk=c.attach('3941',to=trunk.stud[0],by=('hole',0),color='dark green')
        for side in [-1,1] if height>3 else [-1]:
            orient=spin((0,0,1),90 if side>0 else 270)
            arm=c.attach('3941',to=holders[side*10,-10].open[0],by=('tube',0),orient=orient,color='dark green')
            mount=c.attach('99207',to=arm.stud[0 if side>0 else 1],by=('hole',0),orient=orient @ spin(UP,270 if side>0 else 90),color='dark green')
            corner=min(mount.open,key=lambda q:q.at[0]+q.at[2])
            shoot=c.attach('3941',to=corner,by=('hole',2 if side<0 else 0),orient=ID,color='green')
            c.attach('30367',to=shoot.stud[0],by=('hole',0),color='green')
    else:
        for i in range(height-1): trunk=c.attach('3941',to=trunk.stud[0],by=('hole',0),color='dark green')
    c.attach('30367',to=trunk.stud[0],by=('hole',0),color='green')
    a.add(c,pose=move(x,0,z) @ spin(UP,90 if height>3 else 0))

def sandstone(a,x,z):
    r=Assembly('Wind-smoothed sandstone')
    put(r,'3031',0,-8,0,'dark tan')
    for xx in [-20,20]:
        for zz in [-20,20]: put(r,'15068',xx,-8,zz,'dark tan' if xx<0 else 'tan',0 if zz<0 else 180)
    a.add(r,pose=move(x,0,z))


def alien():
    b=Assembly('Baby squid • domed head and curling arms')
    # Broad, soft mantle on a six-stud footprint, with a four-piece curved dome.
    skin={}
    put(b,'3958',0,-8,0,DARKPINK)
    for y in [-32,-56,-80]:
        for x in [-40,0,40]:
            for z in [-40,0,40]:
                if abs(x)==40 and abs(z)==40 and not (z==40 and y==-80):
                    rot={(40,-40):0,(40,40):90,(-40,40):180,(-40,-40):270}[x,z]
                    ang=math.radians(rot)
                    put(b,'85080',30*math.cos(ang)+30*math.sin(ang),y,30*math.sin(ang)-30*math.cos(ang),PINK,rot)
                elif z==40 and x in [-40,40]:
                    for xx in [x-10,x+10]:
                        for zz in [30,50]: skin[xx,y,zz]=put(b,'87087' if zz==50 and xx in [-30,30] and y==-80 else '3005',xx,y,zz,PINK,180)
                elif z==40 and x==0 and y==-32:
                    for xx in [-10,10]:
                        for zz in [30,50]:
                            if (xx,zz)!=(10,50): put(b,'3005',xx,y,zz,PINK)
                elif (x,y,z)==(40,-56,0):
                    for xx in [30,50]:
                        for zz in [-10,10]:
                            if (xx,zz)==(50,10): lift_holder=put(b,'87087',xx,y,zz,PINK,90)
                            else: put(b,'3005',xx,y,zz,PINK)
                else: put(b,'3003',x,y,z,PINK)
    for rot in [0,90,180,270]:
        angle=math.radians(rot)
        xx=10*math.cos(angle)+10*math.sin(angle)
        zz=10*math.sin(angle)-10*math.cos(angle)
        put(b,'88293',xx,-128,zz,PINK,rot)
    # Big forward-facing baby eyes, white sclera, round pupils and highlights.
    for x in [-30,30]:
        holder=skin[x,-80,50]
        eye=b.attach('18674',to=holder.open[0],by=('tube',0),color='white')
        b.attach('98138p07',to=eye.open[0],by=('tube',0),color='white')
    # A puckered little mouth and cheeks below the eyes.
    mouth=put(b,'87087',10,-32,50,PINK,180)
    b.attach('98138',to=mouth.open[0],by=('tube',0),color='dark red')
    # Rear seat connection: a flattened body/tentacle tail trails back into the cabin.
    for z,y in [(-140,-24),(-120,-16),(-100,-8),(-80,0)]:
        put(b,'3710',-10,y,z,DARKPINK,90)
    # Articulated tentacles; each link is a smooth 2-stud paddle with pink suckers.
    def arm(x,y,z,heading,angles,root=None):
        if root is None: root=put(b,'22890',x,y,z,DARKPINK,heading)
        current=root.ball[0]
        for yaw,tilt in angles:
            orient=spin((0,0,1),tilt) @ spin(UP,yaw)
            link=b.attach('14418',to=current,by=('ball',0),orient=orient,color=DARKPINK)
            tip=b.attach('22890',to=link.open[0],by=('hole',1),orient=orient @ spin(UP,180),color=DARKPINK)
            for i in [0,1]: b.attach('98138',to=tip.open[i],by=('tube',0),color='light pink')
            current=tip.ball[0]
        return tip
    arm(-40,0,50,180,[(0,0),(-25,0),(-50,0)])
    arm(-10,0,40,90,[(270,0),(245,0),(220,0)])
    arm(40,0,50,0,[(180,0),(205,0),(230,0)])
    arm(40,0,-50,0,[(180,0),(200,0)])
    spacer=b.attach('6141',to=lift_holder.open[0],by=('tube',0),color=PINK)
    spacer=b.attach('6141',to=spacer.stud[0],by=('tube',0),color=PINK)
    lift_root=b.attach('22890',to=spacer.stud[0],by=('hole',0),orient=spin((0,0,1),90) @ spin(UP,180),color=DARKPINK)
    raised=arm(0,0,0,0,[(180,-35),(180,-35)],root=lift_root)
    fig,foot,hands=figure('Agent suspended by ankle',hanging=True)
    terminal=b.attach('14418',to=raised.ball[0],by=('ball',0),orient=spin((0,0,1),180),color=DARKPINK)
    b.attach(fig,to=terminal.open[0],by=foot,orient=spin((0,0,1),180) @ spin(UP,180))
    return b


def build():
    scene=Assembly('DESERT DELIVERY • roadside nursery emergency')
    terrain(scene)
    # Stud-connected concealed supports hold the rolling car securely for display.
    for x in [-80,0]:
        put(scene,'3003',x,-24,-100,'black')
        put(scene,'3022',x,-32,-100,'black')
        put(scene,'3022',x,-40,-100,'black')
    scene.add(sedan(),pose=move(-60,-48,-100))
    scene.add(alien(),pose=move(20,-48,100))
    # Hidden base for the squid body underneath its rear seat tail.
    put(scene,'3001',20,-24,100,DARKPINK)
    put(scene,'3020',20,-32,100,DARKPINK)
    put(scene,'3020',20,-40,100,DARKPINK)
    put(scene,'3020',20,-48,100,DARKPINK)
    agent,foot=towel_agent()
    # Feet on actual terrain studs.
    scene.add(agent,pose=move(-171.25,-40,80) @ spin(UP,90))
    driver,foot,hands=figure('Startled driver peering over roof',driver=True)
    # Clear display posts keep the driver's over-roof pose visually light.
    for x in [-90,-70]:
        put(scene,'3062b',x,-24,-190,'trans clear')
        put(scene,'3062b',x,-48,-190,'trans clear')
        put(scene,'6141',x,-56,-190,'trans clear')
    scene.add(driver,pose=move(-80,-96,-191.25) @ spin(UP,180))
    sandstone(scene,-320,80)
    cactus(scene,-300,220,4)
    cactus(scene,320,60,3)
    cactus(scene,320,240,2)
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=155,el=25,width=1800,height=1200)
    view(model,output / 'detail.png',az=210,el=28,width=1800,height=1200)
    view(model,output / 'back.png',az=35,el=25,width=1600,height=1100)
