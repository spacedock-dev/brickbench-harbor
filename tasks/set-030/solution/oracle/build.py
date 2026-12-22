"""The Great Circus Roof-Raiser — a brick-built railway vignette.
Native coordinates: X along the train, -Y up, open showcase side at -Z.
"""
from pathlib import Path
from brickagent import Assembly, ID, UP, at, spin, check, view, parts

X=(1,0,0); Z=(0,0,1)
RECT={
 (1,1,'b'):'3005',(2,1,'b'):'3004',(3,1,'b'):'3622',(4,1,'b'):'3010',(6,1,'b'):'3009',(8,1,'b'):'3008',
 (2,2,'b'):'3003',(3,2,'b'):'3002',(4,2,'b'):'3001',(6,2,'b'):'2456',(8,2,'b'):'3007',
 (1,1,'p'):'3024',(2,1,'p'):'3023',(3,1,'p'):'3623',(4,1,'p'):'3710',(6,1,'p'):'3666',(8,1,'p'):'3460',
 (2,2,'p'):'3022',(3,2,'p'):'3021',(4,2,'p'):'3020',(6,2,'p'):'3795',(8,2,'p'):'3034',
 (4,4,'p'):'3031',(6,4,'p'):'3032',(8,4,'p'):'3035',(8,6,'p'):'3036',(10,6,'p'):'3033',(12,6,'p'):'3028',
 (1,1,'t'):'3070b',(2,1,'t'):'3069b',(3,1,'t'):'63864',(4,1,'t'):'2431',(6,1,'t'):'6636',(8,1,'t'):'4162',
 (2,2,'t'):'3068b',(4,2,'t'):'87079'
}

def rect(a,x,z,nx,nz,bottom,kind='p',c='black',stem=None):
    """Place rectangular geometry on a shared integer stud lattice."""
    turn=ID
    if (nx,nz,kind) in RECT:
        s=RECT[nx,nz,kind]
    else:
        s=RECT[nz,nx,kind]; turn=spin(UP,90)
    h=3 if kind=='b' else 1
    return a.add(stem or s,pose=at(x=x+(nx-1)/2,y=-(bottom+h),z=z+(nz-1)/2)@turn,color=c)

def fill(a,x,z,nx,nz,bottom,kind='p',c='black',maxlen=8):
    out=[]
    if nx==1:
        zz=z
        while zz<z+nz:
            n=next(n for n in [8,6,4,3,2,1] if n<=maxlen and n<=z+nz-zz and (n,1,kind) in RECT)
            out.append(rect(a,x,zz,1,n,bottom,kind,c)); zz+=n
        return out
    zz=z
    while zz<z+nz:
        width=2 if nz-zz+z>=2 and kind in ('b','p') else 1
        xx=x
        while xx<x+nx:
            n=next(n for n in [8,6,4,3,2,1] if n<=maxlen and n<=x+nx-xx and ((n,width,kind) in RECT or (width,n,kind) in RECT))
            out.append(rect(a,xx,zz,n,width,bottom,kind,c)); xx+=n
        zz+=width
    return out

def railway_base():
    a=Assembly('01 — ballast, sleepers and museum plinth')
    # A 60 x 16 stud plinth, interlocked by two plate courses.
    for x in range(-34,26,6):
        for z in (-7,1): rect(a,x,z,6,8,-1,'p','black')
    for x in range(-34,26,4):
        for z in range(-7,9,4): rect(a,x,z,4,4,0,'p','dark bluish gray')
    # Continuous frame; dark stone and olive shoulders.
    for z in (-7,8): fill(a,-34,z,60,1,1,'t','black')
    for x in (-34,25): fill(a,x,-6,1,14,1,'t','black')
    for x in range(-33,25):
        for z in (-6,-5,6,7):
            col=['dark bluish gray','light bluish gray','dark tan','olive green'][(x*11+z*3)%4]
            if (x+z)%3==0: rect(a,x,z,1,1,1,'p',col,stem='6141')
            else: rect(a,x,z,1,1,1,'t',col)
    # sleepers perpendicular to the direction of travel, rails at gauge seven studs.
    for x in range(-32,25,2): fill(a,x,-4,1,10,1,'p','dark brown')
    for z in (-3,4): fill(a,-32,z,56,1,2,'t','light bluish gray')
    # Rail fasteners on each sleeper.
    for x in range(-32,24,2):
        for z in (-4,5): rect(a,x,z,1,1,2,'t','dark bluish gray',stem='98138')
    return a

def running_gear(a,x,length,w=8,large=False,wheel_x=None):
    # Axle boxes are seated on the plinth; narrow supports stay behind the wheels.
    wheel_x=wheel_x or [x+1.5,x+length-2.5]
    wheels={-60:[],80:[]}
    for cx in wheel_x:
        lo=int(cx-.5)
        for tx in (lo,lo+1):
            if tx%2: rect(a,tx,0,1,2,1,'p','black')
        rect(a,lo,0,2,2,2,'b','black')
        if large:
            rect(a,lo,0,2,2,5,'p','black'); rect(a,lo,0,2,2,6,'p','black')
            h=10
        else:
            h=8
        box=a.add('3700',pose=at(x=cx,y=-h,z=0),color='black')
        axle=a.attach('3707' if large else '3737',to=box.socket[0],by=('axle',0),orient=spin(UP,90),color='black')
        for zz,ori in [(-60,ID),(80,spin(UP,180))]:
            # Along the same axle, the face of each wheel points outward.
            wheel=a.attach('85489a' if large else '55423',to=axle.axle[0],by=('cross',0),orient=ori,slide=-zz,color='red' if large else 'black')
            wheels[zz].append(wheel)
        # Rise from each axle box to the underframe.
        if not large:
            rect(a,lo,0,2,1,h,'b','black'); rect(a,lo,0,2,1,h+3,'p','black')
        else:
            rect(a,lo,0,2,1,h,'p','black'); rect(a,lo,0,2,1,h+1,'p','black')
    if large:
        loop_contacts=[]
        for zz,ori in [(-60,spin(UP,-90)),(80,spin(UP,90))]:
            pins=[a.attach('2780',to=wh.socket[0],by=('pin',0),orient=ori,color='black') for wh in wheels[zz]]
            rod=a.attach('32525',to=pins[0].pin[1],by=('socket',0),orient=spin(UP,-90)@spin(Z,90 if zz==-60 else -90),color='light bluish gray')
            loop_contacts.extend((rod.socket[i*5],pin.pin[1]) for i,pin in enumerate(pins[1:],1))
        # Validate the additional joins which close the three-driver rod loops.
        check(a,contacts=loop_contacts,stability=False)
    # Structural chassis at h=12, floor at h=16.
    for h in (12,14):
        for xx in range(x,x+length):
            for zz in range(-2,4):
                if xx in (x,x+length-1) and zz in (-2,3): continue
                if h==14 and xx in (x,x+length-1) and zz in (0,1): continue
                rect(a,xx,zz,1,1,h,'p','dark red' if h==14 else 'black')
    for xx in range(x+1,x+length-1,2):
        rect(a,xx,-2,2,6,13,'p','black')
    for xx in (x,x+length-1):
        rect(a,xx,-1,1,4,13,'p','black')
    fill(a,x,-(w//2)+1,length,w,15,'p','black')
    # Coupler beams, two visible buffer heads and a low drawbar at each end.
    for xx,angle in [(x,-90),(x+length-1,90)]:
        for z in (-2,3):
            p=a.add('87087',pose=at(x=xx,y=-15,z=z)@spin(UP,angle),color='black')
            a.attach('4740',to=p.open[0],by=('tube',0),color='black')
    return a

def engine_driver():
    f=Assembly('08 — engineer in the steam cab')
    hips=f.add('3815b',color='dark blue')
    leg=f.attach('3816c',to=hips.hinge[0],by=('hinge',0),orient=spin(X,-90),color='dark blue')
    f.attach('3817c',to=hips.hinge[1],by=('hinge',0),orient=spin(X,-90),color='dark blue')
    torso=f.attach('973p73',to=hips.fixed[1],by=('fixed',0),color='dark blue')
    for arm,i,yaw in [('3818',0,165),('3819',1,195)]:
        limb=f.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=yaw,color='dark blue')
        f.attach('3820',to=limb.hinge[1],by=('hinge',0),color='yellow')
    head=f.attach('3626bpa3',to=torso.pin[0],by=('socket',0),slide=4,color='yellow')
    f.attach('4485b',to=head.open[0],by=('tube',0),color='black')
    return f,leg.hole[0]

def locomotive():
    a=Assembly('02 — steam locomotive, brass bands and red drivers')
    running_gear(a,-30,16,8,True,[-27.5,-22.5,-17.5])
    # Cylindrical boiler is a stack of round bricks in a sideways stud frame.
    for h in (16,19): rect(a,-18,0,1,1,h,'b','black')
    mount=a.add('87087',pose=at(x=-18,y=-25,z=0)@spin(UP,-90),color='black')
    barrel=[]
    last=a.attach('6222',to=mount.open[0],by=('tube',4),orient=spin(Z,-90),color='black');barrel.append(last)
    for i in range(5):
        if i in (0,2,4): last=a.attach('60474',to=last.open[0],by=('hole',0),orient=spin(Z,-90),color='pearl gold')
        last=a.attach('6222',to=last.stud[0] if i in (0,2,4) else last.open[0],by=('hole',0),orient=spin(Z,-90),color='black');barrel.append(last)
    # Round smokebox door and its lamp face forward toward -X.
    front=a.attach('18674',to=last.open[3],by=('hole',0),orient=spin(Z,-90),color='black')
    door=a.attach('3960',to=front.open[0],by=('tube',0),orient=spin(Z,-90),color='black')
    ring=a.attach('4740',to=door.stud[0],by=('tube',0),color='pearl gold')
    a.attach('6141',to=ring.open[0],by=('tube',0),color='trans yellow')
    # Chimney and dome lock to vertical axle sockets in the curved barrel.
    for i,kind in ((5,'chimney'),(2,'dome')):
        ax=a.attach('3704',to=barrel[i].socket[3],by=('axle',0),orient=spin(Z,90),slide=-10,color='black')
        pl=a.attach('4032a',to=ax.axle[0],by=('cross',0),orient=ID,slide=6,color='black' if kind=='chimney' else 'pearl gold')
        if kind=='chimney':
            c=a.attach('3941',to=pl.stud[0],by=('hole',0),orient=ID,color='black')
            c=a.attach('3941',to=c.stud[0],by=('hole',0),orient=ID,color='black')
            top=a.attach('18674',to=c.stud[0],by=('hole',0),orient=ID,color='black')
            socket=a.attach('3062b',to=top.open[0],by=('tube',0),color='black')
            a.attach('68547',to=socket.open[0],by=('post',0),orient=ID,color='white')
        else:
            r=a.attach('4032a',to=pl.stud[0],by=('hole',0),orient=ID,color='pearl gold')
            r=a.attach('4032a',to=r.stud[0],by=('hole',0),orient=ID,color='pearl gold')
            crown=a.attach('18674',to=r.stud[0],by=('hole',0),orient=ID,color='pearl gold')
            a.attach('15395',to=crown.open[0],by=('tube',0),color='pearl gold')
    # Cab windows and plated roof.
    for z in (-3,4):
        fill(a,-18,z,4,1,16,'b','dark red')
        for xx in (-18,-15):
            rect(a,xx,z,1,1,19,'b','black'); rect(a,xx,z,1,1,22,'b','black');rect(a,xx,z,1,1,25,'b','black')
        fill(a,-18,z,4,1,28,'p','pearl gold')
    rect(a,-18,-3,4,8,29,'p','black')
    for zz in (-3,3): fill(a,-18,zz,4,2,30,'t','black')
    for xx in (-18,-16):
        q=rect(a,xx,-1,2,2,30,'p','black');a.attach('15068',to=q.stud[0],by=('hole',2),color='black')
    seat=rect(a,-16,1,1,1,16,'p','dark red')
    driver,base=engine_driver()
    a.attach(driver,to=seat.stud[0],by=base,orient=spin(UP,-90))
    # Red pilot skirt and grated boarding steps.
    fill(a,-30,-2,1,6,16,'p','dark red')
    for zz in (-3,4):
        q=rect(a,-20,zz,2,1,16,'p','black')
        a.attach('2412b',to=q.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    return a

def tender():
    a=Assembly('03 — circus coal tender')
    running_gear(a,-12,8,8)
    for z in (-3,4):
        for xx in (-12,-8):
            holder=a.add('30414',pose=at(x=xx+1.5,y=-19,z=z)@(spin(UP,180) if z==4 else ID),color='dark red')
            a.attach('2431',to=holder.open[0],by=('hole',3 if z==4 else 0),color='red')
        fill(a,-12,z,8,1,19,'p','pearl gold')
        if z==4:
            fill(a,-12,z,8,1,20,'p','dark red');fill(a,-12,z,8,1,21,'p','dark red')
    for xx in (-12,-5): fill(a,xx,-2,1,6,16,'b','dark red')
    fill(a,-11,-2,6,6,16,'p','black')
    for xx in range(-11,-5):
        for zz in range(-2,4):
            q=rect(a,xx,zz,1,1,17,'p','black',stem='6141')
            if (xx+zz)%3==0: a.attach('54200',to=q.stud[0],by=('hole',0),color='black',yaw=(xx%4)*90)
    # C I R C U S on six small printed tiles, mounted to front-facing side studs.
    for i,ch in enumerate('circus'):
        q=a.add('87087',pose=at(x=-11+i,y=-23,z=-3),color='dark red')
        a.attach('3070bpt'+ch,to=q.open[0],by=('hole',0),color='black')
    for xx in (-12,-5): rect(a,xx,-3,1,1,20,'b','dark red')
    fill(a,-12,-3,8,1,23,'p','pearl gold')
    return a

def rhinoceros():
    a=Assembly('05 — rhinoceros, four legs, folded skin and raised muzzle')
    # Four weighty feet, contrasting toenails, interlocked body.
    for xx in (5,11):
        for zz in (-2,2):
            rect(a,xx,zz,2,2,16,'p','dark bluish gray')
            if zz==-2:
                rect(a,xx,zz+1,2,1,17,'b','light bluish gray')
                for tx in (xx,xx+1):
                    toe=a.add('87087',pose=at(x=tx,y=-20,z=zz),color='light bluish gray')
                    a.attach('3070b',to=toe.open[0],by=('hole',0),color='dark bluish gray')
            else: rect(a,xx,zz,2,2,17,'b','light bluish gray')
            leg=rect(a,xx,zz,2,2,20,'b','light bluish gray')
            if xx==5 and zz==-2:
                a.attach('11477',to=leg.stud[2],by=('hole',1),orient=spin(UP,90),color='light bluish gray')
    fill(a,5,-1,6,4,23,'b','light bluish gray')
    for zz in (-2,3): rect(a,11,zz,2,1,23,'b','light bluish gray')
    rect(a,11,-1,6,4,23,'p','light bluish gray')
    rect(a,11,-1,2,4,24,'b','light bluish gray')
    # A broad neck plate links the four legs to the overhanging raised head.
    rect(a,5,-2,6,4,26,'p','light bluish gray')
    rect(a,5,2,6,2,26,'p','light bluish gray')
    for zz in (-2,3): rect(a,11,zz,2,1,26,'p','light bluish gray')
    for xx in range(5,13):
        for zz in range(-1,3):
            if xx==5 and zz==0: continue
            rect(a,xx,zz,1,1,27,'b','light bluish gray')
    tail=a.add('87087',pose=at(x=5,y=-30,z=0)@spin(UP,-90),color='light bluish gray')
    a.attach('53451',to=tail.open[0],by=('post',0),orient=spin(UP,90)@spin(Z,180),color='light bluish gray')
    for zz,turn,rot in [(-2,ID,spin(X,90)),(3,spin(UP,180),spin(X,-90))]:
        for xx in (5,9):
            skin=a.add('30414',pose=at(x=xx+1.5,y=-30,z=zz)@turn,color='light bluish gray')
            for cx in (xx,xx+2):
                face=skin.open.near((cx*20,-230,zz*20+(-10 if zz==-2 else 10)))
                a.attach('15068',to=face,by=('hole',2),orient=rot,color='light bluish gray')
    # Curved shoulders and back, a continuous fold across the neck.
    for xx in (5,7,9,11):
        for zz,rot,index in [(-2,ID,0),(2,spin(UP,180),3)]:
            q=rect(a,xx,zz,2,2,30,'p','light bluish gray')
            a.attach('15068',to=q.stud[index],by=('hole',2),orient=rot,color='light bluish gray')
    fill(a,5,0,8,2,30,'t','light bluish gray')
    for xx in range(13,17):
        for zz in range(-1,3):
            if xx in (13,15,16) and zz in (-1,2): continue
            rect(a,xx,zz,1,1,24,'b','light bluish gray')
    for zz,rot in [(-1,ID),(2,spin(UP,180))]:
        eye=a.add('87087',pose=at(x=13,y=-27,z=zz)@rot,color='light bluish gray')
        a.attach('98138p07',to=eye.open[0],by=('tube',0),color='white')
        ear=rect(a,13,zz,1,1,27,'p','light bluish gray')
        a.attach('54200',to=ear.stud[0],by=('hole',0),orient=spin(UP,90 if zz==-1 else -90),color='dark bluish gray')
    # The raised muzzle has curved cheek panels.
    for zz,rot,skinrot in [(-1,ID,spin(X,90)),(2,spin(UP,180),spin(X,-90))]:
        for xx in (15,16):
            cheek=a.add('87087',pose=at(x=xx,y=-27,z=zz)@rot,color='light bluish gray')
            a.attach('11477',to=cheek.open[0],by=('hole',1),orient=skinrot,color='light bluish gray')
    # Nose top, primary long horn and the smaller second horn behind it.
    nose=rect(a,15,0,2,2,27,'p','light bluish gray')
    horn=a.attach('3942a',to=nose.stud[0],by=('hole',0),orient=ID,color='tan')
    tip=a.attach('4589',to=horn.stud[0],by=('tube',0),color='tan')
    a.attach('13564',to=tip.open[0],by=('post',0),orient=spin(UP,180)@spin(Z,90),color='tan')
    small=rect(a,13,0,2,2,27,'p','light bluish gray',stem='18674')
    a.attach('4589',to=small.open[0],by=('tube',0),color='tan')
    return a

def recoiling_worker():
    fig=Assembly('07 — startled circus brakeman, one foot raised')
    hips=fig.add('3815b',pose=spin(X,-25),color='dark blue')
    planted=fig.attach('3816c',to=hips.hinge[0],by=('hinge',0),orient=ID,color='dark blue')
    fig.attach('3817c',to=hips.hinge[1],by=('hinge',0),orient=spin(X,-32),color='dark blue')
    torso=fig.attach('973p82',to=hips.fixed[1],by=('fixed',0),color='white')
    for arm,idx,angle in [('3818',0,280),('3819',1,80)]:
        limb=fig.attach(arm,to=torso.hinge[idx],by=('hinge',0),yaw=angle,color='white')
        fig.attach('3820',to=limb.hinge[1],by=('hinge',0),color='yellow')
    head=fig.attach('3626cp03',to=torso.pin[0],by=('socket',0),yaw=180,slide=4,color='yellow')
    fig.attach('4485b',to=head.open[0],by=('tube',0),orient=spin(X,-25),color='dark blue')
    return fig,planted.hole[2]

def freight_car():
    a=Assembly('04 — open wooden rhinoceros freight wagon')
    running_gear(a,0,20,10)
    # Wood deck and tiny tufts of straw along the loading sill.
    fill(a,0,-4,20,10,16,'p','dark tan',maxlen=6)
    # End walls and rear wall: six brick courses, staggered colours like weathered boards.
    woods=['reddish brown','reddish brown','dark brown','reddish brown','reddish brown','dark brown']
    for k in range(6):
        h=17+3*k
        for xx in (0,19):
            if k in (1,3,5):
                for zz in (-4,5): rect(a,xx,zz,1,1,h,'b',woods[k])
                turn=spin(UP,-90 if xx==0 else 90)
                for zz in (-3,1):
                    wall=a.add('30414',pose=at(x=xx,y=-(h+3),z=zz+1.5)@turn,color='reddish brown')
                    a.attach('2431p03',to=wall.open[0],by=('hole',0),orient=turn@spin(X,90),color='nougat' if k==3 else 'reddish brown')
            else: fill(a,xx,-4,1,10,h,'b',woods[k])
        fill(a,1,5,18,1,h,'b',woods[k],maxlen=6)
        # Cutaway portal posts: only two studs at either end of the open side.
        for xx in (1,18): rect(a,xx,-4,1,1,h,'b','dark brown')
    for xx in (2,6,10,14):
        header=a.add('30414',pose=at(x=xx+1.5,y=-38,z=-4),color='dark red')
        for i in range(4):
            cx=xx+i
            if 7<=cx<=12:
                a.attach('3070bpt'+'circus'[cx-7],to=header.open[i],by=('hole',0),color='black')
            else:
                a.attach('49668' if cx in (2,3,4,5,15,16,17) else '3070b',to=header.open[i],by=('hole',0),orient=spin(X,90),color='pearl gold' if cx%2 else 'white')
    # Portal lintel is plated; a red/gold circus cornice at the top.
    for z in (-4,5):
        if z==5:
            fill(a,0,z,20,1,35,'p','pearl gold');fill(a,0,z,20,1,36,'p','dark red')
        else:
            for xx in (0,18):
                rect(a,xx,z,2,1,35,'p','pearl gold');rect(a,xx,z,2,1,36,'p','dark red')
    for xx in (0,19):
        fill(a,xx,-3,1,8,35,'p','pearl gold');fill(a,xx,-3,1,8,36,'p','dark brown')
    # Roof substrate at h=37; a 4x4 hole surrounds the thrusting horn.
    for zz in range(-4,6):
        if zz==-4:
            rect(a,0,zz,2,1,37,'p','dark brown');rect(a,18,zz,2,1,37,'p','dark brown')
        elif -1<=zz<=2:
            fill(a,0,zz,14,1,37,'p','dark brown'); fill(a,18,zz,2,1,37,'p','dark brown')
        else: fill(a,0,zz,20,1,37,'p','dark brown')
    # Plank roof. Patterned tiles alternate in warm browns, with staggered ends.
    for zz in range(-2,6):
        ranges=[(0,14),(18,20)] if -1<=zz<=2 else [(0,20)]
        for lo,hi in ranges:
            xx=lo
            while xx<hi:
                n=min(2 if xx==lo else 4,hi-xx)
                n=next(v for v in [4,3,2,1] if v<=n)
                if not (zz==3 and xx in (14,18)) and not (zz==-2 and xx==14):
                    rect(a,xx,zz,n,1,38,'t',['nougat','reddish brown','dark tan'][(xx+zz)%3],stem='2431p03' if n==4 else None)
                xx+=n
    # The valance sits above the opening; a narrow two-stud eave ties it to the roof.
    fill(a,0,-4,20,2,38,'p','dark red',maxlen=4)
    fill(a,0,-4,20,1,39,'t','pearl gold',maxlen=4)
    for xx in range(0,20,4):
        if xx==12: rect(a,xx,-3,2,1,39,'t','reddish brown')
        else: rect(a,xx,-3,4,1,39,'t','reddish brown',stem='2431p03')
    rect(a,14,3,4,1,38,'p','reddish brown')
    
    rect(a,14,2,2,2,39,'p','reddish brown')
    platform=rect(a,14,2,2,1,40,'p','reddish brown',stem='3794b')
    worker,foot=recoiling_worker()
    a.attach(worker,to=platform.open[0],by=foot,orient=spin(UP,25))
    # Lifted splinters are real hinge plates. Each board stays connected at one end.
    for cx,zz,angle in [(14.5,-2,40),(18.5,3,42)]:
        base=a.add('3937',pose=at(x=cx,y=-41,z=zz),color='dark brown')
        lid=a.attach('3938',to=base.hinge[0],by=('hinge',0),orient=spin(X,angle),color='reddish brown')
        a.attach('2431p03',to=lid.open[0],by=('hole',0),orient=spin(X,angle)@spin(UP,90),color='nougat')
        a.attach('49668',to=lid.open[1],by=('hole',0),orient=spin(X,angle)@spin(UP,180),color='reddish brown')
    # A smooth oak loading sill and feed straw along the otherwise studded deck.
    for xx in (2,6,10,14): rect(a,xx,-4,4,1,17,'t','reddish brown',stem='2431p03')
    rect(a,2,1,2,3,17,'b','dark tan')
    for zz in (1,2,3): rect(a,2,zz,2,1,20,'t','tan',stem='2412b')
    for xx in (2,3):
        for zz in (-2,-1,0):
            straw=rect(a,xx,zz,1,1,17,'p','tan')
            a.attach('54200',to=straw.stud[0],by=('hole',0),yaw=90*((xx+zz)%4),color='tan')
    a.add(rhinoceros(),pose=at(y=-1))
    return a

def build():
    scene=Assembly('THE GREAT CIRCUS ROOF-RAISER')
    scene.add(railway_base()); scene.add(locomotive()); scene.add(tender()); scene.add(freight_car())
    # Visible permanent drawbars preserve both couplings in the frozen vignette.
    couplers=Assembly('06 — coupled drawbars')
    rect(couplers,-15,0,4,2,14,'p','black')
    rect(couplers,-5,0,6,2,14,'p','black')
    scene.add(couplers)
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    assert 400 <= len(parts(model)) <= 4000
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=25,el=20,width=1800,height=1100)
    view(model,out/'back.png',az=205,el=23,width=1800,height=1100)
    view(freight_car(),out/'detail.png',az=15,el=18,width=1400,height=1200)
