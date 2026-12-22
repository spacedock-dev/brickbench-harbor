"""Walk the Plank: a stud-connected theatrical pirate diorama."""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts
import random

PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(4,4):'3031',(8,4):'3035',(8,8):'41539'}
BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
TILES={(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(6,1):'6636',(8,1):'4162',(2,2):'3068b'}

def rect(a,kind,nx,nz,x,z,y,c):
    table={'p':PLATES,'b':BRICKS,'t':TILES}[kind]
    rot=ID
    if (nx,nz) in table: stem=table[nx,nz]
    else: stem=table[nz,nx]; rot=spin(UP,90)
    return a.add(stem,pose=move((x+(nx-1)/2)*20,y,(z+(nz-1)/2)*20)@rot,color=c)

def strip(a,kind,x,z,n,y,c,along='x'):
    sizes=sorted({v[0] for v in {'p':PLATES,'b':BRICKS,'t':TILES}[kind] if v[1]==1},reverse=True)
    while n:
        k=next(k for k in sizes if k<=n)
        rect(a,kind,k if along=='x' else 1,1 if along=='x' else k,x,z,y,c)
        if along=='x': x+=k
        else:z+=k
        n-=k

def minifig(role):
    a=Assembly(role)
    captain=role=='Captain Hook'; boy=role=='Green-clad boy'
    legcolor='black' if captain else 'green' if boy else 'blue'
    hips=a.add('3815b',color=legcolor)
    legs=[a.attach(s,to=hips.hinge[i],by=('hinge',0),yaw=25 if captain and i==1 else 0,color=legcolor) for i,s in enumerate(['3816c','3817c'])]
    torso=a.attach('973p36' if captain else '973p48' if boy else '973p32',to=hips.fixed[1],by=('fixed',0),color='red' if captain else 'green' if boy else 'white')
    if captain:a.attach('2526',to=torso.fixed[2],by=('fixed',0),color='pearl gold')
    hands=[]
    swings=(220,230) if captain else (245,210) if boy else (235,225)
    for i,s in enumerate(['3818','3819']):
        arm=a.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=swings[i],color='red' if captain else 'green' if boy else 'white')
        hands.append(a.attach('2531' if captain and i==0 else '3820',to=arm.hinge[1],by=('hinge',0),color='light bluish gray' if captain and i==0 else 'yellow'))
    head=a.attach('3626bp03' if captain else '3626bp05' if boy else '3626bpa1',to=torso.pin[0],by=('socket',0),color='yellow',slide=3 if captain else 0)
    hat=a.attach('2544c01' if captain else '4506c01' if boy else '2543',to=head.open[0],color='black' if captain else 'green' if boy else 'red')
    if boy:a.attach('3847',to=hands[0].clip[0],by=('bar',1),color='light bluish gray')
    return a,legs[0].hole[2]

def sail():
    a=Assembly('Crimson and ivory brick-built sail')
    rows=[9,11,13,13,13,13,13,13,13,11,9,7]
    anchor=None
    for z,w in enumerate(rows):
        start=-(w//2)
        # The continuous horizontal backing is stitched together by vertical front tiles.
        x=start; remaining=w
        while remaining:
            k=next(k for k in [8,6,4,3,2,1] if k<=remaining)
            p=rect(a,'p',k,1,x,z,0,'tan')
            if z==0 and x<=0<x+k:anchor=p.hole.near((0,8,0))
            x+=k;remaining-=k
    occupied=set()
    skull=['01110','10101','11111','01110','01010']
    for z,w in enumerate(rows):
        for x in range(-(w//2),w//2+1):
            if (x,z) in occupied:continue
            c='red' if abs(x) in (3,4) else 'white'
            if -3<=x<=3 and 3<=z<=9:
                c='black'
                if -2<=x<=2 and 4<=z<=8:c='white' if skull[8-z][x+2]=='1' else 'black'
                if (x,z) in {(-3,3),(3,3),(-2,3),(2,3)}:c='white'
            # 1x2 tiles across row seams tie the horizontal backing into one structure.
            if z+1<len(rows) and abs(x)<=rows[z+1]//2 and not (-3<=x<=3 and 2<=z<=9):
                rect(a,'t',1,2,x,z,-8,c);occupied.add((x,z+1))
            else:rect(a,'t',1,1,x,z,-8,c)
    # Reinforcing plates behind the skull, whose single-stud tiles do not span rows.
    for x in (-2,2):rect(a,'p',1,6,x,3,8,'tan')
    rect(a,'p',2,6,5,3,8,'tan')
    rect(a,'p',2,4,3,7,8,'tan')
    return a,anchor

def build():
    m=Assembly('Walk the Plank — Captain Hook’s Last Stand')
    # Two offset layers lock the 48 x 32 ocean display base together.
    for x in range(-24,24,8):
        for z in range(-16,16,8):rect(m,'p',8,8,x,z,8,'black')
    xx=[(-24,4),(-20,8),(-12,8),(-4,8),(4,8),(12,8),(20,4)]
    zz=[(-16,4),(-12,8),(-4,8),(4,8),(12,4)]
    water=[]
    for x,nx in xx:
        for z,nz in zz:water.append(rect(m,'p',nx,nz,x,z,0,'dark azure'))
    def waterstud(x,z):
        point=(x*20,0,z*20)
        return min((p.stud.near(point) for p in water),key=lambda c:sum((v-w)**2 for v,w in zip(c.at,point)))
    # Sculpted hull: a narrower keel, a broad waist and a tapered bow.
    def extent(x):
        return (0,7) if -14<=x<=11 else (1,6) if x in (-15,12,13) else (2,5) if x in (14,15) else (3,4)
    for x in range(-15,17):
        lo,hi=extent(x)
        for z in range(lo,hi+1,2):rect(m,'p',1,min(2,hi-z+1),x,z,-8,'dark brown')
    # Structural ribs and keel remain beneath the deck.
    for y in (-32,-56,-80):
        for x in range(-14,12,4):
            for z in (2,4):rect(m,'b',4,2,x,z,y,'reddish brown')
        for x in (14,16):
            lo,hi=extent(x)
            rect(m,'b',1,hi-lo+1,x,lo,y,'reddish brown')
        for z in (1,6):rect(m,'b',1,1,12,z,y,'reddish brown')
        for x in (-15,):rect(m,'b',1,2,x,3,y,'reddish brown')
    # The wooden side planking expands outward above the waterline.
    for y in (-32,-56,-80):
        for z in (0,7):
            if y!=-56:strip(m,'b',-14,z,26,y,'dark brown' if y==-32 else 'reddish brown')
            else:
                for x in range(-14,12):
                    if x in (-4,2,10):
                        gun=m.add('87087',pose=move(x*20,y,z*20)@(ID if z==0 else spin(UP,180)),color='reddish brown')
                        collar=m.attach('4740',to=gun.open[0],by=('tube',0),color='pearl gold')
                        barrel=m.attach('3062b',to=collar.open[0],by=('tube',0),color='black')
                        m.attach('6141',to=barrel.open[0],by=('tube',0),color='black')
                    else:rect(m,'b',1,1,x,z,y,'reddish brown')
        for x in (-15,12,13,14,15,16):
            lo,hi=extent(x)
            for z in (lo,hi):
                # Bow center ribs already fill the narrow tip.
                if x not in (12,14,16):rect(m,'b',1,1,x,z,y,'reddish brown')
    # Deck plates occupy the complete tapered footprint.
    for x in range(-15,17):
        lo,hi=extent(x);strip(m,'p',x,lo,hi-lo+1,-88,'dark tan','z')
    # Deck boards leave exposed studs beneath the functional structures.
    for z in range(1,7):
        for x in range(-13,12):
            if x<=-8 or (-7<=x<=-4 and 2<=z<=5) or (x in (0,1) and z in (4,5)) or (x in (7,8) and z==1) or (x==-3 and z==5):continue
            rect(m,'t',1,1,x,z,-96,'tan' if z%2 else 'dark tan')
    # Gunwale with a gap for the plank at x=7..8.
    for z in (0,7):
        for x in range(-14,12):
            if z==0 and x in (7,8):continue
            rect(m,'p',1,1,x,z,-96,'pearl gold')
            if x>=-7:
                rect(m,'b',1,1,x,z,-120,'black')
                rect(m,'t',1,1,x,z,-128,'reddish brown')
    # Bow perimeter caps.
    for x in range(12,17):
        lo,hi=extent(x)
        for z in {lo,hi}:
            if x>=14 and z in (3,4):continue
            rect(m,'p',1,1,x,z,-96,'pearl gold')
    # Raised stern castle, red walls, gold-framed windows, and dark roof deck.
    for y in (-112,-136,-160):
        for z in (1,6):
            for x in range(-13,-7):
                if y==-136 and x in (-12,-10):continue
                rect(m,'b',1,1,x,z,y,'red')
        for x in (-13,-8):strip(m,'b',x,2,4,y,'dark brown','z')
    for z in (1,6):
        for x in (-12,-10):
            # Side-mounted portholes sit on their own SNOT bricks.
            holder=m.add('87087',pose=move(x*20,-136,z*20)@ (ID if z==1 else spin(UP,180)),color='red')
            rim=m.attach('4032',to=holder.open[0],by=('tube',0),color='pearl gold')
            m.attach('14769',to=rim.stud[0],by=('hole',0),orient=rim.pose,color='trans light blue')
    for z in range(1,7):strip(m,'p',-13,z,6,-168,'dark brown')
    for z in range(1,7):
        for x in range(-13,-7):
            if x in (-11,-10) and z==4:continue
            rect(m,'t',1,1,x,z,-176,'reddish brown')
    rect(m,'b',2,1,-11,4,-192,'reddish brown')
    rect(m,'b',2,1,-11,4,-216,'reddish brown')
    wheelbase=m.add('3700',pose=move(-210,-240,80),color='black')
    m.attach('52395',to=wheelbase.socket[0],by=('pin',0),orient=spin((1,0,0),90),color='reddish brown')
    rect(m,'t',2,1,-11,4,-248,'pearl gold')
    # Stairs up to the quarterdeck.
    for i,x in enumerate(range(-7,-3)):
        for level in range(i+1):rect(m,'p',1,4,x,2,-96-8*level,'dark tan')
    # Ship mast and the two-color sail, behind the figures.
    for y in range(-112,-425,-24):
        if y==-184:
            # Reserve the front-left stud for the sail's side stud mount.
            for x,z in ((1,4),(0,5),(1,5)):rect(m,'b',1,1,x,z,y,'reddish brown')
        else:rect(m,'b',2,2,0,4,y,'reddish brown')
    side=m.add('87087',pose=move(0,-184,80),color='reddish brown')
    canvas,canvas_hole=sail()
    m.attach(canvas,to=side.open[0],by=canvas_hole,orient=spin((1,0,0),90))
    # Crow's nest and masthead cap.
    rect(m,'p',4,4,-1,3,-432,'black')
    rect(m,'p',2,2,0,4,-440,'pearl gold')
    # A genuine rigging net rises beside the mast, behind the sail.
    rect(m,'b',1,1,-3,5,-112,'black')
    for y in (-120,-128):rect(m,'p',1,1,-3,5,y,'black')
    shroud_clip=m.add('61252',pose=move(-60,-136,100)@spin(UP,90),color='black')
    m.attach('6057',to=shroud_clip.clip[0],by=('bar',5),orient=spin(UP,90)@spin((1,0,0),-90),color='black')
    # Masthead Jolly Roger.
    flagseat=rect(m,'p',2,1,0,4,-448,'black')
    flagfoot=m.attach('3062b',to=flagseat.stud[0],by=('tube',0),color='black')
    flagpole=m.attach('30374',to=flagfoot.open[0],by=('post',1),color='black')
    m.attach('2335p30',to=flagpole.bar[0],by=('clip',0),orient=spin(UP,270),slide=8,color='black')
    # A slender cylindrical bowsprit projects beyond the tapered bow.
    spar=m.add('87087',pose=move(320,-112,60)@spin(UP,90),color='reddish brown')
    for _ in range(4):spar=m.attach('3062b',to=spar.open[0],by=('tube',0),color='reddish brown')
    m.attach('4589',to=spar.open[0],by=('tube',0),color='pearl gold')
    # Thick cantilevered plank: two cross-bonded courses rooted on the deck.
    for x in (7,8):strip(m,'p',x,-10,12,-96,'dark brown','z')
    for z in range(-10,2):rect(m,'p',2,1,7,z,-104,'reddish brown')
    for x in (7,8):
        strip(m,'t',x,-9,9,-112,'dark tan','z')
    for z in (-10,0):
        for x in (7,8):rect(m,'p',1,1,x,z,-112,'reddish brown')
    capt,foot=minifig('Captain Hook')
    # Poses on the two exposed-stud end pads use exact foot connections.
    pads=[]
    for x,z in ((7,-10),(7,0)):
        pad=rect(m,'p',1,1,x,z,-120,'reddish brown');pads.append(pad)
    m.attach(capt,to=pads[0].stud[0],by=foot,orient=spin(UP,10))
    boy,bfoot=minifig('Green-clad boy')
    m.attach(boy,to=pads[1].stud[0],by=bfoot,orient=spin(UP,0))
    # Crocodile, open jaw aimed directly below the plank's end.
    croc=Assembly('Waiting crocodile')
    body=croc.add('6026',color='green')
    croc.attach('6027',to=body.hinge[1],by=('hinge',0),yaw=32,color='green')
    croc.attach('6028',to=body.hinge[0],by=('hinge',0),yaw=10,color='green')
    crocpad=m.attach('3020',to=waterstud(5,-11),by=('hole',0),orient=ID,color='dark azure')
    m.attach(croc,to=crocpad.stud[0],by=body.hole[0],orient=spin(UP,90))
    # Classic rowboat, sailor standing inside, with two clipped oars.
    boatpad=m.attach('3022',to=waterstud(-12,-9),by=('hole',0),color='dark azure')
    boat=m.attach('2551',to=boatpad.stud[0],by=('hole',12),orient=spin(UP,90),color='reddish brown')
    seat=m.attach('3022',to=boat.stud[11],by=('hole',0),orient=spin(UP,90),color='dark tan')
    sailor,sfoot=minifig('Striped sailor')
    m.attach(sailor,to=seat.stud[0],by=sfoot,orient=spin(UP,35))
    for i in (1,2):m.attach('2542',to=boat.clip[i],by=('bar',0),orient=spin((1,0,0),180),slide=40,color='tan')
    # Varied blue tiles create a sparkling ocean surface.
    rng=random.Random(21)
    for z in range(-15,16):
        x=-23
        while x<23:
            k=2 if x<22 else 1
            ship=(-16<=x<=17 and -1<=z<=8)
            rowboat=(-21<=x<=-3 and -13<=z<=-5)
            crocodile=(-5<=x<=13 and -14<=z<=-9)
            if not(ship or rowboat or crocodile):
                if rng.random()<.52:
                    rect(m,'t',k,1,x,z,-8,rng.choices(['dark azure','medium azure','blue','trans light blue'],[7,3,2,1])[0])
            x+=k
    return m

if __name__=='__main__':
    model=build()
    print('Piece count:',len(parts(model)))
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=25,el=25,width=1800,height=1200)
