from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

YELLOW='yellow'
GRAY='light bluish gray'

def seat(a, stem, support, x, z, color, orient=ID, kind='stud'):
    """Seat an underside hole at the desired horizontal part origin."""
    choices=[]
    for i,c in enumerate(connectors(stem,'hole')):
        d=orient.dir(c.at)
        target=getattr(support,kind).near((x+d[0], support.pose.t[1], z+d[2]))
        err=(target.at[0]-x-d[0])**2+(target.at[2]-z-d[2])**2
        choices.append((err,i,target))
    err,i,target=min(choices,key=lambda q:q[0])
    o=a.attach(stem,to=target,by=('hole',i),orient=orient,color=color)
    assert abs(o.pose.t[0]-x)<1e-6 and abs(o.pose.t[2]-z)<1e-6,(stem,o.pose.t,x,z)
    return o

def make_track():
    a=Assembly('maintenance_track')
    base=a.add('91405',color='bright green')
    # Broad sleepers support the narrow rail heads.
    ties=[]
    # Two long brown sleepers and four shorter brown sleeper blocks.
    for x in (-80,80):
        ties.append(seat(a,'3795',base,x,0,'reddish brown',spin(UP,90)))
    for x in (-150,150):
        for z in (-40,40):
            ties.append(seat(a,'3023b',base,x,z,'tan',spin(UP,90)))
    # Continuous sixteen-stud rails reach both ends of the display base.
    for z in (-50,50):
        for x,stem in ((-140,'3004'),(-100,'3004'),(-40,'3010'),(40,'3010'),(100,'3004'),(140,'3004')):
            # All rail undersides lie on the sleeper tops, at -8 LDU.
            a.add(stem,pose=move(x,-32,z),color=GRAY)
    return a

def make_boom():
    a=Assembly('raised_lattice_boom')
    root=a.add('30387',color=YELLOW)
    bottom=seat(a,'60479',root,80,0,YELLOW)
    piers=[]
    for x in (-20,40,100,180):
        piers.append(seat(a,'3004',bottom,x,0,'dark azure'))
    top=seat(a,'3460',piers[0],40,0,'medium azure')
    end=seat(a,'3710',piers[-1],160,0,'blue')
    # A second locking joint keeps the hook suspension vertical.
    tip=seat(a,'60471',end,190,10,'black',spin(UP,90))
    return a,root.hinge[1],tip.hinge[0]

def build():
    scene=Assembly('Railway recovery crane')
    scene.add(make_track())
    car=Assembly('rail_car_and_crane')
    mounts=[]
    for x in (-70,70):
        mount=car.add('2926',pose=move(x,-66,0)@spin(UP,90),color='black')
        mounts.append(mount)
        for i in (0,1):
            wheel=car.attach('6014b',to=mount.hinge[i],by=('hinge',0),color=YELLOW)
            car.attach('87697',to=wheel.fixed[0],by=('fixed',0),color='black')
    deck=seat(car,'3029',mounts[0],0,0,'dark bluish gray',kind='open')
    # Side girders and end buffer beams make the low chassis read as a rail wagon.
    for z in (-30,30):
        for x in (-60,0,60):
            seat(car,'3010' if x==-60 else '3004',deck,40 if x==60 else x,z,'orange')
    for z in (-20,20):
        seat(car,'3004',deck,-110,z,'black',spin(UP,90))
    seat(car,'3004',deck,110,0,'black',spin(UP,90))
    for z in (-30,30):
        buffer=seat(car,'47905',deck,110,z,'red',spin(UP,90))
        car.attach('14769',to=buffer.open[0],by=('tube',0),orient=spin((0,0,1),90),color='dark bluish gray')
    seat(car,'2431',deck,90,0,GRAY,spin(UP,90))
    # The turntable is raised one brick clear of the wagon's side girders.
    pedestal=seat(car,'3001',deck,0,0,'dark bluish gray')
    lower=seat(car,'3680',pedestal,0,0,'blue')
    upper=car.attach('3679',to=lower.hinge[0],by=('hinge',0),orient=ID,color=GRAY)
    left=seat(car,'3034',upper,-20,-20,GRAY)
    right=seat(car,'3034',upper,-20,20,GRAY)
    # Yellow cab sill, then transparent side glazing and a flat overhanging roof.
    sill1=seat(car,'3001',left,-40,-20,YELLOW)
    sill2=seat(car,'3001',right,-40,20,YELLOW)
    windows=[]
    for z,sill in ((-30,sill1),(30,sill2)):
        windows.append(seat(car,'87544',sill,-20,z,'trans clear'))
        walltop=seat(car,'3245c',sill,-60,z,GRAY)
        seat(car,'3004',walltop,-60,z,'dark bluish gray')
    windshield=seat(car,'3065',sill1,-10,0,'trans clear',spin(UP,90))
    windshield=seat(car,'3065',windshield,-10,0,'trans clear',spin(UP,90))
    seat(car,'3004',windshield,-10,0,'bright light yellow',spin(UP,90))
    # Rear wall fills the cab, level with the three-brick panels.
    rear=[]
    for z,sill in ((-10,sill1),(10,sill2)):
        wall=seat(car,'3004',sill,-60,z,'orange')
        wall=seat(car,'3004',wall,-60,z,'orange')
        rear.append(seat(car,'3004',wall,-60,z,'orange'))
    roof=seat(car,'3032',windows[0],-40,0,YELLOW,kind='open')
    # Large dark counterweight, visibly projecting beyond the back of the cab.
    weight1=seat(car,'2456',left,-140,-20,'black')
    weight2=seat(car,'2456',right,-140,20,'black')
    cap1=seat(car,'3001',weight1,-140,-20,GRAY)
    cap2=seat(car,'3001',weight2,-140,20,'light bluish gray')
    seat(car,'87079',cap1,-140,-20,GRAY)
    seat(car,'87079',cap2,-140,20,GRAY)
    # Boom pivot is in front of the cab.
    stand1=seat(car,'3003',left,40,-20,YELLOW)
    stand2=seat(car,'3003',right,40,20,YELLOW)
    bridge=seat(car,'3022',stand1,40,0,'tan')
    hinge=seat(car,'92582',bridge,40,0,'black')
    boom,boom_joint,tip_joint=make_boom()
    boom_pose=spin((0,0,1),-40)
    placed=car.attach(boom,to=hinge.hinge[0],by=boom_joint,orient=boom_pose)
    hanger=car.attach('92582',to=placed.connector(tip_joint),by=('hinge',0),orient=spin((0,0,1),180),color='black')
    # The tip cheek moves the rope surrogate forward, clear of the lattice.
    cheek=car.attach('47905',to=hanger.stud[0],by=('hole',0),orient=spin((0,0,1),180),color='black')
    ropeclip=car.attach('4081b',to=cheek.open[1],by=('hole',0),orient=spin((0,0,1),90)@spin((1,0,0),-90),color='blue')
    hook=Assembly('open_J_hook')
    heel=hook.add('3002',color='black')
    spine=seat(hook,'47905',heel,-20,-10,'black')
    spine=seat(hook,'47905',spine,-20,-10,'black')
    seat(hook,'3040b',heel,20,10,'black')
    rod=hook.attach('3957b',to=spine.stud[0],by=('tube',0),color=GRAY)
    car.attach(hook,to=ropeclip.clip[0],by=rod.bar[0],orient=ID,slide=-34)
    # Amber roof beacon.
    lampbase=car.attach('6141',to=roof.stud.near((-50,roof.pose.t[1],-10)),by=('tube',0),color='dark bluish gray')
    car.attach('59900',to=lampbase.stud[0],by=('tube',0),color='trans orange')
    scene.add(car)
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=35,el=22)
