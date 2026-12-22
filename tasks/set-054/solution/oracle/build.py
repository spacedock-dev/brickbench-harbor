"""A suburban fire vignette: 'The Quiet Lawn'.
Native LDraw coordinates, with a reinforced display base and connected smoke sculpture.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

X=(1,0,0)
Z=(0,0,1)

class Grid:
    """Place horizontal parts by their bottom stud footprint, always using a real mate."""
    def __init__(self, model):
        self.model=model
        self.studs={}
    def record(self, p):
        for typ in ('stud','open'):
            for c in getattr(p,typ):
                x,y,z=c.at
                if abs(x/20-round(x/20))<1e-7 and abs(z/20-round(z/20))<1e-7 and abs(c.axis[1]-1)<1e-7:
                    self.studs[(round(x/20),round(z/20),round(y,6))]=c
        return p
    def put(self, stem, col, x, z, bottom, orient=ID, ground=False):
        hs=list(connectors(stem,'hole'))+list(connectors(stem,'tube'))
        vertical=[c for c in hs if orient.dir(c.axis)[1]>0.999]
        maxy=max(orient(c.at)[1] for c in vertical)
        hs=[c for c in vertical if abs(orient(c.at)[1]-maxy)<1e-7]
        minx=min(orient(c.at)[0] for c in hs)
        minz=min(orient(c.at)[2] for c in hs)
        tx=x*20-minx; tz=z*20-minz
        for c in hs:
            cx,cy,cz=orient(c.at)
            k=(round((tx+cx)/20),round((tz+cz)/20),round(bottom,6))
            if abs((tx+cx)/20-k[0])<1e-7 and abs((tz+cz)/20-k[1])<1e-7 and k in self.studs:
                p=self.model.attach(stem,to=self.studs[k],by=c,orient=orient,color=col)
                return self.record(p)
        if not ground:
            raise RuntimeError(f'No support for {stem} at {x,z,bottom}')
        p=self.model.add(stem,pose=move(tx,bottom-maxy,tz)@orient,color=col)
        return self.record(p)
    def at(self,x,z,y):
        return self.studs[(x,z,round(y,6))]


def girl():
    fig=Assembly('girl_with_a_knowing_smile')
    legs=fig.add('41879b',color='dark blue')
    torso=fig.attach('973p9c',to=legs.fixed[0],by=('fixed',0),color='bright light blue')
    for stem,shoulder,swing in [('3818',0,150),('3819',1,210)]:
        arm=fig.attach(stem,to=torso.hinge[shoulder],by=('hinge',0),yaw=swing,color='bright light blue')
        fig.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    head=fig.attach('3626cp85',to=torso.pin[0],by=('socket',0),yaw=-30,color='light nougat')
    fig.attach('4530',to=head.open[0],by=('hole',0),color='reddish brown')
    return fig,legs.hole[0]


def build():
    """Return the complete connected 661-piece display scene."""
    m=Assembly('The_Quiet_Lawn')
    g=Grid(m)
    # Two cross-laminated layers: no loose baseplates, including the display rim.
    for z in range(0,32,4):
        for x in range(0,40,8):
            g.put('3035','black',x,z,8,ground=True)
    zs=[(0,2)]+[(z,4) for z in range(2,30,4)]+[(30,2)]
    xs=[(0,4)]+[(x,8) for x in range(4,36,8)]+[(36,4)]
    for z,d in zs:
        for x,w in xs:
            stem={(4,2):'3020',(8,2):'3034',(4,4):'3031',(8,4):'3035'}[(w,d)]
            g.put(stem,'black',x,z,0)
    # Lawn: staggered green plates give alternating mowing strips.
    for z in range(0,32,2):
        for x in range(0,40,4):
            rim=x==0 or x==36 or z==0 or z==30
            col='dark green' if rim else ('green' if (z//4)%2 else 'bright green')
            if 4<=x<=20 and 4<=z<=14:col='dark bluish gray'
            g.put('3020',col,x,z,-8)
    lawn=-16
    # Smooth charcoal frame on all four edges.
    for x in range(0,40,4):
        for z in (0,31):g.put('2431','black',x,z,lawn)
    for z in range(1,29,4):
        for x in (0,39):g.put('2431','black',x,z,lawn,spin(UP,90))
    for x in (0,39):g.put('3069b','black',x,29,lawn,spin(UP,90))

    # Stone foundation, continuous around the house footprint.
    def line_x(x0,x1,z,bottom,col,skip=(),holders=None):
        holders=holders or {}
        x=x0
        while x<=x1:
            if x in skip:x+=1;continue
            if x in holders:
                p=g.put('87087',col,x,z,bottom,holders[x][0])
                holders[x][1].append(p)
                x+=1;continue
            avail=0
            while x+avail<=x1 and x+avail not in skip and x+avail not in holders:avail+=1
            n=4 if avail>=4 else 2 if avail>=2 else 1
            g.put({1:'3005',2:'3004',4:'3010'}[n],col,x,z,bottom)
            x+=n
    def line_z(z0,z1,x,bottom,col,skip=(),holders=None):
        holders=holders or {}
        z=z0
        while z<=z1:
            if z in skip:z+=1;continue
            if z in holders:
                p=g.put('87087',col,x,z,bottom,holders[z][0])
                holders[z][1].append(p)
                z+=1;continue
            avail=0
            while z+avail<=z1 and z+avail not in skip and z+avail not in holders:avail+=1
            n=4 if avail>=4 else 2 if avail>=2 else 1
            g.put({1:'3005',2:'3004',4:'3010'}[n],col,x,z,bottom,spin(UP,90))
            z+=n
    line_x(3,20,4,lawn,'dark bluish gray')
    line_x(3,20,15,lawn,'dark bluish gray')
    line_z(5,14,3,lawn,'dark bluish gray')
    line_z(5,14,20,lawn,'dark bluish gray')
    foundation=-40
    front_shutters=[];side_shutters=[];left_shutters=[]
    door=g.put('60596','white',10,15,foundation)
    # Six brick courses, with genuine openings.
    for r in range(6):
        bottom=foundation-r*24
        if r==1:
            for x in (5,16):g.put('60594','white',x,15,-64)
            for x in (6,14):g.put('60594','white',x,4,-64)
            for x in (3,20):g.put('60594','white',x,8,-64,spin(UP,90))
        frontskip=set(range(10,14))
        backskip=set()
        sideskip=set()
        if 1<=r<=3:
            frontskip.update(range(5,9));frontskip.update(range(16,20))
            backskip.update(range(6,10));backskip.update(range(14,18))
            sideskip.update(range(8,12))
        hf={x:(spin(UP,180),front_shutters) for x in (4,9,15,20)} if r==2 else {}
        hr={z:(spin(UP,90),side_shutters) for z in (7,12)} if r==2 else {}
        hl={z:(spin(UP,-90),left_shutters) for z in (7,12)} if r==2 else {}
        line_x(3,20,15,bottom,'white',frontskip,hf)
        line_x(3,20,4,bottom,'white',backskip)
        line_z(5,14,20,bottom,'white',sideskip,hr)
        line_z(5,14,3,bottom,'white',sideskip,hl)
    # Window frames are empty, allowing the fire to show through.
    # Hinged blue front door.
    m.attach('60623',to=door.hinge[0],by=('hinge',0),yaw=0,color='dark blue')
    # Long smooth blue shutters mounted on side studs.
    for p in front_shutters:
        m.attach('2431',to=p.open[0],by=('hole',2),orient=spin(X,-90)@spin(UP,90),color='dark blue')
    for p in side_shutters:
        m.attach('2431',to=p.open[0],by=('hole',2),orient=spin(Z,90),color='dark blue')
    for p in left_shutters:
        m.attach('2431',to=p.open[0],by=('hole',2),orient=spin(Z,-90),color='dark blue')
    # White eaves / roof deck, overhanging by one stud.
    walltop=-184
    for z in range(3,17,2):
        g.put('4282','white',2,z,walltop)
        g.put('3020','white',18,z,walltop)
    deck=-192
    # White gables tucked between the two slopes; open attic concealed by the roof.
    for r,za,zb in [(0,6,13),(1,8,11)]:
        for x in (3,20):line_z(za,zb,x,deck-r*24,'white')
    # Three rows of 33-degree slopes per side. Each row overlaps and attaches to the previous row.
    roof=[]
    for r in range(3):
        for x in range(2,22,4):
            col='black' if (x//4+r)%4 else 'dark bluish gray'
            if (r,x) not in ((1,2),(2,6),(2,10),(2,14)):
                roof.append(g.put('3297',col,x,3+r*2,deck-r*24))
            if (r,x) not in ((1,2),(2,18)):
                roof.append(g.put('3297',col,x,14-r*2,deck-r*24,spin(UP,180)))
    ridge=-264
    for x in range(2,22,4):
        g.put('3020','black',x,9,ridge)
        if x not in (10,14,18):g.put('87079','black',x,9,ridge-8)

    # A slate front path and two broad porch steps.
    for z in range(18,29,2):
        for x in (10,12):g.put('3068b','light bluish gray',x,z,lawn)
    for z in (16,17):
        g.put('3710','dark bluish gray',10,z,lawn)
    g.put('3020','light bluish gray',10,16,-24)
    for x in (10,12):g.put('3068b','light bluish gray',x,16,-32)

    # Window fire, with several lengths and planes rather than a flat row of flames.
    def fire(x,z,bottom,long=False,yaw=0,col='trans orange'):
        pedestal=g.put('3062b','trans orange',x,z,bottom)
        return m.attach('85959' if long else '6126b',to=pedestal.open[0],by=('post',0),
                        orient=spin(UP,yaw)@(ID if long else spin(X,90)),color=('orange' if col=='trans orange' else 'bright light orange'))
    window_fires=[(5,16,False,10,'trans yellow'),(7,16,True,30,'trans orange'),
                  (8,17,False,-10,'trans orange'),(16,16,True,-20,'trans orange'),
                  (18,16,False,0,'trans yellow'),(19,17,False,15,'trans orange')]
    for x,z,long,turn,col in window_fires:
        g.put('3005','trans orange',x,z,lawn)
        g.put('3005','trans orange',x,z,-40)
    for x in (5,16):g.put('3710','white',x,16,-64)
    for x,z,long,turn,col in window_fires:
        fire(x,z,-72 if z==16 else -64,False,0,col)
    # Side window flames, seen from the three-quarter presentation view.
    for z,long,col in [(8,False,'trans yellow'),(10,True,'trans orange'),(12,False,'trans orange')]:
        for bottom in (lawn,-40):g.put('3005','trans orange',22,z,bottom)
        fire(22,z,-64,False,90,col)
    # Roof inferno: studded holders on the seams and ridge.
    for x,z,bottom,long,turn,col in [(4,5,-216,False,10,'trans orange'),(10,7,-240,True,-10,'trans orange'),
        (12,9,-272,True,20,'trans orange'),(16,10,-272,False,-20,'trans yellow'),
        (19,12,-240,True,30,'trans orange'),(5,14,-216,False,0,'trans yellow')]:
        fire(x,z,bottom,long,turn,col)

    # Connected, faceted smoke billows drift upward in three staggered columns.
    for plume,(x,z,bottom,levels) in enumerate([(7,7,-240,4),(15,7,-240,3),(18,10,-272,3)]):
        for k in range(2):g.put('3062b','dark bluish gray',x,z,bottom-k*24)
        target=g.at(x,z,bottom-48)
        if plume in (0,2):
            bridge=m.attach('3710',to=target,by=('hole',3),orient=spin(UP,90),color='dark bluish gray')
            target=bridge.stud[0]
        if plume==2:
            bridge=m.attach('3623',to=target,by=('hole',0),orient=ID,color='dark bluish gray')
            target=bridge.stud[2]
        if plume==1:
            spacer=m.attach('3005',to=target,by=('hole',0),orient=ID,color='dark bluish gray')
            target=spacer.stud[0]
        spacer=m.attach('6141',to=target,by=('tube',0),orient=ID,color='dark bluish gray')
        target=spacer.stud[0]
        for level in range(levels):
            tone='dark bluish gray' if level<2 else 'light bluish gray'
            billow=m.attach('30294c01',to=target,by=('tube',1),orient=spin(UP,(level%2)*90),color=tone)
            if level<levels-1:
                bridge=m.attach('3794b',to=billow.stud[2],by=('hole',0),orient=ID,color=tone)
                target=bridge.open[0]
            else:
                m.attach('30367a',to=billow.stud[0],by=('hole',0),orient=ID,color=tone)
    # Fine smoke curls join the flame zone to the larger gray billows.
    for x,z,bottom in [(2,5,-216),(12,7,-240),(20,10,-272)]:
        holder=g.put('3062b','dark bluish gray',x,z,bottom)
        m.attach('68547',to=holder.open[0],by=('post',0),orient=ID,color='dark bluish gray')
    # Larger tongues rise in front of the window openings.
    for x,z,turn in [(6,18,0),(17,18,0),(23,9,90)]:
        fire(x,z,lawn,True,turn,'trans orange')

    # Picket fencing and finial posts make the lawn unmistakably suburban.
    for x in range(3,35,4):g.put('33303','white',x,2,lawn)
    for z in range(3,23,4):g.put('33303','white',37,z,lawn,spin(UP,90))
    for x,z in [(2,2),(37,2),(37,23)]:
        g.put('3005','white',x,z,lawn)
        g.put('3005','white',x,z,-40)
        g.put('4589','white',x,z,-64)
    # Slim raised flower borders, with small rounded shrubs and varied petals.
    for z in range(5,20,2):
        g.put('3022','reddish brown',33,z,lawn)
    for i,z in enumerate(range(6,20,3)):
        leaf=m.attach('4728',to=g.at(34,z,-24),by=('tube',0),orient=ID,color='dark green')
        blossom=m.attach('24866',to=leaf.open[0],by=('tube',0),orient=ID,
                         color=['yellow','white','bright pink'][i%3])
        m.attach('98138',to=blossom.open[0],by=('tube',0),orient=ID,color='yellow')
    # A quieter bed beside the path, comfortably clear of the burning facade.
    for x in (4,6):g.put('3020','reddish brown',x,25,lawn,spin(UP,90))
    for i,(x,z) in enumerate([(4,25),(6,25),(4,28),(6,28)]):
        leaf=m.attach('4728',to=g.at(x,z,-24),by=('tube',0),orient=ID,color='dark green')
        m.attach('24866',to=leaf.open[0],by=('tube',0),orient=ID,color='white' if i%2 else 'yellow')
    for x,z in [(25,4),(30,4),(35,25),(3,21),(8,29)]:
        m.attach('15279',to=g.at(x,z,lawn),by=('tube',0),orient=spin(UP,35),color='dark green')
    # A compact post-box beside the footpath.
    for y in (lawn,-40):g.put('3003','reddish brown',16,27,y)
    box=g.put('4345bp03','red',16,27,-64)
    m.attach('4346p03',to=box.hinge[0],by=('hinge',0),color='red')

    # Girl on open lawn: body faces away, head turns farther across the garden.
    fig,foot=girl()
    m.attach(fig,to=g.at(29,24,lawn),by=foot,orient=spin(UP,180))
    scene=Assembly('The_Quiet_Lawn_Display')
    scene.add(m,pose=spin(UP,240))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=30,el=23,width=1600,height=1100)
