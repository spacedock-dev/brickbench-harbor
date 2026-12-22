"""Crossing the winter river — a brick-built historical display diorama."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, parts
import random
from pathlib import Path

PLATES={1:'3024',2:'3023b',3:'3623',4:'3710',6:'3666',8:'3460',10:'4477'}
BRICKS={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}
TILES={1:'3070b',2:'3069b',4:'2431',6:'6636',8:'4162'}

class Grid:
    def __init__(self, model): self.m=model; self.studs={}
    def remember(self,p):
        for c in (*p.stud,*p.open):
            x,y,z=c.at
            if tuple(round(v,5) for v in c.axis)==(0.,1.,0.): self.studs[round(x,5),round(y,5),round(z,5)]=c
        return p
    def put(self,stem,x,y,z,col,rot=ID):
        # y is the underside/support height, not an origin guessed from bounds.
        source=connectors(stem,'hole')[0]
        local=rot(source.at)
        target=self.studs[round(x+local[0],5),round(y,5),round(z+local[2],5)]
        return self.remember(self.m.attach(stem,to=target,by=('hole',0),orient=rot,color=col))
    def row(self,cells,y,col,kind='plate',offset=0):
        table={'plate':PLATES,'brick':BRICKS,'tile':TILES}[kind]
        cells=set(cells)
        while cells:
            x,z=min(cells,key=lambda p:(p[1],p[0]))
            n=1
            while (x+20*n,z) in cells:n+=1
            size=max(k for k in table if k<=n and (offset==0 or k<=offset))
            p=self.put(table[size],x+(size-1)*10,y,z,col(x,z) if callable(col) else col)
            cells.difference_update((x+20*k,z) for k in range(size))


def figure(label,coat='dark blue',pants='tan',hat='2544',head='3626bpa3',seated=False,knee=False,arms=(235,235),torso='973p3u',headturn=0):
    f=Assembly(label)
    if seated:
        hips=f.add('73200b-f2',color=pants); foot=hips.hole[2]
    else:
        hips=f.add('3815b',color=pants)
        right=f.attach('3816c',to=hips.hinge[0],by=('hinge',0),yaw=0,color=pants)
        f.attach('3817c',to=hips.hinge[1],by=('hinge',0),yaw=55 if knee else 0,color=pants)
        foot=right.hole[2]
    body=f.attach(torso,to=hips.fixed[1],by=('fixed',0),color=coat)
    hands=[]
    for stem,j,angle in [('3818',0,arms[0]),('3819',1,arms[1])]:
        a=f.attach(stem,to=body.hinge[j],by=('hinge',0),yaw=angle,color=coat)
        hands.append(f.attach('3820',to=a.hinge[1],by=('hinge',0),color='yellow'))
    h=f.attach(head,to=body.pin[0],by=('socket',0),yaw=headturn,color='yellow')
    f.attach(hat,to=h.open[0],color='black' if hat=='2544' else 'dark brown')
    return f,foot,hands


def flag():
    f=Assembly('Thirteen stripes and starry canton')
    # Thirteen thin courses; a solid blue canton carries eight white stud stars.
    bottom=f.add('60479',pose=move(-20,0,0),color='red')
    full=bottom
    for r in range(1,6):
        full=f.attach('4477',to=full.stud[2] if r==1 else full.stud[0],by=('hole',0),orient=ID,color='white' if r%2 else 'red')
    # Upper seven stripe courses occupy the fly's six studs.
    right=f.attach('3666',to=full.stud[4],by=('hole',0),orient=ID,color='red')
    for r in range(7,13):right=f.attach('3666',to=right.stud[0],by=('hole',0),orient=ID,color='white' if r%2 else 'red')
    for i in range(4):
        b=f.attach('47905',to=full.stud[i],by=('hole',0),orient=ID,color='dark blue')
        f.attach('98138',to=b.open[0],by=('tube',0),color='white')
        f.attach('98138',to=b.open[1],by=('tube',0),color='white')
        b=f.attach('47905',to=b.stud[0],by=('hole',0),orient=ID,color='dark blue')
        f.attach('98138',to=b.open[0],by=('tube',0),color='white')
        f.attach('98138',to=b.open[1],by=('tube',0),color='white')
        f.attach('3024',to=b.stud[0],by=('hole',0),orient=ID,color='dark blue')
    clip=f.attach('60897',to=bottom.stud[0],by=('hole',0),orient=ID,color='red')
    return f,clip.clip[0]


def boat(g,cx,cz,length,width,crew=True):
    m=g.m
    shape=set()
    for i in range(length):
        half=min(width//2,1+min(i,length-1-i))
        for j in range(width//2-half,width//2+half):
            shape.add((cx+20*i-(length-1)*10,cz+20*j-(width-1)*10))
    border={p for p in shape if any((p[0]+dx,p[1]+dz) not in shape for dx,dz in [(20,0),(-20,0),(0,20),(0,-20)])}
    inside=shape-border
    g.row(shape,0,'dark brown')
    g.row(shape,-8,'reddish brown',offset=4)
    g.row(inside,-16,'dark tan',offset=4)
    g.row(border,-16,'dark brown','brick',offset=4)
    # Side-facing studs carry long, slightly varied timber strakes.
    plank_mounts=set()
    if crew:
        for side in [-1,1]:
            for k in range(5):
                x=cx-230+80*k+(60 if side>0 else 0)
                z=cz+side*(width-1)*10
                plank_mounts.add((x,z))
                holder=g.put('87087',x,-40,z,'reddish brown',ID if side<0 else spin(UP,180))
                m.attach('2431',to=holder.open[0],by=('hole',0),orient=(ID if side<0 else spin(UP,180)) @ spin((1,0,0),90),color='dark brown' if k%2==0 else 'reddish brown')
    g.row(border-plank_mounts,-40,'reddish brown','brick',offset=4)
    g.row(border,-64,'dark tan')
    # Cap interrupted for functioning rowlocks.
    locks=[]
    rowxs=[cx+(i-(length-1)/2)*20 for i in ([6,10,14,18] if crew else [5,10])]
    for x in rowxs:
        for sign in [-1,1]:
            z=cz+sign*(width-1)*10
            p=g.put('15712',x,-72,z,'dark brown')
            locks.append((p,sign))
    cap=border-{(x,cz+sign*(width-1)*10) for x in rowxs for sign in [-1,1]}
    g.row(cap,-72,'reddish brown','tile',offset=4)
    for p,sign in locks:
        m.attach('2542',to=p.clip[0],by=('bar',0),orient=spin((1,0,0),90*sign),slide=-12*sign,color='dark tan')
    # Benches run across the hull, seated crew attach through their leg undersides.
    for r,x in enumerate(rowxs):
        for z in [cz-(width-3)*10,cz+(width-3)*10]:g.put('3005',x,-24,z,'reddish brown')
        bench=g.put(PLATES[width-2],x,-48,cz,'reddish brown',spin(UP,90))
        if crew:
            for side in [-1,1]:
                f,foot,_=figure('Rower %d %s'%(r+1,side),coat=['dark tan','dark blue','reddish brown','sand blue'][r],pants='dark brown',hat=['2543','2544','90541','2543'][r],head=['3626bpa3','3626bp41','3626bpa5','3626bp35'][r],seated=True,arms=(250,110),torso='973p39' if r%2==0 else '973p3u')
                target=bench.stud.near((x,-56,cz+side*30))
                m.attach(f,to=target,by=foot,orient=ID if side<0 else spin(UP,180))
        else:
            f,foot,_=figure('Distant rower %d'%r,coat='dark blue',pants='dark tan',hat='2544',seated=True,arms=(245,115))
            m.attach(f,to=bench.stud.near((x,-56,cz)),by=foot,orient=spin(UP,90))
    if crew:
        # Broad bow thwart raises the commander's standing foot above the rowers.
        x=cx+180
        for xx in [x-10,x+10]:
            for z in [cz-30,cz-10,cz+10,cz+30]:g.put('3005',xx,-24,z,'reddish brown')
        platform=g.put('3020',x,-48,cz,'dark tan',spin(UP,90))
        f,foot,hands=figure('Commander with raised knee',coat='blue',pants='tan',knee=True,arms=(225,235),torso='973pw1',head='3626bp05',headturn=-25)
        m.attach(f,to=platform.stud.near((x,-56,cz-10)),by=foot,orient=spin(UP,90))
        # Flag bearer immediately aft of the commander.
        f,foot,hands=figure('Continental flag bearer',coat='dark blue',pants='tan',arms=(215,180),torso='973p3u',head='3626bpa5')
        bearer=m.attach(f,to=g.studs[(cx+110,-24,cz+10)],by=foot,orient=ID)
        # The flagstaff is physically gripped by the soldier's raised hand.
        grip=bearer.connector(hands[0].clip[0])
        pole=m.attach('6076',to=grip,by=('bar',0),align=((0,0,1),grip.axis),color='black')
        panel,join=flag()
        m.attach(panel,to=pole.bar[1],by=join,orient=pole.pose @ spin((1,0,0),-90),slide=-48,color='red')
        # Supplies secured in the stern.
        for z in [cz-40,cz+40]:
            b=g.put('3941',cx-220,-24,z,'dark brown')
            g.put('4032a',cx-220,-48,z,'dark tan')
    # Individual deck planks fit around the benches, supplies and standing feet.
    reserved={(x,cz+side*(width-3)*10) for x in rowxs for side in [-1,1]}
    if crew:
        reserved|={(cx+180+dx,cz+dz) for dx in [-10,10] for dz in [-30,-10,10,30]}
        reserved|={(cx+110,cz+10),(cx+130,cz+10)}
        reserved|={(cx-220+dx,cz+dz) for dx in [-10,10] for dz in [-50,-30,30,50]}
    g.row(inside-reserved,-24,lambda x,z:'dark tan' if int((z-cz)/10)%4 else 'reddish brown','tile',offset=4)
    return shape


def build():
    m=Assembly('Crossing the winter river')
    g=Grid(m)
    rng=random.Random(1776)
    # Two interlocked plate courses form a thin black-framed 56 x 36 display base.
    for ix in range(7):
        for iz in range(6):
            g.remember(m.add('3036',pose=move(-480+ix*160,8,-300+iz*120),color='black'))
    # Underside runners stitch the large plates across their shared seams.
    for x in [-400,400]:
        for z in [-120,120]:
            m.add('3034',pose=move(x,16,z) @ spin(UP,90),color='black')
    # Upper plates bridge the seams in both directions.
    for iz in range(9):
        for start,n in [(0,4),(4,8),(12,8),(20,8),(28,8),(36,8),(44,8),(52,4)]:
            g.put('3031' if n==4 else '3035',-550+start*20+(n-1)*10,8,-350+iz*80+30,'black')
    main=boat(g,80,-60,32,10,True)
    small=boat(g,-340,160,16,6,False)
    occupied=main|small
    # Ice floes have irregular stepped silhouettes, layered icy edges and angular snow caps.
    ice=set()
    patches=[(430,-170,5,3),(450,-10,5,3),(-450,210,5,3),(-290,270,5,3),(-90,270,5,3),(170,290,6,2),(450,210,5,4),(470,30,4,3),(330,-110,7,4),(90,-230,7,4),(-130,-290,5,3),(-490,-50,3,3),(-230,-30,3,2)]
    for px,pz,w,h in patches:
        cells={(px+20*i,pz+20*j) for i in range(w) for j in range(h) if not ((i in [0,w-1]) and (j in [0,h-1]))}
        cells-=occupied|ice
        g.row(cells,0,'light aqua',offset=4)
        g.row(cells,-8,'white',offset=3)
        ice|=cells
        for x,z in sorted(cells):
            if rng.random()<.22:g.put('54200',x,-16,z,'white',spin(UP,rng.choice([0,90,180,270])))
            else:g.put('3070b',x,-16,z,'white')
    # Dark water tile strokes follow the river's flow, leaving individual fragmented chips.
    allcells={(20*i-550,20*j-350) for i in range(56) for j in range(36)}
    water=allcells-occupied-ice
    def watercolor(x,z):
        if x in [-550,550] or z in [-350,350]:return 'black'
        return rng.choices(['dark blue','black','dark turquoise','sand blue'],[74,19,6,1])[0]
    g.row(water,0,watercolor,'tile',offset=4)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=25,el=30,width=1600,height=1000)
    view(model,out/'back.png',az=210,el=32,width=1600,height=1000)
