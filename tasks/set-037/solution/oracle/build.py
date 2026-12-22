"""Chicken Jockey Championship: a brick-built arena display."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

# Coordinates below are stud centres; h is height in plates, increasing upward.
BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(2,2):'3003',(4,2):'3001'}
PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(4,4):'3031',(6,4):'3032',(8,4):'3035',(8,6):'3036',(16,8):'92438',(16,16):'91405'}
TILES={(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',(2,2):'3068b',(4,2):'87079'}

def rect(a,x,z,w,d,b,h,c,kind='brick'):
    table=BRICKS if kind=='brick' else PLATES if kind=='plate' else TILES
    if (w,d) in table:
        stem=table[w,d]; rot=ID
    elif (d,w) in table:
        stem=table[d,w]; rot=spin(UP,90)
    else:
        return fill(a,x,z,w,d,b,h,c,kind)
    return a.add(stem,pose=move((x+(w-1)/2)*20,-(b+h)*8,(z+(d-1)/2)*20)@rot,color=c)

def fill(a,x,z,w,d,b,h,c,kind='brick'):
    # Bonded courses are alternated by their caller where a larger span is needed.
    for zz in range(z,z+d):
        xx=x
        while xx<x+w:
            n=next(n for n in (8,6,4,3,2,1) if n<=x+w-xx and (n,1) in (BRICKS if kind=='brick' else PLATES if kind=='plate' else TILES))
            rect(a,xx,zz,n,1,b,h,c,kind); xx+=n

def side_tile(a,brick,c,stem='3070b'):
    return a.attach(stem,to=brick.open[0],by=('tube' if stem=='98138' else 'hole',0),color=c)

def chicken_jockey():
    a=Assembly('White chicken and baby zombie')
    # Two broad, angular golden feet and narrow shins.
    for x in (-2,1):
        rect(a,x,-3,2,4,0,1,'yellow','plate')
        rect(a,x,0,1,1,1,3,'yellow')
    # White body with layered wings, stepped breast and raised tail.
    rect(a,-2,-1,4,4,4,1,'white','plate')
    for b in (5,8):
        rect(a,-2,-1,4,2,b,3,'white'); rect(a,-2,1,4,2,b,3,'white')
    fill(a,-3,0,6,3,11,1,'white','plate')
    for x in (-3,2):
        rect(a,x,0,1,3,8,3,'white')
        # The bonded body cap covers this wing.
        # The wing's studs support the rider's hanging legs.
    rect(a,-1,3,2,1,8,3,'white')
    rect(a,-1,3,2,1,11,1,'white','plate')
    # Neck reaches forward from the body. A broad studded crown stays square.
    rect(a,-1,-2,2,1,8,3,'white')
    rect(a,-2,-4,4,4,11,1,'white','plate')
    for b in (12,15):
        rect(a,-2,-4,4,2,b,3,'white'); rect(a,-2,-2,4,2,b,3,'white')
    rect(a,-2,-4,4,4,18,1,'white','plate')
    # Side eyes connect to the left/right cheeks; holders replace the cheek cells.
    # Eye holders sit on the crown, with a white rim framing a black pupil.
    for x,angle in ((-2,-90),(1,90)):
        eye=a.add('87087',pose=move(x*20,-22*8,-3*20)@spin(UP,angle),color='white')
        side_tile(a,eye,'black','98138')
    # Fill crown around eye supports, leaving a smooth square top.
    for xx in range(-2,2):
        for zz in range(-4,0):
            if (xx,zz) not in [(-2,-3),(1,-3),(-1,-4),(0,-4)]: rect(a,xx,zz,1,1,19,3,'white')
    for b in (19,21): rect(a,-1,-4,2,1,b,1,'white','plate')
    rect(a,-2,-4,4,4,22,1,'white','plate')
    # The beak protrudes two studs and the scarlet wattle hangs underneath.
    rect(a,-1,-5,2,1,13,3,'red')
    rect(a,-1,-6,2,2,16,1,'yellow','plate')
    rect(a,-1,-6,2,2,17,3,'yellow')
    rect(a,-1,-6,2,3,20,1,'yellow','plate')
    r=Assembly('Tiny green zombie rider')
    # Rider: purple trousers astride the back, turquoise chest, reaching arms.
    for x in (-3,2):
        # Purple legs hang outside the white body.
        rect(r,x,1,1,2,12,3,'dark purple')
    rect(r,-3,1,6,2,15,1,'dark purple','plate')
    rect(r,-1,0,2,3,12,3,'dark purple')
    rect(r,-1,0,3,2,16,3,'dark turquoise')
    rect(r,-1,0,3,2,19,3,'dark turquoise')
    rect(r,-2,0,6,2,22,1,'dark turquoise','plate')
    for x in (-2,2):
        rect(r,x,0,1,2,19,3,'dark turquoise')
        rect(r,x,-1,1,2,18,1,'green','plate')
        rect(r,x,-1,1,1,19,3,'green')
    # Baby zombie's cubical head with black eyes and dark green mouth.
    for zz in (0,1,2):
        for xx in (-1,0,1):
            if xx==0 and zz==0:
                mouth=r.add('87087',pose=move(0,-26*8,0),color='green')
                side_tile(r,mouth,'dark green')
            else: rect(r,xx,zz,1,1,23,3,'green')
    for xx in (-1,0,1):
        for zz in (0,1,2):
            if zz==0:
                p=rect(r,xx,zz,1,1,26,3,'green') if xx==0 else r.add('87087',pose=move(xx*20,-29*8,zz*20),color='green')
                if xx!=0: side_tile(r,p,'black')
            else: rect(r,xx,zz,1,1,26,3,'green')
    rect(r,-1,0,3,2,29,1,'green','plate')
    rect(r,-1,2,3,1,29,1,'green','plate')
    for xx in (-1,0,1): rect(r,xx,0,1,3,30,1,'green','plate')
    a.add(r,pose=move(0,0,20))
    return a

def opponent():
    a=Assembly('Towering long haired challenger')
    for x in (-3,1):
        rect(a,x,-3,3,5,0,1,'black','plate')
        fill(a,x,-3,3,5,1,3,'black')
        rect(a,x,-3,3,1,4,1,'dark bluish gray','tile')
        for b in (4,7,10,13,16):
            rect(a,x,-1,3,3,b,3,'dark blue')
    fill(a,-3,-1,7,3,19,3,'dark blue')
    # Jacket is open at the front, exposing a narrow white shirt.
    for b in (22,25,28,31,34,37):
        for zz in (-2,-1,0,1):
            rect(a,-3,zz,3,1,b,3,'bright pink')
            if zz==-2 and b in (28,34):
                button=a.add('87087',pose=move(0,-(b+3)*8,zz*20),color='white')
                side_tile(a,button,'black','98138')
            else: rect(a,0,zz,1,1,b,3,'white' if zz==-2 else 'bright pink')
            rect(a,1,zz,3,1,b,3,'bright pink')
    rect(a,-4,-2,8,4,40,1,'bright pink','plate')
    for xx in (-5,4,5): rect(a,xx,-2,1,4,40,1,'bright pink','plate')
    for xx in range(-5,6):
        for zz in range(-2,2):
            if (xx in (-3,4)) or (xx in (-1,0,1) and zz in (-1,0)): continue
            rect(a,xx,zz,1,1,41,1,'bright pink','tile')
    # Broad jacket sleeves, elbows forward, and tan fists.
    for x in (-5,4):
        for b in (28,31,34,37): rect(a,x,-1,2,2,b,3,'bright pink')
        rect(a,x,-3,2,4,27,1,'bright pink','plate')
        rect(a,x,-3,2,2,28,3,'light nougat')
        rect(a,x,-3,2,2,31,1,'light nougat','tile')
    rect(a,-1,-1,3,2,41,1,'light nougat','plate')
    rect(a,-1,-1,3,2,42,1,'light nougat','plate')
    # Face: skin cube, brown beard and black eyes on side-stud bricks.
    for b in (43,46,49):
        for zz in (-2,-1,0,1):
            for xx in range(-2,4):
                if zz==-2 and ((b==49 and xx in (-1,2)) or (b==43 and xx in (0,1))):
                    p=a.add('87087',pose=move(xx*20,-(b+3)*8,zz*20),color='light nougat')
                    side_tile(a,p,'black' if b==49 else 'reddish brown')
                else: rect(a,xx,zz,1,1,b,3,'light nougat')
    # Long hair falls to the shoulders at both sides and behind the neck.
    for b in (43,46,49):
        for x in (-3,4):
            for zz in range(-2,3): rect(a,x,zz,1,1,b,3,'dark brown' if zz==0 else 'reddish brown')
        for xx in range(-2,4): rect(a,xx,2,1,1,b,3,'dark brown' if xx in (-1,2) else 'reddish brown')
    for x in (-3,4):
        for b in (41,42): fill(a,x,-2,1,5,b,1,'reddish brown','plate')
    for b in (37,40): fill(a,-2,2,6,1,b,3,'reddish brown')
    rect(a,-3,-2,8,4,52,1,'reddish brown','plate')
    rect(a,-3,2,8,1,52,1,'reddish brown','plate')
    for xx in (-3,-1,1,3):
        rect(a,xx,-2,2,2,53,1,'reddish brown','plate')
        rect(a,xx,0,2,3,53,1,'reddish brown','plate')
    fill(a,-3,-2,8,5,54,3,'reddish brown')
    # Side locks and layered crown show intentional hair texture.
    for x in (-3,4): fill(a,x,-2,1,5,57,1,'dark brown','tile')
    fill(a,-2,-2,6,5,57,1,'reddish brown','tile')
    return a

def spectator(index):
    a=Assembly('Cheering spectator %02d'%index)
    shirts=['orange','medium blue','lime','red','lavender','yellow','dark turquoise','white']
    torsos=['973p03','973p13','973p28','973p12']
    hips=a.add('3815b',color='dark bluish gray')
    foot=a.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='dark bluish gray')
    a.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='dark bluish gray')
    torso=a.attach(torsos[index%4],to=hips.fixed[1],by=('fixed',0),color=shirts[index%8])
    for stem,i,swing in [('3818',0,150 if index%2 else 270),('3819',1,90 if index%2 else 210)]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=swing,color=shirts[index%8])
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=a.attach(['3626bp01','3626bp02','3626bp03','3626bpa3'][index%4],to=torso.pin[0],by=('socket',0),color='yellow')
    # Headwear gives the audience varied, recognisable silhouettes.
    if index%3==0: a.attach('40251',to=head.open[0],color='reddish brown')
    elif index%3==1: a.attach('3901',to=head.open[0],color='blue' if index%2 else 'red')
    else: a.attach('3901',to=head.open[0],color='black')
    return a,foot.hole[2]

def build():
    a=Assembly('CHICKEN JOCKEY - Championship Arena')
    # Continuous 32 x 40 display plinth, with cross-bonded upper plates.
    for x in (0,16):
        for z in (0,16): rect(a,x,z,16,16,-1,1,'black','plate')
        rect(a,x,32,16,8,-1,1,'black','plate')
    for z in range(0,40,4):
        for x in range(0,32,8): rect(a,x,z,8,4,0,1,'dark bluish gray','plate')
    # Stitch both large foundation seams, using a staggered layer.
    for z in range(0,40,2):
        for x in range(0,32,4): rect(a,x,z,4,2,1,1,'dark bluish gray','plate')
    for x,z,w,d in ((14,28,4,2),(0,30,2,4),(30,30,2,4)):
        rect(a,x,z,w,d,2,1,'dark bluish gray','plate')
        fill(a,x,z,w,d,3,1,'dark bluish gray','tile')
    # Raised square ring with a deep midnight blue apron.
    for z in range(3,27,2):
        for x in range(3,27,4): rect(a,x,z,4,2,2,3,'dark blue')
    for z in range(3,27,4):
        for x in range(3,27,4): rect(a,x,z,4,4,5,1,'light bluish gray','plate')
    for z in range(3,27,2):
        for x in range(3,27,2):
            # A studded floor allows both sculptures and corner posts to lock down.
            feet={(xx,zz) for xx in range(10,14) for zz in range(13,17)}
            feet|={(xx,zz) for xx in range(18,23) for zz in list(range(13,16))+list(range(17,20))}
            corners={(xx,zz) for px in (4,25) for pz in (4,25) for xx in (px,px+1) for zz in (pz,pz+1)}
            kind='plate' if any((xx,zz) in feet|corners for xx in (x,x+1) for zz in (z,z+1)) else 'tile'
            c='dark blue' if x in (3,25) or z in (3,25) else 'light bluish gray'
            if z==7 and x in (13,17): c='yellow'
            if z==7 and x==15: c='dark blue'
            rect(a,x,z,2,2,6,1,c,kind)
    # Four turnbuckled corners; end studs on adjacent ropes use separate studs.
    posts={}
    for x in (4,25):
        for z in (4,25):
            unit=Assembly(('Red' if x==4 else 'Blue')+' corner post')
            c='red' if x==4 else 'blue'
            rect(unit,0,0,2,2,0,3,c)
            supports=[rect(unit,0,0,2,2,3,1,c,'plate')]
            for b in (5,12):
                rect(unit,0,0,2,2,b,3,c)
                supports.append(rect(unit,0,0,2,2,b+3,3,c))
            rect(unit,0,0,2,2,19,1,c,'tile')
            p=a.add(unit,pose=move(x*20,-7*8,z*20))
            posts[x,z]=(p,supports)
    # Each string starts on a corner stud and lands exactly on the opposite post.
    for tier,b in enumerate((11,18,25)):
        for z in (4,26):
            p,supports=posts[4,4 if z==4 else 25]
            target=p.connector(supports[tier].stud[2 if z==4 else 3])
            a.attach('75924',to=target,by=('tube',0),orient=ID,color='white')
        for x in (4,26):
            p,supports=posts[4 if x==4 else 25,4]
            target=p.connector(supports[tier].stud[1 if x==4 else 3])
            a.attach('75924',to=target,by=('tube',0),orient=spin(UP,90),color='white')
        for x in (4,25):
            for z in (4,25):
                # Determine the two top studs not occupied by ropes.
                occupied={(5 if x==4 else 25,4 if z==4 else 26),(4 if x==4 else 26,5 if z==4 else 25)}
                for xx in (x,x+1):
                    for zz in (z,z+1):
                        if (xx,zz) not in occupied:rect(a,xx,zz,1,1,b,1,'red' if x==4 else 'blue','plate')
    # The protagonists face each other across the canvas.
    a.add(chicken_jockey(),pose=move(10*20,-7*8,15*20)@spin(UP,90))
    a.add(opponent(),pose=move(21*20,-7*8,16*20)@spin(UP,-90))
    # Three broad entrance steps at the front.
    for i in range(3):
        rect(a,13,0+i,4,1,2,1,'dark blue','plate')
        for b in range(3,3+i):rect(a,13,i,4,1,b,1,'dark blue','plate')
        rect(a,13,i,4,1,3+i,1,'light bluish gray','tile')
    # Rear bleachers: warm seats above slate risers, with fourteen colourful fans.
    for row,z in enumerate((30,35)):
        h=2+row*3
        if row:
            for x in range(2,30,4):rect(a,x,z,4,2,2,3,'dark bluish gray')
        for x in range(2,30,4):rect(a,x,z,4,2,h,1,'dark blue','plate')
        for x in range(3,29,4):
            seat=rect(a,x,z,2,2,h+1,1,'tan','plate')
            f,foot=spectator(row*7+(x-3)//4)
            a.attach(f,to=seat.stud[0],by=foot,orient=ID)
    # A low rear rail and broad circulation aisle finish the stadium silhouette.
    for x in range(0,32,4):
        rect(a,x,39,4,1,2,3,'black');rect(a,x,39,4,1,5,1,'dark blue','tile')
    return a

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=-35,el=24,width=1600,height=1200)
    view(model,out/'reverse.png',az=35,el=24,width=1600,height=1200)
