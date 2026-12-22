"""Wreckhaven: a pirate settlement built from five salvaged ships."""
from brickagent import Assembly, ID, UP, move, spin, check, view
import random

# Coordinates below address stud centers; h measures height in plates.
RECT = {
 'brick': {(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',
           (2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'},
 'plate': {(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',
           (2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(12,2):'2445',(10,2):'3832',(10,1):'4477',
           (4,4):'3031',(6,4):'3032',(8,4):'3035',(8,6):'3036'},
 'tile': {(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(2,2):'3068b',(4,2):'87079'}
}

def rect(a, kind, x,z,w,d,h,c):
    if (w,d) in RECT[kind]: s=RECT[kind][w,d]; r=ID
    else: s=RECT[kind][d,w]; r=spin(UP,90)
    return a.add(s, pose=move(20*(x+(w-1)/2),-8*(h+(3 if kind=='brick' else 1)),20*(z+(d-1)/2)) @ r,color=c)

def fill(a,kind,x,z,w,d,h,c):
    free={(i,j) for i in range(x,x+w) for j in range(z,z+d)}
    choices=sorted(set(RECT[kind])|{(b,a) for a,b in RECT[kind]},key=lambda p:p[0]*p[1],reverse=True)
    while free:
        i,j=min(free,key=lambda p:(p[1],p[0]))
        for u,v in choices:
            cells={(i+dx,j+dz) for dx in range(u) for dz in range(v)}
            if cells<=free:
                rect(a,kind,i,j,u,v,h,c); free-=cells; break

def slope(a,x,z,h,c,reverse=False):
    # A 2x2 45-degree slope, rising toward the back of the cove.
    return a.add('3039',color=c,pose=move(20*(x+.5),-8*(h+3),20*(z if reverse else z+1)) @ (spin(UP,180) if reverse else ID))

def fence(a,x,z,w,h,c='reddish brown',side=False):
    for i in range(0,w,4):
        a.add('30055',color=c,pose=move(20*(x if side else x+i+1.5),-8*(h+6),20*(z+i+1.5 if side else z)) @ (spin(UP,90) if side else ID))

def roundcol(a,x,z,h,n,c='dark brown'):
    for j in range(n):
        a.add('3062b',color=c,pose=move(x*20,-8*(h+3*j+3),z*20))

def pirate(label,torso='973p31',hat='2543',hatcolor='dark red',pants='dark blue',tool=None):
    a=Assembly(label)
    hips=a.add('3815b',color=pants)
    left=a.attach('3816c',to=hips.hinge[0],by=('hinge',0),color=pants)
    a.attach('3817c',to=hips.hinge[1],by=('hinge',0),color=pants)
    body=a.attach(torso,to=hips.fixed[1],by=('fixed',0),color='white' if torso=='973p31' else 'dark red')
    hands=[]
    for arm,k,angle in [('3818',0,180 if label=='Helmsman' else 225),('3819',1,225 if tool is None else 245)]:
        limb=a.attach(arm,to=body.hinge[k],by=('hinge',0),yaw=angle,color='white' if torso=='973p31' else 'dark red')
        hands.append(a.attach('3820',to=limb.hinge[1],by=('hinge',0),color='yellow'))
    head=a.attach('3626cp30' if torso=='973p36' else '3626bpa3',to=body.pin[0],by=('socket',0),color='yellow')
    a.attach(hat,to=head.open[0],color=hatcolor)
    if tool: a.attach(tool,to=hands[1].clip[0],by=('bar',0),color='light bluish gray')
    return a,left.hole[2]

def putfig(a,x,z,h,label,**kw):
    fig,foot=pirate(label,**kw)
    # Both feet engage the platform studs. Local foot x is -10, z=-1.25.
    a.add(fig,pose=move(20*(x+.5),-8*h-40,20*z+1.25))

def stern_house(label,wall,roof):
    a=Assembly(label)
    # The recovered hull flares out from the keel into the broad ornate stern.
    for j,(off,w) in enumerate([(2,8),(1,10),(0,12)]):
        if j<2:
            fill(a,'brick',off,0,w,8,j*3,'dark brown' if j!=1 else 'reddish brown')
        else:
            fill(a,'brick',0,1,12,7,6,'dark brown')
            for x in range(12):
                p=a.add('87087' if x in [2,5,8,11] else '3005',color='dark brown',pose=move(x*20,-8*9,0))
                if x in [2,5,8,11]: a.attach('6141',to=p.open[0],by=('tube',0),color='black')
    fill(a,'plate',0,-4,12,12,9,'reddish brown')
    # Balcony cantilevers off the former quarterdeck.
    for fx in [0,4,8]:
        if (label=='Compass-makers stern' and fx==4) or (label=="Admiral's wreck" and fx==0): continue
        fence(a,fx,-4,4,10)
    # Front carved window frames and colored cabin siding.
    for x in [0,5,6,11]:
        for j in range(3):
            rect(a,'brick',x,0,1,1,10+3*j,wall if x in [5,6] else 'pearl gold')
    for x in [1,3,7,9]:
        frame=a.add('30044',color='pearl gold',pose=move(20*(x+.5),-8*18,0))
        a.attach('30046',to=frame.hinge[0],by=('hinge',0),orient=ID,color='black')
    for x in [1,7]: rect(a,'plate',x,0,4,1,18,'pearl gold')
    for j in range(3):
        fill(a,'brick',0,1,1,7,10+3*j,wall)
        fill(a,'brick',11,1,1,7,10+3*j,wall)
        fill(a,'brick',1,7,10,1,10+3*j,wall)
    fill(a,'plate',0,0,12,8,19,'pearl gold')
    # An upside-down boat-shaped roof: flared gunwales, broad sloped hull,
    # raised keel, and ribs in contrasting timber.
    for x in range(0,12,2):
        slope(a,x,0,20,roof)
        slope(a,x,6,20,roof,True)
    fill(a,'brick',0,2,12,4,20,roof)
    fill(a,'plate',0,1,12,6,23,'dark brown')
    for x in range(0,12,2):
        slope(a,x,1,24,roof)
        slope(a,x,5,24,roof,True)
    fill(a,'brick',0,3,12,2,24,roof)
    fill(a,'plate',0,2,12,4,27,'dark brown')
    # Broken ribs stand out across the hull roof; flat center accepts stacking.
    for x in [0,3,8,11]:
        if label=='The old gold stern' and x in [3,8]: continue
        rect(a,'tile',x,2,1,4,28,'reddish brown')
    if label=='The old gold stern':
        rect(a,'plate',5,3,2,1,28,'dark brown')
        for h in [29,30,31]:
            a.add('2625',color='dark brown' if h!=29 else 'reddish brown',pose=move(5.5*20,-8*(h+1),3*20))
    for x in [0,11]:
        a.add('4589',color='pearl gold',pose=move(x*20,-8*32,2*20))
    return a

def dock(a,x,z,w,d,h=8):
    # Broad structural bearers below individually tiled planks.
    for px in [x,x+w-1]:
        for pz in range(z,z+d,5): roundcol(a,px,pz,2,2)
    fill(a,'plate',x,z,w,d,h,'reddish brown')
    # A one-stud plank rhythm, with end studs left for cargo and figures.
    for pz in range(z,z+d):
        for px in range(x+1,x+w-1):
            cargo=any(cx<=px<cx+2 and cz<=pz<cz+2 for cx,cz in [(11,12),(11,17),(42,19),(42,24)])
            if not cargo and (px,pz)!=(11,20): rect(a,'tile',px,pz,1,1,h+1,'tan' if pz%4==0 else 'reddish brown')
    for px in [x,x+w-1]:
        for pz in range(z,z+d,5):
            roundcol(a,px,pz,h+1,1)
            a.add('6141',color='tan',pose=move(px*20,-8*(h+5),pz*20))

def crooked_mast(label,n,angle=15):
    a=Assembly(label)
    base=a.add('22890',color='dark brown')
    R=spin(UP,180) @ spin((0,0,1),angle)
    arm=a.attach('14418',to=base.ball[0],by=('ball',0),orient=R,color='dark brown')
    p=arm
    for j in range(n): p=a.attach('3062b',to=p.open[-1],by=('tube',0),orient=R,color='dark brown')
    ant=a.attach('3957a',to=p.open[0],by=('tube',0),orient=R,color='black')
    a.attach('2335p30',to=ant.bar[0],by=('clip',0),slide=20,yaw=90,color='black')
    return a

def ship():
    a=Assembly('The arriving brig - Sea Lark')
    # A long stepped keel, sharp bow, red waterline, and curved side strakes.
    fill(a,'plate',3,2,22,4,0,'dark brown')
    fill(a,'brick',2,1,24,6,1,'dark brown')
    fill(a,'plate',1,0,26,8,4,'dark red')
    for z in [0,7]: fill(a,'brick',2,z,23,1,5,'reddish brown')
    for x in [1,25]: fill(a,'brick',x,1,1,6,5,'reddish brown')
    fill(a,'plate',1,0,26,8,8,'tan')
    for z in [0,7]: fill(a,'plate',2,z,23,1,9,'black')
    # Upturned bow and sterncastle.
    for j in range(3):
        fill(a,'brick',24-j,1,3+j,6,9+3*j,'dark brown')
    fill(a,'plate',21,0,6,8,18,'tan')
    fence(a,21,0,4,19)
    fence(a,21,7,4,19)
    for j in range(2): fill(a,'brick',0,1,3,6,9+3*j,'dark brown')
    fill(a,'plate',0,1,4,6,15,'tan')
    # Bowsprit extends beyond the cutwater.
    rect(a,'plate',-5,3,8,1,16,'dark brown')
    # Two square sails, with cream canvas and cropped corners.
    for mx,base,rows in [(6,24,8),(18,21,6)]:
        def mastbrick(h):
            return a.add('3941',color='dark brown',pose=move(20*(mx+.5),-8*(h+3),20*4.5))
        for h in range(9,base,3): mastbrick(h)
        fill(a,'plate',mx-4,3,10,3,base,'dark brown')
        for j in range(rows):
            mastbrick(base+1+3*j)
            wide=6 if j in [0,rows-1] else (8 if j in [1,rows-2] else 10)
            fill(a,'brick',mx-(wide//2)+1,3,wide,1,base+1+3*j,'white')
        top=base+1+rows*3
        fill(a,'plate',mx-4,3,10,3,top,'dark brown')
        for h in range(top+1,top+10,3): mastbrick(h)
        cap=a.add('4032a',color='black',pose=move(20*(mx+.5),-8*(top+11),20*4.5))
        ant=a.attach('3957a',to=cap.stud[0],by=('tube',0),color='black')
        a.attach('2335p30' if mx==6 else '2335',to=ant.bar[0],by=('clip',0),slide=20,yaw=90,color='black' if mx==6 else 'dark red')
    # Deck fittings and crew.
    fill(a,'brick',14,2,2,2,9,'reddish brown')
    fill(a,'tile',14,2,2,2,12,'tan')
    rect(a,'brick',24,3,2,1,19,'dark brown')
    rect(a,'brick',24,3,2,1,22,'dark brown')
    a.add('4790c04',color='reddish brown',pose=move(24.5*20,-8*28,3*20))
    putfig(a,25,5,19,'Helmsman',torso='973p36',hat='2544',hatcolor='black',pants='black')
    putfig(a,11,5,9,'Lookout',hat='2543',hatcolor='dark red')
    return a

def build():
    a=Assembly('WRECKHAVEN - The town of a thousand voyages')
    rng=random.Random(17)
    # Two overlapping plate courses give the whole harbor one rigid foundation.
    fill(a,'plate',0,0,56,44,0,'black')
    # Offset joints in both directions.
    for z,d in [(0,2)]+[(i,4) for i in range(2,42,4)]+[(42,2)]:
        fill(a,'plate',0,z,4,d,1,'dark turquoise')
        fill(a,'plate',4,z,48,d,1,'dark turquoise')
        fill(a,'plate',52,z,4,d,1,'dark turquoise')
    # Irregular cove contour in two-stud blocks.
    H={}
    for x in range(0,56,2):
        for z in range(20,44,2):
            n=0
            if 2<=x<16 and z>=24+(2 if x in [2,14] else 0): n=6
            if 16<=x<40 and z>=34: n=12
            if 40<=x<54 and z>=28+(2 if x in [40,52] else 0): n=9
            if x<10 and z>=20+(2 if x==8 else 0): n=max(n,4)
            if x>=48 and z>=24: n=max(n,5)
            if n: H[x,z]=n
    original=dict(H)
    for (x,z),n in original.items():
        if (x,z-2) not in original: H[x,z]=max(2,n-2)
        elif (x,z-4) not in original: H[x,z]=max(2,n-1)
    # Bonded stone courses. Paired blocks have full-width cross ties at the tops.
    for layer in range(12):
        free={p for p,n in H.items() if n>layer}
        while free:
            x,z=min(free,key=lambda p:(p[1],p[0]))
            c=rng.choices(['dark bluish gray','light bluish gray','dark gray'],[7,2,1])[0]
            front=(x,z-2) not in H
            if front and layer%3!=1 and H[x,z]>layer+1:
                slope(a,x,z,2+3*layer,c); free.remove((x,z))
            elif (x+2,z) in free and not ((x+2,z-2) not in H and layer%3!=1):
                rect(a,'brick',x,z,4,2,2+3*layer,c);free.remove((x,z));free.remove((x+2,z))
            else:
                rect(a,'brick',x,z,2,2,2+3*layer,c);free.remove((x,z))
    # Terraced timber decks bind each stone mass and overhang the cove.
    fill(a,'plate',2,24,14,16,20,'dark brown')
    fill(a,'plate',16,30,24,14,38,'dark brown')
    fill(a,'plate',40,28,14,16,29,'dark brown')
    # Ship-houses are independent detailed definitions with recoverable roofs.
    houses=[('The Red Corsair tavern','dark red','dark brown',2,27,21),
            ('Compass-makers stern','dark blue','reddish brown',18,31,39),
            ('The green galleon chandlery','dark green','dark brown',40,31,30),
            ('Admiral\'s wreck','dark turquoise','dark brown',28,35,68),
            ('The old gold stern','dark orange','reddish brown',10,35,68)]
    # A complete recovered bow has become the curved wall under the Admiral.
    rect(a,'plate',36,35,2,2,39,'dark brown')
    a.add('64645',color='reddish brown',pose=move(34*20,-8*49,35.5*20) @ spin(UP,90))
    # Timber piles support upper hulls alongside the lower recovered cabins.
    for x,z,h0,h1 in [(12,40,21,68),(20,40,39,68),(35,40,49,68),(30,42,46,68)]:
        for h in range(h0,h1-2,3): rect(a,'brick',x,z,2,2,h,'dark brown')
        for h in range(h0+3*((h1-h0)//3),h1): rect(a,'plate',x,z,2,2,h,'dark brown')
    for label,wall,roof,x,z,h in houses:
        a.add(stern_house(label,wall,roof),pose=move(x*20,-h*8,z*20))
    # A low crossing, a long middle gangway, and an upper connecting bridge.
    fill(a,'plate',12,24,6,2,31,'reddish brown')
    fill(a,'plate',28,28,14,2,49,'reddish brown')
    fill(a,'plate',20,32,10,2,78,'reddish brown')
    rect(a,'plate',38,28,4,2,50,'reddish brown')
    fence(a,30,28,8,50)
    fence(a,22,32,4,79)
    # Long salvaged ship ladders clip to the timber platforms.
    c=a.add('4085b',color='dark brown',pose=move(22*20,-8*50,27*20))
    a.attach('11299',to=c.clip[0],by=('bar',0),orient=spin(UP,90) @ spin((0,0,1),90),slide=-125,color='reddish brown')
    # A small stone landing finishes the route down to the harbor wharf.
    for h in [2,5,8]: rect(a,'brick',20,24,2,2,h,'dark bluish gray')
    rect(a,'plate',20,24,2,2,11,'dark brown')
    fill(a,'plate',19,23,4,3,12,'reddish brown')
    rect(a,'plate',26,31,4,4,79,'reddish brown')
    c=a.add('4085b',color='dark brown',pose=move(28*20,-8*81,31*20))
    a.attach('11299',to=c.clip[0],by=('bar',0),orient=spin(UP,90) @ spin((0,0,1),90),slide=-80,color='reddish brown')
    # Salvaged masts rising between cabins. Hollow round timber engages flags.
    for x,z,h,n in [(34,39,96,7),(46,35,58,10)]:
        roundcol(a,x,z,h,n)
        ant=a.add('3957a',color='black',pose=move(x*20,-8*(h+n*3+1),z*20))
        a.attach('2335p30',to=ant.bar[0],by=('clip',0),slide=20,yaw=90,color='black')
    rect(a,'brick',6,31,2,1,49,'dark brown')
    a.add(crooked_mast('Tavern broken mast',10,15),pose=move(6.5*20,-8*53,31*20))
    rect(a,'brick',19,39,2,1,96,'dark brown')
    a.add(crooked_mast('Gold stern leaning mast',7,-12),pose=move(19.5*20,-8*100,39*20))
    # Working harbor: two finger piers, a shore wharf, cargo, and crew.
    dock(a,10,9,6,13)
    dock(a,40,17,6,11)
    dock(a,10,22,30,2)
    roundcol(a,24,22,2,2)
    for x,z in [(11,12),(11,17),(42,19),(42,24)]:
        for j in range(2): a.add('3941',color='reddish brown',pose=move((x+.5)*20,-8*(12+3*j), (z+.5)*20))
        a.add('4032a',color='tan',pose=move((x+.5)*20,-8*16,(z+.5)*20))
    # Crates retain studs on top and make the dock a busy arrival scene.
    for x,z in [(13,22),(35,22)]:
        rect(a,'brick',x,z,2,2,10,'tan')
        rect(a,'tile',x,z,2,2,13,'dark brown')
    # The arriving ship sits physically on the harbor surface.
    a.add(ship(),pose=move(22*20,-2*8,6*20))
    # Pirates visible on recovered ship railings at four different elevations.
    putfig(a,6,25,31,'Tavern balcony pirate',hat='2544',hatcolor='black')
    putfig(a,20,29,49,'Navigator',hat='2543',hatcolor='red')
    putfig(a,45,29,40,'Chandlery balcony pirate',torso='973p39',hat='2544',hatcolor='reddish brown')
    putfig(a,32,33,78,'Admiral',torso='973p36',hat='2528a',hatcolor='black',pants='black')
    putfig(a,10,20,9,'Dock master',hat='2543',hatcolor='dark blue')
    # Water tiles and foam are kept clear of vessel and piling footprints.
    for z in range(0,22,2):
        for x in range(0,56,2):
            occupied=(20<=x<51 and 4<=z<16) or (8<=x<17 and z>=8) or (38<=x<48 and z>=16)
            if not occupied and (x,z) not in H:
                rect(a,'tile',x,z,2,2,2,rng.choice(['dark turquoise','dark turquoise','dark blue','trans light blue']))
    for x,z in [(18,26),(22,27),(30,26),(34,27)]:
        rect(a,'tile',x,z,2,1,2,'white')
    return a

if __name__=='__main__':
    model=build()
    check(model)
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=25,el=23,width=1800,height=1400)
