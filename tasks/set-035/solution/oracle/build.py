"""Small Wonders: The Cookie Expedition. A LEGO backyard macro diorama."""
from pathlib import Path
import random

from brickagent import Assembly, ID, UP, move, spin, check, view

X=(1,0,0)
Z=(0,0,1)


def child(label, shirt, trousers, hair, hair_color, seated=False, arms=(225,225), look=0):
    f=Assembly(label)
    if seated:
        hips=f.add('3815b',color=trousers)
        right=f.attach('3816',to=hips.hinge[0],by=('hinge',0),yaw=-90,color=trousers)
        f.attach('3817',to=hips.hinge[1],by=('hinge',0),yaw=90,color=trousers)
        anchor=right.hole[0]
    else:
        hips=f.add('41879b',color=trousers)
        anchor=hips.hole[0]
    torso_id=({'Milo':'973p1d','Ada':'973p99','Finn':'973puf','Nora':'973p1v'}).get(label.split(' ')[0],'973')
    torso=f.attach(torso_id,to=hips.fixed[1 if seated else 0],by=('fixed',0),color=shirt)
    hands=[]
    for stem,i,angle in [('3818',0,arms[0]),('3819',1,arms[1])]:
        arm=f.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=angle,color=shirt)
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    head=f.attach('3626bp01',to=torso.pin[0],by=('socket',0),yaw=look,color='yellow')
    f.attach(hair,to=head.open[0],by=('tube',0) if hair!='6093a' else ('hole',0),color=hair_color)
    return f,anchor,hands


def grass(label, height, shade, lean=0, dew=True):
    """A tapered SNOT blade on a yawed side stud; all dew beads are stud mounted."""
    g=Assembly(label)
    root=g.add('87087',color='dark green')
    # Long stem follows its local X axis upward; its front face points toward -Z.
    R=spin(Z,-90) @ spin(X,90)
    stem_id='3460' if height=='tall' else '3710'
    stem=g.attach(stem_id,to=root.open[0],by=('hole',0),orient=R @ spin(UP,lean),color=shade)
    # Match the wedge's wide end to the top of the stem. Its narrow end is above.
    tipR=R @ spin(UP,lean) @ spin(UP,90)
    tip=g.attach('47397',to=stem.stud[-2],by=('hole',23),orient=tipR,color=shade)
    # Raised lighter midrib on the broad straight edge.
    for i in [4,8]:
        g.attach('2431',to=tip.stud[i],by=('hole',0),orient=tipR @ spin(UP,90),color='green' if shade=='dark green' else 'lime')
    # Cover the stem in two longitudinal smooth strips; keep the wedge joint exposed.
    n=8 if height=='tall' else 4
    for i in range(0,n-2,2):
        g.attach('3069b',to=stem.stud[i],by=('hole',0),orient=R @ spin(UP,lean),color=shade)
    if dew:
        bead=g.attach('6141',to=tip.stud[2],by=('tube',0),color='trans clear')
        g.attach('33176',to=bead.stud[0],by=('tube',0),color='trans clear')
        g.attach('98138',to=tip.stud[17],by=('tube',0),color='trans clear')
    return g,root.hole[0]


def build():
    s=Assembly('Small Wonders - The Cookie Expedition')
    floor=[]
    for x in [-160,160]:
        for z in [-180,-60,60,180]:
            floor.append(s.add('3027',pose=move(x,0,z),color='dark tan'))
    def ground(x,z):
        return min((c for p in floor for c in p.stud),key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
    # An overlapping lower plate layer stitches the display into one rigid base.
    for z in [-180,-60,60,180]:
        s.add('3020',pose=move(0,8,z),color='dark brown')
    for x in [-160,160]:
        for z in [-120,0,120]:
            s.add('3020',pose=move(x,8,z) @ spin(UP,90),color='dark brown')
    # Dark chocolate wafer faces with a white centre. Structural row plates bind
    # each stepped circular strip, including the overhanging lower quadrants.
    cookie=Assembly('Giant embossed cream sandwich cookie')
    widths=[4,8,10,12,12,10,8,4]
    plate_ids={4:'3710',8:'3460',10:'4477',12:'60479'}
    cells={}
    for row,w in enumerate(widths):
        y=-24-32*row
        for z,shade in [(30,'dark brown'),(50,'white'),(70,'dark brown')]:
            for i in range(w):
                x=40+(2*i-w+1)*10
                if row==2 and i==w-1 and z==30:
                    continue  # The fragment in Finn's hand leaves a small exposed-cream notch.
                p=cookie.add('87087' if z==30 else '3005',pose=move(x,y,z),color=shade)
                if z==30:
                    # Alternating inset biscuits and raised studs read as baked embossing.
                    edge=i in (0,w-1) or row in (0,7)
                    cookie.attach('98138' if edge else '6141',to=p.open[0],by=('tube',0),color='reddish brown' if edge else 'dark brown')
                    cells[row,i]=p
            cookie.add(plate_ids[w],pose=move(40,y-8,z),color=shade)
    # A compact rosette in the middle of the cookie's embossed face.
    for row,i in [(3,5),(3,6),(4,5),(4,6)]:
        p=cells[row,i]
        # The existing one-stud emboss is also the mounting point for the rosette.
        face=cookie.children[cookie.children.index(p)+1]
        cookie.attach('98138',to=face.stud[0],by=('tube',0),color='reddish brown')
    s.add(cookie)

    # Ant: six splayed articulated-looking legs, rounded abdomen and thorax,
    # narrow waist, a broad head, glossy eyes and paired antennae.
    ant=Assembly('Chestnut ant with two riders')
    az=-80
    belly=ant.add('2445',pose=move(-180,-72,az),color='dark brown')
    # Two discreet central supports carry the display; six bent, narrow limbs
    # are clipped to its belly and splay outward to the forest floor.
    for x in [-250,-110]:
        foot=ant.add('3024',pose=move(x,-8,az+10),color='dark brown')
        post=ant.attach('3062b',to=foot.stud[0],by=('tube',0),color='dark brown')
        post=ant.attach('3062b',to=post.open[0],by=('tube',0),color='dark brown')
        ant.attach('3024',to=post.open[0],by=('hole',0),color='dark brown')
    for j,x in enumerate([-230,-190,-150]):
        for side in [-1,1]:
            leg=Assembly('Ant leg %d %s'%(j+1,'front' if side==-1 else 'rear'))
            root=leg.add('48336',color='reddish brown')
            upper=leg.attach('30377',to=root.bar[0],by=('clip',0),orient=spin(X,-90),color='reddish brown')
            joint=leg.attach('48729a',to=upper.clip[1],by=('bar',0),orient=spin(X,53) @ spin(Z,-90),color='reddish brown')
            leg.attach('30374',to=joint.clip[0],by=('bar',0),orient=spin(X,-37),slide=40,color='reddish brown')
            ant.attach(leg,to=belly.hole.near((x+(20 if side==1 else 0),-64,az+side*10)),by=root.stud[0],orient=ID if side==-1 else spin(UP,180))
    # A six-stud domed abdomen with four smooth curved quadrants.
    for angle in [0,90,180,270]:
        R=spin(UP,angle)
        # The inner corner of each quadrant is the centre of the abdomen.
        offset=R.matrix[:3,:3] @ [10,0,-10]
        ant.add('88293',pose=move(-260+offset[0],-120,az+offset[2]) @ R,color='reddish brown')
    abdseat=ant.add('3022',pose=move(-260,-128,az),color='dark brown')
    # Smaller circular thorax and a shallow smooth dome with a studded saddle.
    thorax=ant.add('6222',pose=move(-160,-96,az),color='reddish brown')
    jumper=ant.attach('87580',to=thorax.open[3],by=('hole',0),orient=ID,color='reddish brown')
    cap=ant.attach('3960',to=jumper.open[0],by=('tube',0),color='reddish brown')
    thorseat=ant.attach('3022',to=cap.stud[0],by=('tube',0),color='dark brown')
    ant.add('3622',pose=move(-90,-96,az-10),color='dark brown')
    ant.add('3622',pose=move(-90,-96,az+10),color='dark brown')
    ant.add('3022',pose=move(-80,-104,az),color='reddish brown')
    headblocks=[]
    for dx in [-10,10]:
        for dz in [-10,10]:
            headblocks.append(ant.add('87087' if dx==10 else '3005',pose=move(-80+dx,-128,az+dz) @ spin(UP,90),color='reddish brown'))
    headtop=ant.add('3022',pose=move(-80,-136,az),color='reddish brown')
    for dx in [-10,10]:
        ant.attach('98138',to=headblocks[2 if dx==-10 else 3].open[0],by=('tube',0),color='black')
    # Upright hollow studs carry a pair of widely separated elbow antennae.
    for i in [0,3]:
        holder=ant.attach('3062b',to=headtop.stud[i],by=('tube',0),color='reddish brown')
        stalk=ant.attach('87994',to=holder.open[0],by=('post',1),orient=ID,color='dark brown')
        angle=70 if i==0 else 110
        elbow=ant.attach('11090',to=stalk.bar[0],by=('clip',1),orient=spin(UP,angle),slide=30,color='dark brown')
        ant.attach('87994',to=elbow.clip[0],by=('bar',0),orient=spin(UP,angle) @ spin(X,-90),slide=20,color='dark brown')
    # Riders have forward-bent legs, attached through their rear-leg stud sockets.
    f,a,h=child('Milo - ant navigator','white','blue','3901','dark brown',True,arms=(245,220),look=20)
    ant.attach(f,to=abdseat.stud[0],by=a,orient=spin(UP,90))
    f,a,h=child('Ada - ant passenger','medium azure','dark blue','6093a','reddish brown',True,arms=(215,260),look=-15)
    ant.attach(f,to=thorseat.stud[0],by=a,orient=spin(UP,90))
    s.add(ant)

    # A discarded ring pull: raised silver rim, clear through-opening and rivet.
    tab=Assembly('Discarded aluminium soda can pull tab')
    tx,tz=220,-120
    ring=tab.add('11833',pose=move(tx,-8,tz),color='light bluish gray')
    tab_bar=tab.add('3710',pose=move(tx,-8,tz+50),color='light bluish gray')
    for c in ring.stud:
        tab.attach('98138',to=c,by=('tube',0),color='flat silver')
    rivet=tab.add('6141',pose=move(tx+30,-16,tz+50),color='dark bluish gray')
    tab.attach('98138',to=rivet.stud[0],by=('tube',0),color='flat silver')
    placed_tab=s.add(tab)
    f,a,h=child('Nora - exploring the tab','bright pink','dark purple','43751','black',arms=(250,240),look=10)
    f.attach('30152ap01',to=h[0].clip[0],by=('bar',0),color='light bluish gray')
    s.attach(f,to=placed_tab.connector(tab_bar.stud[1]),by=a,orient=ID)

    f,a,h=child('Finn - breaking off a cookie crumb','red','dark turquoise','3901','tan',arms=(265,245),look=-15)
    crumb=f.attach('32828',to=h[0].clip[0],by=('bar',0),yaw=90,color='reddish brown')
    cream=f.attach('6141',to=crumb.open[0],by=('tube',0),color='white')
    f.attach('25269',to=cream.stud[0],by=('hole',0),color='dark brown')
    s.attach(f,to=ground(110,-30),by=a,orient=spin(UP,180))
    # Crumbs beside the child's reaching hands, and fragments on the soil below.
    for x,z in [(130,-30),(90,-50),(170,30),(110,-70)]:
        p=s.attach('6141',to=ground(x,z),by=('tube',0),color='reddish brown')
        if x==130:s.attach('3024',to=p.stud[0],by=('hole',0),color='dark brown')

    # Grass surrounds the clearing while preserving the foreground sight lines.
    grass_locations=[(-290,190,0,'tall','dark green',-5),(-170,190,8,'tall','green',3),(-50,210,-6,'short','dark green',0),(90,210,12,'tall','green',-8),(230,190,-15,'tall','dark green',10),(290,70,70,'short','green',0),(-290,50,-55,'short','green',0)]
    for i,(x,z,yaw,height,shade,lean) in enumerate(grass_locations):
        g,a=grass('Dew grass blade %d'%(i+1),height,shade,lean)
        s.attach(g,to=ground(x,z),by=a,orient=spin(UP,yaw))

    # Low ground cover: moss islands and warm pebbles, kept away from action.
    rng=random.Random(17)
    for x,z in [(x,z) for x in range(-290,311,20) for z in range(-210,231,20)]:
        if z>=130 or (z<=-190) or (x<-110 and z>=30):
            if x<-90 and (-220<=z<=-150 or -10<=z<=60): continue
            if any(abs(x-g[0])<45 and abs(z-g[1])<35 for g in grass_locations): continue
            if rng.random()<.43:
                p=s.attach('6141',to=ground(x,z),by=('tube',0),color=rng.choice(['olive green','dark green','green','tan']))
                if rng.random()<.45:s.attach('98138',to=p.stud[0],by=('tube',0),color=p.color)
    # Finished front edge of the collector's display base.
    for x in range(-280,281,80):
        s.add('2431',pose=move(x,-8,-230),color='dark brown')
    return s


if __name__=='__main__':
    model=build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=25, el=24, width=1600, height=1100)
