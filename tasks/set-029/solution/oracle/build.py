"""Midnight Snack — a brick-built railway encounter.

All coordinates are on the LEGO module, except connector-mounted decorations.
The giant is a bonded, stepped sculpture; its knees, shoulders and knuckles
are dressed with circular armour and sideways-built panels.
"""
from brickagent import Assembly, ID, UP, move, spin, check, view
from pathlib import Path
import random

BRICKS = {(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',
          (6,1):'3009',(8,1):'3008',(2,2):'3003',(3,2):'3002',
          (4,2):'3001',(6,2):'2456',(8,2):'3007',(10,2):'3006'}
PLATES = {(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',
          (6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',
          (4,2):'3020',(6,2):'3795',(8,2):'3034',(8,4):'3035',
          (8,6):'3036'}
TILES = {(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(6,1):'6636',
         (8,1):'4162',(2,2):'3068b'}

def rect(a, table, x, z, w, d, top, c):
    """Bonded grid rectangle. x/z locate the lower corner in studs."""
    cells={(i,j) for i in range(x,x+w) for j in range(z,z+d)}
    return tessellate(a,cells,table,top,c)

def tessellate(a,cells,table,top,c, special=None,turn=False,axis=None):
    cells=set(cells); result=[]; special=special or {}
    for (i,j), (stem,angle,col,key) in special.items():
        if (i,j) not in cells: continue
        o=a.add(stem,pose=move(20*(i+.5),-top,20*(j+.5))@spin(UP,angle),color=col)
        result.append(o); cells.remove((i,j)); key.append(o)
    # Offset every second strip's first seam by a stud.
    if axis and (1,1) in table:
        starts={}
        for i,j in cells:
            line=j if axis=='x' else i
            v=i if axis=='x' else j
            starts[line]=min(starts.get(line,v),v)
        for line,v in starts.items():
            if (line+int(top//8))%2==0: continue
            i,j=(v,line) if axis=='x' else (line,v)
            result.append(a.add(table[1,1],pose=move(20*(i+.5),-top,20*(j+.5)),color=c))
            cells.remove((i,j))
    choices=[]
    for (w,d),stem in table.items():
        if axis != 'z': choices.append((w*d,w,d,stem,0))
        if w!=d and axis != 'x': choices.append((w*d,d,w,stem,90))
        elif w==d and axis=='z': choices.append((w*d,w,d,stem,0))
    choices.sort(key=lambda v:(v[0],v[2] if turn else v[1]),reverse=True)
    while cells:
        i,j=min(cells,key=lambda t:(t[1],t[0]))
        for _,w,d,stem,angle in choices:
            footprint={(i+u,j+v) for u in range(w) for v in range(d)}
            if footprint<=cells:
                o=a.add(stem,pose=move(20*(i+w/2),-top,20*(j+d/2))@spin(UP,angle),color=c)
                result.append(o); cells-=footprint; break
    return result

def footprint(x,z,w,d,chamfer=0):
    return {(i,j) for i in range(x,x+w) for j in range(z,z+d)
            if not (chamfer and (i in (x,x+w-1)) and (j in (z,z+d-1)))}

def disk(a, holder, stem='3960', c='light bluish gray'):
    o=a.attach(stem,to=holder.open[0],by=('tube',0),color=c)
    return o

def armor_panel(kind):
    """Sideways-built rolled armor, with a connector on its hidden face."""
    a=Assembly('rolled armor · '+kind)
    if kind=='chest':
        p=a.add('3036',color='dark bluish gray')
        for x in [-2,2]:
            for z in [-2,2]:
                a.add('88930',pose=move(x*20,0,z*20)@spin(UP,180 if z<0 else 0),color='light bluish gray')
        rect(a,PLATES,-4,-1,8,2,8,'dark bluish gray')
        for x in [-4,-2,0,2]:
            for z in [-1,0]:
                a.add('2412b',pose=move((x+1)*20,-16,(z+.5)*20),color='dark bluish gray')
        return a,p.hole[1]
    if kind in ('knee','forearm'):
        p=a.add('3031',color='dark bluish gray')
        if kind=='knee':
            for x in [-1,1]:
                for z in [-1,1]:
                    a.add('3068b',pose=move(x*20,-8,z*20),color='light bluish gray')
        else:
            for z in [-1,1]:
                a.add('88930',pose=move(0,0,z*20)@spin(UP,180 if z<0 else 0),color='light bluish gray')
        return a,p.hole[6 if kind=='knee' else 4]
    p=a.add('3795',color='dark bluish gray')
    a.add('88930',pose=move(-20,0,0),color='light bluish gray')
    a.add('15068',pose=move(40,0,0),color='light bluish gray')
    return a,p.hole[3]

def build_base():
    a=Assembly('01 · beveled exhibition plinth')
    rect(a,BRICKS,-18,-24,36,48,-16,'black')
    rect(a,PLATES,-18,-24,36,48,-8,'dark bluish gray')
    # Cross the seams of the foundation with the terrain plates.
    rect(a,PLATES,-18,-24,36,48,0,'dark green')
    # Finished black front and side rim.
    for z in range(-20,24,4):
        rect(a,TILES,-18,z,1,4,8,'black')
        rect(a,TILES,17,z,1,4,8,'black')
    rect(a,TILES,-17,23,34,1,8,'black')
    return a

def build_track():
    a=Assembly('02 · torn railway and exposed sleepers')
    # The ballast uses a continuous lower plate so that every sleeper seats.
    rect(a,PLATES,-4,-22,8,44,8,'dark bluish gray')
    for z in range(-22,22,2):
        rect(a,PLATES,-4,z,8,1,16,'reddish brown')
        # Exposed sleeper ends have weathered, smooth wood grain strips.
        rect(a,TILES,-4,z,1,1,24,'dark brown')
        rect(a,TILES,3,z,1,1,24,'dark brown')
    # Raised, plate-built rails, with a long ragged missing stretch.
    for x, intervals in [(-3,[(-22,-10),(4,22)]),(2,[(-22,-12),(6,22)])]:
        for lo,hi in intervals:
            rect(a,PLATES,x,lo,1,hi-lo,24,'dark bluish gray')
            rect(a,TILES,x,lo,1,hi-lo,32,'light bluish gray')
    for x,z in [(-3,-10),(2,-12),(-3,3),(2,5)]:
        if z>0:
            rect(a,PLATES,x,z,1,1,16,'reddish brown')
        rect(a,PLATES,x,z,1,1,24,'dark bluish gray')
        a.add('54200',pose=move(20*(x+.5),-24,20*(z+.5)),color='light bluish gray')
    # Fishplates and remaining fastening studs.
    for z in range(-20,22,2):
        if -10<=z<6: continue
        for x in [-1.5,1.5]:
            a.add('6141',pose=move(x*20,-24,(z+.5)*20),color='dark bluish gray')
    # The lamp's expanding pool of light runs along the exposed wooden ties.
    for z in range(8):
        w=6 if z<2 else 4 if z<4 else 2
        if z%2:
            rect(a,PLATES,-w//2,z,w,1,16,'dark bluish gray')
        rect(a,TILES,-w//2,z,w,1,24,'trans yellow')
    return a

def build_giant():
    a=Assembly('03 · the hungry iron giant')
    layers={l:set() for l in range(26)}
    def fill(l,x,z,w,d,ch=1): layers[l]|=footprint(x,z,w,d,ch)
    for x in [-11,5]:
        for l in range(3): fill(l,x,-12,6,9)
        for l,z in enumerate([-10,-9,-9,-8,-7],3): fill(l,x+1,z,4,4,0)
        for l in range(7,10): fill(l,x,-6,6,6)
    for l,z in enumerate([-7,-9,-10,-12],10):
        fill(l,-10,z,5,5); fill(l,5,z,5,5)
    for l in [13,14]: fill(l,-7,-13,14,6)
    for l,w,z in [(15,10,-13),(16,10,-12),(17,12,-12),(18,12,-11),(19,12,-10),(20,10,-9)]:
        fill(l,-w//2,z,w,7)
    fill(21,-2,-7,4,4,0)
    # Shoulder masses and the bent right arm bringing metal to the mouth.
    for l in range(18,21):
        fill(l,-10,-8,4,5); fill(l,6,-8,4,5)
    for l,x,z in [(15,10,-2),(16,10,-3),(17,9,-4),(18,8,-5)]: fill(l,x,z,4,4)
    for l in [14,15]: fill(l,10,-1,4,4)
    for l,x in [(16,9),(17,8),(18,7),(19,6)]: fill(l,x,0,4,4)
    for l in [20,21]: fill(l,3,0,5,4,0)
    # The other arm folds down to rest beside the forward knee.
    for l,x,z in [(17,-12,-6),(16,-13,-5),(15,-13,-4),(14,-13,-3),
                  (13,-13,-2),(12,-12,-1),(11,-11,0),(10,-10,1),
                  (9,-9,1),(8,-8,1)]: fill(l,x,z,4,4)
    # Broad squared chin, open mouth, long face and a domed cranium.
    fill(22,-3,-6,6,4)
    fill(22,-4,-2,2,2,0); fill(22,2,-2,2,2,0)
    for l in [23,24]: fill(l,-4,-6,8,6)
    fill(25,-3,-5,6,4)
    specials={l:{} for l in layers}
    eyes=[]; cheek=[]; chest=[]; knees=[]; shoulders=[]; ears=[]; elbows=[]
    fronts=[]; boots=[]; mouth=[]; forearm=[]
    def stud(l,i,j,angle,arr,c='light bluish gray'):
        specials[l][i,j]=('87087',angle,c,arr)
    # Front-facing studs are native side-stud bricks turned 180 degrees.
    for i in [-3,2]: stud(24,i,-1,180,eyes)
    # The cheeks stay recessed beneath the circular eye sockets.
    stud(18,-4,-5,180,chest)
    for i in [-9,7]: stud(8,i,-1,180,fronts)
    for i in [-10,6]: stud(1,i,-4,180,boots)
    stud(22,-1,-3,180,mouth,'black')
    stud(18,8,3,180,forearm)
    for side in [-1,1]:
        stud(8,-11 if side<0 else 10,-3,270 if side<0 else 90,knees)
        stud(19,-10 if side<0 else 9,-6,270 if side<0 else 90,shoulders)
        stud(24,-4 if side<0 else 3,-4,270 if side<0 else 90,ears)
    stud(14,13,0,90,elbows)
    # Fill the sculpture, alternating the bond direction at every level.
    for l,cells in layers.items():
        c='dark bluish gray' if l in [3,7,10,14,21] else 'light bluish gray'
        tessellate(a,set(specials[l]),{},24*(l+1),c,specials[l])
        core=cells-set(specials[l])
        strips={k:v for k,v in PLATES.items() if k[1]==1}
        for step in range(3):
            top=24*l+8*(step+1)
            course=set(core)
            # Cross the four small seams beside chamfered joint corners.
            corner_bonds={320:(-13,0),344:(-13,-2),416:(9,-2),560:(-3,-6)}
            if top in corner_bonds:
                i,j=corner_bonds[top]
                course-={(i,j),(i+1,j)}
                a.add('3023',pose=move((i+1)*20,-top,(j+.5)*20),color=c)
            tessellate(a,course,strips,top,c,axis='x' if (step+l)%2==0 else 'z')
    # Smooth exposed ledges retain deliberate seams between the armor shells.
    for l in range(21):
        exposed=layers[l]-layers[l+1]
        if l==2:
            exposed={(i,j) for i,j in exposed if not(-6<=j<-3)}
        if l==20:
            exposed={(i,j) for i,j in exposed if not(3<=i<8 and 0<=j<4)}
        tessellate(a,exposed,TILES,24*(l+1)+8,'light bluish gray')
    for h in chest+fronts+boots+forearm:
        kind='chest' if h in chest else 'knee' if h in fronts else 'forearm' if h in forearm else 'boot'
        panel,back=armor_panel(kind)
        target=h.open[0]
        if kind=='chest':
            spacer=a.attach('3062b',to=target,by=('tube',0),color='dark bluish gray')
            target=spacer.open[0]
        a.attach(panel,to=target,by=back,orient=spin((1,0,0),-90))
    # A dark recess and a separate lower lip make the mouth an actual opening.
    a.attach('2431',to=mouth[0].open[0],by=('hole',1),orient=spin((1,0,0),-90),color='black')
    rect(a,PLATES,-4,-2,8,2,528,'light bluish gray')
    for h in knees+shoulders:
        if h in shoulders:
            shaft=a.attach('3062b',to=h.open[0],by=('tube',0),color='dark bluish gray')
            shaft=a.attach('3062b',to=shaft.open[0],by=('tube',0),color='dark bluish gray')
            o=a.attach('3960',to=shaft.open[0],by=('tube',0),color='dark bluish gray')
        else:
            o=disk(a,h,c='dark bluish gray')
        p=a.attach('4032a',to=o.stud[0],by=('tube',0),color='light bluish gray')
        a.attach('4150',to=p.stud[0],by=('hole',0),color='dark bluish gray')
    for h in ears+elbows:
        o=disk(a,h,'4740','dark bluish gray')
        a.attach('98138',to=o.open[0],by=('tube',0),color='light bluish gray')
    for h in eyes:
        bezel=disk(a,h,'4740','black')
        lens=a.attach('4032a',to=bezel.open[0],by=('tube',0),color='trans yellow')
        a.attach('4150',to=lens.stud[0],by=('hole',0),color='trans yellow')
    for h in cheek:
        a.attach('98138',to=h.open[0],by=('tube',0),color='dark bluish gray')
    # Smooth crown: curved slopes meet down the helmet's centre line.
    for x in [-3,-1,1]:
        a.add('88930',pose=move((x+1)*20,-624,-60)@spin(UP,90),color='light bluish gray')
    # Toe armour and panel seams.
    for x in [-11,5]:
        for dx in [1,3]:
            a.add('15068',pose=move((x+dx+1)*20,-72,-80),color='light bluish gray')
    # Four individually curled fingers surround the rail. Open centre channel.
    for x in [3,4,5,6]:
        rect(a,BRICKS,x,3,1,1,552,'dark bluish gray')
        rect(a,PLATES,x,2,1,2,560,'light bluish gray')
        rect(a,PLATES,x,1,1,2,568,'light bluish gray')
        rect(a,TILES,x,2,1,1,576,'light bluish gray')
    # Thumb curls in from the other side, with a visible black separation.
    rect(a,BRICKS,7,0,1,1,552,'light bluish gray')
    rect(a,PLATES,6,0,2,1,560,'light bluish gray')
    rect(a,TILES,6,0,1,1,568,'dark bluish gray')
    # The torn I-section turns up and into the mouth; the fist wraps its web.
    rect(a,PLATES,0,1,10,1,536,'dark bluish gray')
    rect(a,TILES,1,1,9,1,544,'light bluish gray')
    rect(a,PLATES,0,-1,1,3,544,'dark bluish gray')
    rect(a,TILES,0,-1,1,3,552,'light bluish gray')
    return a

def build_sky():
    a=Assembly('04 · midnight sky, stars and crescent')
    stars={(3,-15), (8,11),(15,-13),(22,14),(24,5),(18,16),(12,-16)}
    holders=[]; moon=[]
    for l in range(28):
        cells=footprint(-18,-24,36,2,0)
        sp={}
        for ll,i in stars:
            if l==ll: sp[i,-23]=('87087',180,'dark blue',holders)
        if l==24: sp[-12,-23]=('87087',180,'dark blue',moon)
        tessellate(a,cells,BRICKS,24*(l+1),'dark blue',sp,turn=bool(l%2))
    for h in holders:
        o=a.attach('6141',to=h.open[0],by=('tube',0),color='white')
        a.attach('98138',to=o.stud[0],by=('tube',0),color='white')
    # Two offset round dishes describe the lit rim and shadow of the moon.
    h=moon[0]
    shaft=a.attach('3062b',to=h.open[0],by=('tube',0),color='dark blue')
    rim=a.attach('3961',to=shaft.open[0],by=('tube',0),color='white')
    reach=a.attach('3023',to=rim.stud[2],by=('hole',0),orient=rim.pose,color='dark blue')
    spacer=a.attach('3062b',to=reach.stud[1],by=('tube',0),color='dark blue')
    a.attach('44375b',to=spacer.open[0],by=('hole',0),orient=rim.pose,color='dark blue')
    return a

def build_train():
    a=Assembly('05 · approaching night express')
    # Discreet display supports connect the train into the intact track.
    for z in [12,16,20]:
        rect(a,PLATES,-1,z,2,1,24,'black')
        rect(a,BRICKS,-1,z,2,1,48,'black')
        rect(a,BRICKS,-1,z,2,1,72,'black')
    # Axle-bearing side frames, three pairs of genuine train wheels.
    for z in [11,15,19]:
        for x in [-1.5,1.5]:
            b=a.add('3700',pose=move(x*20,-72,z*20)@spin(UP,90),color='black')
            if x<0: left=b
        axle=a.attach('3706',to=left.socket[0],by=('axle',0),orient=ID,slide=30,color='black')
        for sign in [-1,1]:
            a.attach('55423',to=axle.axle[0],by=('cross',0),orient=spin(UP,-90 if sign>0 else 90),slide=-sign*50,color='black')
    rect(a,PLATES,-2,8,4,13,80,'black')
    rect(a,PLATES,-2,8,4,13,88,'black')
    rect(a,PLATES,-2,8,4,13,96,'black')
    rect(a,PLATES,-3,8,6,13,104,'dark red')
    # Rear cab with hollow windows; roof overhangs the boiler.
    rect(a,BRICKS,-3,17,6,4,128,'black')
    for x in [-2.5,2.5]:
        for z in [17.5,20.5]:
            a.add('3005',pose=move(x*20,-152,z*20),color='black')
        win=a.add('60592',pose=move(x*20,-176,19*20)@spin(UP,90),color='black')
    rect(a,BRICKS,-2,20,4,1,152,'black')
    rect(a,BRICKS,-2,20,4,1,176,'black')
    rect(a,PLATES,-3,17,6,4,184,'black')
    for x in [-3,-2,-1,0,1,2]:
        a.add('93273',pose=move((x+.5)*20,-184,380),color='black')
    # Horizontal circular boiler, carried on an upright sideways-stud bulkhead.
    h=a.add('87087',pose=move(-10,-152,350),color='black')
    b=a.attach('6222',to=h.open[0],by=('hole',3),orient=spin((1,0,0),90),color='black')
    for n in range(5):
        b=a.attach('6222',to=b.open[3],by=('hole',3),orient=spin((1,0,0),90),color='black' if n%3 else 'dark bluish gray')
    face=a.attach('60474',to=b.open[3],by=('hole',3),orient=spin((1,0,0),90),color='black')
    # Large yellow lamp at the front, visibly directed up the railway.
    lamp=a.attach('4032a',to=face.stud[4],by=('hole',0),orient=spin((1,0,0),90),color='pearl gold')
    a.attach('4150',to=lamp.stud[0],by=('hole',0),orient=spin((1,0,0),90),color='trans yellow')
    # A rear bulkhead seats the SNOT boiler mount into the chassis.
    # The boiler mount sits directly on the cab's front floor.
    # Thin boiler straps carry the chimney and brass steam dome.
    for z in [10,13]:
        for x in [-3,2]:
            for ht in [128,152,176,200]:
                rect(a,BRICKS,x,z,1,2,ht,'black')
        strap=rect(a,PLATES,-3,z,6,2,208,'black')[0]
        a.add('3941',pose=move(0,-232,(z+1)*20),color='black' if z==10 else 'pearl gold')
        if z==10:
            chimney=a.add('3941',pose=move(0,-256,(z+1)*20),color='black')
            a.attach('3960',to=chimney.stud[0],by=('tube',0),color='black')
        else:
            a.add('30367c',pose=move(0,-256,(z+1)*20),color='pearl gold')
    # Buffer beam, cowcatcher and tiny red marker lights.
    rect(a,BRICKS,-2,8,4,1,128,'dark red')
    for x in [-3,2]:
        h=a.add('87087',pose=move((x+.5)*20,-128,170),color='black')
        disk(a,h,'4740','black')
    return a

def build_boy():
    a=Assembly('06 · the boy looking up')
    hips=a.add('3815b',color='dark blue')
    for stem,n in [('3816',0),('3817',1)]:
        a.attach(stem,to=hips.hinge[n],by=('hinge',0),color='dark blue')
    torso=a.attach('973',to=hips.fixed[1],by=('fixed',0),color='dark red')
    for stem,n,angle in [('3818',0,175),('3819',1,185)]:
        arm=a.attach(stem,to=torso.hinge[n],by=('hinge',0),yaw=angle,color='dark red')
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=a.attach('3626bp01',to=torso.pin[0],by=('socket',0),yaw=-20,color='yellow')
    a.attach('3901',to=head.open[0],by=('tube',0),color='reddish brown')
    return a

def build():
    scene=Assembly('MIDNIGHT SNACK · railway encounter')
    scene.add(build_base())
    scene.add(build_track())
    scene.add(build_giant())
    scene.add(build_sky())
    scene.add(build_train())
    boy=build_boy()
    # Native face points -Z; turn him toward the huge figure across the tracks.
    scene.add(boy,pose=move(-180,-40,231.25))
    # A small mossy verge, stones, and rail scrap frame the action.
    ground=Assembly('07 · moonlit verge')
    rng=random.Random(17)
    trees=[(-14,-18),(14,-17),(15,-8)]
    available=[(x,z) for x in list(range(-16,-12))+list(range(13,16)) for z in range(-20,21)
               if all(abs(x+.5-tx)>2.5 or abs(z+.5-tz)>2.5 for tx,tz in trees)]
    for x,z in rng.sample(available,75):
        ground.add('6141',pose=move((x+.5)*20,-8,(z+.5)*20),color=rng.choice(['olive green','dark green','dark bluish gray']))
    for x,z in trees:
        ground.add('3471',pose=move(x*20,-8,z*20),color='dark green')
    scene.add(ground)
    display=Assembly('MIDNIGHT SNACK')
    display.add(scene,pose=spin(UP,180))
    return display

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=25,el=18,width=1600,height=1200)
