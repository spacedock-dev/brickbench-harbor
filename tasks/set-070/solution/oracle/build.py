"""The Overgrown Florist — a cutaway shop with a brick-built carnivorous pod."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure

P = {1:'3024',2:'3023',3:'3623',4:'3710',6:'3666',8:'3460',10:'4477',12:'60479',16:'4282'}
P2 = {2:'3022',3:'3021',4:'3020',6:'3795',8:'3034',10:'3832',12:'2445'}
B2={2:'3003',4:'3001',6:'2456',8:'3007',10:'3006'}
B = {1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}

def rect(a,stem,x,y,z,c,rot=0):
    return a.add(stem,pose=move(x,y,z) @ spin(UP,rot),color=c)

def strip(a,x0,z0,n,depth,y,c,brick=False):
    # Coordinates are the lower left corner of the rectangle; studs are 10 LDU in.
    ids = (B if depth==1 else B2) if brick else (P if depth==1 else P2)
    left=n
    while left:
        k=max(i for i in ids if i<=left)
        rect(a,ids[k],x0+10*k,y,z0+10*depth,c)
        x0+=20*k; left-=k

def head():
    a=Assembly('The hungry pod')
    widths=[8,12,16,16,12,8]
    # Interleaved plate courses make a strong curved shell. Local Z becomes world up.
    for row,n in enumerate(widths):
        strip(a,-10*n,-120+40*row,n,2,0,'dark green')
    # Bond the parallel courses with columns on the next plate course.
    for x in range(-150,160,20):
        zs=[-110+20*j for j in range(12) if abs(x)<10*widths[j//2]]
        for z in zs:
            rect(a,'3024',x,-8,z,'dark green')
    # A staggered long plate lattice on the back, across every course seam.
    for x in range(-100,101,40):
        rect(a,'3832',x,8,0,'dark green',90)
    # Four stepped oval brick courses give the pod a full rounded back.
    for y,ws in [(16,[8,12,12,8]),(40,[6,10,10,6]),(64,[6,8,8,6]),(88,[4,6,6,4])]:
        for row,n in enumerate(ws):
            strip(a,-10*n,-80+40*row,n,2,y,'green' if y in [16,40] else 'dark green',brick=True)
    # Smooth caps hide the rear clutch tubes while preserving the neck attachment.
    for row,n in enumerate([4,6,6,4]):
        for x in range(-10*n+20,10*n,40):
            z=-60+40*row
            if z==-20:continue
            rect(a,'11203',x,112,z,'dark green')
    # Rounded green cheeks. Every shell cell sits on the fully bonded backing.
    cells={}
    for j in range(12):
        z=-110+20*j
        for x in range(-10*widths[j//2]+10,10*widths[j//2],20):
            inside=(x/118)**2+(z/74)**2 < 1 and (x,z) not in {(i,k) for i in [-70,-30,10,50] for k in [-70,70]}
            if inside:
                cells[x,z]=rect(a,'3024',x,-16,z,'dark red')
            else:
                cells[x,z]=rect(a,'3005',x,-32,z,'green' if (j+x//20)%4 else 'dark green')
    # Smooth inner cavity; it is recessed three bricks behind the outer lips.
    for (x,z),p in cells.items():
        if (x/118)**2+(z/74)**2 < 1 and (x,z) not in {(i,k) for i in [-70,-30,10,50] for k in [-70,70]} and (x,z) not in [(i,-30) for i in [-30,-10,10,30]]:
            a.attach('3070b',to=p.stud[0],by=('hole',0),orient=ID,color='dark red' if abs(z)>30 else 'black')
    # The rim is a broad elliptical ring of sculpted red gum, framed in green.
    teeth={(x,z) for x in [-70,-30,10,50] for z in [-70,70]}
    patches=set()
    for z in [-110,110]:
        for x in ([-70,-30,10,50] if z<0 else [-50,-10,30,70]):
            # These curved 2x2 pieces extend into the next shell row.
            for dx in ([0,-20] if z>0 else [0,20]):
                for dz in ([0,-20] if z>0 else [0,20]):patches.add((x+dx,z+dz))
    cheeks=[(-130,-30,90),(-130,10,90),(130,-10,270),(130,30,270)]
    for x,z,r in cheeks:
        for dx,dz in ([(0,0),(-20,0),(0,20),(-20,20)] if r==90 else [(0,0),(20,0),(0,-20),(20,-20)]):
            patches.add((x+dx,z+dz))
    redcells=set()
    for (x,z),p in cells.items():
        if (x/118)**2+(z/74)**2 >= 1:
            if (x,z) in teeth or (x,z) in patches:continue
            outside=(x/142)**2+(z/96)**2 >= 1
            if outside:
                a.attach('3070b',to=p.stud[0],by=('hole',0),color='lime' if z>50 and abs(x)<80 else 'green')
            else:redcells.add((x,z))
    # Pair adjacent gum studs into continuous curved lip segments.
    while redcells:
        x,z=min(redcells);redcells.remove((x,z))
        p=cells[x,z]
        opts=[((x+20,z),270),((x,z+20),0),((x-20,z),90),((x,z-20),180)]
        mate=next(((q,r) for q,r in opts if q in redcells),None)
        if mate:
            q,r=mate;redcells.remove(q)
            a.attach('11477',to=p.stud[0],by=('hole',1),orient=spin(UP,r),color='red')
        else:a.attach('25269',to=p.stud[0],by=('hole',0),color='red')
    # Teeth: the inline pointed tooth extends towards the middle of the oval.
    for x in [-70,-30,10,50]:
        for z in [-70,70]:
            p=cells.get((x,z))
            if p:
                t=a.attach('49668',to=p.stud[0],by=('hole',0),orient=spin(UP,180 if z<0 else 0),color='white')
                a.attach('98138',to=t.stud[0],by=('tube',0),color='red')
    # Crown and chin use broad curved slopes; they give the silhouette a fleshy pod form.
    for z in [-110,110]:
        for x in ([-70,-30,10,50] if z<0 else [-50,-10,30,70]):
            p=cells[x,z]
            a.attach('15068',to=p.stud[0],by=('hole',2),orient=spin(UP,0 if z<0 else 180),color='green')
    for x,z,r in cheeks:
        a.attach('15068',to=cells[x,z].stud[0],by=('hole',2),orient=spin(UP,r),color='red')
    # A small tongue in the recessed lower palate.
    for x in [-30,-10,10,30]:
        p=cells.get((x,-30))
        if p: a.attach('54200',to=p.stud[0],by=('hole',0),orient=spin(UP,180),color='dark pink')
    return a

def florist():
    f=Assembly('Bespectacled florist')
    hips=f.add('3815b',color='dark tan')
    f.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='dark tan')
    f.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='dark tan')
    torso=f.attach('973p0o',to=hips.fixed[1],by=('fixed',0),color='white')
    hands=[]
    for stem,idx,swing in [('3818',0,215),('3819',1,245)]:
        arm=f.attach(stem,to=torso.hinge[idx],by=('hinge',0),yaw=swing,color='white')
        hands.append(f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    h=f.attach('3626cpbk',to=torso.pin[0],by=('socket',0),color='yellow')
    f.attach('3901',to=h.open[0],by=('tube',0),color='reddish brown')
    f.attach('79736',to=hands[0].clip[0],by=('bar',0),color='light bluish gray')
    return f

def bouquet(a,x,y,z,shade='red',potcolor='dark orange',yaw=0):
    # Small tapered pots hold three colored flowers on a green branched stem.
    pot=rect(a,'7077',x,y-8,z,potcolor)
    riser=a.attach('6141',to=pot.open[0],by=('tube',0),color='green')
    riser=a.attach('6141',to=riser.stud[0],by=('tube',0),color='green')
    a.attach('3741ac03',to=riser.stud[0],by=('tube',0),orient=spin(UP,yaw),color=shade)

def build():
    s=Assembly('The Overgrown Florist')
    # 32 x 24 stud foundation, with crossing 8 x 8 plates locking the four slabs.
    for x in [-160,160]:
        rect(s,'91405',x,16,-80,'black')
        rect(s,'92438',x,16,160,'black')
    for x in [-240,-80,80,240]:
        for z in [-160,0,160]:rect(s,'41539',x,8,z,'dark bluish gray')
    # Keep studs beneath furniture and vines; the exposed floor is checkerboard tile.
    for i in range(16):
        for j in range(12):
            x=-300+40*i; z=-220+40*j
            needed = (
                j==11 or (i==0 and -80<=z<=200)
                or (abs(x-20)<=100 and abs(z-20)<=100)
                or (-280<=x<=-240 and -80<=z<=80)
                or ((-280<=x<=-160 or 180<=x<=300) and 120<=z<=200)
                or (abs(x+160)<=100 and abs(z+120)<=100)
                or (abs(x-160)<=100 and abs(z+120)<=100)
                or (120<=x<=240 and abs(z)<=40)
                or (x,z) in [(-260,-180),(260,-180),(220,60),(-60,-220)]
            )
            rect(s,'3022' if needed else '3068b',x,0,z,'tan' if (i+j)%2==0 else 'dark tan')
    # Back wall: warm brick dado, muted green plaster, and cream cornice.
    for course in range(12):
        y=-24*(course+1)
        c='dark tan' if course<3 else 'sand green'
        lengths=[4]*8 if course%2==0 else [2]+[4]*7+[2]
        x0=-320
        for n in lengths:
            rect(s,B[n],x0+10*n,y,230,c); x0+=20*n
    for x0 in range(-320,320,80):strip(s,x0,220,4,1,-296,'tan')
    # Left return wall, with a lower front end to preserve the cutaway view.
    for course in range(10):
        for z in range(-60,181,40):
            if z<20 and course>5:continue
            w=rect(s,'11211' if course==8 and z==60 else '3004',-310,-24*(course+1),z,'dark tan' if course<3 else 'sand green',90)
            if course==8 and z==60:
                s.attach('3068bpf0',to=w.open[0],by=('hole',0),orient=spin((0,0,1),90),color='tan')
    # Cream skirting and a dark timber top edge.
    for z in range(-60,181,40):rect(s,'3069b',-310,-248 if z>=20 else -152,z,'tan',90)
    # Two flower racks, with upright timber posts and three fully bonded shelves.
    for side,x0,n in [('left',-280,6),('right',180,6)]:
        for xp in [x0+10,x0+20*n-10]:
            for tier in range(3):
                for row in range(3):rect(s,'3005',xp,-8-80*tier-24*(row+1),190,'reddish brown')
        for y in [-8,-88,-168,-248]:
            rect(s,'3032',x0+60,y,160,'dark brown')
        shades=['red','bright pink','yellow','lavender','white','orange']
        for tier,y in enumerate([-8,-88,-168]):
            for k in range(2):bouquet(s,x0+30+60*k,y,150,shades[(tier*2+k+(0 if side=='left' else 2))%6], 'dark orange' if k==0 else 'white')
    # Side workbench, small seed drawers, paper, and loose blooms.
    for z in [-60,60]:
        for row in range(3):
            if z==-60:
                front=rect(s,'11211',-260,-24*(row+1),-70,'reddish brown')
                rect(s,'3004',-260,-24*(row+1),-50,'reddish brown')
                face=s.attach('3023',to=front.open[0],by=('hole',0),orient=spin((1,0,0),90),color='dark tan')
                s.attach('98138',to=face.stud[0],by=('tube',0),color='black')
            else:rect(s,'3003',-260,-24*(row+1),z,'reddish brown')
    rect(s,'3034',-260,-80,0,'dark brown',90)
    bouquet(s,-250,-80,-50,'bright pink','white',90)
    bouquet(s,-250,-80,50,'yellow','dark orange',90)
    # Huge terracotta planter: tapering, stepped octagonal construction.
    for level in range(6):
        n=8 if level<2 else 10
        y=-24*(level+1)
        for j in range(n//2):
            width=n-2 if j in [0,n//2-1] else n
            if level==3 and j==0:
                pot_mount_left=rect(s,'30414',-20,y,-70,'dark orange')
                pot_mount=rect(s,'30414',60,y,-70,'dark orange')
                rect(s,'3008',20,y,-50,'dark orange')
            else:
                strip(s,20-10*width,20-10*n+40*j,width,2,y,'dark orange' if level in [0,3,4] else 'reddish brown',brick=True)
    for holder,limit in [(pot_mount_left,4),(pot_mount,2)]:
        for index in range(limit):
            s.attach('3070b',to=holder.open[index],by=('hole',0),orient=spin((1,0,0),90),color='dark orange')
    # A rooted tendril curls up the planter's front face.
    curl=s.attach('48092',to=pot_mount.open[3],by=('hole',2),orient=spin((1,0,0),90),color='green')
    for st in curl.stud:s.attach('98138',to=st,by=('tube',0),color='green')
    # Overhanging lip and dark soil, with a substantial green neck.
    for j in range(6):
        width=8 if j in [0,5] else 12
        strip(s,20-10*width,20-120+40*j,width,2,-152,'dark orange')
    for j in range(5):
        width=8 if j in [0,4] else 10
        strip(s,20-10*width,20-100+40*j,width,2,-160,'dark brown')
    for level in range(6):
        for z in [0,40]:rect(s,'3001',20,-184-24*level,z,'dark green')
    bracket=rect(s,'30414',20,-328,-10,'dark green')
    for z in [10,30,50]:rect(s,'3010',20,-328,z,'dark green')
    pod=head()
    # Place the pod using a hole of its rear lattice; orientation turns it upright.
        # A rear anchor sits on a matching grid location and binds into the shell.
    anchor=rect(pod,'3024',-30,112,-10,'dark green')
    s.attach(pod,to=bracket.open[0],by=anchor.hole[0],orient=spin((1,0,0),90))
    # Broad bracts emerge behind the pod and spread outward from the neck.
    for x,z,angle in [(-10,30,90),(50,30,270)]:
        base=rect(s,'3024',x,-336,z,'dark green')
        s.attach('2417',to=base.stud[0],by=('tube',2),orient=spin(UP,angle),color='green')
    # Thick floor vines, built from quarter-circle bricks and connected floor studs.
    for ox,oz,rots in [(-160,-120,[0,90,180]),(160,-120,[0,90,180,270])]:
        for r in rots:
            v=rect(s,'48092',ox,-24,oz,'green',r)
            for st in v.stud:s.attach('98138',to=st,by=('tube',0),color='green')
    # A winding tendril trailing right from the pot; leaf buds grow from its joints.
    for x,z in [(140,0),(180,0),(220,0)]:
        p=rect(s,'3022',x,-8,z,'dark green')
        for st in p.stud:s.attach('6141',to=st,by=('tube',0),color='green')
    for x,z,angle in [(-250,-170,60),(270,-190,280),(230,50,270)]:
        p=rect(s,'85861',x,-8,z,'dark green')
        s.attach('28870',to=p.open[0],by=('post',0),orient=spin(UP,angle),color='green')
    # A thick coil wraps around the neck inside the enormous planter.
    for angle in [0,90,180,270]:
        v=rect(s,'48092',20,-184,20,'green',angle)
        for st in v.stud:s.attach('98138',to=st,by=('tube',0),color='green')
    for x,z,angle in [(-50,90,150),(90,90,210)]:
        base=rect(s,'3024',x,-168,z,'dark green')
        s.attach('2423',to=base.stud[0],by=('tube',1),orient=spin(UP,angle),color='green')
    # Florist in the tight aisle, apron and watering can visible from the front.
    fig=florist()
    rect(s,'3068b',-60,-8,-220,'dark tan')
    floor_y=-8
    s.add(fig,pose=move(-60,floor_y-measure(fig)[1][1],-220) @ spin(UP,-15))
    return s

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=25,el=20,width=1600,height=1200)
