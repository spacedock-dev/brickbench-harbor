"""The Last Crossing -- a frozen-lake steam-train display.
Native LDraw units are used for the small vehicle details; terrain uses studs.
"""
from brickagent import Assembly, ID, UP, at, move, spin, check, view
from pathlib import Path
import math

BLACK='black'; RED='dark red'; GREEN='dark green'

def put(a, stem, x=0, y=0, z=0, c=BLACK, rot=ID):
    return a.add(stem, pose=move(x,y,z) @ rot, color=c)

def conductor():
    f=Assembly('Conductor leaning out')
    # Upright feet, with the hips and upper body pitched out through the opening.
    hips=put(f,'3815b',rot=spin((1,0,0),40),c='blue')
    legs=[]
    for s,i in [('3816c',0),('3817c',1)]:
        legs.append(f.attach(s,to=hips.hinge[i],by=('hinge',0),orient=ID,color='blue'))
    torso=f.attach('973p7r',to=hips.fixed[1],by=('fixed',0),color='blue')
    for s,i,angle in [('3818',0,255),('3819',1,230)]:
        arm=f.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='blue')
        f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=f.attach('3626bpa3',to=torso.pin[0],by=('socket',0),color='yellow')
    f.attach('30135',to=head.open[0],by=('hole',0),color='blue')
    return f,legs[0].hole[2]

def coach(label):
    a=Assembly(label)
    floor=put(a,'3026',y=-71,c=BLACK)
    for x in [-170,-110,110,170]:
        put(a,'2878c01',x,-63,0,BLACK,spin(UP,90))
    # Brick-built lower panels and a thin gold waist line.
    for z in [-50,50]:
        for x in [-200,-120,-40,40,120,200]:
            put(a,'3010',x,-95,z,GREEN)
            put(a,'3710',x,-103,z,'tan')
        # Five broad glazed openings, separated by cream pillars.
        for x in [-160,-80,0,80,160]:
            put(a,'4033c01',x,-175,z,'tan')
        for x in [-220,220]:
            for y in [-127,-151,-175]:
                put(a,'3004',x,y,z,GREEN)
        for x in [-200,-120,-40,40,120,200]:
            put(a,'3710',x,-183,z,GREEN)
    # End walls with center windows and a paneled vestibule.
    for x in [-230,230]:
        for z in [-20,20]:
            put(a,'3004',x,-95,z,GREEN,spin(UP,90))
        put(a,'4035c01',x,-167,0,'tan',spin(UP,90))
        for z in [-30,30]:
            for y in [-119,-143,-167]:
                put(a,'3005',x,y,z,GREEN)
        put(a,'3710',x,-175,0,GREEN,spin(UP,90))
        put(a,'3710',x,-183,0,GREEN,spin(UP,90))
    # Roof plate and continuous pitched train roof.
    put(a,'3026',0,-191,0,BLACK)
    for x in [-180,-60,60,180]:
        put(a,'4509',x,-215,0,BLACK)
        for xx in [x-40,x,x+40]:
            if xx in [-140,-20,100]:
                vent=put(a,'87580',xx,-223,0,BLACK)
                cap=a.attach('6141',to=vent.open[0],by=('tube',0),color=BLACK)
                a.attach('98138',to=cap.stud[0],by=('tube',0),color='pearl gold')
            else:
                put(a,'3068b',xx,-223,0,BLACK)
    # Interior: four pairs of blue upholstered seats and a central aisle.
    for x in [-160,-60,60,160]:
        for z in [-20,20]:
            put(a,'3022',x,-79,z,'dark blue')
            put(a,'3004',x,-103,z+(10 if z>0 else -10),'dark blue')
    # End coupler tongues sit beneath the floor, on its underside holes.
    a.attach('60478',to=floor.hole.near((230,-63,10)),by=('stud',0),orient=ID,color=BLACK)
    a.attach('60478',to=floor.hole.near((-210,-63,10)),by=('stud',0),orient=spin(UP,180),color=BLACK)
    return a

def locomotive():
    a=Assembly('Black steam locomotive')
    # Raise the deck and upper body one plate above the wheel flanges.
    rawput=globals()['put']
    def put(a,stem,x=0,y=0,z=0,c=BLACK,rot=ID):
        return rawput(a,stem,x,y-8 if y<=-96 else y,z,c,rot)
    base=put(a,'3026',y=-96,c=BLACK)
    # Three flanged drivers carried on exact Technic axle joins.
    drivers={-55:[],55:[]}
    for x in [-80,20,120]:
        bearing=None
        for z in [-30,30]:
            b=put(a,'32064b',x,-56,z,BLACK)
            put(a,'3004',x,-80,z,BLACK)
            if z==-30: bearing=b
        put(a,'3031',x,-88,0,BLACK)
        rawput(a,'3031',x,-96,0,BLACK)
        axle=a.attach('3706',to=bearing.cross[0],by=('axle',0),orient=spin(UP,90),slide=-30,color='black')
        for z in [-55,55]:
            # The small native 0.001 offsets are resolved by attach().
            drivers[z].append(a.attach('85489a',to=axle.axle[0],by=('cross',0),orient=ID,slide=z,color='red'))
    # Connecting rods follow the three synchronized crank pins.
    rod_orientation=spin((1,0,0),90) @ spin(UP,-90)
    for side,wheels in drivers.items():
        pins=[]
        for wheel in wheels:
            pins.append(a.attach('2780',to=wheel.socket[0],by=('pin',0),orient=spin(UP,90 if side<0 else -90),color='light bluish gray'))
        a.attach('32525',to=pins[0].pin[1],by=('socket',0),orient=rod_orientation,color='light bluish gray')
    # Pilot wheel set beneath the front apron.
    for z in [-30,30]:
        rawput(a,'3005',210,-96,z,BLACK)
        put(a,'3005',210,-72,z,BLACK)
        put(a,'3005',210,-48,z,BLACK)
    # Front wheels mounted on a 1x4 pin plate, oriented across the frame.
    p=put(a,'2926',210,-24,0,BLACK,spin(UP,90))
    for i in [0,1]:
        a.attach('50254',to=p.hinge[i],by=('hinge',0),color='black')
    # Boiler: nine round sections on a SNOT bulkhead; two silver boiler bands.
    holder=put(a,'87087',-90,-120,-10,BLACK,spin(UP,90))
    put(a,'87087',-90,-120,10,BLACK,spin(UP,90))
    axis=spin((0,0,1),90)
    b=a.attach('87081',to=holder.open[0],by=('hole',10),orient=axis,color=BLACK)
    for i in range(1,9):
        if i in [3,7]:
            # An 8-LDU round plate makes a slim metal band around the boiler.
            band=a.attach('60474',to=b.stud[0],by=('hole',0),orient=axis,color='dark bluish gray')
            b=a.attach('87081',to=band.stud[0],by=('hole',0),orient=axis,color=BLACK)
        else:
            b=a.attach('87081',to=b.stud[0],by=('hole',0),orient=axis,color=BLACK)
    # A top bracket carries the steam dome and also joins the smokebox cap.
    bracket=a.attach('99781',to=b.stud[0],by=('hole',1),orient=axis @ spin(UP,-90),color=BLACK)
    dome=a.attach('30367c',to=bracket.open[0],by=('hole',1),orient=ID,color=BLACK)
    a.attach('98138',to=dome.open[0],by=('tube',0),color='pearl gold')
    cap=a.attach('60474',to=bracket.stud[0],by=('hole',1),orient=axis,color=BLACK)
    boss=a.attach('87580',to=cap.stud[3],by=('hole',0),orient=axis,color=BLACK)
    dish=a.attach('3960',to=boss.open[0],by=('tube',0),orient=axis,color=BLACK)
    a.attach('98138',to=dish.stud[0],by=('tube',0),orient=axis,color='pearl gold')
    # Side running boards leave the curved boiler fully visible.
    for z in [-50,50]:
        for x in [-40,40,120]:
            put(a,'3710',x,-104,z,BLACK)
            put(a,'2431',x,-112,z,BLACK)
    # Front headlamp and stack carried by the nose platform, forward of the cylinder.
    for y in [-120,-144,-168]:
        for z in [-10,10]:
            if y==-144 and z==10:
                lamp=put(a,'87087',230,y,z,BLACK,spin(UP,90))
            else:
                put(a,'3005',230,y,z,BLACK)
    deck=put(a,'3022',220,-176,0,BLACK)
    chimney=a.attach('3941',to=deck.stud[0],by=('hole',0),orient=ID,color=BLACK)
    chimney=a.attach('3941',to=chimney.stud[0],by=('hole',0),orient=ID,color=BLACK)
    a.attach('4032',to=chimney.stud[0],by=('hole',0),orient=ID,color=BLACK)
    rim=a.attach('6141',to=lamp.open[0],by=('tube',0),orient=axis,color='pearl gold')
    a.attach('98138',to=rim.stud[0],by=('tube',0),orient=axis,color='trans yellow')
    # Red front beam and two horizontal circular buffers.
    for z in [-50,50]:
        h=put(a,'87087',230,-120,z,RED,spin(UP,90))
        a.attach('4150',to=h.open[0],by=('hole',3),orient=axis,color=BLACK)
    # Cab walls, generous open near-side window, glazing on the far side.
    for z in [-50,50]:
        for x in [-200,-120]:
            put(a,'3010',x,-120,z,BLACK)
        for x in [-230,-110]:
            for y in [-144,-168,-192]:
                put(a,'3005',x,y,z,BLACK)
        if z==50:
            put(a,'4033c01',-160,-192,z,BLACK)
        put(a,'3666',-180,-200,z,BLACK)
        put(a,'3023',-100,-200,z,BLACK)
    for z in [-20,20]:
        for y in [-120,-144,-168,-192]:
            put(a,'3004',-230,y,z,BLACK,spin(UP,90))
    # Roof overhang and sloping crown.
    put(a,'3036',-160,-208,0,BLACK)
    put(a,'4509',-180,-232,0,BLACK)
    
    # The conductor leans through the open cab side, with both feet attached.
    fig,sole=conductor()
    a.attach(fig,to=base.stud.near((-190,-104,-30)),by=sole,orient=ID)
    a.attach('60478',to=base.hole.near((-210,-96,10)),by=('stud',0),orient=spin(UP,180),color=BLACK)
    return a


def closest(p,a,b):
    vx,vz=b[0]-a[0],b[1]-a[1]
    t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vz)/(vx*vx+vz*vz)))
    return (a[0]+t*vx,a[1]+t*vz)

VEHICLES=[(22,-14,0,26),(-4,-8,-25,24),(-25,8,-48,24)]
def under_train(x,z):
    for cx,cz,ang,length in VEHICLES:
        t=math.radians(ang)
        dx,dz=x-cx,z-cz
        lx=dx*math.cos(t)+dz*math.sin(t)
        lz=-dx*math.sin(t)+dz*math.cos(t)
        if abs(lx)<length/2+1 and abs(lz)<4.3: return True
    return False

def terrain():
    a=Assembly('Fractured lake and snowy railhead')
    # Two crossed layers make one rigid, shallow display plinth.
    for x in [-32,-16,0,16,32]:
        for z in [-24,-16,-8,0,8,16,24]:
            put(a,'92438',20*x,32,20*z,BLACK)
    for x in range(-36,37,8):
        for z in [-26,-20,-12,-4,4,12,20,26]:
            put(a,'3035' if abs(z)==26 else '41539',20*x,24,20*z,'dark blue')
    fissures=[((-14,24),(-8,18)),((-8,18),(1,20)),((1,20),(8,13)),((8,13),(17,17)),((17,17),(25,10)),((25,10),(36,15)),
              ((17,17),(16,7)),((16,7),(23,2)),((23,2),(20,-4)),((25,10),(30,1)),((30,1),(35,-3)),
              ((-10,16),(-14,8)),((-14,8),(-8,2)),((-8,2),(-12,-6)),
              ((-22,-22),(-13,-18)),((-13,-18),(-6,-22)),((-6,-22),(5,-20)),((5,-20),(12,-24))]
    trees={(-37,-3),(-37,23)}
    drifts={(17,-19),(23,-19),(27,-19),(33,-19),(-29,-25),(-29,-9),(-35,7)}
    for x in range(-39,40,2):
        for z in range(-27,28,2):
            shore=(x<=-25) if z<-6 else (x<-33)
            border=abs(x)==39 or abs(z)==27
            q=min((closest((x,z),u,v) for u,v in fissures),key=lambda q:math.hypot(x-q[0],z-q[1]))
            d=math.hypot(x-q[0],z-q[1])
            crack=d < 1.0 and not shore and not border and not under_train(x,z)
            if crack:
                put(a,'3068b',20*x,16,20*z,'medium blue' if (x+z)%6 else 'dark azure')
            else:
                col='white'
                if border: col=BLACK
                elif shore and ((z<-6 and x==-25) or (z>=-6 and x==-35)):
                    col='light bluish gray' if z%4==1 else 'dark bluish gray'
                elif not shore:
                    if ((x+12)**2+(z+7)**2<160) or ((x-27)**2+(z-20)**2<75): col='light aqua'
                    elif (x*17+z*11)%37<4: col='very light bluish gray'
                put(a,'3022',20*x,16,20*z,'dark azure' if not shore else 'light bluish gray')
                # Fully seated display details use the same two-stud terrain grid.
                if (x,z) in trees:
                    pad=put(a,'3022',20*x,8,20*z,'white')
                    a.attach('3471',to=pad.stud[0],by=('hole',0),orient=ID,color='white')
                elif (x,z) in drifts:
                    pad=put(a,'3022',20*x,8,20*z,'white')
                    for i in range(4):
                        a.attach('54200',to=pad.stud[i],by=('hole',0),orient=spin(UP,90*(i%2)),color='white')
                # Triangle pairs keep the diagonal crack edges smooth.
                elif 1.0<=d<2.4 and not shore and not border and not under_train(x,z):
                    # The triangle's missing corner points toward the nearest fissure.
                    angle={(1,1):0,(-1,1):90,(-1,-1):180,(1,-1):270}[(1 if q[0]>=x else -1,1 if q[1]>=z else -1)]
                    put(a,'35787',20*x,8,20*z,col,spin(UP,angle))
                    put(a,'35787',20*x,8,20*z,'medium blue',spin(UP,angle+180))
                elif x in [17,23,27] and -9<=z<=-1:
                    # Fine grooves trail laterally behind the driving wheels.
                    put(a,'3069b',20*x-10,8,20*z,col,spin(UP,90))
                    put(a,'3069b',20*x+10,8,20*z,'light aqua' if z>=-3 else 'light bluish gray',spin(UP,90))
                else:
                    put(a,'3068b',20*x,8,20*z,col)
    # One actual track section, ending abruptly at the icy shoreline.
    # Plates support the two rows of sleepers directly on the smooth bank.
    for x in [-36.5,-35.5,-32.5,-31.5,-28.5,-27.5]:
        for z in [-20.5,-13.5]:
            # Track supports are free-standing plates on the tiled bank.
            put(a,'3024',20*x,0,20*z,'dark bluish gray')
    put(a,'53401',-640,-8,-340,'dark bluish gray')
    return a

def build():
    scene=Assembly('THE LAST CROSSING')
    scene.add(terrain())
    scene.add(locomotive(),pose=at(x=22,z=-14) @ move(y=8))
    c=coach('Emerald passenger coach')
    scene.add(c,pose=at(x=-4,z=-8) @ move(y=8) @ spin(UP,-25))
    scene.add(c,pose=at(x=-25,z=8) @ move(y=8) @ spin(UP,-48))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=-15,el=38,width=1800,height=1200)
