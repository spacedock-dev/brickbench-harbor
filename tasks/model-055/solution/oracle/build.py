"""The Mailroom Theory — a compact, physically connected LEGO vignette."""
from brickagent import Assembly, ID, UP, move, spin, check, view, connectors
import math

X = (1, 0, 0)


def investigator():
    fig = Assembly('The frantic mail clerk')
    hips = fig.add('3815b', color='dark bluish gray')
    right = fig.attach('3816c', to=hips.hinge[0], by=('hinge', 0), color='dark bluish gray')
    fig.attach('3817c', to=hips.hinge[1], by=('hinge', 0), color='dark bluish gray')
    torso = fig.attach('973p8j', to=hips.fixed[1], by=('fixed', 0), color='white')
    # One emphatic raised hand, one open hand explaining the evidence.
    for stem, index, angle in [('3818', 0, 235), ('3819', 1, 315)]:
        arm = fig.attach(stem, to=torso.hinge[index], by=('hinge', 0), yaw=angle, color='white')
        fig.attach('3820', to=arm.hinge[1], by=('hinge', 0), color='yellow')
    head = fig.attach('3626bp8h', to=torso.pin[0], by=('socket', 0), yaw=168, slide=12, color='yellow')
    fig.attach('10048', to=head.open[0], by=('tube', 0), orient=ID, color='reddish brown')
    return fig, right.hole[2]


def evidence_board():
    board = Assembly('Evidence board with interwoven red threads')
    backing = board.add('92438', color='dark tan')
    def stud(x, z):
        return backing.stud.near((x, 0, z))
    # A narrow, continuous walnut frame surrounding a crowded cork surface.
    for z in [-70, 70]:
        for x in [-80, 80]:
            board.attach('3460', to=stud(x-70, z), by=('hole', 0), orient=ID, color='reddish brown')
    for x in [-150, 150]:
        board.attach('3666', to=stud(x, -50), by=('hole', 0), orient=spin(UP, 90), color='reddish brown')

    # Paper and photograph positions are intentionally irregular rather than a tiled grid.
    papers = [
        ('3068bpt3', -120, -40, 0, 'white'),
        ('3069bp01', -60, -50, 0, 'white'),
        ('3068bp77', -20, -40, 0, 'white'),
        ('3069bp0l', 30, -40, 90, 'white'),
        ('3068bp75', 80, -40, 0, 'white'),
        ('3069bp01', 130, -40, 90, 'white'),
        ('3069bp0c', -130, 0, 90, 'white'),
        ('3068bpt4', -80, 0, 0, 'white'),
        ('3069bp0b', -30, 0, 90, 'white'),
        ('3068bp30', 20, 0, 0, 'white'),
        ('3069bp0l', 60, 10, 0, 'white'),
        ('3068bp74', 120, 0, 0, 'white'),
        ('3069bp01', -120, 50, 0, 'white'),
        ('3068b', -80, 40, 0, 'white'),
        ('3069bp0l', -30, 40, 90, 'white'),
        ('3068bpth', 20, 40, 0, 'white'),
        ('3069bp0c', 70, 40, 90, 'white'),
        ('3068b', 120, 40, 0, 'white'),
    ]
    # Select a transformed underside hole so each sheet's center is exact.
    for stem, x, z, angle, col in papers:
        rot = spin(UP, angle+180)
        h = connectors(stem, 'hole')[0]
        hx, _, hz = rot(h.at)
        board.attach(stem, to=stud(x+hx, z+hz), by=('hole', 0), orient=rot, color=col)

    # Actual braided LEGO strings: six intersecting lines with stud-ended red pins.
    # 160^2 + 120^2 = 200^2, so diagonal endpoints land exactly on the stud grid.
    thread_pairs = [
        ((-110,-70),(50,50),2),
        ((-110,70),(50,-50),4),
        ((-70,-70),(90,50),2),
        ((-50,50),(110,-70),4),
        ((-150,50),(10,-70),4),
        ((-150,-50),(10,70),2),
    ]
    frame_studs={}
    for edge in board.children[1:7]:
        for c in edge.stud:
            frame_studs[(round(c.at[0]),round(c.at[2]))]=c
    endpoints={q for a,b,_ in thread_pairs for q in [a,b]}
    for a,b,depth in thread_pairs:
        roots=[]
        for x,z in [a,b]:
            c=frame_studs.get((x,z),stud(x,z))
            levels=depth-(1 if (x,z) in frame_studs else 0)
            for _ in range(levels):
                root=board.attach('6141',to=c,by=('tube',0),color='dark tan')
                c=root.stud[0]
            roots.append(c)
        angle=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
        cord=board.attach('76384',to=roots[0],by=('tube',0),orient=spin(UP,angle),color='red')
        for i in [0,1]:
            board.attach('6141',to=cord.stud[i],by=('tube',0),color='red')
    # Tiles complete the smooth timber frame between the red pins.
    for q,c in frame_studs.items():
        if q not in endpoints:
            board.attach('3070b',to=c,by=('hole',0),color='reddish brown')
    return board, backing.hole.near((-110,8,10))


def parcel(width=4, depth=2, height=2, label=True):
    box = Assembly('Cardboard parcel')
    stem = '3001' if (width,depth)==(4,2) else '3003'
    brick = box.add(stem, color='tan')
    bottom = brick.hole[0]
    for _ in range(height-1):
        brick = box.attach(stem, to=brick.stud[0], by=('hole',0), orient=ID, color='tan')
    # Packing tape crosses the closed flaps; a printed address sits beside it.
    if width==4:
        for x in [-20,20]:
            box.attach('3069b', to=brick.stud.near((x-10, brick.stud[0].at[1], -10)), by=('hole',0), color='dark tan')
        box.attach('3069bp0l' if label else '3069b', to=brick.stud[1], by=('hole',0), color='white' if label else 'tan')
        box.attach('3069b', to=brick.stud[5], by=('hole',0), color='tan')
    else:
        box.attach('3069b', to=brick.stud[0], by=('hole',0), color='dark tan')
        box.attach('3069bp01', to=brick.stud[1], by=('hole',0), color='white')
    return box,bottom


def mail_stack(levels=5):
    mail = Assembly('Overflowing bundle of letters')
    support = mail.add('3022', color='white')
    bottom = support.hole[0]
    for i in range(levels):
        # Alternating plate widths create half-stud offsets in the haphazard piles.
        stem = '3022' if i%2==0 else '3021'
        support = mail.attach(stem, to=support.stud[0], by=('hole',0), orient=ID, color='white' if i%3 else 'light bluish gray')
    mail.attach('3069bp01', to=support.stud[0], by=('hole',0), color='white')
    if len(support.stud)>=4:
        mail.attach('3069bp0l', to=support.stud[1], by=('hole',0), color='white')
    return mail,bottom


def open_mail_carton():
    box=Assembly('Open cardboard carton overflowing with mail')
    bottom=box.add('3031',color='tan')
    for z in [-30,30]:
        wall=box.attach('3010',to=bottom.stud.near((-30,0,z)),by=('hole',0),color='tan')
        box.attach('2431',to=wall.stud[0],by=('hole',0),color='dark tan')
    for x in [-30,30]:
        wall=box.attach('3004',to=bottom.stud.near((x,0,-10)),by=('hole',0),orient=spin(UP,90),color='tan')
        box.attach('3069b',to=wall.stud[0],by=('hole',0),orient=spin(UP,90),color='dark tan')
    stack=box.attach('3022',to=bottom.stud.near((-10,0,-10)),by=('hole',0),color='white')
    for _ in range(3):
        stack=box.attach('3022',to=stack.stud[0],by=('hole',0),color='white')
    box.attach('3069bp01',to=stack.stud[0],by=('hole',0),color='white')
    box.attach('3069bp0l',to=stack.stud[1],by=('hole',0),color='white')
    return box,bottom.hole[0]


def build():
    scene=Assembly('The Mailroom Theory')
    base=scene.add('91405',color='black')
    floor=scene.attach('91405',to=base.stud[0],by=('hole',0),color='dark bluish gray')
    extension=scene.add('4282',pose=move(-180,0,0) @ spin(UP,90),color='black')
    edge=scene.attach('4282',to=extension.stud[0],by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
    for z in [140]:
        scene.attach('3022',to=floor.stud.near((-150,-8,z-10)),by=('hole',2),color='dark bluish gray')
    fs=lambda x,z: floor.stud.near((x,-8,z))
    # A sand green stripe ties the two industrial walls together.
    mount=None
    for row in range(9):
        yy=-32-24*row
        for j,x in enumerate([-120,-40,40,120]):
            stem='30414' if row==4 else '3010'
            wall=scene.add(stem,pose=move(x,yy,-150) @ spin(UP,180),color='sand green' if row==1 else 'light bluish gray')
            if row==4 and j==0: mount=wall
        scene.add('3009',pose=move(-170,yy,-80) @ spin(UP,90),color='sand green' if row==1 else 'light bluish gray')
        scene.add('3005',pose=move(-170,yy,-150),color='sand green' if row==1 else 'light bluish gray')
    # Cap the walls with a dark, polished coping.
    for x in [-120,-40,40,120]:
        scene.add('2431',pose=move(x,-232,-150),color='dark bluish gray')
    scene.add('6636',pose=move(-170,-232,-80) @ spin(UP,90),color='dark bluish gray')
    scene.add('3070b',pose=move(-170,-232,-150),color='dark bluish gray')
    board, mount_hole=evidence_board()
    scene.attach(board,to=mount.open.near((-110,-118,-140)),by=mount_hole,orient=spin(X,-90))

    # Objects occupy the floor densely, with a small clear patch for the gesturing clerk.
    occupied=set()
    def reserve(x0,z0,w,d):
        for x in range(x0,x0+w):
            for z in range(z0,z0+d): occupied.add((x,z))
    # Floor studs indexed 0..15, from -150 to 150.
    objects = [(-110,-90,4,2,1),(-90,-30,4,2,1),(110,-60,2,2,2),(100,60,4,4,1),(-110,80,2,2,2)]
    for x,z,w,d,h in objects:
        unit,foot=open_mail_carton() if d==4 else parcel(w,d,h)
        scene.attach(unit,to=fs(x-w*10+10,z-d*10+10),by=foot,orient=ID)
        reserve(int((x-w*10+160)/20),int((z-d*10+160)/20),w,d)
    for x,z,levels in [(-20,-70,4),(40,-80,4),(100,-10,7),(-80,60,4),(-100,130,3),(120,120,5)]:
        pile,foot=mail_stack(levels)
        scene.attach(pile,to=fs(x-10,z-10),by=foot,orient=ID)
        # Stacks have a protruding 2x3 footprint toward +X.
        reserve(int((x-20+160)/20),int((z-20+160)/20),3,2)
    fig,foot=investigator()
    scene.attach(fig,to=fs(10,50),by=foot,orient=spin(UP,180))
    reserve(6,9,4,3)

    loose=[(10,110,0),(50,130,90),(-50,110,0),(50,10,90)]
    for x,z,ang in loose:
        reserve(int((x+150)/20),int((z+150)/20),2 if ang==0 else 1,1 if ang==0 else 2)
    # Pale concrete flooring, visible around rather than underneath the mail piles.
    for ix in range(1,16,2):
        for iz in range(1,16,2):
            cells={(ix,iz),(ix+1,iz),(ix,iz+1),(ix+1,iz+1)}
            if ix+1>=16 or iz+1>=16 or cells & occupied: continue
            scene.attach('3068b',to=fs(-150+20*ix,-150+20*iz),by=('hole',0),color='light bluish gray' if (ix+iz)%4 else 'dark bluish gray')
    # Loose envelopes that have spilled from the overflowing bundles.
    for x,z,ang in loose:
        slip=scene.attach('3023',to=fs(x,z),by=('hole',0),orient=spin(UP,ang),color='light bluish gray')
        scene.attach('3069bp01',to=slip.stud[0],by=('hole',0),orient=spin(UP,ang),color='white')
    # Complete the concrete floor around the irregular footprints of the mail piles.
    floor_finish = [
        ('3069b', -150, -130, 0), ('3069b', -150, -70, 0), ('3069b', -150, -50, 90),
        ('3069b', -150, -10, 90), ('3069b', -150, 30, 90), ('3069b', -150, 70, 90),
        ('3069b', -150, 110, 0), ('3069b', -130, 130, 90), ('3069b', -110, -130, 0),
        ('3069b', -110, -70, 0), ('3069b', -110, 150, 0), ('3069b', -90, 30, 0),
        ('3069b', -90, 90, 0), ('3069b', -70, -130, 90), ('3068b', -70, -90, 0),
        ('3069b', -70, 110, 90), ('3069b', -70, 150, 0), ('3068b', -50, 30, 0),
        ('3068b', -50, 70, 0), ('3069b', -50, 130, 0), ('3069b', -30, 150, 0),
        ('3069b', -10, 30, 0), ('3068b', -10, 70, 0), ('3069b', -10, 110, 90),
        ('3069b', 10, -90, 90), ('3068b', 10, 130, 0), ('3069b', 30, -10, 0),
        ('3069b', 30, 10, 90), ('3068b', 30, 50, 0), ('3069b', 30, 90, 0),
        ('3070b', 50, 110, 0), ('3069b', 70, -90, 0), ('3069b', 70, -70, 90),
        ('3069b', 70, -30, 90), ('3069b', 70, 10, 0), ('3069b', 70, 150, 0),
        ('3069b', 110, -90, 0), ('3069b', 110, 10, 0), ('3069b', 110, 150, 0),
        ('3068b', 130, -70, 0), ('3068b', 130, -30, 0), ('3069b', 150, -130, 90),
        ('3070b', 150, -90, 0), ('3069b', 150, 10, 90), ('3069b', 150, 50, 90),
        ('3069b', 150, 90, 90), ('3069b', 150, 130, 90),
    ]
    for stem,x,z,angle in floor_finish:
        scene.attach(stem,to=fs(x,z),by=('hole',0),orient=spin(UP,angle),color='light bluish gray')
    for z in [-150,10]:
        scene.attach('4162',to=edge.stud.near((-190,-8,z)),by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
    scene.attach('6636',to=edge.stud.near((-170,-8,-10)),by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
    scene.attach('3070b',to=edge.stud.near((-170,-8,110)),by=('hole',0),color='dark bluish gray')
    finished=Assembly("The Mailroom Theory — display model")
    finished.add(scene,pose=spin(UP,180))
    return finished


if __name__ == '__main__':
    model=build()
    check(model)
    from pathlib import Path
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=22,width=1600,height=1200)
