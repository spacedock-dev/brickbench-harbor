"""Rainbow pastry cat: a connected, brick-built display sculpture."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, parts

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)

def placed_on(a, stem, receiver, x, z, color, orient=ID, back=False):
    """Seat a part at a requested X/Z centre using an actual connector."""
    kind = 'stud' if back else 'hole'
    cc = connectors(stem, kind)
    if not cc:
        kind = 'open' if back else 'tube'
        cc = connectors(stem, kind)
    receivers = receiver if isinstance(receiver, list) else [receiver]
    for recv in receivers:
        targets = recv.hole if back else recv.stud
        for index,c in enumerate(cc):
            p = orient(c.at)
            target = targets.near((x+p[0], 0, z+p[2]))
            tx, _, tz = target.at
            if abs(tx-x-p[0]) < .01 and abs(tz-z-p[2]) < .01:
                return a.attach(stem, to=target, by=(kind, index), orient=orient, color=color)
    raise ValueError((stem, x, z))



def rainbow_and_cat():
    art = Assembly('Rainbow and pastry cat')
    columns = []
    # Each end of a ribbon rises one stud. Back plates bridge the seams.
    for i in range(5):
        c = art.add('3795', pose=move(-180+40*i, 0, 60+20*i) @ TURN,
                    color='dark purple')
        columns.append(c)
    for i in range(4):
        placed_on(art, '3020', columns[i], -160+40*i, 80+20*i,
                  'dark purple', orient=TURN, back=True)
    rainbow = ['dark purple', 'blue', 'green', 'yellow', 'orange', 'red']
    for i,c in enumerate(columns):
        for row, col in enumerate(rainbow):
            if i == 4:  # The final two studs continue behind the pastry.
                continue
            placed_on(art, '3069b', c, -180+40*i, 10+20*i+20*row, col)
    # The pastry has a brick-thick core and overlaps the rainbow by two studs.
    body = placed_on(art, '3033', columns[-1], 60, 140, 'tan')
    pastry_core = [placed_on(art, '3006', body, 60, z, 'tan')
                   for z in (100,140,180)]
    placed_on(art,'83496',body,80,140,'tan',back=True)
    crust = placed_on(art, '3033', pastry_core, 60, 140, 'tan')
    icing = placed_on(art, '3035', crust, 60, 140, 'bright pink')

    # Toasted, tiled rim. Small quarter-round corners soften the silhouette.
    for x in range(-30,151,20):
        for z in (90,190):
            stem='25269' if x in (-30,150) else '3070b'
            rot=ID
            if stem=='25269':
                rot=spin(UP, {(-30,90):270,(150,90):0,(150,190):90,(-30,190):180}[(x,z)])
            placed_on(art,stem,crust,x,z,'tan',orient=rot)
    for z in (110,130,150,170):
        if z!=150:
            placed_on(art,'3070b',crust,-30,z,'tan')
        placed_on(art,'3070b',crust,150,z,'tan')

    # Individual dark pink sugar dots lie flush in the frosting surface.
    sprinkles={(-10,130),(10,170),(30,110),(50,150),(90,110),(110,170),(90,150)}
    for x in range(-10,131,20):
        for z in range(110,171,20):
            if x==130 and z<=150:  # The cat's cheek overlaps the icing.
                continue
            is_corner=x in (-10,130) and z in (110,170)
            stem='98138' if (x,z) in sprinkles else ('25269' if is_corner else '3070b')
            col='dark pink' if (x,z) in sprinkles else 'bright pink'
            rot=ID
            if is_corner and stem=='25269':
                rot=spin(UP,{(-10,110):270,(130,110):0,(130,170):90,(-10,170):180}[(x,z)])
            placed_on(art,stem,icing,x,z,col,orient=rot)

    # Four little flying legs, attached to the back of the pastry.
    for x,short,col in [(10,False,'light bluish gray'),(30,True,'dark bluish gray'),
                         (110,False,'light bluish gray'),(130,True,'dark bluish gray')]:
        leg=placed_on(art,'3623' if short else '3710',body,x,70 if short else 60,
                      col,orient=TURN,back=True)
        placed_on(art,'1126',leg,x,60 if short else 40,col,orient=TURN)
        if not short:
            placed_on(art,'3070b',leg,x,70,col)

    # Raised, upward-curled pixel tail on the pastry's rear rim.
    tail=placed_on(art,'3710',crust,-60,150,'light bluish gray')
    for x in (-70,-50,-30):
        placed_on(art,'3070b',tail,x,150,'light bluish gray')
    placed_on(art,'1126',tail,-90,160,'light bluish gray',orient=TURN)

    # The cheek is another plate in front of the frosting, giving a real head.
    # Pick the second row as its join, because the first row is below the icing.
    head=art.attach('3032',to=icing.stud.near((130,icing.pose.t[1],110)),by=('hole',1),
                    orient=ID,color='light bluish gray')
    for z in (100,140):
        placed_on(art,'3395',head,200,z,'light bluish gray',back=True)
    head_core = [placed_on(art,'2456',head,180,z,'light bluish gray')
                 for z in (100,140)]
    head = placed_on(art,'3032',head_core,180,120,'light bluish gray')
    # Head is centered on X=180,Z=120.
    for x in range(130,231,20):
        for z in (90,110,130,150):
            if z==150 and x in (130,150,210,230):
                continue
            if z==110 and x in (170,190):
                continue
            if z==90 and x in (170,190):
                continue
            stem='3070b'; col='light bluish gray'; rot=ID
            if (x,z) in [(150,130),(210,130)]:
                stem='98138px6';col='black';rot=spin(UP,270)
            elif (x,z) in [(130,110),(230,110)]:
                stem='98138';col='bright pink'
            elif x in (130,230) and z==90:
                stem='25269';rot=spin(UP,270 if x==130 else 0)
            placed_on(art,stem,head,x,z,col,orient=rot)
    placed_on(art,'3069bp69',head,180,90,'light bluish gray')
    muzzle=placed_on(art,'15573',head,180,110,'light bluish gray')
    art.attach('98138',to=muzzle.open[0],by=('tube',0),orient=ID,color='dark pink')
    # Short, mirrored triangular ears, with pink insets facing the viewer.
    for cx,rot,outer,inner in [(140,TURN,130,150),(220,spin(UP,180),230,210)]:
        ear=placed_on(art,'26601',head,cx,160,'light bluish gray',orient=rot)
        placed_on(art,'25269',ear,outer,170,'light bluish gray',
                  orient=spin(UP,90 if cx==140 else 180))
        placed_on(art,'3070b',ear,inner,150,'light bluish gray')
        placed_on(art,'25269',ear,outer,150,'dark pink',
                  orient=spin(UP,90 if cx==140 else 180))
    return art, columns[0].hole.near((-190,8,10))


def build():
    """Return the fully connected 249-piece display, without exporting files."""
    model=Assembly('Starflight - Rainbow Pastry Cat')
    # A low, dark plinth, 24 x 6 studs, with a bonded second course.
    plates=[]
    for cx in (-160,0,160):
        plates.append(model.add('3036',pose=move(cx,0,0),color='black'))
    top=[]
    for cx,stem,rot in [(-140,'3033',ID),(60,'3033',ID),(200,'3032',TURN)]:
        recv=plates
        top.append(placed_on(model,stem,recv,cx,0,'dark blue',orient=rot))
    # Front fascia at Z=-50, one brick high. Every stud is on the base grid.
    face=[]
    for x in range(-230,231,20):
        recv=top
        face.append(placed_on(model,'87087',recv,x,-50,'dark blue'))
    # Solid rear course strengthens the mount and gives the plinth depth.
    rear=[]
    for cx in (-200,-120,-40,40,120,200):
        recv=top
        rear.append(placed_on(model,'3001',recv,cx,40,'dark blue'))
    # Mid-row pieces support the rainbow's SNOT mounting bricks.
    middle=[]
    for cx in (-200,-120,-40,40,120,200):
        recv=top
        middle.append(placed_on(model,'3010',recv,cx,-30,'dark blue'))
    # Lid is tied across the lower seams.
    lid=[]
    for cx in (-160,0,160):
        recv=face
        lid.append(placed_on(model,'3036',recv,cx,0,'black'))
    # A pair of side-stud bricks seats the rainbow's lowest two studs.
    mounts=[]
    for x in (-190,-170):
        recv=lid[0]
        mounts.append(placed_on(model,'87087',recv,x,10,'dark purple'))
    # Pack the polished lid with long tiles, preserving individual star tiles.
    stars={(-210,-30),(-150,-50),(-110,30),(-50,-30),(10,50),
           (50,-50),(110,10),(170,-30),(210,50),(230,-10)}
    cutouts={(-190,10),(-170,10),(-190,-10),(-170,-10)}
    tile_ids={1:'3070b',2:'3069b',3:'63864',4:'2431',6:'6636'}
    xs=list(range(-230,231,20))
    for z in (-50,-30,-10,10,30,50):
        i=0
        while i<len(xs):
            x=xs[i]
            if (x,z) in cutouts:
                i+=1
                continue
            if (x,z) in stars:
                placed_on(model,'3070bpx0',lid,x,z,'black')
                i+=1
                continue
            run=0
            while (i+run<len(xs) and run<6 and
                   (xs[i+run],z) not in stars|cutouts):
                run+=1
            n=max(k for k in tile_ids if k<=run)
            placed_on(model,tile_ids[n],lid,x+10*(n-1),z,'black')
            i+=n
    fascia_stars={1,5,10,15,19,22}
    i=0
    while i<len(face):
        if i in fascia_stars:
            stem='3070bpx0'; n=1
        else:
            n=2 if i+1<len(face) and i+1 not in fascia_stars else 1
            stem='3069b' if n==2 else '3070b'
        model.attach(stem,to=face[i].open[0],by=('hole',0),
                     orient=FRONT,color='dark blue')
        i+=n
    art, mount_hole=rainbow_and_cat()
    model.attach(art,to=mounts[0].open[0],by=mount_hole,orient=FRONT)
    return model

if __name__=='__main__':
    model=build()
    check(model)
    assert len(parts(model)) <= 400
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=12, el=15)
