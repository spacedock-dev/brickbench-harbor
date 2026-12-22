from brickagent import Assembly, ID, UP, at, move, spin, check, view, parts, measure

# All structural work uses the 20 LDU stud / 8 LDU plate grid.
BRICKS={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}
PLATES={1:'3024',2:'3023',3:'3623',4:'3710',6:'3666',8:'3460'}

def box(a,x,z,w,d,y,col,plate=False):
    out=[]
    turned=(int(y//8)%2==0)
    if turned: x,z,w,d=z,x,d,w
    table1=PLATES if plate else BRICKS
    table2=({2:'3022',3:'3021',4:'3020',6:'3795',8:'3034'} if plate else {2:'3003',3:'3002',4:'3001',6:'2456',8:'3007'})
    dz=0
    while dz<d:
        depth=min(2,d-dz);left=w;xx=x
        while left:
            n=next(n for n in (8,6,4,3,2,1) if n<=left)
            rev=False
            if depth==1: stem=table1[n]
            elif n==1: stem=table1[2];rev=True
            else: stem=table2[n]
            cx=xx+(n-1)/2;cz=z+dz+(depth-1)/2
            if turned: cx,cz=cz,cx
            rot=spin(UP,90) if turned != rev else ID
            out.append(a.add(stem,pose=move(cx*20,y,cz*20) @ rot,color=col))
            xx+=n;left-=n
        dz+=depth
    return out

def solid(a,x,z,w,d,bottom,h,col):
    while h>=24:
        bottom-=24;box(a,x,z,w,d,bottom,col);h-=24
    while h>=8:
        bottom-=8;box(a,x,z,w,d,bottom,col,True);h-=8
    return bottom

FACE=spin((1,0,0),90)

def front_brick(a,x,z,y,col='tan',reverse=False):
    return a.add('87087',pose=move(x*20,y,z*20) @ (spin(UP,180) if reverse else ID),color=col)

def face_tile(a,p,stem,col):
    return a.attach(stem,to=p.open[0],by=('hole',0),color=col)

def head(a,bottom,col,kind,shift=0):
    # Four stagger-free 20-LDU rows of sideways studs allow expressive mosaics.
    solid(a,-3,-1+shift,6,3,bottom,104,col)
    box(a,-3,-2+shift,6,1,bottom-24,col)
    studs={}
    for band in range(2):
        y=bottom-64-40*band
        for x in (-2.5,-.5,1.5):
            p=a.add('22885',pose=move(x*20,y,20*(-2+shift)),color=col)
            for c in p.open:
                cx=round(c.at[0]/20); cy=round(c.at[1])
                studs[(cx,cy)]=c
    rows=sorted(set(y for x,y in studs))
    # Top to bottom facial pixels, with separate round eyes and sculpted muzzle.
    for (x,y),c in studs.items():
        r=rows.index(y)
        if kind=='sloth':
            cc='tan' if x in (-3,2) or r==3 else 'dark brown'
            if x in (-1,0): cc='tan'
        elif kind=='rabbit': cc='light bluish gray'
        else: cc='white' if r>=2 else 'orange'
        if (kind=='sloth' and r==1 and x in (-2,1)) or (kind!='sloth' and r==1 and x in (-2,1)):
            a.attach('98138p0b' if kind=='sloth' else '98138p07',to=c,by=('tube',0),color='white')
        elif r==2 and x in (-1,0):
            if x==-1:
                muzzle=a.attach('3023',to=c,by=('hole',0),color='tan' if kind=='sloth' else 'white')
                nosebase=a.attach('15573',to=muzzle.stud[0],by=('hole',0),color='tan' if kind=='sloth' else 'white')
                a.attach('98138',to=nosebase.open[0],by=('tube',0),color='dark brown' if kind=='sloth' else ('bright pink' if kind=='rabbit' else 'black'))
        elif r==3 and x in (-1,0):
            a.attach('3070b',to=c,by=('hole',0),color='reddish brown' if kind=='sloth' else 'white')
        else: a.attach('3070b',to=c,by=('hole',0),color=cc)
    top=bottom-104
    # Smooth rounded crown, with curved slopes on the front and rear edges.
    for x in (-2.5,-.5,1.5):
        if kind != 'sloth' and x != -.5:
            solid(a,x-.5,-2+shift,2,4,top,16,col)
            continue
        # 2x2 curve seats on its lower hole pair at the front edge.
        base=a.add('3022',pose=move(x*20,top-8,20*(-1.5+shift)),color=col)
        a.attach('15068',to=base.stud[0],by=('hole',2),color=col)
        base2=a.add('3022',pose=move(x*20,top-8,20*(.5+shift)),color=col)
        a.attach('15068',to=base2.stud[3],by=('hole',2),orient=spin(UP,180),color=col)
    return top

def shirt(a,bottom,col,shift=0,badge=False,tie=False):
    # Compact torso, two shoulder sleeves, and SNOT chest trim.
    solid(a,-2,shift,4,2,bottom,72,col)
    for y in (bottom-24,bottom-48,bottom-72):
        for x in range(-2,2):
            p=front_brick(a,x,-1+shift,y,col)
            cc=col
            if tie and x==0: cc='dark blue' if y==bottom-48 else 'yellow'
            if badge and x==-1 and y==bottom-48: cc='blue'
            if badge and y==bottom-24: cc='black'
            face_tile(a,p,'3070bp70' if badge and x==-1 and y==bottom-48 else '3070b',cc)
    # Contrast collar and shoulders.
    box(a,-2,-1+shift,4,3,bottom-80,col,True)
    for x in (-2,1):
        p=front_brick(a,x,-1+shift,bottom-104,col)
        face_tile(a,p,'3070b','white' if tie else col)
    box(a,-1,-1+shift,2,3,bottom-104,col)
    return bottom-104

def sloth():
    a=Assembly('Flash — seated clerk')
    # Dark office chair with exposed pedestal and high upholstered back.
    solid(a,-2,-1,4,2,-8,24,'black')
    solid(a,-1,0,2,1,-32,32,'dark bluish gray')
    box(a,-3,-2,6,5,-72,'dark blue',True)
    for xx in (-2.5,-.5,1.5):
        a.add('3795',pose=move(xx*20,-80,-10) @ spin(UP,90),color='dark blue')
    solid(a,-3,2,6,1,-80,144,'dark blue')
    # Seated trouser legs extend forward beneath the desk.
    solid(a,-2,-3,2,3,-80,24,'dark tan')
    solid(a,1,-3,2,3,-80,24,'dark tan')
    solid(a,-2,-1,4,3,-104,16,'dark tan')
    neck=shirt(a,-120,'green',tie=True)
    # Upper sleeves and long forearms reach forward from the counter's rear.
    for x in (-3,2):
        solid(a,x,0,1,1,-160,48,'green')
        a.add('3622',pose=move(x*20,-184,-40) @ spin(UP,90),color='tan')
        p=front_brick(a,x,-4,-184,'tan')
        
        if x==-3: face_tile(a,p,'3070b','dark tan')
        a.add('3623',pose=move(x*20,-192,-60) @ spin(UP,90),color='tan')
    # Left hand holds the rubber stamp just above its paper.
    # The handle is connected to a bridging hand plate; rubber foot hangs beneath.
    a.add('3020',pose=move(50,-200,-90) @ spin(UP,90),color='tan')
    handle=a.add('3062b',pose=move(60,-192,-120),color='reddish brown')
    foot=a.add('3022',pose=move(50,-168,-110),color='black')
    for x in (-3,2):
        box(a,x,-1,1,1,-208,'tan')
        a.add('3023',pose=move(x*20,-216,-10) @ spin(UP,90),color='green')
        box(a,x,0,1,1,-224,'green',True)
    box(a,-3,0,6,1,neck-8,'green',True)
    head(a,neck-8,'dark tan','sloth')
    return a

def rabbit():
    a=Assembly('Judy — officer leaning into the counter')
    # Large rabbit feet, straight legs, belt, and torso shifted toward the desk.
    solid(a,-2,-3,2,4,-8,16,'dark blue')
    solid(a,1,-3,2,4,-8,16,'dark blue')
    for x in (-2,1): solid(a,x,-1,2,2,-24,48,'blue')
    solid(a,-2,-1,5,3,-72,16,'black')
    neck=shirt(a,-88,'blue',shift=-1,badge=True)
    for x in (-3,2):
        if x==2:
            shoulder=a.add('87087',pose=move(40,-160,-20) @ spin(UP,90),color='blue')
            face_tile(a,shoulder,'3070bp70','blue')
            box(a,x,-1,1,1,-184,'blue')
        else: solid(a,x,-1,1,1,-136,48,'blue')
        solid(a,x,-5,1,4,-160,24,'blue')
        solid(a,x,-7,1,2,-152,32,'light bluish gray')
        a.add('3460',pose=move(x*20,-192,-70) @ spin(UP,90),color='blue')
    box(a,-3,-1,6,1,neck-8,'blue',True)
    headtop=head(a,neck-8,'light bluish gray','rabbit',shift=-2)
    # Two tall ears with inset pink stripes and different tip heights.
    for x,extra in ((-2,24),(1,0)):
        for k in range(4+extra//24):
            y=headtop-40-24*k
            p=front_brick(a,x,-1,y,'light bluish gray')
            face_tile(a,p,'3070b','bright pink' if k<3 else 'light bluish gray')
            box(a,x,0,1,1,y,'light bluish gray')
        a.add('3023',pose=move(x*20,headtop-24*(4+extra//24)-24,-10) @ spin(UP,90),color='light bluish gray')
    return a

def fox():
    a=Assembly('Nick — waiting in line')
    for x in (-2,1):
        solid(a,x,-2,2,3,-8,16,'black')
        solid(a,x,-1,2,2,-24,48,'dark tan')
    solid(a,-2,-1,5,5,-72,16,'dark tan')
    a.add('3023',pose=move(30,-96,60),color='dark tan')
    neck=shirt(a,-88,'lime',tie=True)
    for x in (-3,2):
        solid(a,x,-1,1,2,-136,48,'lime')
        solid(a,x,-1,1,2,-112,24,'orange')
    for x in (-3,2): box(a,x,-1,1,2,-192,'lime',True)
    box(a,-3,-1,6,2,neck-8,'lime',True)
    top=head(a,neck-8,'orange','fox')
    for x in (-3,2):
        solid(a,x,-1,1,2,top-16,24,'orange')
        p=front_brick(a,x,-1,top-64,'orange')
        face_tile(a,p,'3070b','black')
        a.attach('3040b',to=p.stud[0],by=('hole',1),color='orange')
    # Bushy tail curves outward from the back and ends in a broad white tip.
    solid(a,-1,2,2,2,-88,24,'orange')
    solid(a,-1,4,2,2,-88,24,'orange')
    solid(a,-1,6,2,2,-88,24,'white')
    spine=a.add('3795',pose=move(-10,-120,90) @ spin(UP,90),color='orange')
    for z in (3,5,7):
        target=spine.stud.near((-20,-120,z*20-20))
        a.attach('15068',to=target,by=('hole',2),color='white' if z==7 else 'orange')
    return a

def build():
    s=Assembly('Slow Service — Department of Mammal Vehicles')
    # Two bonded layers form a continuous display plinth, with contrasting edge band.
    for x in range(-20,20,8):
        for z in range(-15,17,4):
            s.add('3035',pose=move((x+3.5)*20,0,(z+1.5)*20),color='black')
    for z,d in [(-15,1)]+[(k,2) for k in range(-14,16,2)]+[(16,1)]:
        for x,w in [(-20,2)]+[(k,4) for k in range(-18,18,4)]+[(18,2)]:
            stem=({2:'3022',4:'3020'} if d==2 else {2:'3023',4:'3710'})[w]
            s.add(stem,pose=move((x+(w-1)/2)*20,-8,(z+(d-1)/2)*20),color='dark bluish gray')
    # Floor tiled only in open circulation zones; all major objects seat onto studs.
    for x in range(-20,20,2):
        for z in range(-15,17,2):
            occupied=False
            for xx in (x,x+1):
                for zz in (z,z+1):
                    occupied |= (zz<=-12) or (2<=xx<18 and -2<=zz<2) or (5<=xx<15 and -10<=zz<-2) or (-6<=xx<2 and -4<=zz<5) or (-16<=xx<-5 and 3<=zz<12)
                    occupied |= (zz==12 and -17<=xx<=17) or (xx==17 and 4<=zz<=12) or (zz==4 and 7<=xx<=17)
            if not occupied:
                s.add('3068b',pose=move((x+.5)*20,-16,(z+.5)*20),color='tan' if ((x+z)//2)%3 else 'dark tan')
    # Back wall: warm panels framed in petrol blue, with complete SNOT upper courses.
    wallstuds={}
    for course in range(11):
        y=-48-course*40
        for x in range(-20,20,2):
            cc='dark turquoise' if x in (-20,18) or course in (0,10) else ('dark tan' if course<3 else 'white')
            solid(s,x,-15,2,1,y+40,40,cc)
            p=s.add('22885',pose=move((x+.5)*20,y,-280) @ spin(UP,180),color=cc)
            for c in p.open:
                wallstuds[(round(c.at[0]/20),round(c.at[1]))]=c
    font={'D':['110','101','101','110'],'M':['101','111','101','101'],'V':['101','101','101','010']}
    # Printed wall clock above the seated clerk.
    c=wallstuds[(10,-398)]
    mount=s.attach('6141',to=c,by=('tube',0),color='black')
    clockbase=s.attach('3022',to=mount.stud[0],by=('hole',0),color='black')
    s.attach('4150p03',to=clockbase.stud[0],by=('hole',0),color='white')
    for x in range(-19,20,2):
        for y in range(-438,-37,20):
            if x==11 and y==-398: continue
            cc='dark turquoise' if x in (-19,19) or y<=-418 or y>=-38 else ('dark tan' if y>=-118 else 'white')
            s.attach('3069b',to=wallstuds[(x,y)],by=('hole',0),color=cc)
    # Counter with panelled dark teal frontage, brass line, and thick charcoal worktop.
    for y in (-32,-56,-80,-104,-128):
        box(s,2,-2,16,3,y,'dark turquoise')
    counterstuds={}
    for y in (-48,-88,-128):
        for x in range(2,18,2):
            p=s.add('22885',pose=move((x+.5)*20,y,20) @ spin(UP,180),color='dark turquoise')
            for c in p.open: counterstuds[(round(c.at[0]/20),round(c.at[1]))]=c
    lettering={}
    for i,ch in enumerate('DMV'):
        for r,line in enumerate(font[ch]):
            for j,v in enumerate(line): lettering[(15-4*i-j,-118+20*r)]=v
    for (x,y),c in counterstuds.items():
        if y==-18: continue
        cc='dark turquoise'
        if 4<=x<=16 and -118<=y<=-58:
            cc='dark blue' if lettering.get((x,y))=='1' else 'white'
        s.attach('3070b',to=c,by=('hole',0),color=cc)
    box(s,2,-2,16,4,-136,'tan',True)
    top=box(s,1,-3,18,6,-144,'dark bluish gray',True)
    # Smooth desktop, leaving the stack and accessories mounted on studs.
    for x in range(1,19,2):
        for z in range(-3,3,2):
            if (x>=13 and z<=-1) or (5<=x<=7 and z in (-1,1)): continue
            s.add('3068b',pose=move((x+.5)*20,-152,(z+.5)*20),color='black')
    # Forms: layered white plates and thin tan dividers. Top has a printed form.
    for k in range(20):
        box(s,14,-2,4,3,-152-8*k,'white' if k%4 else 'tan',True)
    for x in (14,16):
        s.add('3068b',pose=move((x+.5)*20,-312,-30),color='white')
    s.add('3069bp01',pose=move(310,-312,0),color='white')
    # Stamp target sheet: white paper lies just beneath Flash's raised stamp.
    s.add('3068b',pose=move(150,-152,-10),color='white')
    s.add('3069bp01',pose=move(110,-152,0),color='white')
    # Brick-built seated and standing animals.
    s.add(sloth(),pose=move(200,0,-120) @ spin(UP,180))
    s.add(rabbit(),pose=move(-60,0,20) @ spin(UP,90))
    s.add(fox(),pose=move(-220,0,140) @ spin(UP,90))
    # Serpentine queue barrier, a continuous U with a shorter returning run.
    for x,z in ((-17,12),(-3,12),(7,12),(17,12),(17,4),(7,4)):
        solid(s,x,z,1,1,-8,8,'black')
        solid(s,x,z,1,1,-16,72,'light bluish gray')
    def belt(x,z,n,y,turn=False):
        s.add(PLATES[n],pose=move((x if turn else x+(n-1)/2)*20,y,(z+(n-1)/2 if turn else z)*20) @ (spin(UP,90) if turn else ID),color='dark red')
    for x,n in ((-17,8),(-9,6),(-3,8),(5,8),(13,4),(17,1)): belt(x,12,n,-96)
    for x,n in ((-17,6),(-11,6),(-5,6),(1,8),(9,6),(15,3)): belt(x,12,n,-104)
    for x,n in ((7,6),(13,4)): belt(x,4,n,-96)
    for x,n in ((7,4),(11,6)): belt(x,4,n,-104)
    belt(17,4,8,-96,True)
    belt(17,4,4,-104,True);belt(17,8,4,-104,True)
    for x,z in ((-17,12),(-3,12),(7,12),(17,12),(17,4),(7,4)):
        s.add('98138',pose=move(x*20,-112,z*20),color='black')
    capcells={(-17,12),(-3,12),(7,12),(17,12),(17,4),(7,4)}
    railcells={(x,12) for x in range(-17,18)} | {(17,z) for z in range(4,12)} | {(x,4) for x in range(7,17)}
    for x,z in sorted(railcells-capcells):
        s.add('3070b',pose=move(x*20,-112,z*20),color='dark red')
    # Fill the remaining floor cells around the exact feet and stanchion bases.
    import numpy as np
    from itertools import product
    occupied=set()
    for p in parts(s):
        if p.pos[1]>=-8: continue
        lo,hi=measure(p.stem)
        corners=np.array(list(product(*zip(lo,hi))))
        mat=np.array(p.pose.matrix)
        corners=corners @ mat[:3,:3].T + mat[:3,3]
        low=corners.min(0);high=corners.max(0)
        if high[1] < -8-.01: continue
        for xx in range(-20,20):
            if xx*20+9 < low[0] or xx*20-9 > high[0]: continue
            for zz in range(-15,17):
                if zz*20+9 >= low[2] and zz*20-9 <= high[2]: occupied.add((xx,zz))
    for x in range(-20,20):
        for z in range(-15,17):
            if (x,z) not in occupied:
                s.add('3070b',pose=move(x*20,-16,z*20),color='tan' if (x//2+z//2)%3 else 'dark tan')
    return s

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=150,el=23,width=1600,height=1200)
