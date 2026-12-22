"""Fetch at the Natural History Museum: a brick-built fossil play-bow diorama."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

IVORY='white'
STONE='tan'
ARM_YAW=60
ARM_PITCH=-15

def put(a,s,x,y,z,c=IVORY,r=ID):
    return a.add(s,pose=move(x,y,z)@r,color=c)

def skull():
    a=Assembly('Tyrannosaurus_skull')
    # Open, U-shaped mandible; the rear hinge block supports the upper skull.
    for z in [-30,30]:
        rail=put(a,'3460',-60,64,z)
        for i in range(1,6):
            a.attach('4589b',to=rail.stud[i],by=('tube',0),color=IVORY)
    put(a,'3710',-130,56,0,r=spin(UP,90))
    put(a,'3020',0,56,0,r=spin(UP,90))
    for z in [-30,30]:
        for y in [32,8]: put(a,'3004',0,y,z)
    put(a,'3020',0,0,0,r=spin(UP,90))
    for z in [-30,30]:
        rail=put(a,'3460',-60,-8,z)
        for i in range(6):
            a.attach('15070',to=rail.hole[i],by=('stud',0),orient=ID,color=IVORY)
        # Large temporal fenestrae cut completely through both sides.
        put(a,'6182',-20,-56,z)
        put(a,'3004',-100,-32,z)
        nose=put(a,'4070',-130,-32,z,r=ID if z<0 else spin(UP,180))
        a.attach('98138',to=nose.open[0],by=('tube',0),color='black')
        cap=put(a,'3710',-100,-40,z)
        for i in [0,2]:
            a.attach('11477',to=cap.stud[i],by=('hole',1),orient=spin(UP,90),color=IVORY)
        roof=put(a,'3710',-20,-64,z)
        a.attach('11477',to=roof.stud[0],by=('hole',1),orient=spin(UP,90),color=IVORY)
    put(a,'3020',0,-72,0,r=spin(UP,90))
    mount=put(a,'14418',20,-80,-10)
    return a,mount.ball[0]

def skeleton():
    a=Assembly('Play_bowing_T_rex')
    # Every rib hangs from the two-stud-wide spinal beam.
    spine=put(a,'3832',20,-216,0)
    for x in [-50,-10,30,70]:
        rib=a.attach('6183',to=spine.hole.near((x,-208,-10)),by=('stud',0),orient=spin(UP,90),color=IVORY)
        for j in [2,3]:
            tip=a.attach('3062b',to=rib.hole[j],by=('open',0),orient=ID,color=IVORY)
            a.attach('6141',to=tip.tube[0],by=('stud',0),orient=ID,color=IVORY)
    for x in range(-30,71,20):
        ridge=put(a,'3023',x,-224,0,r=spin(UP,90))
        a.attach('3069b',to=ridge.stud[0],by=('hole',0),orient=spin(UP,90),color=IVORY)
    # A low neck turns toward the guard.
    neckroot=put(a,'22890',-60,-224,-10,r=spin(UP,180))
    target=neckroot.ball[0]
    for angle in [-25,-40,-20]:
        seg=a.attach('14419',to=target,by=('ball',1),orient=spin((0,0,1),angle),color=IVORY)
        a.attach('3069b',to=seg.open[0],by=('hole',0),orient=spin((0,0,1),angle),color=IVORY)
        target=seg.ball[0]
    sk,m=skull()
    a.attach(sk,to=target,by=m,orient=ID,color=IVORY)
    # Raised haunches and long, curling vertebral tail.
    tailroot=put(a,'22890',100,-224,-10)
    target=tailroot.ball[0]
    for angle in [0,0,20,45,70,95,120,145,165]:
        ori=spin(UP,angle)@spin((0,0,1),8)
        seg=a.attach('14419',to=target,by=('ball',1),orient=ori@spin(UP,180),color=IVORY)
        # Here the socket is at local +X; the opposite ball advances the tail.
        for j in [0,1]:
            a.attach('6141',to=seg.open[j],by=('tube',0),orient=ori@spin(UP,180),color=IVORY)
        target=seg.ball[0]
    # Folded hind legs: narrow pierced beams read as fossil femur and tibia.
    put(a,'3795',100,-208,0,r=spin(UP,90))
    for side in [-1,1]:
        hip=put(a,'3700',100,-200,side*50)
        pin=a.attach('2780',to=hip.socket[0],by=('pin',0),orient=spin(UP,90 if side>0 else -90),color=IVORY)
        femur=a.attach('32524',to=pin.pin[1],by=('socket',0),orient=spin((0,0,1),50)@spin((1,0,0),-90),color=IVORY)
        knee=a.attach('2780',to=femur.socket[-1],by=('pin',0),orient=spin(UP,90 if side>0 else -90),color=IVORY)
        shin=a.attach('32524',to=knee.pin[1],by=('socket',0),orient=spin((0,0,1),-30)@spin((1,0,0),-90),color=IVORY)
        ankle=a.attach('2780',to=shin.socket[-1],by=('pin',0),orient=spin(UP,90 if side>0 else -90),color=IVORY)
        foot=a.attach('3700',to=ankle.pin[1],by=('socket',0),orient=ID,color=IVORY)
        sole=a.attach('3020',to=foot.hole[2],by=('stud',6),orient=ID,color=IVORY)
        for idx in [0,1]:
            clip=a.attach('15712',to=sole.stud[idx],by=('hole',0),orient=spin(UP,90),color=IVORY)
            a.attach('13564',to=clip.clip[0],by=('bar',0),orient=ID,color=IVORY)
    # Short articulated forearms end in a pair of slender fossil claws.
    for side in [-1,1]:
        root=put(a,'14417',-60,-232 if side<0 else -224,side*10,r=ID if side<0 else spin(UP,180))
        limb=Assembly('Fossil_forearm_'+str(side))
        joint=limb.add('14418',color=IVORY)
        palm=limb.attach('3023',to=joint.open[0],by=('hole',0),orient=spin(UP,-90 if side<0 else 90),color=IVORY)
        limb.attach('98138',to=joint.open[1],by=('tube',0),color=IVORY)
        for k in [0,1]:
            clawclip=limb.attach('15712',to=palm.stud[k],by=('hole',0),orient=spin(UP,90),color=IVORY)
            limb.attach('13564',to=clawclip.clip[0],by=('bar',0),orient=ID,color=IVORY)
        a.attach(limb,to=root.ball[0],by=joint.ball[0],orient=spin(UP,-side*ARM_YAW)@spin((0,0,1),ARM_PITCH),color=IVORY)
    # A clear display support is concealed inside the raised pelvis.
    for z in [-10]:
        for y in range(-8,-201,-24): put(a,'3005',90,y,z,'trans clear')

    return a

def column(a,x,z,height=8):
    put(a,'3031',x,8,z,STONE)
    for i in range(height): put(a,'6143',x,-16-24*i,z,STONE)
    y=-16-24*(height-1)
    put(a,'3031',x,y-8,z,'dark tan')
    put(a,'3031',x,y-16,z,STONE)
    return y-16

def guard():
    a=Assembly('Museum_night_guard')
    hips=a.add('3815b',color='dark blue')
    a.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='dark blue')
    a.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='dark blue')
    torso=a.attach('973p7m',to=hips.fixed[1],by=('fixed',0),color='dark blue')
    hands=[]
    for stem,j,angle,wrist in [('3818',0,243.83308,74.1165),('3819',1,167.09165,231.52247)]:
        arm=a.attach(stem,to=torso.hinge[j],by=('hinge',0),yaw=angle,color='dark blue')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),yaw=wrist,color='yellow'))
    head=a.attach('3626bpa3',to=torso.pin[0],by=('socket',0),color='yellow')
    a.attach('15530',to=head.open[0],by=('tube',0),color='dark blue')
    a.attach('92691',to=hands[0].clip[0],by=('bar',0),slide=-26.381, color='tan')
    return a

def build():
    a=Assembly('Fetch_at_the_Natural_History_Museum')
    # A continuous tiled plinth, with exposed mounting studs only beneath scenery.
    for x in range(-440,441,80):
        for z in range(-280,281,80): put(a,'3031',x,32,z,'dark bluish gray')
    # Offset strips tie adjacent plinth modules together.
    for x in range(-400,401,80):
        for z in range(-240,241,80): put(a,'3031',x,24,z,'dark bluish gray')
    for x in [-460,460]:
        for z in range(-240,241,80): put(a,'3020',x,24,z,'dark bluish gray',spin(UP,90))
    for z in [-300,300]:
        for x in range(-400,401,80): put(a,'3020',x,24,z,'dark bluish gray')
        for x in [-460,460]: put(a,'3022',x,24,z,'dark bluish gray')
    mounts={(140,-20),(140,20),(-260,220),(-140,220),(20,220)}
    for cx in [-400,-240,-80,80,240,400]:
        mounts.update((cx+dx,-240+dz) for dx in [-20,20] for dz in [-20,20])
    mounts.update((360+dx,140+dz) for dx in [-20,20] for dz in [-20,20])
    for x in range(-460,461,40):
        for z in range(-300,301,40):
            # Borders and a repeated central diamond-like mosaic.
            c='dark tan' if abs(x)==460 or abs(z)==300 else ('dark bluish gray' if (x//40+z//40)%2 else 'tan')
            if abs(x)<240 and abs(z)<160:
                c='dark blue' if (abs(x)+abs(z))//40%4==0 else 'tan'
            put(a,'3022' if (x,z) in mounts else '3068b',x,16,z,c)
    a.add(skeleton(),pose=move(60,0,0))
    # Tuscan lower colonnade and its broad upper gallery.
    for x in [-400,-240,-80,80,240,400]:
        column(a,x,-240,7)
        for y in [-200,-224]: put(a,'3003',x,y,-240,STONE)
    for x in [-320,-160,0,160,320]:
        put(a,'3308a',x,-272,-250,STONE)
        put(a,'3308a',x,-272,-230,STONE)
    for x in range(-400,401,80):
        if x==0:
            put(a,'3010',x,-296,-250,STONE)
            for dx in [-30,-10,10,30]:
                holder=put(a,'87087' if dx==-10 else '3005',dx,-296,-230,STONE,spin(UP,180))
                if dx==-10:
                    rim=a.attach('18674',to=holder.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='pearl gold')
                    a.attach('14769p0a',to=rim.open[0],by=('tube',0),color='white')
        else:
            put(a,'3001',x,-296,-240,STONE)
        put(a,'3031',x,-304,-240,'dark tan')
        put(a,'3031',x,-312,-240,STONE)
    # Upper arcade behind the balustrade.
    for x in [-400,-240,-80,80,240,400]:
        for y in [-336,-360,-384,-408]:
            if y==-384:
                put(a,'3004',x,y,-270,STONE)
                put(a,'3005',x+10,y,-250,STONE)
                sconce=put(a,'87087',x-10,y,-250,STONE,spin(UP,180))
                bezel=a.attach('6141',to=sconce.open[0],by=('tube',0),color='pearl gold')
                a.attach('98138',to=bezel.stud[0],by=('tube',0),color='trans yellow')
            else:
                put(a,'3003',x,y,-260,STONE)
    for x in [-320,-160,0,160,320]:
        put(a,'30528',x,-552,-250,STONE)
    for x in range(-400,401,80):
        put(a,'3001',x,-576,-260,STONE)
        put(a,'3020',x,-592,-260,STONE)
    for x in range(-360,361,80):
        put(a,'3020',x,-584,-260,'dark tan')
    for x in [-420,420]:
        put(a,'3022',x,-584,-260,'dark tan')
    for x in range(-430,431,20):
        put(a,'6141',x,-600,-270,'pearl gold')
    for x in range(-430,431,20):
        put(a,'3062b',x,-336,-210,STONE)
        put(a,'3062b',x,-360,-210,STONE)
    for x in range(-400,401,80):
        put(a,'3710',x,-368,-210,'dark blue')
        put(a,'2431',x,-376,-210,'dark blue')
    # The tail wraps this free-standing stone column.
    column(a,360,140,14)
    # A polished gallery bench and an interpretive fossil terminal.
    for x in [-260,-140]: put(a,'3003',x,-8,220,'dark blue')
    put(a,'3034',-200,-16,220,'reddish brown')
    for z in [210,230]: put(a,'6636',-200,-24,z,'reddish brown')
    for x in [-270,-130]:
        put(a,'3004',x,-40,220,'dark tan',spin(UP,90))
        put(a,'3069b',x,-48,220,'reddish brown',spin(UP,90))
    put(a,'3003',20,-8,220,'dark blue')
    put(a,'3003',20,-32,220,'dark blue')
    terminal=put(a,'3039p23',20,-56,210,'black',spin(UP,180))
    a.attach('3069bpa3',to=terminal.stud[0],by=('hole',0),orient=spin(UP,180),color='tan')
    # Uniformed attendant faces the lowered muzzle.
    fig=guard()
    a.add(fig,pose=move(-420,-24,10)@spin(UP,90))
    return a

if __name__ == '__main__':
    model = build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=205, el=25, width=1600, height=1100)
