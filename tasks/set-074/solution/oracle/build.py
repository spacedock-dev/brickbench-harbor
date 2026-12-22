"""Operation Fishbone — a four-penguin zoo escape display.
All dimensions in LDraw units; the stud grid is authored explicitly.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1,0,0),90)

def put(a, stem, x=0,y=0,z=0,c='black',r=ID):
    return a.add(stem,pose=move(x,y,z) @ r,color=c)

def flipper():
    a=Assembly('smooth tapered flipper')
    p=put(a,'3020',r=spin(UP,90))
    for x in (-10,10):
        a.attach('93273',to=p.stud.near((x,0,-30)),by=('hole',2),orient=ID,color='black')
    return a,p.hole.near((-10,8,10))

def flipper_left(salute=False):
    a=Assembly('opposite smooth flipper')
    p=put(a,'3020',r=spin(UP,90))
    for x in (-10,10): a.attach('93273',to=p.stud.near((x,0,-30)),by=('hole',2),orient=ID,color='black')
    return a,p.hole.near((10,8,30 if salute else 10))

def penguin(role='commander'):
    a=Assembly(role+' penguin')
    tall=role=='navigator'
    # Feet are orange, with smooth rounded toes ahead of the body.
    for x in (-20,20):
        foot=put(a,'3021',x=x,z=-10,c='orange',r=spin(UP,90))
        for dx in (-10,10):
            a.attach('24246',to=foot.stud.near((x+dx,0,-30)),by=('hole',0),orient=ID,color='orange')
    put(a,'3020',y=-8,z=20)
    put(a,'3710',y=-8,z=-10)
    put(a,'3001',y=-32,z=20)
    put(a,'3010',y=-32,z=-10)
    put(a,'3020',y=-40,z=20)
    put(a,'3710',y=-40,z=-10)
    # Two 5-plate SNOT blocks give an exact 20-LDU face grid.
    faces=[]
    for y in (-80,-120):
        for x in (-20,20):
            faces.append(put(a,'22885',x=x,y=y,z=-10))
    for y in (-64,-88,-112):
        if y==-88:
            put(a,'3010',y=y,z=30)
            put(a,'3004',y=y,z=10)
            for x in (-30,30): put(a,'3005',x=x,y=y,z=10)
        else: put(a,'3001',y=y,z=20)
    put(a,'3020',y=-120,z=20)
    # Smooth white oval breast; black remains at the sides.
    for x in (-10,10):
        target=min((o for f in faces for o in f.open),key=lambda q:sum((u-v)**2 for u,v in zip(q.at,(x,-50,-20))))
        if not tall: a.attach('93273',to=target,by=('hole',2),orient=FRONT,color='white')
    for f in faces:
        for q in f.open:
            if abs(q.at[0])==30 and q.at[1]!=-70:
                a.attach('3070b',to=q,by=('hole',0),orient=FRONT,color='black')
    headbase=-120
    if tall:
        # Slender extended neck with its own white face.
        for y in (-144,-168):
            put(a,'3001',y=y,z=20)
            for x in (-30,30): put(a,'3005',x=x,y=y,z=-10)
            neck=put(a,'11211',y=y,z=-10)
            a.attach('3069b',to=neck.open[0],by=('hole',0),orient=FRONT,color='white')
        headbase-=48
    # White mask, black temples, and a rounded black cap.
    eye_holders=[put(a,'87087',x=x,y=headbase-24,z=-10,c='white') for x in (-30,30)]
    eyes=put(a,'11211',y=headbase-24,z=-10,c='white')
    put(a,'3001',y=headbase-24,z=20)
    for i in range(2):
        a.attach('98138p07',to=eye_holders[i].open[0],by=('tube',0),orient=FRONT,color='white')
    a.attach('85984',to=eyes.open[0],by=('hole',0),orient=FRONT,color='orange')
    put(a,'3020',y=headbase-32,z=20)
    put(a,'3710',y=headbase-32,z=-10)
    for x in (-20,20):
        put(a,'30602',x=x,y=headbase-32,z=0)
        put(a,'3069b',x=x,y=headbase-40,z=30)
    for i,x in enumerate((-30,30)):
        target=min((o for f in faces for o in f.open),key=lambda q:sum((u-v)**2 for u,v in zip(q.at,(x,-70,-20))))
        hinge=a.attach('6141',to=target,by=('tube',0),orient=FRONT,color='black')
        hinge=a.attach('6141',to=hinge.stud[0],by=('tube',0),orient=FRONT,color='black')
        wing,unused=flipper()
        # Anchor addresses are kept by the factory; select the opposite corner for the salute.
        join=unused
        if i==0:
            # The returned hole lies on the left edge; the left arm uses the right edge.
            wing,join=flipper_left()
        orient=FRONT
        if role=='commander' and i==1:
            wing,join=flipper_left(True)
            orient=FRONT @ spin(UP,160)
        a.attach(wing,to=hinge.stud[0],by=join,orient=orient)
    if tall:
        target=faces[2].open[1]
        mount=a.attach('3023',to=target,by=('hole',0),orient=FRONT,color='white')
        for _ in range(3): mount=a.attach('3023',to=mount.stud[0],by=('hole',0),orient=FRONT,color='white')
        bracket=a.attach('2436a',to=mount.stud[0],by=('hole',1),orient=FRONT @ spin(UP,180),color='black')
        paper,j=escape_map()
        a.attach(paper,to=bracket.open[1],by=j,orient=ID)
    return a

def escape_map():
    a=Assembly('unfolded escape map')
    p=put(a,'3032',c='tan')
    for x in (-20,20):
        a.attach('3068bp32',to=p.stud.near((x-10,0,-30)),by=('hole',0),orient=ID,color='tan')
        a.attach('3069b',to=p.stud.near((x-10,0,10)),by=('hole',0),orient=ID,color='tan')
    for x in (-50,50):
        a.attach('2431',to=p.stud.near((x,0,-30)),by=('hole',3),orient=spin(UP,90),color='tan')
        # Gripping black flipper tips resting over the paper's outer edges.
        tip=a.attach('6141',to=p.stud.near((x,0,-10)),by=('tube',0),orient=ID,color='black')
        a.attach('98138',to=tip.stud[0],by=('tube',0),orient=ID,color='black')
    return a,p.hole.near((-10,8,30))

def fish():
    a=Assembly('large silver fish with round head and forked tail')
    p=put(a,'3795',c='light bluish gray')
    # Two continuous curves form the long oval body, rather than stepped rectangles.
    for z in (-10,10):
        a.attach('93273',to=p.stud.near((30,0,z)),by=('hole',2),orient=spin(UP,90),color='light bluish gray')
    head=a.attach('4032',to=p.stud.near((-50,0,-10)),by=('hole',2),orient=ID,color='light bluish gray')
    eye_mount=a.attach('3794b',to=head.stud.near((-70,-8,10)),by=('hole',0),orient=ID,color='light bluish gray')
    a.attach('98138p07',to=eye_mount.open[0],by=('tube',0),orient=ID,color='white')
    a.attach('3070b',to=head.stud.near((-70,-8,-10)),by=('hole',0),orient=ID,color='light bluish gray')
    a.attach('24246',to=head.stud.near((-50,-8,-10)),by=('hole',0),orient=ID,color='black')
    tail=a.attach('3022',to=p.stud.near((50,0,-10)),by=('hole',0),orient=ID,color='dark azure')
    a.attach('24246',to=tail.stud.near((50,-8,-10)),by=('hole',0),orient=ID,color='black')
    # Small triangular lobes flare from a narrow tail root.
    a.attach('35787',to=tail.stud.near((70,-8,10)),by=('hole',1),orient=spin(UP,90),color='dark azure')
    a.attach('35787',to=tail.stud.near((70,-8,-10)),by=('hole',2),orient=spin(UP,180),color='dark azure')
    return a,p.hole.near((-10,8,10))

def round_penguin():
    a=Assembly('round fish carrier penguin')
    for x in (-20,20):
        f=put(a,'3021',x=x,z=-10,c='orange',r=spin(UP,90))
        for dx in (-10,10): a.attach('24246',to=f.stud.near((x+dx,0,-30)),by=('hole',0),orient=ID,color='orange')
    put(a,'3020',y=-8,z=20)
    put(a,'3710',y=-8,z=-10)
    put(a,'3001',y=-32,z=20)
    put(a,'3010',y=-32,z=-10)
    put(a,'3032',y=-40,z=0)
    faces=[]
    for y in (-80,-120):
        for x in (-40,0,40): faces.append(put(a,'22885',x=x,y=y,z=-30))
    for y in (-64,-88,-112):
        for x in (-20,20): put(a,'3003',x=x,y=y,z=0)
        put(a,'3010',y=y,z=30)
        for x in (-50,50): put(a,'3005',x=x,y=y,z=30)
        for x in (-50,50): put(a,'3004',x=x,y=y,z=0,r=spin(UP,90))
    put(a,'3020',y=-120,z=0)
    put(a,'3710',y=-120,z=30)
    for x in (-50,50): put(a,'3623',x=x,y=-120,z=10,r=spin(UP,90))
    for x in (-30,30):
        q=min((o for f in faces for o in f.open),key=lambda q:sum((u-v)**2 for u,v in zip(q.at,(x,-50,-40))))
        a.attach('93273',to=q,by=('hole',2),orient=FRONT,color='white')
    for x in (-50,50):
        q=min((o for f in faces for o in f.open),key=lambda q:sum((u-v)**2 for u,v in zip(q.at,(x,-50,-40))))
        a.attach('93273',to=q,by=('hole',2),orient=FRONT,color='black')
        put(a,'11477',x=x,y=-120,z=-20)
        put(a,'11477',x=x,y=-120,z=20,r=spin(UP,180))
    for x in (-30,30):
        eh=put(a,'87087',x=x,y=-144,z=-10,c='white')
        a.attach('98138p07',to=eh.open[0],by=('tube',0),orient=FRONT,color='white')
    beak=put(a,'11211',y=-144,z=-10,c='white')
    a.attach('85984',to=beak.open[0],by=('hole',0),orient=FRONT,color='orange')
    put(a,'3001',y=-144,z=20)
    put(a,'3020',y=-152,z=20)
    put(a,'3710',y=-152,z=-10)
    for x in (-20,20):
        put(a,'30602',x=x,y=-152,z=0)
        put(a,'3069b',x=x,y=-160,z=30)
    # A discrete SNOT support carries the fish clear of the curved white belly.
    target=faces[4].open[2] # x=-10, y=-90
    hold=a.attach('3023',to=target,by=('hole',0),orient=FRONT,color='white')
    for _ in range(3): hold=a.attach('3023',to=hold.stud[0],by=('hole',0),orient=FRONT,color='white')
    for ff in faces:
        for q in ff.open:
            if abs(q.at[0])==10 and q.at[1]!=-90: a.attach('3070b',to=q,by=('hole',0),orient=FRONT,color='white')
    f,j=fish()
    a.attach(f,to=hold.stud[0],by=j,orient=FRONT)
    return a

def smallest():
    a=Assembly('smallest tunnel scout penguin')
    for x in (-10,10): put(a,'3023',x=x,z=0,c='orange',r=spin(UP,90))
    put(a,'3022',y=-8)
    put(a,'3003',y=-32)
    belly=put(a,'11211',y=-56,z=-10)
    put(a,'3004',y=-56,z=10)
    mid=a.attach('3794b',to=belly.open[0],by=('hole',0),orient=FRONT,color='white')
    a.attach('54200',to=mid.open[0],by=('hole',0),orient=FRONT,color='orange')
    for x in (-10,10):
        eh=put(a,'87087',x=x,y=-80,z=-10,c='white')
        a.attach('98138p07',to=eh.open[0],by=('tube',0),orient=FRONT,color='white')
    put(a,'3004',y=-80,z=10)
    put(a,'30602',y=-80)
    return a

def bucket():
    a=Assembly('overturned galvanized bucket podium')
    # Broad open rim underneath, tapering to the upturned bottom.
    rim=put(a,'60474',c='dark bluish gray')
    cone=a.attach('3943b',to=rim.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    top=a.attach('3022',to=cone.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    # Enlarged bottom supports the commander's feet.
    footrest=a.attach('60474',to=top.stud[0],by=('hole',3),orient=ID,color='light bluish gray')
    clip=a.attach('61252',to=footrest.stud.near((-10,-64,30)),by=('hole',0),orient=spin(UP,180),color='dark bluish gray')
    a.attach('71861',to=clip.clip[0],by=('bar',0),orient=ID,color='light bluish gray')
    return a,footrest

def wooden_crate():
    a=Assembly('open wood-grain crate with raised hinged lid')
    # Ring-shaped base leaves an actual opening down into the tunnel.
    for z in (-50,50): put(a,'3666',y=-8,z=z,c='reddish brown')
    for x in (-50,50): put(a,'3710',x=x,y=-8,c='reddish brown',r=spin(UP,90))
    for y in (-32,-56):
        for z,ang in ((-50,0),(50,180)):
            holders=[put(a,'11211',x=x,y=y,z=z,c='reddish brown',r=spin(UP,ang)) for x in (-40,0,40)]
            target=min((o for h in holders for o in h.open),key=lambda o:o.at[0] if ang==0 else -o.at[0])
            a.attach('6636p10',to=target,by=('hole',0),orient=spin(UP,ang) @ FRONT,color='tan')
        for x,ang in ((-50,-90),(50,90)):
            hs=[put(a,'11211',x=x,y=y,z=z,c='reddish brown',r=spin(UP,ang)) for z in (-20,20)]
            orient=spin(UP,ang) @ FRONT
            target=hs[1].open[0] if ang==-90 else hs[0].open[0]
            a.attach('2431p03',to=target,by=('hole',0),orient=orient,color='tan')
    for x in (-50,50):
        for z in (-50,50): put(a,'98138',x=x,y=-64,z=z,c='dark bluish gray')
    put(a,'3023',y=-64,z=50,c='reddish brown')
    base=put(a,'3937',y=-88,z=50,c='reddish brown',r=spin(UP,180))
    lid=Assembly('six plank raised crate lid')
    h=put(lid,'3938',c='reddish brown')
    p=lid.attach('3958',to=h.open[0],by=('hole',12),orient=ID,color='reddish brown')
    for x in (-40,0,40):
        for z in (10,50,90):
            if x==0 and z==10: continue
            lid.attach('11203',to=p.hole.near((x-10,0,z-10)),by=('open',0),orient=ID,color='dark tan')
    for z in range(0,101,20):
        lid.attach('6636p10',to=p.stud.near((-50,-8,z)),by=('hole',0),orient=ID,color='tan')
    a.attach(lid,to=base.hinge[0],by=h.hinge[0],orient=spin(UP,180) @ spin((1,0,0),90))
    return a

def secret_tunnel():
    a=Assembly('concealed tunnel and rocky bank')
    # Four-stud clear portal, opening toward the viewer (-Z).
    for x in (-50,50):
        for z in range(-70,51,20):
            for y in (-24,-48): put(a,'3005',x=x,y=y,z=z,c='dark tan')
            if z!=-70:
                for y in (-72,-96): put(a,'3005',x=x,y=y,z=z,c='dark tan')
    for y in (-24,-48,-72,-96): put(a,'3010',y=y,z=50,c='dark brown')
    arch=put(a,'3307',y=-96,z=-70,c='dark tan')
    # The platform is a ring, allowing a view from the open crate into the shaft.
    for z in (-60,40): put(a,'3795',y=-104,z=z,c='dark tan')
    for x in (-50,50): put(a,'3623',x=x,y=-104,z=-10,c='dark tan',r=spin(UP,90))
    a.add(wooden_crate(),pose=move(0,-104,0))
    # Layered grey outcrops conceal the man-made portal sides.
    for side in (-1,1):
        for j,z in enumerate((-40,0,40)):
            for k,y in enumerate((-24,-48)):
                put(a,'3003',x=side*80,y=y,z=z,c=('dark bluish gray' if (j+k)%2 else 'light bluish gray'))
            put(a,'3039',x=side*70,y=-72,z=z,c='light bluish gray',r=spin(UP,side*90))
    return a

def build():
    scene=Assembly('OPERATION FISHBONE - The Great Zoo Escape')
    # A substantial interlocked, two-brick plinth, 40 x 32 studs.
    for x in range(0,40,8):
        for z in range(0,32,8): put(scene,'41539',x=(x+3.5)*20,z=(z+3.5)*20,c='black')
    for y in (-24,-48):
        for x in range(0,40,4):
            for z in range(0,32,2):
                c='dark bluish gray' if y==-48 else 'black'
                put(scene,'3001',x=(x+1.5)*20,y=y,z=(z+.5)*20,c=c)
    # The offset floor plates bridge all seams between base modules.
    xs=[(0,2)]+[(x,4) for x in range(2,38,4)]+[(38,2)]
    zs=[(0,1)]+[(z,2) for z in range(1,31,2)]+[(31,1)]
    plate={(2,1):'3023',(4,1):'3710',(2,2):'3022',(4,2):'3020'}
    for x,w in xs:
        for z,d in zs:
            put(scene,plate[w,d],x=(x+(w-1)/2)*20,y=-56,z=(z+(d-1)/2)*20,c='tan' if x>=26 else 'light bluish gray')
    reserved=set()
    def reserve(x0,x1,z0,z1):
        reserved.update((x,z) for x in range(x0,x1+1) for z in range(z0,z1+1))
    # Perimeter fence: stone posts, steel lattice, continuous top rails.
    for x in (1,8,15,22,29,36):
        for z in (1,29):
            for y in (-80,-104,-128): put(scene,'3005',x=x*20,y=y,z=z*20,c='dark bluish gray')
            put(scene,'54200',x=x*20,y=-128,z=z*20,c='light bluish gray')
            reserve(x,x,z,z)
    for z in (8,15,22):
        for x in (1,36):
            for y in (-80,-104,-128): put(scene,'3005',x=x*20,y=y,z=z*20,c='dark bluish gray')
            put(scene,'54200',x=x*20,y=-128,z=z*20,c='light bluish gray')
            reserve(x,x,z,z)
    for x in (4.5,11.5,18.5,25.5,32.5):
        for z in (1,29):
            f=put(scene,'30077',x=x*20,y=-104,z=z*20,c='light bluish gray')
            scene.attach('6636',to=f.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
            reserve(int(x-2.5),int(x+2.5),z,z)
    for z in (4.5,11.5,18.5,25.5):
        for x in (1,36):
            f=put(scene,'30077',x=x*20,y=-104,z=z*20,c='light bluish gray',r=spin(UP,90))
            scene.attach('6636',to=f.stud[0],by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
            reserve(x,x,int(z-2.5),int(z+2.5))
    # The crew are staggered, keeping all faces and props visible from the front.
    podium,rest=bucket()
    scene.add(podium,pose=move(170,-64,190))
    scene.add(penguin(),pose=move(170,-136,190))
    reserve(6,11,7,12)
    scene.add(penguin('navigator'),pose=move(350,-64,430))
    reserve(15,20,18,23)
    scene.add(round_penguin(),pose=move(410,-64,190))
    reserve(17,24,7,12)
    scene.add(secret_tunnel(),pose=move(610,-56,430))
    reserve(25,35,17,25)
    scene.add(smallest(),pose=move(610,-64,330))
    reserve(29,32,15,17)
    # Excavated earth is on the crate's rear (+Z), opposite the tunnel mouth.
    for i,x in enumerate((29.5,31.5,33.5)):
        for j,z in enumerate((25.5,27.5)):
            b=put(scene,'3003',x=x*20,y=-80,z=z*20,c='dark brown')
            for level in range(2 + (1 if i==1 else 0)):
                b=scene.attach('3003',to=b.stud[0],by=('hole',0),orient=ID,color='reddish brown' if level%2 else 'dark brown')
            cap=scene.attach('3039',to=b.stud[0],by=('hole',0),orient=ID,color='dark tan' if j else 'reddish brown')
            rubble=scene.attach('6141',to=cap.stud[(i+j)%2],by=('tube',0),orient=ID,color='dark brown')
            scene.attach('54200',to=rubble.stud[0],by=('hole',0),orient=spin(UP,90*i),color='reddish brown')
    reserve(29,34,25,28)
    for y in (-80,-104,-128,-152): put(scene,'3004',x=700,y=y,z=530,c='dark brown' if y in (-80,-128) else 'reddish brown',r=spin(UP,90))
    put(scene,'3040b',x=700,y=-176,z=540,c='dark tan')
    reserve(35,35,26,27)
    # Small glacial outcrop beside the blue pool.
    put(scene,'3031',x=130,y=-64,z=510,c='white')
    for x in (110,150):
        for z in (490,530):
            b=put(scene,'3003',x=x,y=-88,z=z,c='white')
            if x==110 and z==530: b=scene.attach('3003',to=b.stud[0],by=('hole',0),orient=ID,color='white')
            scene.attach('30602',to=b.stud[0],by=('hole',3 if z==530 else 0),orient=spin(UP,180) if z==530 else ID,color='white')
    reserve(5,8,24,27)
    # Rounded pebbles and foot tracks remain attached to the floor.
    for x,z in [(15,13),(16,13),(18,14),(19,14),(21,15),(22,15),(24,16),(25,16)]:
        reserved.add((x,z));put(scene,'98138',x=x*20,y=-64,z=z*20,c='dark tan')
    for x,z in [(27,14),(28,14),(33,15),(34,16),(26,27),(27,27),(28,26)]:
        reserved.add((x,z));put(scene,'6141',x=x*20,y=-64,z=z*20,c='dark tan')
        put(scene,'54200',x=x*20,y=-64,z=z*20,c='dark tan')
    # An icy pool and irregular snow/sand patches make the enclosure read as a habitat.
    cells={}
    for x in range(40):
        for z in range(32):
            if (x,z) in reserved: continue
            if 3<=x<=14 and 24<=z<=27 and not ((x in (3,14)) and z in (24,27)):
                c='medium azure' if (x+z)%4 else 'dark azure'
            elif x>=26 and 4<=z<=28:
                c='tan' if (x+2*z)%7 else 'dark tan'
            elif (x<17 and z>15) or (5<x<31 and 4<z<17):
                c='white'
            else: c='light bluish gray'
            cells[x,z]=c
    # Greedy rectangular tiling gives calm surfaces while leaving selected studded work areas.
    for z in range(32):
        for x in range(40):
            if (x,z) not in cells: continue
            c=cells[x,z]; w=d=1; stem='3070b'
            if all(cells.get((x+dx,z+dz))==c for dx in (0,1) for dz in (0,1)):
                w=d=2;stem='3068b'
            elif cells.get((x+1,z))==c:
                w=2;stem='3069b'
            put(scene,stem,x=(x+(w-1)/2)*20,y=-64,z=(z+(d-1)/2)*20,c=c)
            for dx in range(w):
                for dz in range(d): cells.pop((x+dx,z+dz),None)
    return scene

if __name__=='__main__':
    m=build()
    check(m)
    output_dir=Path(__file__).resolve().parent
    m.write(output_dir / 'model.mpd')
    view(m,output_dir / 'preview.png',az=25,el=28,width=1800,height=1200)
