"""The Milk-and-Cookies Siege — a brick-built fairy-tale display set."""
from brickagent import Assembly, UP, move, spin, check, view

B1={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}
B2={2:'3003',3:'3002',4:'3001',6:'2456',8:'3007'}
P1={1:'3024',2:'3023',3:'3623',4:'3710',6:'3666',8:'3460'}
P2={2:'3022',3:'3021',4:'3020',6:'3795',8:'3034'}

def box(a,stem,x,z,y,w,d,c):
    return a.add(stem,pose=move(20*(x+w/2),y,20*(z+d/2)),color=c)

def strip(a,x,z,y,w,d,c,plate=False):
    table=(P1 if d==1 else P2) if plate else (B1 if d==1 else B2)
    out=[]
    while w:
        if w==1 and d==2:
            out+=strip(a,x,z,y,1,1,c,plate)
            out+=strip(a,x,z+1,y,1,1,c,plate)
            break
        n=max(k for k in table if k<=w)
        out.append(box(a,table[n],x,z,y,n,d,c));x+=n;w-=n
    return out

def guard(label,swings=(235,125)):
    a=Assembly(label)
    h=a.add('3815b',color='dark bluish gray')
    r=a.attach('3816c',to=h.hinge[0],by=('hinge',0),color='dark bluish gray')
    a.attach('3817c',to=h.hinge[1],by=('hinge',0),color='dark bluish gray')
    t=a.attach('973p40',to=h.fixed[1],by=('fixed',0),color='light bluish gray')
    for stem,i,angle in [('3818',0,swings[0]),('3819',1,swings[1])]:
        arm=a.attach(stem,to=t.hinge[i],by=('hinge',0),yaw=angle,color='dark red')
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=a.attach('3626bpa3',to=t.pin[0],by=('socket',0),color='yellow')
    a.attach('3844',to=head.open[0],by=('tube',0),color='light bluish gray')
    return a,r.hole[2]

def small_cookie():
    a=Assembly('Pip the shoulder cookie')
    # Minuscule brick-built cookie with a readable icing face.
    for x in [-1.5,.5]:
        box(a,'3005',x,-.5,-24,1,1,'medium nougat')
    strip(a,-2.5,-.5,-48,5,1,'medium nougat')
    holders=[]
    for x in [-1,0,1]:
        holders.append(a.add('87087',pose=move(x*20,-72,0),color='medium nougat'))
    for xx in [-2,2]:
        h=a.add('87087',pose=move(xx*20,-72,0),color='medium nougat')
        a.attach('98138',to=h.open[0],by=('tube',0),color='white')
    strip(a,-2.5,-.5,-80,5,1,'medium nougat',True)
    for x in [-1,0,1]:
        h=a.add('87087',pose=move(x*20,-104,0),color='medium nougat')
        a.attach('98138',to=h.open[0],by=('tube',0),color='black' if x else 'medium nougat')
    a.attach('98138',to=holders[1].open[0],by=('tube',0),color='red')
    for h in [holders[0],holders[2]]:
        a.attach('98138',to=h.open[0],by=('tube',0),color='white')
    return a

def giant():
    a=Assembly('Colossal gingerbread attacker')
    front={};rows={};cookie='medium nougat'; vox={}
    def row(level,l,r,z=-10,d=4):
        rows[level]=(l,r)
        for zz in range(z,z+d):
            vox.setdefault((level,zz),set()).update(range(l,r))
    for lev in range(6):
        for l,r in ([(-20,-14),(-12,-6)] if lev<2 else [(-19,-14),(-12,-7)]):row(lev,l,r)
    for lev,w in zip(range(6,13),[10,10,10,10,10,12,12]):row(lev,-13-w//2,-13+w//2)
    row(13,-15,-11)
    for lev,w in zip(range(14,22),[6,8,10,10,10,10,6,4]):row(lev,-13-w//2,-13+w//2)
    for lev,l,r in [(8,-23,-18),(9,-24,-18),(10,-23,-18),(11,-22,-18),(12,-21,-18)]:
        old=rows[lev];row(lev,l,r);rows[lev]=old
    for lev,l,r in [(11,-8,-3),(12,-7,-2),(13,-6,-1),(14,-4,-1),(15,-3,0),(16,-3,0),(17,-3,0),(18,-3,1)]:
        old=rows[lev];row(lev,l,r,-10 if lev<14 else -9,4 if lev<14 else 3);rows[lev]=old
    def runs(xs):
        xs=sorted(xs);result=[]
        for x in xs:
            if result and result[-1][1]==x:result[-1]=(result[-1][0],x+1)
            else:result.append((x,x+1))
        return result
    # All courses have horizontal ties: the visible front is a plate skin
    # over side-stud bricks, and the back uses long, overlapping brick runs.
    holders={}
    for (lev,zz),xs in sorted(vox.items()):
        y=-16-24*(lev+1)
        frontxs={xx for xx in xs if (lev,zz-1) not in vox or xx not in vox[(lev,zz-1)]}
        for xx in sorted(frontxs):
            holders[(lev,xx)]=box(a,'87087',xx,zz,y,1,1,cookie)
        for l,r in runs(xs-frontxs):strip(a,l,zz,y,r-l,1,cookie)
        for l,r in runs(frontxs):
            xx=l
            while xx<r:
                n=max(k for k in P1 if k<=r-xx and (r-xx==1 or r-xx-k!=1))
                plate=a.attach(P1[n],to=holders[(lev,xx)].open[0],by=('hole',0),orient=spin((1,0,0),90),color=cookie)
                for i in range(n):front[(lev,xx+i)]=plate.stud[i]
                xx+=n
    # Sloped upper corners round the cookie's baked silhouette.
    for lev,lx,rx in [(20,-330,-190),(21,-310,-210)]:
        for zz in [-180,-140]:
            a.add('3039',pose=move(lx,-16-24*(lev+1),zz) @ spin(UP,-90),color=cookie)
            a.add('3039',pose=move(rx,-16-24*(lev+1),zz) @ spin(UP,90),color=cookie)
    for zz in [-190,-170,-150,-130]:
        a.add('6636',pose=move(-260,-552,zz),color='white' if zz==-190 else cookie)
    # Capped bent fingers connect the palm to the battlement itself.
    for xx in [-2,-1]:
        for yy in [-496,-520,-544]:
            knuckle=box(a,'87087',xx,-7,yy,1,1,cookie)
            a.attach('98138',to=knuckle.open[0],by=('tube',0),color='white')
        box(a,'3005',xx,-5,-536,1,1,cookie)
        box(a,'3024',xx,-5,-544,1,1,cookie)
    a.add('3021',pose=move(-20,-552,-110) @ spin(UP,90),color=cookie)
    for zz in [-130,-110,-90]:a.add('3069b',pose=move(-20,-560,zz),color='white' if zz==-130 else cookie)
    # Piped perimeter, cuffs, and smiling face. Round tiles give icing a soft edge.
    iced=set()
    def ice(lev,x,stem='98138',c='white'):
        if (lev,x) in front and (lev,x) not in iced:
            a.attach(stem,to=front[(lev,x)],by=('tube',0),color=c)
            iced.add((lev,x))
    for lev in range(14,22):
        l,r=rows[lev]
        if lev in [14,21]:
            for x in range(l,r):ice(lev,x)
        else:
            ice(lev,l);ice(lev,r-1)
    for lev in range(2,13):
        for x in ([-19,-15,-12,-8] if lev<6 else [rows[lev][0],rows[lev][1]-1]):ice(lev,x)
    for x in range(-20,-14):ice(1,x)
    for x in range(-12,-6):ice(1,x)
    for lev,x in [(8,-23),(9,-24),(10,-23),(11,-22),(12,-21),(9,-19),(10,-19),(11,-19)]:ice(lev,x)
    for lev,x in [(12,-4),(13,-3),(14,-2),(15,-2),(16,-2),(17,-2),(18,-2),(18,0)]:ice(lev,x)
    # Eyes in sugar-white sockets with chocolate pupils.
    for x in [-16,-11]:
        sp=a.attach('6141',to=front[(18,x)],by=('tube',0),color='white')
        socket=a.attach('18674',to=sp.stud[0],by=('tube',0),color='white')
        a.attach('98138',to=socket.open[0],by=('tube',0),color='black')
    for lev,x in [(16,-16),(15,-15),(15,-14),(15,-13),(15,-12),(16,-11)]:ice(lev,x)
    for x in [-17,-10]:ice(17,x,c='dark pink')
    # Three oversized jewel-like gumdrops.
    for lev,c in [(7,'lime'),(9,'red'),(11,'bright light blue')]:
        sp=a.attach('6141',to=front[(lev,-14)],by=('tube',0),color=c)
        a.attach('30367a',to=sp.stud[0],by=('tube',0),color=c)
    # Toasted studs and freckles add baked texture.
    for lev,x in [(3,-17),(4,-10),(8,-16),(10,-12),(19,-14),(17,-14),(20,-13)]:
        if (lev,x) not in iced:
            a.attach('98138',to=front[(lev,x)],by=('tube',0),color='dark tan')
    # Shoulder passenger placed with both feet over shoulder studs.
    a.add(small_cookie(),pose=move(-110,-352,-150))
    return a

def tower(label,x):
    a=Assembly(label)
    # Seven by eight stud hollow tower. Staggered textured courses and corner quoins.
    for lev in range(18):
        y=-16-24*(lev+1)
        for z in [-5,2]:
            start=x
            if lev%2:
                box(a,'3005',start,z,y,1,1,'light bluish gray');start+=1
            while start+2<=x+7:
                co='dark bluish gray' if (lev*3+int(start))%17==0 else 'light bluish gray'
                box(a,'98283',start,z,y,2,1,co);start+=2
            if start<x+7:box(a,'3005',start,z,y,1,1,'light bluish gray')
        for side in [x,x+6]:
            for z in [-4,-2,0]:
                # Perpendicular masonry courses on each side.
                a.add('98283',pose=move(20*(side+.5),y,20*(z+1)) @ spin(UP,90),color='light bluish gray')
        if lev in [0,6,12,17]:
            # Interior ties make the tower a single practical module.
            strip(a,x+1,-3,y,5,2,'dark bluish gray')
            if lev!=17:box(a,'3022',x+4,-3,y-8,2,2,'dark bluish gray')
    # Floor/cornice ties all four walls.
    for z in range(-5,3,2):strip(a,x,z,-456,7,2,'light bluish gray',True)
    # Continuous parapet with crenels on alternating two-stud blocks.
    for z in ([-5] if label.startswith('West') else [-5,2]):strip(a,x,z,-480,7,1,'light bluish gray')
    for side in [x,x+6]:
        for z in [-4,-2,0]:
            a.add('3004',pose=move(20*(side+.5),-480,20*(z+1)) @ spin(UP,90),color='light bluish gray')
    for z in ([-5] if label.startswith('West') else [-5,2]):
        for xx,w in [(x,2),(x+3,1),(x+5,2)]:
            strip(a,xx,z,-504,w,1,'light bluish gray')
            strip(a,xx,z,-512,w,1,'light bluish gray',True)
    # Side crenels.
    for side in [x,x+6]:
        for z in [-2,0]:box(a,'3005',side,z,-504,1,1,'light bluish gray')
    return a

def milk_vat():
    a=Assembly('Tipping oak milk vat')
    bottom=box(a,'3031',-2,-2,0,4,4,'reddish brown')
    for lev in range(2):
        y=-24*(lev+1)
        for z in [-2,1]:strip(a,-2,z,y,4,1,'reddish brown')
        for x in [-2,1]:
            a.add('3004',pose=move(20*(x+.5),y,0) @ spin(UP,90),color='reddish brown')
    # Milk held visibly within the rim.
    plug=box(a,'3003',-1,-1,-24,2,2,'white')
    box(a,'3003',-1,-1,-48,2,2,'white')
    box(a,'3068b',-1,-1,-56,2,2,'white')
    for z in [-2,1]:strip(a,-2,z,-56,4,1,'dark bluish gray',True)
    for x in [-2,1]:
        a.add('3023',pose=move(20*(x+.5),-56,0) @ spin(UP,90),color='dark bluish gray')
    # A white studded gush attaches to the rim and pours toward the giant.
    lip=a.add('87087',pose=move(-30,-80,-30),color='reddish brown')
    stream=a.attach('3623',to=lip.open[0],by=('hole',0),orient=spin((0,0,1),90) @ spin((1,0,0),90),color='white')
    for target in stream.stud:
        a.attach('6141',to=target,by=('tube',0),color='white')
    return a,bottom.tube[4]

def build():
    a=Assembly('THE MILK AND COOKIES SIEGE')
    # Black display plinth, 48 by 32 studs, with seams bridged by the landscape.
    for x in range(-24,24,8):
        for z in range(-20,12,8):box(a,'41539',x,z,16,8,8,'black')
    for x in range(-24,24,4):
        for z in range(-20,12,4):
            co='dark azure' if z<-10 else 'dark green'
            box(a,'3031',x,z,8,4,4,co)
    # Raised banks, leaving a six-stud water channel in front of the castle.
    for x in range(-24,24,4):
        for z in range(-10,12,2):box(a,'3001',x,z,-16,4,2,'dark green')
    for x in range(-24,24,4):
        for z in [-20,-18]:box(a,'3001',x,z,-16,4,2,'dark green')
    for x in range(-24,24,2):
        for z in range(-16,-10,2):
            box(a,'3068b',x,z,0,2,2,'trans light blue' if (x+z)%6 else 'medium azure')
    # Shoreline blocks and pale ripples.
    for x in range(-24,24,2):
        for z in [-17,-10]:
            if not 6<=x<16 and not (z==-10 and (-20<=x<-14 or -12<=x<-6)):box(a,'3004',x,z,-40,2,1,'dark tan')
    for x,z in [(-20,-14),(-14,-12),(-6,-15),(0,-12),(18,-14),(20,-12)]:
        box(a,'2431',x,z,-8,4,1,'white')
    a.add(giant())
    a.add(tower('West gate tower',-2))
    a.add(tower('East gate tower',17))
    # Independent gateway piers and the three-deep twelve-stud arch.
    for lev in range(7):
        for x in [5,16]:
            for z in [-5,-4,-3]:box(a,'3005',x,z,-16-24*(lev+1),1,1,'light bluish gray')
    for z in [-5,-4,-3]:box(a,'6108',5,z,-256,12,1,'light bluish gray')
    for lev in range(10,15):
        for z in [-5,-4,-3]:
            if lev==12 and z==-5:
                strip(a,5,z,-328,5,1,'light bluish gray')
                holders=[]
                for xx in [10,11]:holders.append(box(a,'87087',xx,z,-328,1,1,'light bluish gray'))
                strip(a,12,z,-328,5,1,'light bluish gray')
                sp=a.attach('3024',to=holders[0].open[0],by=('hole',0),color='blue')
                shield=a.attach('3022',to=sp.stud[0],by=('hole',0),orient=spin((1,0,0),90),color='blue')
                for idx in [0,3]:a.attach('98138',to=shield.stud[idx],by=('tube',0),color='pearl gold')
            else:strip(a,5,z,-16-24*(lev+1),12,1,'light bluish gray')
    for z in [-5,-3]:strip(a,5,z,-384,12,1,'dark bluish gray',True)
    for xx in [5,8,11,14,16]:
        box(a,'3005',xx,-5,-408,1,1,'light bluish gray')
        box(a,'3024',xx,-5,-416,1,1,'light bluish gray')
    # Wood-and-iron portcullis recessed in the open stone arch.
    for x in range(6,16):
        for lev in range(7):
            if x%2==0 and lev not in [2,5]:box(a,'3005',x,-2,-16-24*(lev+1),1,1,'dark brown')
    for lev in [2,5]:strip(a,6,-2,-16-24*(lev+1),10,1,'dark brown')
    # Wooden drawbridge is two studs above the water, anchored at both banks.
    for x in [6,14]:
        for z in [-17,-10]:box(a,'3003',x,z,-40,2,2,'dark bluish gray')
    for z in range(-17,-4,2):
        strip(a,6,z,-48,10,2,'reddish brown',True)
    for z in range(-17,-4):
        for x,w,stem in [(6,4,'2431'),(10,4,'2431'),(14,2,'3069b')]:
            box(a,stem,x,z,-56,w,1,'dark brown' if z%4==0 else 'reddish brown')
    # Low timber edges on the bridge.
    for x in [6,15]:
        for z in [-16,-12,-8]:box(a,'3005',x,z,-80,1,1,'dark brown')
    # Raised working platform gives both guards room around the tipping vat.
    for lev in range(2):
        for z in range(-4,4,2):strip(a,-1,z,-480-24*lev,5,2,'dark bluish gray')
    for xx in [-10,10,30,50,70]:a.add('3460',pose=move(xx,-512,40) @ spin(UP,90),color='dark bluish gray')
    for label,z,rot,sw in [('Captain',-71.25,180,(245,115)),('Milk bearer',91.25,0,(240,120))]:
        fig,foot=guard(label,sw)
        a.add(fig,pose=move(60 if label=='Milk bearer' else 40,-552 if label=='Milk bearer' else -544,z) @ spin(UP,rot))
    a.add('3004',pose=move(50,-536,0) @ spin(UP,-90),color='dark bluish gray')
    base=a.add('3937',pose=move(50,-560,0) @ spin(UP,-90),color='dark bluish gray')
    top=a.attach('3938',to=base.hinge[0],by=('hinge',0),yaw=-60,color='dark bluish gray')
    spacer=a.attach('3024',to=top.open[0],by=('hole',0),orient=top.pose,color='reddish brown')
    vat,ref=milk_vat()
    a.attach(vat,to=spacer.stud[0],by=ref,orient=top.pose)
    # Flags on the far tower, leaving the siege action unobstructed.
    for x in [370,410]:
        p=a.add('3062b',pose=move(x,-536,50),color='pearl gold')
        bar=a.attach('30374',to=p.open[0],by=('post',1),color='black')
        a.attach('2335',to=bar.bar[0],by=('clip',0),slide=25,color='blue')
    # Pebbles and grass across the banks.
    for x,z in [(-22,-7),(-21,3),(-17,6),(-10,5),(-5,8),(3,7),(11,7),(18,7),(22,9),(-21,-19),(-9,-19),(1,-19),(20,-19)]:
        box(a,'4032a',x,z,-24,2,2,'olive green')
        box(a,'98138',x,z,-32,1,1,'dark tan')
    return a

if __name__=='__main__':
    model=build()
    model.write('/work/model.mpd')
    check(model)
    view(model,'/work/preview.png',az=345,el=28,width=1800,height=1300)
