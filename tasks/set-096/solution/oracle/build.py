"""Circus Maximus: two quadrigas racing at the triple meta.

BrickAgent display model with a bonded plinth and three reusable tribunes.
"""
from brickagent import Assembly, ID, UP, move, spin, check, view
import math

def figure(label, tunic, legs_color='white', helmet=False, swing=180, head='3626bpa3', hair='3901', reins=False):
    f=Assembly(label)
    hip=f.add('3815b',color=legs_color)
    legs=[]
    for s,i in [('3816c',0),('3817c',1)]:
        legs.append(f.attach(s,to=hip.hinge[i],by=('hinge',0),color=legs_color))
    torso=f.attach('973pc6a' if helmet else '973',to=hip.fixed[1],by=('fixed',0),color=tunic)
    for s,i in [('3818',0),('3819',1)]:
        arm=f.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=swing if i==0 else (140 if swing==270 and not helmet else 360-swing),color='yellow' if helmet else tunic)
        hand=f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
        if reins:
            grip=f.attach('48729a',to=hand.clip[0],by=('bar',0),align=((0,-1,0),hand.clip[0].axis),color='black')
            f.attach('71175',to=grip.clip[0],by=('bar',0),align=((0,1,0),grip.clip[0].axis),slide=100,color='black')
    h=f.attach(head,to=torso.pin[0],by=('socket',0),color='yellow')
    f.attach('98366' if helmet else hair,to=h.open[0],by=('tube',0),color='pearl gold' if helmet else 'dark brown')
    return f,legs[0].hole[2]

def quadriga(label,horse_color,livery):
    m=Assembly(label)
    # The complete classic horse has a molded mane, bridle, eyes and four standing feet.
    hs=[]
    horse_anchor=None
    for i,x in enumerate([-80,-30,30,80]):
        h=m.add('4493c04' if horse_color=='white' else '4493c02',pose=move(x,-57,-230),color=horse_color)
        if i==0: horse_anchor=h.tube[0]
        saddle=m.attach('3023',to=h.open[0],by=('hole',0),orient=ID,color=livery)
        if i in (1,2):
            saddle=m.attach('3794b',to=saddle.stud[0],by=('hole',0),orient=ID,color='reddish brown')
        else:
            saddle=m.attach('3023',to=saddle.stud[0],by=('hole',0),orient=ID,color='reddish brown')
        hs.append(saddle)
    yoke=m.attach('4477',to=hs[0].stud[0],by=('hole',0),orient=ID,color='reddish brown') # 1x10
    m.attach('30359a',to=yoke.post[4],by=('open',0),orient=ID,color='reddish brown')
    for i in range(10):
        m.attach('3070b',to=yoke.stud[i],by=('hole',0),color='pearl gold' if i in (0,9) else livery)
    horses=m
    m=Assembly(label+' chariot')
    # Wide open-backed semicircular cab, two quarter-circle shells.
    floor=m.add('3036',pose=move(0,-72,-20),color='reddish brown')
    supports=[]
    for x in [-50,50]:
        b=m.add('3700',pose=move(x,-64,0)@spin(UP,90),color='dark brown');supports.append(b)
    axle=m.attach('3737',to=supports[0].socket[0],by=('axle',0),orient=ID,slide=50,color='black')
    for slide,angle in [(-90,90),(90,-90)]:
        m.attach('33211',to=axle.axle[0],by=('socket',0),orient=spin(UP,angle),slide=slide,color='dark tan')
    shells=[]
    for angle in [0,-90]:
        shell=m.add('48092',pose=move(0,-96,0)@spin(UP,angle),color=livery)
        shell=m.attach('48092',to=shell.stud[0],by=('hole',0),orient=spin(UP,angle),color=livery)
        shells.append(shell)
        for j,stud in enumerate(shell.stud):
            if (angle==0 and j==0) or (angle==-90 and j==2): continue
            m.attach('98138',to=stud,by=('tube',0),color='pearl gold')
    crest=m.attach('99781',to=shells[1].stud[2],by=('hole',0),orient=ID,color=livery)
    m.attach('14769',to=crest.open[0],by=('hole',1),orient=spin((1,0,0),90),color='pearl gold')
    m.attach('3069b',to=crest.stud[0],by=('hole',0),orient=ID,color='pearl gold')
    # Display support also locks the floor into a sturdy upright racing stance.
    for support_z in (-50,30):
        support=m.add('3004',pose=move(0,-24,support_z),color='trans clear')
        if support_z==30: cab_anchor=support.hole[0]
        support=m.attach('3004',to=support.stud[0],by=('hole',0),orient=ID,color='trans clear')
        for _ in range(2): support=m.attach('3023',to=support.stud[0],by=('hole',0),orient=ID,color='trans clear')
    driver,foot=figure(label+' auriga',livery,helmet=True,swing=230,reins=True)
    m.attach(driver,to=floor.stud.near((-10,-72,10)),by=foot,orient=ID)
    return horses,horse_anchor,m,cab_anchor

def grandstand(label,variant=0):
    a=Assembly(label)
    decks=[]
    decks.append(a.add('2445',pose=move(0,0,-80),color='dark tan'))
    a.add('60479',pose=move(0,0,-50),color='dark tan')
    for z in (0,80): decks.append(a.add('3029',pose=move(0,0,z),color='dark tan'))
    a.add('2445',pose=move(0,0,140),color='dark tan')
    colors=['white','dark blue','dark green','dark red','tan','sand blue','medium nougat','dark orange','white']
    for row,z in enumerate((-40,40,120)):
        for zz in (z-20,z+20):
            for x,stem in [(-80,'3001'),(0,'3001'),(60,'3003')]:
                b=a.add(stem,pose=move(x,-24,zz),color='tan')
                for layer in range(1,2*(row+1)):
                    b=a.attach(stem,to=b.stud[0],by=('hole',0),orient=ID,color='tan' if layer%3 else 'dark tan')
        cap=a.add('3030',pose=move(-20,-56-48*row,z),color='light bluish gray')
        # Smooth stone bench lip, with an open studded promenade behind it.
        for x in (-80,0):
            a.attach('2431',to=cap.stud.near((x-30,-56-48*row,z-30)),by=('hole',0),orient=ID,color='white')
        a.attach('3069b',to=cap.stud.near((50,-56-48*row,z-30)),by=('hole',0),orient=ID,color='white')
        for col,x in enumerate((-90,-30,30)):
            k=row*3+col
            f,foot=figure(label+f' spectator {k+1}',colors[(k+variant)%9],legs_color='tan' if k%2 else 'white',swing=[200,270,180,220][(k+variant)%4],head=['3626bp01','3626bp05','3626bpa3'][k%3],hair='3901' if (k+variant)%3 else '12890')
            a.attach(f,to=cap.stud.near((x,-56-48*row,z-10)),by=foot,orient=ID)
    # A continuous staircase at the right-hand aisle.
    for step in range(6):
        z=-60+40*step
        b=a.add('3003',pose=move(100,-24,z),color='tan')
        for _ in range(step): b=a.attach('3003',to=b.stud[0],by=('hole',0),orient=ID,color='tan')
        cap=a.attach('3022',to=b.stud[0],by=('hole',0),orient=ID,color='white')
        for stud in (() if step==5 else (cap.stud[0],cap.stud[2])):
            a.attach('3069b',to=stud,by=('hole',0),orient=spin(UP,90),color='white')
    # Paired columns and open arches face the track.
    for x in (-110,-50,-30,30,50,110):
        b=a.add('3062b',pose=move(x,-24,-90),color='tan')
        a.attach('3062b',to=b.open[0],by=('tube',0),color='tan')
    for x in (-80,0,80):
        a.add('3659',pose=move(x,-72,-90),color='tan')
        a.add('2431',pose=move(x,-80,-90),color='white')
    # Rear parapet and colorful faction pennants.
    for x in (-80,0,80):
        b=a.add('3010',pose=move(x,-176,150),color='tan')
        b=a.attach('3010',to=b.stud[0],by=('hole',0),orient=ID,color='tan')
        for stud in b.stud:
            if abs(stud.at[0]) != 90:
                a.attach('3070b',to=stud,by=('hole',0),color='white')
    for x in (-90,90):
        post=a.add('3062b',pose=move(x,-224,150),color='tan')
        rod=a.attach('30374',to=post.open[0],by=('post',1),orient=ID,color='pearl gold')
        a.attach('4495a',to=rod.bar[0],by=('clip',0),orient=spin(UP,90),color='dark red' if variant%2==0 else 'dark blue')
    return a,decks[0].hole.near((10,8,-70))

def turning_marker():
    a=Assembly('META • triple turning monument')
    for x,stem in [(-60,'3001'),(20,'3001'),(80,'3003')]:
        # Two rows of masonry support the shared cornice.
        for z in (-20,20):
            b=a.add(stem,pose=move(x,-24,z),color='dark tan')
            if x==-60 and z==-20: anchor=b.hole[0]
    platform=a.add('3030',pose=move(0,-32,0),color='white')
    for x in (-60,0,60):
        b=a.attach('92947',to=platform.stud.near((x-10,-32,-10)),by=('hole',0),orient=ID,color='tan')
        for j in range(3): b=a.attach('92947',to=b.stud[0],by=('hole',0),orient=ID,color='tan')
        b=a.attach('98100',to=b.stud[0],by=('hole',0),orient=ID,color='white')
        b=a.attach('4589',to=b.open[0],by=('tube',0),color='white')
        a.attach('98138',to=b.open[0],by=('tube',0),color='pearl gold')
    return a,anchor

def build():
    """Return the complete, physically validated Roman arena display."""
    model=Assembly('CIRCUS MAXIMUS • The race at the meta')
    anchor_sites={(-90,-230),(-110,70),(110,-150),(90,150),(-290,190),(10,230),(310,190),(-450,-210)}
    anchors={}
    # 56 x 42 stud display plinth: black foundation, sand deck, tessellated track.
    for x in range(-520,560,80):
        for z in range(-340,480,40):
            model.add('3001',pose=move(x,16,z),color='black')
    # Stagger the deck seams across the foundation bricks in both directions.
    for x in range(-480,481,80):
        for z in range(-300,421,80):
            model.add('3031',pose=move(x,8,z),color='dark tan')
        model.add('3710',pose=move(x,8,-350),color='dark tan')
        model.add('3710',pose=move(x,8,470),color='dark tan')
    for x in (-540,540):
        for z in range(-300,421,80):
            model.add('3020',pose=move(x,8,z)@spin(UP,90),color='dark tan')
        model.add('3023',pose=move(x,8,-350),color='dark tan')
        model.add('3023',pose=move(x,8,470),color='dark tan')
    for x in range(-540,560,40):
        for z in range(-340,480,40):
            r=math.hypot(x+380,z+180)
            rut=any(abs(r-radius)<15 for radius in (230,430,630))
            c='dark tan' if rut else 'tan'
            if x in (-540,540) or z in (-340,460): c='dark bluish gray'
            # Four smaller pavers at selected rut edges add granular sand and curved wheel trails.
            if not (x in (-540,540) or z in (-340,460)) and (rut or (x//40+z//40)%13==0 or any((x+dx,z+dz) in anchor_sites for dx in (-10,10) for dz in (-10,10))):
                for dx in (-10,10):
                    for dz in (-10,10):
                        rr=math.hypot(x+dx+380,z+dz+180)
                        cc='dark tan' if any(abs(rr-radius)<12 for radius in (230,430,630)) else 'tan'
                        if (int(x+dx)*3+int(z+dz))%113==0: cc='medium nougat'
                        if (x+dx,z+dz) in anchor_sites:
                            anchors[x+dx,z+dz]=model.add('3024',pose=move(x+dx,0,z+dz),color=cc)
                        else: model.add('3070b',pose=move(x+dx,0,z+dz),color=cc)
            else: model.add('3068b',pose=move(x,0,z),color=c)
    turn=spin(UP,20)
    # Each module is locked to a concealed stud. The wheel rims clear by 7.3 LDU.
    for hc,lc,label,horse_site,cab_site in [
        ('white','dark red','ALBA',(-90,-230),(-110,70)),
        ('reddish brown','dark blue','UMBRA',(110,-150),(90,150)),
    ]:
        horses,hoof,cab,foot=quadriga(label,hc,lc)
        model.attach(horses,to=anchors[horse_site].stud[0],by=hoof,orient=turn)
        model.attach(cab,to=anchors[cab_site].stud[0],by=foot,orient=turn)
    monument,foot=turning_marker()
    model.attach(monument,to=anchors[-450,-210].stud[0],by=foot,orient=turn)
    for label,variant,site,angle in [
        ('Western tribune',0,(-290,190),30),
        ('Imperial tribune',3,(10,230),0),
        ('Eastern tribune',5,(310,190),-30),
    ]:
        stand,foot=grandstand(label,variant)
        model.attach(stand,to=anchors[site].stud[0],by=foot,orient=spin(UP,angle))
    return model

if __name__=='__main__':
    model=build()
    model.write('/work/model.mpd')
    check(model)
    view(model,'/work/preview.png',az=45,el=28,width=1600,height=1100)
