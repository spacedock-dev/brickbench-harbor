"""Lagoon Aquarium: a stud-built display tank with suspended tropical fish."""
from brickagent import Assembly, ID, UP, move, spin, check, view
import random
from pathlib import Path


def orange_fish():
    a = Assembly('Orange fish')
    body = a.add('3020', color='orange')
    # A pair of spine plates ties the forked tail to the body from behind.
    for z in (-10, 10):
        spine = a.add('3710', pose=move(-40, 8, z), color='orange')
    tails=[]
    tails.append(a.add('24299', pose=move(-60, 0, -20) @ spin(UP,180),color='orange'))
    tails.append(a.add('24307', pose=move(-60, 0, 20) @ spin(UP,180),color='orange'))
    for t in tails:
        for s in t.stud:
            a.attach('54200', to=s, by=('hole',0), orient=spin(UP,90), color='bright light orange')
    # Smooth back, warm belly, eye, and a small projecting pectoral fin.
    a.attach('15068',to=body.stud[2],by=('hole',2),orient=spin(UP,90),color='orange')
    a.attach('1748',to=body.stud[5],by=('hole',0),orient=ID,color='bright light orange')
    a.attach('98138p07',to=body.stud[6],by=('tube',0),color='white')
    a.attach('54200',to=body.stud[4],by=('hole',0),orient=spin(UP,90),color='dark orange')
    return a, spine.hole[-1]


def angel_fish():
    a=Assembly('Striped angelfish')
    spines=[]
    for x in (-10,10):
        spines.append(a.add('3710',pose=move(x,8,0) @ spin(UP,90),color='white'))
    wings=[]
    for stem,x,z,r in [('43722',-20,-30,0),('43723',20,-30,0),('43723',-20,30,180),('43722',20,30,180)]:
        wings.append(a.add(stem,pose=move(x,0,z) @ spin(UP,r),color='white'))
    # Offset jumpers allow two separated black bands on the slim body.
    a.add('2431',pose=move(-10,-8,0) @ spin(UP,90),color='black')
    jumpers=[]
    for w in (wings[1],wings[3]):
        for s in w.stud:
            if abs(s.at[2])==10:
                jumpers.append(a.attach('3794b',to=s,by=('hole',0),orient=ID,color='white'))
            else:
                a.attach('98138',to=s,by=('tube',0),color='white')
    a.attach('3069b',to=jumpers[0].open[0],by=('hole',0),orient=spin(UP,90),color='black')
    nose=a.add('3023',pose=move(40,8,10),color='white')
    a.attach('98138p07',to=nose.stud[1],by=('tube',0),color='white')
    # Tail and center are united by a transverse plate on the rear.
    rear=a.add('3022',pose=move(0,16,0),color='white')
    for z in (-10,10):
        a.add('3710',pose=move(-40,24,z),color='white')
    for stem,z,r in [('24299',-20,180),('24307',20,180)]:
        t=a.add(stem,pose=move(-60,16,z) @ spin(UP,r),color='light bluish gray')
        a.attach('35787',to=t.stud[1],by=('hole',0),orient=spin(UP,90 if stem=='24299' else 0),color='white')
    return a, rear.hole[-1]


def build():
    m=Assembly('Lagoon Aquarium')
    # Two foundation plates, with a transverse layer that locks their seam.
    foundation=[m.add('91405',pose=move(x,0,0),color='black') for x in (-160,160)]
    floor=[]
    for x in (-240,-80,80,240):
        floor.append(m.add('92438',pose=move(x,-8,0) @ spin(UP,90),color='dark tan'))
    def floor_stud(x,z):
        return min((s for p in floor for s in p.stud),key=lambda s:(s.at[0]-x)**2+(s.at[2]-z)**2)
    occupied=set()
    def reserve(x,z): occupied.add((x,z))
    def anchor(stem,x,z,c,by=('hole',0),orient=ID):
        reserve(x,z)
        return m.attach(stem,to=floor_stud(x,z),by=by,orient=orient,color=c)
    # Black bottom molding, then ten-brick-tall clear walls.
    wall=[]
    for z in (-150,150):
        for x in (-240,-120,0,120,240):
            p=m.add('3666',pose=move(x,-16,z),color='black')
            low=m.attach('59349',to=p.stud[0],by=('hole',0),orient=ID,color='trans clear')
            high=m.attach('59349',to=low.open[0],by=('hole',0),orient=ID,color='trans clear')
            wall.append(high)
    for x in (-310,310):
        for z,stem,pl in [(-80,'59349','3666'),(60,'7567','3460')]:
            p=m.add(pl,pose=move(x,-16,z) @ spin(UP,90),color='black')
            low=m.attach(stem,to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='trans clear')
            wall.append(m.attach(stem,to=low.open[0],by=('hole',0),orient=spin(UP,90),color='trans clear'))
    corners=[]
    for x in (-310,310):
        for z in (-150,150):
            p=m.add('3024',pose=move(x,-16,z),color='black')
            for level in range(10):
                p=m.attach('3005',to=p.stud[0],by=('hole',0),color='trans clear')
            corners.append(p)
    # Offset seams on the top rim tie all glass panels and corner posts together.
    for z in (-150,150):
        for x in (-240,-80,80,240):
            p=m.add('3460',pose=move(x,-264,z),color='black')
            m.attach('4162',to=p.stud[0],by=('hole',0),orient=ID,color='black')
    for x in (-310,310):
        for z,pl,tl in [(-80,'3666','6636'),(60,'3460','4162')]:
            p=m.add(pl,pose=move(x,-264,z) @ spin(UP,90),color='black')
            m.attach(tl,to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='black')
    # Weathered stone gateway in the left half. Three parallel arches give depth.
    for z in (-30,-10,10):
        supports=[]
        for x in (-230,-90):
            p=anchor('3005',x,z,'dark bluish gray')
            p=m.attach('3005',to=p.stud[0],by=('hole',0),color='light bluish gray')
            supports.append(p)
        a=m.attach('3308a',to=supports[0].stud[0],by=('hole',0),orient=ID,color='light bluish gray')
        # Small irregular stones break up the masonry along the crest.
        for j,s in enumerate(a.stud):
            if j in (0,2,5,7):
                m.attach('54200',to=s,by=('hole',0),orient=spin(UP,90 if j%2 else 270),color='dark bluish gray' if j%2 else 'light bluish gray')
            else:
                m.attach('98138',to=s,by=('tube',0),color='light bluish gray')
    # Rubble feet flanking the arch opening.
    for x,z in [(-250,30),(-230,30),(-210,30),(-110,30),(-90,30),(-70,30),(-250,-50),(-90,-50)]:
        p=anchor('6141',x,z,'dark bluish gray',('tube',0))
        m.attach('54200',to=p.stud[0],by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    # Tall, delicate freshwater plants: sea grass and leafy stem clusters.
    for i,(x,z,h) in enumerate([(-250,-90,4),(-170,-90,3),(-90,-90,4),(-10,-90,3),(70,-90,4),(150,-90,3),(250,30,3),(250,-30,3)]):
        p=anchor('3062b',x,z,'dark green',('tube',0))
        for j in range(h-1):
            p=m.attach('3062b',to=p.open[0],by=('tube',0),color='green')
        m.attach('30093',to=p.open[0],by=('post',0),orient=spin(UP,(i%3)*15),color='green' if i%2 else 'bright green')
    # Slender clear bars support the swimmers at three distinct levels.
    def fish_mount(x,z,height):
        p=anchor('3062b',x,z,'trans clear',('tube',0))
        # Hollow round plates keep the bar bases positively connected.
        for j in range({4:2,6:1,7:4}[height]):
            p=m.attach('85861',to=p.open[0],by=('tube',0),color='trans clear')
        if height==4:
            rod=m.attach('30374',to=p.open[0],by=('post',0),orient=spin((1,0,0),180),color='trans clear')
            slide=-36
        else:
            rod=m.attach('4095',to=p.open[0],by=('post',1),orient=ID,color='trans clear')
            slide=54
        return m.attach('4070',to=rod.bar[0],by=('clip',0),orient=spin((1,0,0),-90),slide=slide,color='trans clear')
    fish_positions=[(-170,50,6,0),(30,50,4,0),(150,50,7,180)]
    for i,(x,z,h,turn) in enumerate(fish_positions):
        holder=fish_mount(x,z,h)
        f,ref=orange_fish()
        if turn:
            mirrored=f.mirror('x')
            ref=mirrored.connector(ref)
            f=mirrored
        m.attach(f,to=holder.stud[0],by=ref,orient=spin((1,0,0),-90))
    holder=fish_mount(10,-30,6)
    f,ref=angel_fish()
    m.attach(f,to=holder.stud[0],by=ref,orient=spin((1,0,0),-90))
    # Compact corner filter, across the aquarium from the stone arch.
    # A ribbed dark canister, intake pipe, and visible outlet.
    for x in (270,290):
        for z in (-130,-110):reserve(x,z)
    p=m.attach('3022',to=floor_stud(270,-130),by=('hole',0),orient=ID,color='black')
    for j in range(6):
        front=m.attach('11211' if j==5 else '2877',to=p.stud[1],by=('hole',1),orient=spin(UP,180),color='black')
        back=m.attach('3004',to=p.stud[0],by=('hole',0),orient=ID,color='black')
        if j<5:
            p=m.attach('3022',to=back.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    top=m.attach('3022',to=back.stud[0],by=('hole',0),orient=ID,color='black')
    m.attach('15068',to=top.stud[0],by=('hole',2),orient=ID,color='black')
    m.attach('3062b',to=front.open[0],by=('tube',0),orient=spin((1,0,0),-90),color='black')
    pipe=anchor('3062b',270,-70,'black',('tube',0))
    for j in range(3):pipe=m.attach('3062b',to=pipe.open[0],by=('tube',0),color='black')
    tap=m.attach('4599',to=pipe.open[0],by=('tube',0),orient=ID,color='black')
    # Snail adhered to the inside front glass. Its clear mount ends behind the shell.
    p=anchor('3062b',250,110,'trans clear',('tube',0))
    for j in range(2):p=m.attach('3062b',to=p.open[0],by=('tube',0),color='trans clear')
    holder=m.attach('4070',to=p.open[0],by=('hole',1),orient=spin(UP,180),color='trans clear')
    snail=Assembly('Glass snail')
    body=snail.add('3710',color='tan')
    shell=snail.attach('4032a',to=body.stud[2],by=('hole',0),orient=ID,color='reddish brown')
    snail.attach('14769p0e',to=shell.stud[0],by=('hole',0),orient=ID,color='tan')
    neck=snail.add('3023',pose=move(-40,8,0),color='tan')
    clip=snail.attach('2555',to=neck.stud[0],by=('hole',0),orient=ID,color='tan')
    snail.attach('6899',to=clip.clip[0],by=('bar',0),orient=spin((1,0,0),90),slide=2.5,color='black')
    m.attach(snail,to=holder.open[0],by=body.hole[1],orient=spin((1,0,0),-90))
    # Rich gravel field, with a restrained seven-color mix and raised pebbles.
    rng=random.Random(22)
    palette=['dark turquoise','medium azure','lavender','white','dark pink','dark tan','tan']
    for x in range(-290,291,20):
        for z in range(-130,131,20):
            if (x,z) in occupied:continue
            c=rng.choices(palette,[22,18,15,13,8,14,10])[0]
            if rng.random()<.25:
                q=m.attach('6141',to=floor_stud(x,z),by=('tube',0),color=c)
                m.attach('98138',to=q.stud[0],by=('tube',0),color=c)
            else:m.attach('98138',to=floor_stud(x,z),by=('tube',0),color=c)
    scene=Assembly('Lagoon Aquarium display')
    scene.add(m,pose=spin(UP,180))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=24,width=1600,height=1000)
