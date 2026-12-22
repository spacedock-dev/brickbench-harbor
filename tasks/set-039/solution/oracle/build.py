"""The Last Crossing — a LEGO stone-bridge confrontation display."""
from brickagent import Assembly, ID, UP, move, spin, connectors, parts, check, view
from pathlib import Path
import random

BLACK='black'
STONE='dark bluish gray'
PALE='light bluish gray'


def block(a, stem, x, z, top, color, w, d, rot=0):
    """Regular rectangular footprint, with integer stud centers and exact seating."""
    return a.add(stem, pose=move(20*(x+(w-1)/2),top,20*(z+(d-1)/2)) @ spin(UP,rot), color=color)


def seat(a, stem, x, z, surface, col, hole=0, orient=ID):
    """Place one particular underside hole on an authored stud grid."""
    c=connectors(stem,'hole')[hole]
    p=orient @ move(*c.at)
    return a.add(stem,pose=move(20*x-p.t[0],surface-p.t[1],20*z-p.t[2]) @ orient,color=col)


def footprint(a, stem, x, z, surface, col, rot=0):
    orient=spin(UP,rot)
    holes=[orient @ move(*c.at) for c in connectors(stem,'hole')]
    minx=min(p.t[0] for p in holes);minz=min(p.t[2] for p in holes)
    return a.add(stem,pose=move(20*x-minx,surface-holes[0].t[1],20*z-minz) @ orient,color=col)


def wizard():
    a=Assembly('The gray wizard')
    robe=a.add('36036',color=PALE)
    torso=a.attach('973pm1',to=robe.fixed[1],by=('fixed',0),color=PALE)
    # The neckwear collar is trapped between the torso and seated head.
    beard=a.add('10052',pose=move(0,-32,0),color=PALE)
    head=a.attach('3626cpm1',to=torso.pin[0],by=('socket',0),color='light nougat')
    a.attach('6131',to=head.open[0],by=('hole',0),orient=ID,color=STONE)
    hands=[]
    for stem,idx,angle in [('3818',0,245),('3819',1,130)]:
        arm=a.attach(stem,to=torso.hinge[idx],by=('hinge',0),yaw=angle,color=PALE)
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat'))
    staff=a.attach('4095',to=hands[0].clip[0],by=('bar',0),slide=14,color='reddish brown')
    a.attach('3847',to=hands[1].clip[0],by=('bar',1),color='flat silver')
    return a,robe.hole[0]


def hall_column():
    a=Assembly('Fluted monumental stone pillar')
    # 6x6 foot assembled from three strips.
    for z in (0,2,4): block(a,'3795',0,z,-8,STONE,6,2)
    for z in (1,3): block(a,'3001',1,z,-32,PALE,4,2)
    block(a,'3031',1,1,-40,PALE,4,4)
    surface=-40
    for level in range(17):
        top=surface-24
        for x,z in ((1,1),(3,1),(1,3),(3,3)):
            block(a,'92947' if level%5 not in (0,4) else '3941',x,z,top,STONE if level in (4,9,14) else PALE,2,2)
        surface=top
        if level in (4,9,14):
            block(a,'3031',1,1,surface-8,STONE,4,4);surface-=8
    # Oversailing capital, stone abacus, and chiseled crown.
    block(a,'3031',1,1,surface-8,PALE,4,4);surface-=8
    for z in (0,2,4): block(a,'3795',0,z,surface-8,STONE,6,2)
    surface-=8
    for z in (0,2,4): block(a,'2456',0,z,surface-24,PALE,6,2)
    surface-=24
    for z in (0,2,4): block(a,'3795',0,z,surface-8,PALE,6,2)
    surface-=8
    for x in range(0,6,2):
        for z in range(0,6,2): block(a,'3068b',x,z,surface-8,STONE if (x+z)%4==0 else PALE,2,2)
    return a


def scenery():
    a=Assembly('The black chasm and narrow stone bridge')
    rng=random.Random(22)
    # Six large plates; the overlaid rim and masonry stitch their seams.
    for x in (-24,-8,8):
        for z in (-16,0): block(a,'91405',x,z,0,BLACK,16,16)
    # Continuous tailored black display rim.
    for z in (-16,14):
        for x in range(-24,24,4):
            if x in (-12,-8,4,8):continue
            block(a,'3020',x,z,-8,BLACK,4,2)
        for x in (-12,-6,4,10):block(a,'3022',x,z,-8,BLACK,2,2)
        for x in (-10,6):block(a,'3020',x,z,-8,BLACK,4,2)
    for z in (-14,12):
        for x in (-24,22): block(a,'3022',x,z,-8,BLACK,2,2)
    for x in range(-24,24,2):
        for z in (-16,14):
            if z==-16 and x in (-20,-18,16,18):
                block(a,'3069b',x,z,-16,'pearl gold',2,1)
                block(a,'3069b',x,z+1,-16,BLACK,2,1)
            else:block(a,'3068b',x,z,-16,BLACK,2,2)
    for z in (-14,12):
        for x in (-24,22): block(a,'3068b',x,z,-16,BLACK,2,2)
    # A tiled black void lies deep below the elevated stone span.
    for x in range(-12,10,2):
        for z in range(-14,14,2): block(a,'3068b',x,z,-8,BLACK,2,2)
    for x in list(range(-22,-12,2))+list(range(10,22,2)):
        for z in (-14,12): block(a,'3068b',x,z,-8,BLACK,2,2)
    # Tall rocky abutments, bonded in alternating courses.
    for lev in range(8):
        top=-24*(lev+1)
        for start,width in ((-24,12),(10,14)):
            for z in range(-12,12,2):
                # Greedy offset brickwork, with shorter blocks at alternating ends.
                x=start
                if lev%2:
                    n=2;block(a,'3003',x,z,top,STONE,2,2);x+=2
                while x<start+width:
                    n=min(4,start+width-x)
                    col=rng.choices([STONE,PALE,'black'],[78,5,17])[0]
                    if n==4 and z in (-12,10) and lev%3==1:
                        footprint(a,'3037',x,z,top+24,col,0 if z==-12 else 180)
                    elif n==2 and (x==start or x+n==start+width) and lev in (1,3,5):
                        footprint(a,'3039',x,z,top+24,col,-90 if x==start else 90)
                    elif z in (-12,10) and lev in (2,5,7):
                        for xxx in range(x,x+n,2):
                            block(a,'98283',xxx,z,top,col,2,1)
                            block(a,'3004',xxx,z+1,top,col,2,1)
                    else:
                        block(a,'3001' if n==4 else '3003',x,z,top,col,n,2)
                    x+=n
    # Paving foundations lock the abutments to the bridge.
    for x,width in ((-24,12),(10,14)):
        for z in range(-12,12,2):
            for xx in range(x,x+width,2):
                if z in (-2,0) and xx in (-14,10): continue
                block(a,'3022',xx,z,-200,STONE,2,2)
    # Rail-free bridge: 22 studs over the void, only four wide.
    for x in range(-12,10,4):
        n=min(4,10-x)
        for z in (-2,0):block(a,'3001' if n==4 else '3003',x,z,-192,STONE,n,2)
    for z in (-2,0):
        block(a,'3034',-14,z,-200,PALE,8,2)
        block(a,'3034',-6,z,-200,PALE,8,2)
        block(a,'3832',2,z,-200,PALE,10,2)
    # Hand-laid paving across the landings. Keep useful studs under figures
    # and pillar feet; these recesses disappear under the placed assemblies.
    for x in range(-24,24,2):
        for z in range(-12,12,2):
            onland=x<=-14 or x>=10
            onbridge=-12<=x<=8 and z in (-2,0)
            if not(onland or onbridge):continue
            if x in (-8,-6) and z in (-2,0): continue
            if 8<=x<=14 and -6<=z<=4: continue
            if 16<=x<=22 and (z<=-6 or z>=6):continue
            col=rng.choices([PALE,STONE,'dark gray'],[68,27,5])[0]
            if (x//2+z//2)%3:
                block(a,'3068b',x,z,-208,col,2,2)
            else:
                for zz in (z,z+1): block(a,'3069b',x,zz,-208,col,2,1)
    # Corbelled shoulders under the span, narrowing toward the central void.
    for side in (-1,1):
        x=-12 if side<0 else 9
        orient=spin(UP,90 if side<0 else -90)
        for layer in range(2):
            # underside of each inverse slope on a support at the landward end
            for z in (-2,0):
                seat(a,'3660b',x,z,-120-24*layer,STONE,hole=0,orient=orient)
            x+=1 if side<0 else -1
    # Raised stone plinths beyond the demon: paired monumental columns.
    col=hall_column()
    for z in (-12,6):a.add(col,pose=move(20*17,-200,20*z))
    return a


def flame_on(a, support, height='69858', turn=0, color='trans orange', orient=ID):
    socket=a.attach('85861',to=support,by=('tube',0),orient=orient,color='black')
    return a.attach(height,to=socket.open[0],by=('post',0),orient=orient @ spin(UP,turn),color=color)


def demon():
    a=Assembly('The horned demon of fire')
    footref=None
    # Long clawed feet and separated, powerful legs.
    for xx in (-5,2):
        sole=block(a,'3032',xx,-3,-8,BLACK,4,6,90)
        if footref is None:footref=sole.hole.near((-80,0,0))
        for x in (xx,xx+2):seat(a,'3039',x,-2,-8,BLACK,hole=0)
        for x in (xx,xx+2):
            claw=seat(a,'15208',x,-3,-8,'dark bluish gray')
            for st in claw.stud:a.attach('3070b',to=st,by=('hole',0),color=BLACK)
        block(a,'3001',xx,0,-32,BLACK,4,2)
        # Narrow shins, wider thighs, and glowing knee cracks.
        for y in (-56,-80,-104):
            if y==-80:
                block(a,'3004',xx+1,1,y,BLACK,2,1)
                h=block(a,'11211',xx+1,0,y,BLACK,2,1)
                backing=a.attach('3023',to=h.open[0],by=('hole',0),color='dark red')
                a.attach('15068',to=backing.stud[0],by=('hole',2),orient=spin((1,0,0),90),color=BLACK)
            else:block(a,'3003',xx+1,0,y,BLACK,2,2)
        for y in (-128,-152):
            thigh=block(a,'3002',xx,0,y,BLACK,3,2)
        flame_on(a,thigh.stud.near((20*(xx if xx<0 else xx+2),-152,0)),height='69858',turn=90)
        # Flaming heel and front shin armor.
        for x in (xx,xx+3):
            flame_on(a,sole.stud.near((20*x,-8,40)),turn=35 if xx<0 else -30)
    # Pelvis bridges the separated thighs.
    block(a,'3034',-4,0,-160,BLACK,8,2)
    for y in (-184,-208,-232):
        for z in (0,1,2):block(a,'3010',-2,z,y,BLACK,4,1)
        for x in (-2,0):
            h=block(a,'11211',x,-1,y,BLACK,2,1)
            if y==-184:
                backing=a.attach('3023',to=h.open[0],by=('hole',0),color='dark red')
                a.attach('15068',to=backing.stud[0],by=('hole',2),orient=spin((1,0,0),90),color=BLACK)
            else:
                for st in h.open:a.attach('3070b',to=st,by=('hole',0),color='trans orange')
    # Expanding ribcage, with a glowing breastplate in the black armor.
    block(a,'3035',-4,-1,-240,BLACK,8,4)
    for y in (-264,-288):
        for z in (0,1,2):
            for x in (-4,0):block(a,'3010',x,z,y,BLACK,4,1)
        for x in range(-4,4):
            h=seat(a,'87087',x,-1,y+24,BLACK)
            if -3<=x<=2:
                plate=a.attach('3024',to=h.open[0],by=('hole',0),color='trans orange' if x in (-1,0) else 'dark red')
                a.attach('54200',to=plate.stud[0],by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,180 if x<0 else 0),color=BLACK)
    shoulder=block(a,'3035',-4,-1,-296,BLACK,8,4)
    block(a,'3001',-2,0,-320,BLACK,4,2)
    # Flames rise around the shoulders and the spine.
    for x,z,kind,turn in [(-4,-1,'85959',0),(3,-1,'85959',0)]:
        flame_on(a,shoulder.stud.near((20*x,-296,20*z)),height=kind,turn=turn)
    # Skull: recessed fire mouth, angry eyes and a sloping heavy brow.
    for y in (-344,-368):
        for z in (0,1,2):block(a,'3004',-2,z,y,BLACK,2,1);block(a,'3004',0,z,y,BLACK,2,1)
        front=[]
        for x in range(-2,2):front.append(seat(a,'87087',x,-1,y+24,BLACK))
        if y==-344:
            fire=a.attach('3023',to=front[1].open[0],by=('hole',0),color='trans orange')
            a.attach('2412b',to=fire.stud[0],by=('hole',0),orient=spin((1,0,0),90),color=BLACK)
        else:
            for idx in (0,3):
                a.attach('54200',to=front[idx].open[0],by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,90 if idx==0 else -90),color='trans yellow')
            a.attach('15068',to=front[1].open[0],by=('hole',2),orient=spin((1,0,0),90),color=BLACK)
    cap=block(a,'3031',-2,-1,-376,BLACK,4,4)
    # Heavy brow and cranial ridges.
    for x in (-2,0):seat(a,'3039',x,-1,-376,BLACK,hole=0)
    # Two immense tapered horns curve out and up, each mounted to a side stud.
    for x,angle in ((-2,-90),(1,90)):
        holder=seat(a,'87087',x,1,-376,BLACK,orient=spin(UP,angle))
        a.attach('40379',to=holder.open[0],by=('post',0),yaw=180,color=BLACK)
    # Fire in the mane behind the head.
    for x in (-1,0):flame_on(a,cap.stud.near((20*x,-376,20)),height='85959',turn=90,color='trans orange')
    # Spread bat-like wings; each is clipped behind a shoulder.
    for x,angle in ((-4,90),(3,-90)):
        wh=a.attach('61252',to=shoulder.stud.near((20*x,-296,40)),by=('hole',0),orient=spin(UP,180),color=BLACK)
        wing=a.attach('38547',to=wh.clip[0],by=('bar',1),orient=spin(UP,angle),color=BLACK)
    # Ball-jointed, armored arms. One reaches for the wizard; the other
    # raises the fiery whip. Each hand has two curved hooked claws.
    for side in (-1,1):
        sx=-4 if side<0 else 3
        mounting=spin(UP,180) if side<0 else ID
        ball=a.attach('22890',to=shoulder.stud.near((20*sx,-296,0)),by=('hole',0),orient=mounting,color=BLACK)
        upperrot=spin((0,0,1),-25 if side<0 else 155)
        upper=a.attach('14419',to=ball.ball[0],by=('ball',1),orient=upperrot,color=BLACK)
        casing=a.attach('15068',to=upper.open[0],by=('hole',2),orient=upperrot,color=BLACK)
        lowerrot=spin((0,0,1),20 if side<0 else 175) @ spin(UP,25 if side<0 else -15)
        lower=a.attach('14419',to=upper.ball[0],by=('ball',1),orient=lowerrot,color=BLACK)
        armor=a.attach('15068',to=lower.open[0],by=('hole',2),orient=lowerrot,color=BLACK)
        wrist=a.attach('14418',to=lower.ball[0],by=('ball',0),orient=lowerrot,color=BLACK)
        hand=a.attach('30236',to=wrist.open[0],by=('hole',0),orient=lowerrot,color=BLACK)
        for finger in (0,2):a.attach('16770',to=hand.bar[finger],by=('clip',0),orient=lowerrot,color='dark bluish gray')
        # A curled fire whip and its yellow flame extend from the raised hand.
        if side>0:
            grip=a.attach('15712',to=hand.stud[0],by=('hole',0),orient=lowerrot,color=BLACK)
            whip=a.attach('88704',to=grip.clip[0],by=('bar',1),flip=False,color='trans orange')
            link=a.attach('11090',to=whip.bar[0],by=('clip',0),yaw=180,color='orange')
            curl=a.attach('1997',to=link.clip[1],by=('bar',0),flip=True,slide=-4,color='trans orange')
            a.attach('80519',to=whip.bar[1],by=('clip',0),slide=10,yaw=0,color='trans yellow')
    return a,footref


def build():
    model=scenery()
    fig,foot=wizard()
    # The wizard faces +X, alone near the middle of the western half.
    anchor=next(o for o in model.children if isinstance(o.what,str) and o.what=='3034' and o.pose.t[0]==-210 and o.pose.t[2]==-30)
    model.attach(fig,to=anchor.stud.near((-140,-200,-20)),by=foot,orient=spin(UP,90))
    monster,sole=demon()
    orient=spin(UP,-90)
    p=orient @ move(*sole.at)
    model.add(monster,pose=move(20*12-p.t[0],-200-p.t[1],20*3-p.t[2]) @ orient)
    return model

if __name__=='__main__':
    m=build()
    assert 400 <= len(parts(m)) <= 4000
    check(m)
    output=Path(__file__).resolve().parent
    m.write(output/'model.mpd')
    view(m,output/'preview.png',az=315,el=20,width=1800,height=1200)
