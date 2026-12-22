"""Wonderland: Too Large for the Little House — a stud-built display diorama."""
from brickagent import Assembly, ID, UP, move, spin, check, view

BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(2,2):'3003',(3,2):'3002',(4,2):'3001'}
PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(2,2):'3022',(3,2):'3021',(4,2):'3020',(8,4):'3035',(8,6):'3036'}

class Builder:
    def __init__(self):
        self.m=Assembly('Wonderland - Too Large for the Little House')
        self.studs={}
        self.features={}
    def register(self,p):
        for c in (*p.stud,*p.open):
            xyz=tuple(round(v,5) for v in c.at)
            if tuple(round(v,4) for v in c.axis)==(0.,1.,0.):self.studs[xyz]=c
    def rect(self,x,z,w,d,h,col,plate=False):
        stem=(PLATES if plate else BRICKS)[w,d]
        tall=1 if plate else 3
        center=((x+(w-1)/2)*20,-(h+tall)*8,(z+(d-1)/2)*20)
        support=None; source=None
        from brickagent import connectors
        for c in connectors(stem,'hole'):
            pos=(round(center[0]+c.at[0],5),round(center[1]+c.at[1],5),round(center[2]+c.at[2],5))
            if pos in self.studs: support=self.studs[pos];source=(c.type,int(c.address.split('[')[1][:-1]));break
        if support is not None:p=self.m.attach(stem,to=support,by=source,orient=ID,color=col)
        else:p=self.m.add(stem,pose=move(*center),color=col)
        self.register(p)
        return p
    def layer(self,cells,k,plate=False):
        cells=dict(cells); sizes=[(4,2),(3,2),(2,2),(4,1),(3,1),(2,1),(1,1)]
        # Reverse the packing direction on successive courses to bond their seams.
        course=int(k)//3
        sx=-1 if course%2 else 1
        sz=-1 if course%4 in (2,3) else 1
        while cells:
            x,z=min(cells,key=lambda v:(v[1]*sz,v[0]*sx))
            col=cells[x,z]
            for w,d in sizes:
                if all(cells.get((x+sx*i,z+sz*j))==col for i in range(w) for j in range(d)):
                    p=self.rect(min(x,x+sx*(w-1)),min(z,z+sz*(d-1)),w,d,k,col,plate)
                    for i in range(w):
                        for j in range(d):del cells[x+sx*i,z+sz*j]
                    break
    def side(self,x,z,k,key,col='light nougat',yaw=0):
        pose=move(x*20,-(k+1)*24,z*20)@spin(UP,yaw)
        p=self.m.add('87087',pose=pose,color=col);self.register(p);self.features[key]=p
        return p

def build():
    b=Builder();m=b.m
    # Two overlapping plate courses tie the black display plinth into one rigid base.
    for z in range(-17,15,4):
        for x in range(-21,19,8): b.rect(x,z,8,4,-2,'black',True)
    terrain={}
    for x in range(-21,19):
        for z in range(-17,15):
            col='dark green' if x in (-21,18) or z in (-17,14) else 'sand green'
            if abs(x)<10 and -6<=z<=8:col='tan'
            if -2<=x<=1 and z<-6:col='light bluish gray'
            terrain[x,z]=col
    b.layer(terrain,-1,True)
    # Sculptural volume: timber cottage, dress, stockings, and head are bonded course by course.
    for k in range(21):
        c={}
        def box(x0,x1,z0,z1,col):
            for x in range(x0,x1+1):
                for z in range(z0,z1+1):c[x,z]=col
        # Ballooning skirt; white apron and blue bodice.
        if k<10:
            radius=[4,5,6,6,6,6,5,5,4,4][k]
            for x in range(-radius,radius+1):
                for z in range(-4,6):
                    if abs(x)==radius and z in (-4,5):continue
                    c[x,z]='medium blue' if x<0 else 'blue'
            for x in range(-3,4):c[x,-4]='white'
            if k==6:
                c[6,-3]='blue';c[-6,-3]='medium blue'
        if 9<=k<=11:
            box(-4,4,-2,4,'medium blue')
            box(-2,2,-3,-3,'white')
            if k<11:box(-6,6,0,2,'medium blue')
        if k in (11,12):box(-2,2,-2,2,'light nougat')
        # Bent stockinged legs run out through two torn openings in the front wall.
        if k<=4:
            for cx in (-4,4):
                if k==0:
                    box(cx-1,cx+1,-15,-10,'black')
                elif k==1:
                    box(cx-1,cx+1,-14,-10,'black')
                    box(cx-1,cx+1,-11,-8,'white')
                elif k==2:
                    box(cx-1,cx+1,-12,-5,'white')
                elif k==3:
                    box(cx-1,cx+1,-11,-3,'white')
                elif k==4:
                    box(cx-1,cx+1,-8,-3,'white')
        # Arms emerge at the same height through opposite cottage windows.
        if k in (6,7):
            for sign in (-1,1):
                for x in range(6,15):box(sign*x,sign*x,0,2,'light nougat')
                box(sign*15,sign*15,-1,2,'light nougat')
                if k==6:
                    for zz in (-1,1,3):c[sign*16,zz]='light nougat'
        if 7<=k<=10:
            for sx in (-6,6):
                rr=1 if k<10 else 0
                box(sx-rr,sx+rr,-1,3,'medium blue')
        # Cottage outer walls. Structural corners, sills and braces make the small scale clear.
        if k<10:
            for x in range(-8,9):
                for z in range(-5,8):
                    if x not in (-8,8) and z not in (-5,7):continue
                    if z==-5 and 1<=k<=5 and (2<=abs(x)<=5):continue
                    if abs(x)==8 and 5<=k<=8 and -1<=z<=3:continue
                    if z==-5 and abs(x)<=1 and k<=6:
                        c[x,z]='reddish brown' # narrow central cottage door
                        continue
                    timber=(abs(x)==8 and z in (-5,7)) or k in (0,9) or (z==-5 and (abs(x)==2 or k==6)) or (z==7 and x in (-4,4))
                    if z==-5 and abs(x) in (6,7) and k in (2,3,4):
                        timber=abs(x)==(6 if k==2 else 7)
                    c[x,z]='dark brown' if timber else ('light pink' if (x+z+k)%9 else 'bright pink')
            # White window frames on both sides, with the arms visible through their apertures.
            for sx in (-8,8):
                if k in (4,9):
                    for z in range(-2,5):c[sx,z]='white'
                if 5<=k<=8:
                    c[sx,-2]='white';c[sx,4]='white'
            # Torn plaster blocks around the legs, emphasizing the broken walls.
            if k in (5,6):
                for x in (-5,-2,2,5):c[x,-5]='light pink'
        # Head silhouette: jaw, cheeks, forehead and swept blonde hair.
        if 13<=k<=20:
            rr={13:3,14:4,15:4,16:4,17:4,18:4,19:4,20:3}[k]
            for x in range(-rr,rr+1):
                for z in range(-4,5):
                    if abs(x)==rr and z in (-4,4):continue
                    hair=(abs(x)>=3 or z>=2 or k>=19)
                    if k==18 and (x<=-2 or x>=3):hair=True
                    c[x,z]='bright light yellow' if hair else 'light nougat'
            # Long locks frame the face and sit behind her puff sleeves.
        if 10<=k<=18:
            for sx in (-5,5):
                for z in range(-1,5):
                    c[sx,z]='bright light yellow'
        if k in (19,20):box(-4,4,-2,4,'bright light yellow')
        if k==19:
            c[-5,4]='bright light yellow';c[5,4]='bright light yellow'
        # Replace selected face bricks with outward-facing SNOT sockets.
        for xx,zz,kk,key,col in [(-2,-4,16,'eyeL','light nougat'),(2,-4,16,'eyeR','light nougat'),(0,-4,14,'mouth','light nougat'),(-3,-4,15,'cheekL','light nougat'),(3,-4,15,'cheekR','light nougat'),(0,-4,15,'nose','light nougat'),(-2,-4,18,'browL','light nougat'),(2,-4,18,'browR','light nougat'),(-5,-5,7,'braceL','dark brown'),(5,-5,7,'braceR','dark brown'),(0,-5,4,'doorknob','reddish brown'),(0,-4,19,'hairband','bright light yellow'),(-2,4,16,'strandL','bright light yellow'),(2,4,16,'strandR','bright light yellow'),(0,4,11,'backBow','medium blue')]:
            if k==kk:
                c.pop((xx,zz),None)
                b.side(xx,zz,k,key,col,180 if key in ('strandL','strandR','backBow') else 0)
        b.layer(c,k*3)
    # Continuous white headers tie the narrow window-lintel columns to both jambs.
    for sx in (-8,8):
        header=m.attach('3460',to=b.studs[(float(sx*20),-240.,-40.)],by=('hole',0),orient=spin(UP,90),color='white')
        b.register(header)
    # Thin under-arm plate rafts bond the cantilevers and finger roots into the sleeves.
    for sign in (-1,1):
        band={}
        for x in range(7,17):
            for z in range(-1,4):
                if x<=12 and z not in (0,1,2):continue
                band[sign*x,z]='light nougat'
        b.layer(band,17,True)
        # A second plate across the rear finger row closes the last longitudinal seam.
        b.rect(13 if sign==1 else -16,2,4,2,16,'light nougat',True)
    m.attach('2431',to=b.features['hairband'].open[0],by=('post',1),color='black')
    for key in ('strandL','strandR'):
        m.attach('2431',to=b.features[key].open[0],by=('post',1),yaw=90,color='yellow')
    bow=m.attach('3020',to=b.features['backBow'].open[0],by=('tube',1),color='white')
    m.attach('3068b',to=bow.stud[2],by=('hole',0),color='white')
    # Smooth top surfaces for the long arms, stockinged knees, and Mary Jane shoes.
    def curved(stem,x,z,h,col):
        idx=2 if stem=='15068' else 1
        support=b.studs[(float(x*20),float(-h*8),float(z*20))]
        return m.attach(stem,to=support,by=('hole',idx),orient=ID,color=col)
    for sign in (-1,1):
        for a in (9,11,13):
            xx=a if sign==1 else -a-1
            curved('15068',xx,0,24,'light nougat')
        curved('11477',15*sign,0,24,'light nougat')
        for zz in (-1,1,3):
            m.attach('98138',to=b.studs[(float(16*sign*20),-168.,float(zz*20))],by=('tube',0),color='light nougat')
        # The sleeves have a rounded blue crest.
        curved('11477',6*sign,-1,33,'medium blue')
    for cx in (-4,4):
        curved('15068',cx-1,-14,6,'black')
        curved('11477',cx+1,-14,6,'black')
        curved('15068',cx-1,-11,12,'white')
        curved('11477',cx+1,-11,12,'white')
        curved('15068',cx-1,-8,15,'white')
        curved('11477',cx+1,-8,15,'white')
        # Straps across the stockings identify the oversized black shoes.
        m.attach('63864',to=b.studs[(float(cx*20),-72.,-240.)],by=('hole',1),orient=ID,color='black')
    for key,ang in [('braceL',-42),('braceR',42)]:
        m.attach('2431',to=b.features[key].open[0],by=('post',1),yaw=ang,color='dark brown')
    m.attach('6141',to=b.features['doorknob'].open[0],by=('tube',0),color='pearl gold')
    # Eyes: round whites, blue irises and black pupils, fully connected SNOT layers.
    for key in ('eyeL','eyeR'):
        white=m.attach('18674',to=b.features[key].open[0],by=('tube',0),color='white')
        iris=m.attach('6141',to=white.open[0],by=('tube',0),color='medium azure')
        m.attach('98138',to=iris.stud[0],by=('tube',0),color='black')
    for key in ('cheekL','cheekR'):
        m.attach('98138',to=b.features[key].open[0],by=('tube',0),color='light pink')
    m.attach('98138',to=b.features['mouth'].open[0],by=('tube',0),color='dark red')
    m.attach('6141',to=b.features['nose'].open[0],by=('tube',0),color='light nougat')
    for key in ('browL','browR'):
        m.attach('3069b',to=b.features[key].open[0],by=('hole',1),color='tan')
    # Lifted roof: broad eaves, dark red pitched slopes, a contrasting ridge and a chimney.
    # A plate raft rests on and joins to the girl's hair, so the roof really is lifted by her.
    roofcells={(x,z):'dark brown' for x in range(-11,12) for z in range(-6,10)}
    b.layer(roofcells,63,True)
    for level in range(10):
        low=-11+level;high=11-level;h=64+level*3
        # Pair of slopes is repeated along the ridge. Native slope slopes toward -Z.
        for z in range(-6,10,2):
            for side,x,yaw in [('left',low+1,-90),('right',high-1,90)]:
                orient=spin(UP,yaw)
                p=m.add('3039',pose=move(x*20,-(h+3)*8,(z+.5)*20)@orient,color='dark brown' if z==-6 else ('dark red' if (z+level)%7 else 'reddish brown'))
                b.register(p)
        inner={(x,z):('dark brown' if z==-6 and (x==0 or level in (0,3)) else ('light pink' if z==-6 else 'dark red')) for x in range(low+2,high-1) for z in range(-6,10)}
        if level==4:
            inner.pop((0,-6))
            b.side(0,-6,h/3,'atticWindow','dark brown')
        b.layer(inner,h)
    window=m.attach('3960',to=b.features['atticWindow'].open[0],by=('tube',0),color='white')
    spacer=m.attach('6141',to=window.stud[0],by=('tube',0),color='white')
    m.attach('43898',to=spacer.stud[0],by=('tube',0),color='trans light blue')
    b.layer({(x,z):'dark brown' for x in range(-1,2) for z in range(-6,10)},94,True)
    # Small brick chimney at the rear of the raised roof.
    for h in (95,98,101):b.rect(-1,5,2,2,h,'dark bluish gray')
    b.rect(-2,4,4,2,104,'light bluish gray',True)
    b.rect(-2,6,4,2,104,'light bluish gray',True)
    # White Rabbit, in a formal pocket-watch waistcoat. He turns toward the giant girl.
    rabbit=Assembly('The White Rabbit and his pocket watch')
    hips=rabbit.add('3815b',color='white')
    legs=[]
    for stem,i in [('3816',0),('3817',1)]:legs.append(rabbit.attach(stem,to=hips.hinge[i],by=('hinge',0),color='white'))
    torso=rabbit.attach('973p9h',to=hips.fixed[1],by=('fixed',0),color='dark red')
    for arm,i in [('3818',0),('3819',1)]:
        p=rabbit.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=220 if i==0 else 190,color='white')
        rabbit.attach('3820',to=p.hinge[1],by=('hinge',0),color='white')
    head=rabbit.attach('3626bp01',to=torso.pin[0],by=('socket',0),yaw=-15,color='white')
    rabbit.attach('99244',to=head.open[0],by=('tube',0),color='white')
    for x in range(10,14):
        for z in range(-12,-8):
            if (x,z)==(12,-11):
                rabbit_support=b.rect(x,z,1,1,0,'tan',True)
            else:
                m.attach('3070b',to=b.studs[(float(x*20),0.,float(z*20))],by=('hole',0),color='tan')
    m.attach(rabbit,to=rabbit_support.stud[0],by=legs[0].hole[2],orient=spin(UP,215))
    # An oversized golden pocket watch standing beside the rabbit on a studded holder.
    p=b.rect(9,-13,1,1,0,'sand green')
    holder=m.attach('87087',to=p.stud[0],by=('hole',0),color='pearl gold')
    dial=m.attach('98138p2r',to=holder.open[0],by=('tube',0),color='white')
    # A flowerpot lies on its side, plugged into a discreet terrain-coloured SNOT mount.
    b.rect(14,-10,1,1,0,'sand green',True)
    b.rect(14,-10,1,1,1,'sand green',True)
    mount=b.side(14,-10,2/3,'potMount','sand green',90)
    pot=m.attach('7077',to=mount.open[0],by=('hole',0),color='dark orange')
    # Spilled soil and scattered flowers are fastened to the meadow.
    for x,z,col in [(17,-9,'reddish brown'),(17,-11,'reddish brown'),(17,-10,'dark brown'),(15,-12,'reddish brown'),(16,-12,'dark brown'),(14,-13,'bright pink'),(17,-12,'yellow')]:
        s=b.studs[(float(x*20),0.,float(z*20))]
        m.attach('98138',to=s,by=('tube',0),color=col)
    # Low flowering garden clumps stay clear of the dramatic silhouette.
    for x,z in [(-17,-12),(-16,8),(15,9),(-13,-7),(12,12),(-8,11)]:
        support=b.studs[(float(x*20),0.,float(z*20))]
        from brickagent import connectors
        leaf_hole=min(connectors('2423','tube'),key=lambda c:sum(v*v for v in (c.at[0],c.at[2])))
        leaf=m.attach('2423',to=support,by=leaf_hole,yaw=0,color='green')
        stalk=m.attach('3062b',to=leaf.open.near((x*20,-8,z*20)),by=('tube',0),color='green')
        m.attach('99249c01',to=stalk.open[0],by=('post',0),color='bright pink' if x%2 else 'yellow')
    for x,z in [(-18,1),(-15,11),(16,4),(7,12)]:
        m.attach('15279',to=b.studs[(float(x*20),0.,float(z*20))],by=('tube',0),color='green')
    for x in range(-2,2):
        for z in range(-16,-6):
            m.attach('3070b',to=b.studs[(float(x*20),0.,float(z*20))],by=('hole',0),color='light bluish gray' if (x+z)%5 else 'dark bluish gray')
    # Loose broken plaster fragments and timbers on the lawn.
    for x,z,w,col in [(-10,-7,2,'light pink'),(8,-8,2,'bright pink'),(-12,4,3,'dark brown'),(11,4,3,'dark brown')]:
        b.rect(x,z,w,1,0,col,True)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=335,el=22,width=1600,height=1400)
