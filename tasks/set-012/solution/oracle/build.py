"""Biscuit at the Crossroads — a brick-built suburban giant-dog encounter."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, measure, parts, check, view

BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(16,1):'2465',(2,2):'3003',(3,2):'3002',(4,2):'3001'}
PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(8,2):'3034',(4,4):'3031',(6,4):'3032',(8,4):'3035',(12,4):'3029',(12,6):'3028',(16,2):'4282',(16,6):'3027',(16,8):'92438',(16,16):'91405'}
TILES={(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(2,2):'3068b',(4,2):'87079'}

class Builder:
    """Place on exact stud coordinates, recording a real join whenever possible."""
    def __init__(self, name):
        self.a=Assembly(name); self.studs={}
    def put(self, stem, pose=ID, color='red'):
        rotation=type(pose)(pose.rot)
        found=None
        for typ in ('hole','tube','post'):
            for idx,c in enumerate(connectors(stem,typ)):
                key=tuple(round(v,6) for v in pose(c.at))
                t=self.studs.get(key)
                if t is not None and sum(a*b for a,b in zip(pose.dir(c.axis),t.axis))>0.999999:
                    if typ!='post' or t.sub=='open':
                        found=(t,typ,idx);break
            if found: break
        if found:
            t,typ,idx=found
            o=self.a.attach(stem,to=t,by=(typ,idx),orient=rotation,color=color)
        else:
            o=self.a.add(stem,pose=pose,color=color)
        for typ in ('stud','open'):
            for c in getattr(o,typ):
                self.studs[tuple(round(v,6) for v in c.at)]=c
        return o
    def rect(self,i,k,w,d,p,kind='brick',color='red'):
        table={'brick':BRICKS,'plate':PLATES,'tile':TILES}[kind]
        h=3 if kind=='brick' else 1
        if (w,d) in table:
            stem=table[w,d];rot=ID
        elif (d,w) in table:
            stem=table[d,w];rot=spin(UP,90)
        else: raise ValueError((w,d,kind))
        return self.put(stem,move((i+w/2)*20,-(p+h)*8,(k+d/2)*20)@rot,color)
    def fill(self,i,k,w,d,p,kind='brick',color='red'):
        # Interleave courses to tie the sculpted volumes together.
        stride=2 if d%2==0 else 1
        for z in range(k,k+d,stride):
            x=i
            sizes=[2,4] if (p//3)%2 else [4,2]
            while x<i+w:
                remaining=i+w-x
                n=next((s for s in sizes if s<=remaining),1)
                self.rect(x,z,n,stride,p,kind,color);x+=n
    def slope(self,stem,i,k,bottom,color='red',yaw=0):
        # i,k locate the native origin on the half-stud lattice.
        origin = bottom + (3 if stem in ('3039','30363','3045') else 0)
        return self.put(stem,move(i*20,-origin*8,k*20)@spin(UP,yaw),color)


def figure(name,shirt,legs,head,hair,raised=False):
    a=Assembly(name)
    hip=a.add('3815b',color=legs)
    a.attach('3816',to=hip.hinge[0],by=('hinge',0),color=legs)
    a.attach('3817',to=hip.hinge[1],by=('hinge',0),color=legs)
    torso=a.attach(shirt,to=hip.fixed[1],by=('fixed',0),color='white' if raised else 'medium blue')
    hands=[]
    for stem,j,angle in [('3818',0,280 if raised else 180),('3819',1,210 if raised else 180)]:
        arm=a.attach(stem,to=torso.hinge[j],by=('hinge',0),yaw=angle,color='white' if raised else 'medium blue')
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow'))
    h=a.attach(head,to=torso.pin[0],by=('socket',0),color='yellow')
    a.attach(hair,to=h.open[0],color='white' if raised else 'reddish brown')
    if raised:
        a.attach('93160',to=hands[0].clip[0],by=('bar',0),color='tan',slide=0)
    return a


def house(b,x,wall,roof,neighbors=False):
    z=25; w=16; d=12
    # Foundation, front veranda, and staggered entry steps.
    b.fill(x,z,w,d,1,color='light bluish gray')
    b.fill(x,20,16,5,1,color='tan')
    b.fill(x,20,16,5,4,kind='plate',color='reddish brown')
    b.fill(x+5,17,6,2,1,kind='plate',color='light bluish gray')
    b.fill(x+5,18,6,2,2,kind='plate',color='light bluish gray')
    b.fill(x+5,19,6,1,3,kind='plate',color='light bluish gray')
    # Two floors; openings are built into each facade rather than painted on.
    for story,p0 in enumerate((4,23)):
        for j in range(6):
            p=p0+3*j
            # back and side walls
            for off in range(16):
                rear_window=(2<=off<6 or 10<=off<14) and (2<=j<5 if story==0 else 1<=j<4)
                if not rear_window: b.rect(x+off,z+d-1,1,1,p,color=wall)
            for xx in (x,x+15):
                b.rect(xx,z+1,1,4,p,color=wall)
                b.rect(xx,z+5,1,6,p,color=wall)
            for off in range(16):
                door=story==0 and 6<=off<10
                window=(1<=off<5 or 11<=off<15) and (2<=j<5 if story==0 else 1<=j<4)
                if door or window: continue
                b.rect(x+off,z,1,1,p,color=wall)
        if story==0:
            frame=b.put('60596',move((x+8)*20,-(p0+18)*8,(z+.5)*20),'white')
            door=b.a.attach('60616a',to=frame.hinge[0],by=('hinge',0),color='dark blue')
            b.a.attach('98138',to=door.open[0],by=('tube',0),color='pearl gold')
        for off in (1,11):
            bottom=p0+(6 if story==0 else 3)
            win=b.put('3853',move((x+off+2)*20,-(bottom+9)*8,(z+.5)*20),'white')
            # Actual opening glass uses two independently hinged panes.
            for j in (1,3):
                b.a.attach('3854',to=win.hinge[j],by=('hinge',0),yaw=90 if j==1 else -90,color='trans light blue')
        for off in (2,10):
            bottom=p0+(6 if story==0 else 3)
            win=b.put('3853',move((x+off+2)*20,-(bottom+9)*8,(z+d-.5)*20)@spin(UP,180),'white')
            for j in (1,3):
                b.a.attach('3854',to=win.hinge[j],by=('hinge',0),yaw=90 if j==1 else -90,color='trans light blue')
        b.rect(x,z,16,6,p0+18,'plate','white')
        b.rect(x,z+6,16,6,p0+18,'plate','white')
    # Porch posts and a low open railing with a gap at the stairs.
    for off in (0,15):
        for p in range(5,23,3): b.rect(x+off,20,1,1,p,color='white')
    for off in (1,2,3,4,11,12,13,14):
        b.rect(x+off,20,1,1,5,color='white')
    for off in (1,11): b.rect(x+off,20,4,1,8,'plate','white')
    # Slim canopy ties columns into the house, tiled with shallow slopes.
    b.rect(x,20,16,2,23,'plate','white')
    b.rect(x,22,16,2,23,'plate','white')
    for off in range(0,16,2):
        b.slope('30363',x+off+1,23.5,24,roof)
    # Four courses of real 45-degree roof slopes, paired about the ridge.
    b.rect(x,24,16,16,42,'plate',roof)
    b.rect(x-1,24,16,8,43,'plate',roof)
    b.rect(x+15,24,2,8,43,'plate',roof)
    b.rect(x+1,32,16,8,43,'plate',roof)
    b.rect(x-1,32,2,8,43,'plate',roof)
    # Support the inner courses with a stepped solid attic.
    for level in range(4):
        front=24+2*level; back=40-2*level
        if level:
            b.fill(x-1,front,18,back-front,44+3*(level-1),color=roof)
        for off in range(0,18,2):
            b.slope('3039',x+off,front+1.5,44+3*level,roof)
            b.slope('3039',x+off,back-1.5,44+3*level,roof,180)
    b.fill(x-1,31,18,2,56,'tile',roof)
    if neighbors:
        f1=figure('Neighbor in blue','973p9c','dark blue','3626bp01','3901')
        f2=figure('Neighbor in cardigan','973p4m','dark green','3626bp02','20877')
        # Native minifig sole is y=40; both figures face the street.
        b.a.add(f1,pose=move((x+4)*20,-5*8-40,22.5*20+1.25))
        b.a.add(f2,pose=move((x+11)*20,-5*8-40,22.5*20+1.25))


def bevel(b,x,z,w,d,p,col='red'):
    """A continuous bevel, with four native convex corner slopes."""
    b.fill(x+2,z+2,w-4,d-4,p,color=col)
    for xx in range(x+2,x+w-2,2):
        b.slope('3039',xx+1,z+1.5,p,col)
        b.slope('3039',xx+1,z+d-1.5,p,col,180)
    for zz in range(z+2,z+d-2,2):
        b.slope('3039',x+1.5,zz+1,p,col,270)
        b.slope('3039',x+w-1.5,zz+1,p,col,90)
    # The single high stud at each inside corner points toward the center.
    b.slope('3045',x+1.5,z+1.5,p,col,270)
    b.slope('3045',x+w-1.5,z+1.5,p,col)
    b.slope('3045',x+w-1.5,z+d-1.5,p,col,90)
    b.slope('3045',x+1.5,z+d-1.5,p,col,180)
    for xx in range(x+1,x+w-1):
        for zz in range(z+1,z+d-1):
            if x==26 and 31<=xx<33 and 39<=zz<41: continue
            b.rect(xx,zz,1,1,p+3,'tile',col)


def giant_dog(b):
    # Unite overlapping sculptural volumes before packing them with real bricks.
    vox={}
    def volume(x,z,w,d,lo,hi):
        for p in range(lo,hi,3):
            vox.setdefault(p,set()).update((xx,zz) for xx in range(x,x+w) for zz in range(z,z+d))
    for x in (25,34):
        for z in (25,38):
            volume(x,z,5,6,1,4)
            volume(x+1,z+2,4,4,4,34)
    volume(27,28,10,14,31,34)
    volume(26,26,12,16,34,49)
    volume(27,22,10,6,31,46)
    volume(27,15,10,10,22,43)
    volume(28,11,8,7,16,28)
    # A tapered crown unites the skull and nape at the same level.
    volume(28,16,8,10,43,46)
    rounded=[]
    def roundbox(x,z,w,d,lo,hi):
        for p in range(lo,hi,3):
            for xx,zz,yaw in ((x,z,270),(x+w-2,z,0),(x+w-2,z+d-2,90),(x,z+d-2,180)):
                cells={(i,k) for i in range(xx,xx+2) for k in range(zz,zz+2)}
                if cells<=vox[p]:
                    vox[p].difference_update(cells)
                    rounded.append((xx,zz,p,yaw))
    for xx in (26,35):
        for zz in (27,40): roundbox(xx,zz,4,4,4,34)
    roundbox(26,26,12,16,34,49)
    roundbox(27,15,10,10,22,43)
    vox[37].difference_update(((29,15),(34,15)))
    vox[40].difference_update(((27,25),(36,25)))
    vox[31].discard((36,25))
    vox[22].difference_update((xx,zz) for xx in range(30,34) for zz in range(13,17))
    vox[16].difference_update((xx,11) for xx in range(29,35))
    vox[34].difference_update((xx,zz) for xx in range(26,28) for zz in range(38,42))
    rounded=[r for r in rounded if r!=(26,40,34,180)]
    for p,cells in sorted(vox.items()):
        cells=set(cells)
        while cells:
            x,z=min(cells,key=lambda v:(v[1],v[0]))
            options=[(4,2),(3,2),(2,2),(4,1),(3,1),(2,1),(1,1)]
            if (p//3)%2: options=[(2,4),(2,3),(2,2)]+options
            w,d=next((w,d) for w,d in options if all((xx,zz) in cells for xx in range(x,x+w) for zz in range(z,z+d)))
            b.rect(x,z,w,d,p,color='red')
            cells.difference_update((xx,zz) for xx in range(x,x+w) for zz in range(z,z+d))
    from itertools import product
    bounds=measure('3063b')
    for x,z,p,yaw in rounded:
        rot=spin(UP,yaw)
        corners=[rot(v) for v in product(*zip(*bounds))]
        ox=x*20-min(v[0] for v in corners)
        oz=z*20-min(v[2] for v in corners)
        b.put('3063b',move(ox,-(p+3)*8,oz)@rot,'red')
    for pp in (22,23,24): b.rect(30,13,4,4,pp,'plate','red')
    for pp in (34,35,36): b.rect(26,38,2,4,pp,'plate','red')
    for x in (25,34):
        for z in (25,38):
            for xx in range(x,x+5): b.slope('11477',xx+.5,z+1,4,'red')
    bevel(b,26,26,12,16,49)
    # Smooth forehead and a few exposed studs retain the unmistakable LEGO surface.
    for xx in range(28,36):
        for zz in range(16,24):
            if zz==19 and xx in (28,29,34,35): continue
            b.rect(xx,zz,1,1,46,'tile','red')
    for x in range(28,36,2): b.slope('15068',x+1,15,43,'red',180)
    # A softly rounded muzzle crown, clear of the tall skull behind it.
    b.fill(29,12,6,3,28,'plate','red')
    b.fill(29,12,6,3,29,'tile','red')
    for x in range(28,36,2): b.slope('15068',x+1,11,28,'red',180)
    for z in range(12,14,2):
        b.slope('15068',28, z+1,28,'red',90)
        b.slope('15068',36,z+1,28,'red',270)
    for xx in (29,31,33): b.rect(xx,9,2,3,16,color='black')
    for x in range(29,35,2): b.slope('15068',x+1,10,19,'black',180)
    # Big eye whites and offset dark pupils on exact side-stud joins.
    for x in (29,34):
        holder=b.put('87087',move((x+.5)*20,-40*8,15.5*20),'red')
        eye=b.a.attach('4740',to=holder.open[0],by=('tube',0),color='white')
        pupil=b.a.attach('6141',to=eye.open[0],by=('tube',0),color='black')
        b.a.attach('98138p8f',to=pupil.stud[0],by=('tube',0),color='black')
    # Long red ears attach to a bridge above the skull; dark red inner panels add depth.
    for x in (24,37):
        for p in range(28,43,3): b.fill(x,19,3,4,p,color='red')
        b.rect(x if x==24 else 36,19,4,2,43,'plate','red')
        b.fill(x,21,3,2,43,'plate','red')
        bridge=x if x==24 else 34
        b.rect(bridge,19,6,1,46,'plate','red')
        # Two-stud overlaps tie the hanging ear to the head without crossing its volume.
        b.rect(x,19,2,4,44,'plate','red')
        b.rect(x+2,19,1,4,44,'plate','red')
        b.fill(x,19,3,4,45,'plate','red')
    # Blue collar with a gold ID tag on a small SNOT mount at the side.
    for xx,yaw,turn,index in ((27,270,-90,2),(36,90,90,1)):
        h=b.put('87087',move((xx+.5)*20,-43*8,25.5*20)@spin(UP,yaw),'blue')
        b.a.attach('2431',to=h.open[0],by=('hole',index),orient=spin((0,0,1),turn),color='blue')
    tag=b.put('87087',move(36.5*20,-34*8,25.5*20)@spin(UP,90),'blue')
    b.a.attach('98138',to=tag.open[0],by=('tube',0),color='pearl gold')
    b.fill(27,24,10,2,46,'plate','blue')
    b.fill(27,24,10,2,47,'tile','blue')
    b.rect(31,39,2,4,52,'plate','red')
    for p,z in ((53,41),(56,42),(59,43)):
        b.fill(31,z,2,2,p,color='red')
    b.slope('30602',32,44,62,'red')


def hotdog_car(b):
    c=Builder('Hot dog vehicle')
    # Two transverse wheel units with a raised floor; all four tyres stand clear.
    for ax in (3,13):
        for z,yaw in ((1,270),(5,90)):
            mount=c.put('4488',move(ax*20,-30,z*20)@spin(UP,yaw),'black')
            rim=c.a.attach('6014b',to=mount.hinge[0],by=('hinge',0),color='light bluish gray')
            c.a.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
    c.fill(0,0,16,6,3.75,'plate','black')
    # Rounded yellow bread: curved shoulders, a recessed brown sausage, and round ends.
    c.fill(2,0,12,6,4.75,color='yellow')
    for xx in (1,14):
        c.fill(xx,1,1,4,4.75,color='yellow')
        for zz in (0,5): c.rect(xx,zz,1,1,4.75,color='trans red' if xx==1 else 'trans yellow')
    c.fill(1,2,14,2,7.75,'plate','yellow')
    for x in range(1,15,2):
        c.slope('15068',x+1,1,7.75,'yellow')
        c.slope('15068',x+1,5,7.75,'yellow',180)

    # A central flat sausage section is the driver's actual roof.
    c.fill(6,2,2,2,8.75,color='reddish brown')
    c.rect(5,3,1,1,8.75,color='reddish brown')
    c.rect(8,3,1,1,8.75,color='reddish brown')
    c.fill(5,2,4,2,11.75,'plate','reddish brown')
    c.fill(5,2,4,2,12.75,'tile','reddish brown')
    # Cylindrical sausage sections grow from the roof's SNOT end bricks.
    for x,yaw,n in ((5.5,270,4),(8.5,90,5)):
        holder=c.put('87087',move(x*20,-11.75*8,50)@spin(UP,yaw),'reddish brown')
        orient=spin((0,0,1),-90 if yaw==270 else 90)
        sausage=c.a.attach('3941',to=holder.open[0],by=('hole',0 if yaw==270 else 2),orient=orient,color='reddish brown')
        for j in range(n-1):
            sausage=c.a.attach('3941',to=sausage.stud[0 if yaw==270 else 2],by=('hole',0 if yaw==270 else 2),orient=orient,color='reddish brown')
        c.a.attach('30367c',to=sausage.stud[0 if yaw==270 else 2],by=('hole',0 if yaw==270 else 2),orient=orient,color='reddish brown')
    # Lamps and bun sesame studs on the outside shoulders.
    driver=figure('Driver offering a dog biscuit','973pc8','dark blue','3626bp01','98381',True)
    c.a.add(driver,pose=move(140,-13.75*8-40,61.25))
    # Tyres have y=0 at their lowest point; the intersection tiles are at y=-8.
    b.a.add(c.a,pose=move(24*20,-8,90))


def garden(b,x,z,length=10):
    # Compact beds with colorful flowers; restrained so the red dog stays dominant.
    for dx in range(0,length,2):
        b.rect(x+dx,z,2,2,1,color='dark tan')
        b.rect(x+dx,z,2,2,4,'plate','dark green')
        for j in (0,1):
            stem=b.put('6141',move((x+dx+j+.5)*20,-6*8,(z+.5)*20),'green')
            b.a.attach('24866',to=stem.stud[0],by=('tube',0),color='yellow' if dx%4 else 'bright pink')


def build():
    b=Builder('Biscuit at the Crossroads')
    # Twelve full-size plates, with a surface that bridges the seams.
    for x in range(0,64,16):
        for z in range(0,48,16): b.rect(x,z,16,16,-1,'plate','dark bluish gray')
    # Road across the foreground and between the houses, with pale pavements and lawns.
    for z in range(0,48,2):
        for x in range(0,64,4):
            road=z<16 or 20<=x<44
            sidewalk=z in (16,18) or x in (16,44)
            col='dark bluish gray' if road else 'light bluish gray' if sidewalk else 'green'
            # Dog feet, houses and landscaping sit on studded surface.
            kind='plate' if z>=16 else 'tile'
            if 16<=z<=20 and 20<=x<24 and z not in (16,18): kind='tile'
            
            b.rect(x,z,4,2,0,kind,col)
    # White zebra stripes and dotted yellow centerline leave an open intersection.
    for x in range(2,20,3): b.rect(x,10,2,4,1,'tile','white')
    for x in range(45,63,3): b.rect(x,10,2,4,1,'tile','white')
    for x in range(0,64,6):
        if 22<=x<=40: continue
        b.rect(x,6,4,1,1,'tile','yellow')
    for z in range(18,48,6): b.rect(31,z,2,4,1,'tile','yellow')
    house(b,1,'medium blue','dark blue',True)
    house(b,47,'tan','dark orange')
    giant_dog(b)
    hotdog_car(b)
    garden(b,2,17,4); garden(b,13,17,2)
    garden(b,48,17,4); garden(b,59,17,4)
    # A printed stop sign makes the suburban crossing unambiguous.
    pole=b.put('30256',move(45*20,-16,17*20),'light bluish gray')
    b.a.attach('30260p01',to=pole.bar[0],by=('clip',0),orient=ID,slide=35,color='white')
    for xx in (2,6,10,50,54,58):
        b.put('33303',move((xx+2)*20,-56,44.5*20),'white')
    # Mailbox and a bicycle knocked over beside it, at the corner by the porch.
    for p in range(1,10,3): b.rect(16,17,2,2,p,color='white')
    box=b.put('4345bp03',move(17*20,-16*8,18*20),'blue')
    b.a.attach('4346p03',to=box.hinge[0],by=('hinge',0),color='blue')
    b.rect(16,17,2,2,16,'tile','blue')
    # This tube's 10.62-degree rake sets the clip's rotation in the pavement plane.
    support=b.rect(23,17,1,1,1,color='dark bluish gray')
    clamp=b.a.attach('15712',to=support.stud[0],by=('hole',0),orient=spin(UP,100.62),color='dark bluish gray')
    bike=Assembly('Fallen bicycle')
    frame=bike.add('4719c01',pose=spin((0,0,1),90),color='red')
    b.a.attach(bike,to=clamp.clip[0],by=frame.bar[4],orient=spin(UP,90))
    return b.a

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=25,el=25,width=1800,height=1200)
