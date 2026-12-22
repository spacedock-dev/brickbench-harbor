"""After the Campaign -- a brick-built officer on a wave-washed shore."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, measure, check, view


def build():
    model = Assembly('After the Campaign')
    def put(stem, x, z, b, color, turn=0):
        """Lower-left footprint cell and underside height in plates."""
        rot = spin(UP, turn)
        # Bounds are used only for quarter-turn, upright placements.
        lo, hi = measure(stem)
        if stem=='87087':lo=(-10,lo[1],-10)
        if stem=='11211':lo=(-20,lo[1],-10)
        if stem=='3937':lo=(-20,lo[1],-10)
        if stem=='3938':lo=(-20,lo[1],-10)
        pts = [rot((xx, yy, zz)) for xx in (lo[0],hi[0]) for yy in (lo[1],hi[1]) for zz in (lo[2],hi[2])]
        xmin=round(min(p[0] for p in pts)); zmin=round(min(p[2] for p in pts))
        ymax=round(max(p[1] for p in pts))
        return model.add(stem, pose=move((x-.5)*20-xmin, -8*b-ymax, (z-.5)*20-zmin)@rot, color=color)
    def brick(w,d,x,z,b,c):
        stems={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',
               (2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
        if (w,d) in stems:return put(stems[w,d],x,z,b,c)
        return put(stems[d,w],x,z,b,c,90)
    def plate(w,d,x,z,b,c):
        stems={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',
               (2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',
               (4,4):'3031',(6,4):'3032',(8,4):'3035',(6,6):'3958'}
        if (w,d) in stems:return put(stems[w,d],x,z,b,c)
        return put(stems[d,w],x,z,b,c,90)
    def tile(w,d,x,z,b,c):
        stems={(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',(6,1):'6636',
               (8,1):'4162',(2,2):'3068b',(3,2):'26603',(4,2):'87079'}
        if (w,d) in stems:return put(stems[w,d],x,z,b,c)
        return put(stems[d,w],x,z,b,c,90)
    # A framed 16 x 16 display base. All water and land lock to the same plate.
    put('91405',-7,-7,-1,'black')
    for z in range(-6,8,2):
        plate(6,2,-6,z,0,'dark blue');plate(6,2,0,z,0,'dark blue');plate(2,2,6,z,0,'dark blue')
    for x in (-7,8):
        tile(1,8,x,-7,0,'black');tile(1,8,x,1,0,'black')
    tile(6,1,-6,-7,0,'black');tile(8,1,0,-7,0,'black')
    tile(6,1,-6,8,0,'black');tile(8,1,0,8,0,'black')
    # Main rock: a stepped central core and outward-facing facets.
    for z in (0,2,4):brick(6,2,-5,z,1,'dark bluish gray')
    brick(2,2,-3,2,4,'dark bluish gray')
    for z in (0,2,4):
        put('3039',-5,z,4,'light bluish gray',90)
        put('3039',-1,z,4,'dark bluish gray',270)
    put('3039',-3,0,4,'light bluish gray')
    put('3039',-3,4,4,'light bluish gray',180)
    # The upper layers bridge the lower facets with genuine stud joins.
    plate(4,4,-4,1,7,'dark bluish gray')
    brick(4,2,-4,1,8,'dark bluish gray')
    brick(4,1,-4,3,8,'dark bluish gray')
    for x in (-4,-3,-2,-1):
        skirt_mount=put('87087',x,4,8,'black',180)
        model.attach('63864',to=skirt_mount.open[0],by=('hole',2),orient=spin((1,0,0),-90)@spin(UP,90),color='black')
    brick(4,2,-4,1,11,'light bluish gray')
    put('3039',-4,3,11,'black',180)
    put('3039',-2,3,11,'black',180)
    # The rear outcrop has a broad faceted base and a narrow summit.
    for z in (2,4,6):brick(6,2,2,z,1,'dark bluish gray')
    brick(2,2,4,4,4,'dark bluish gray')
    for z in (4,5):
        put('3040b',2,z,4,'light bluish gray',270)
        put('3040b',6,z,4,'dark bluish gray',90)
    put('3039',4,2,4,'light bluish gray')
    put('3039',4,6,4,'light bluish gray',180)
    # Low corner facets complete the irregular shoreline.
    for x,z,t in [(2,2,0),(6,2,270),(2,6,90),(6,6,180)]:
        shard=put('3045',x,z,4,'dark bluish gray',t)
        model.attach('54200',to=shard.stud[0],by=('hole',0),orient=spin(UP,t+90),color='light bluish gray' if x==2 else 'dark bluish gray')
    plate(2,2,4,4,7,'light bluish gray')
    brick(2,2,4,4,8,'dark bluish gray')
    # Broad bicorne: two swept points, central crown and a white cockade.
    plate(6,2,2,4,11,'black')
    for z in (4,5):
        put('3040b',2,z,12,'black',270)
        put('3040b',6,z,12,'black',90)
    crown=put('11211',4,4,12,'black')
    brick(2,1,4,5,12,'black')
    model.attach('98138',to=crown.open[0],by=('tube',0),color='white')
    model.attach('98138',to=crown.open[1],by=('tube',0),color='black')
    put('15068',4,4,15,'black',180)
    for x in (3,6):tile(1,2,x,4,15,'black')
    # Bent trouser legs, rounded knees and polished boots.
    for x in (-4,-1):
        plate(2,3,x,-4,1,'black')
        # Only the rear of the boot has a brick-height shaft.
        brick(2,1,x,-2,2,'black')
        put('15068',x,-4,2,'black',180)
        brick(2,1,x,-2,5,'black')
        brick(2,1,x,-2,8,'dark bluish gray')
        brick(2,1,x,-2,11,'dark bluish gray')
        plate(2,4,x,-2,14,'dark bluish gray')
        put('15068',x,-2,15,'dark bluish gray',180)
        brick(2,2,x,0,15,'black')
    plate(4,2,-4,1,18,'black')
    put('15068',-1,-1,18,'black',180)
    put('11477',-3,-1,18,'black',180)
    # The coat folds across the seat and falls in two broad rear skirts.
    plate(4,1,-4,3,14,'black')
    plate(4,1,-4,3,15,'black')
    put('15068',-4,2,16,'black',180)
    put('15068',-2,2,16,'black',180)
    # Long coat skirts drape over either side of the rock.
    for x in (-5,0):
        put('4460b',x,2,10,'black',180)
    plate(6,1,-5,2,19,'black')
    # A waist hinge gives the entire torso a visible forward lean.
    waist=put('3937',-3,1,19,'black')
    torso=Assembly('Officer -- hunched torso and portrait')
    saved=model
    model=torso
    hinge=put('3938',-3,1,20,'black')
    # Top of native 3938 is 16 LDU above its bottom: native origin at h22.
    plate(4,2,-4,1,22,'black')
    brick(4,1,-4,2,23,'black')
    for x in (-4,-3,-2,-1):
        m=put('87087',x,1,23,'black')
        model.attach('98138' if x in (-3,-2) else '3070b',to=m.open[0],by=('tube' if x in (-3,-2) else 'hole',0),color='pearl gold' if x in (-3,-2) else 'black')
    brick(4,1,-4,2,26,'black')
    for x in (-4,-3,-2,-1):
        m=put('87087',x,1,26,'black')
        model.attach('98138' if x in (-3,-2) else '3070b',to=m.open[0],by=('tube' if x in (-3,-2) else 'hole',0),color='pearl gold' if x in (-3,-2) else 'black')
    plate(6,2,-5,1,29,'black')
    # Low, rounded shoulders and gold epaulettes.
    put('11477',-5,1,30,'pearl gold',180)
    plate(2,2,-3,1,30,'dark red')
    plate(2,1,-3,1,31,'white')
    plate(2,1,-3,2,31,'tan')
    # Angular portrait with a strong nose, eyebrows and short swept hair.
    brick(3,2,-4,0,32,'tan')
    face=[]
    for x in (-4,-3,-2):face.append(put('87087',x,0,35,'tan'))
    brick(1,1,-3,1,35,'tan')
    for x,t in [(-4,270),(-2,90)]:
        ear=put('87087',x,1,35,'tan',t)
        model.attach('98138',to=ear.open[0],by=('tube',0),color='tan')
    model.attach('3070b',to=face[0].open[0],by=('hole',0),color='dark brown')
    model.attach('54200',to=face[1].open[0],by=('hole',0),color='tan')
    model.attach('3070b',to=face[2].open[0],by=('hole',0),color='dark brown')
    plate(3,2,-4,0,38,'dark brown')
    plate(3,1,-4,0,39,'dark brown')
    for x in (-4,-3,-2):put('11477',x,0,39,'dark brown',180)
    shoulder_mount=put('87087',0,1,30,'black',90)
    shoulder=model.attach('22890',to=shoulder_mount.open[0],by=('hole',0),orient=spin((1,0,0),-50)@spin((0,0,1),90),color='black')
    model.attach('3069b',to=shoulder.open[0],by=('hole',0),orient=spin((1,0,0),-50)@spin((0,0,1),90),color='black')
    tile(1,1,0,1,33,'pearl gold')
    # Left sleeve is long and tapers into a bent elbow.
    put('4460b',-5,1,20,'black',180)
    model=saved
    officer=model.attach(torso,to=waist.hinge[0],by=hinge.hinge[0],orient=spin((1,0,0),20))
    arm=Assembly('Officer -- hanging right arm')
    socket=arm.add('14418',color='black')
    shell=arm.attach('3623',to=socket.open[1],by=('hole',2),orient=ID,color='black')
    palm=arm.attach('3023',to=shell.stud[0],by=('hole',1),orient=ID,color='tan')
    arm.attach('3069b',to=palm.stud[0],by=('hole',0),orient=ID,color='tan')
    arm.attach('11477',to=shell.stud[1],by=('hole',1),orient=spin(UP,270),color='black')
    model.attach(arm,to=officer.connector(shoulder.ball[0]),by=socket.ball[0],orient=spin((1,0,0),-10)@spin((0,0,1),-90)@spin((1,0,0),180))
    # Chin hand and forearm rise from the left knee, with a bent elbow.
    plate(1,4,-5,-3,14,'black')
    plate(1,1,-4,0,18,'black')
    plate(2,1,-5,0,19,'black')
    brick(1,3,-5,-2,15,'black')
    plate(1,3,-5,-2,18,'black')
    put('11477',-5,-2,19,'black')
    for b in (15,21):brick(1,1,-5,-3,b,'black')
    forearm=put('87087',-5,-3,18,'black')
    model.attach('63864',to=forearm.open[0],by=('hole',1),orient=spin((1,0,0),90)@spin(UP,90),color='black')
    plate(1,1,-5,-3,24,'dark red')
    brick(1,1,-5,-3,25,'tan')
    plate(2,2,-5,-3,28,'tan')
    tile(2,2,-5,-3,29,'tan')
    # Tiled sea, with connected foam on uncovered studs at the rock feet.
    occupied=set()
    for x in range(-5,1):
        for z in range(0,6):occupied.add((x,z))
    for x in range(2,8):
        for z in range(2,8):occupied.add((x,z))
    for x in (-4,-3,-1,0):
        for z in range(-4,0):occupied.add((x,z))
    foam=[(-6,0,0),(1,-1,180),(2,0,0),(4,0,0),(6,-1,0),(-5,-4,180)]
    foam_cells=set()
    for x,z,t in foam:
        foam_cells.add((x,z));foam_cells.add((x+(1 if t in (90,270) else 0),z+(1 if t in (0,180) else 0)))
    bubbles=[(-6,-1),(-5,-2),(-2,-4),(1,-2),(1,3),(3,1),(7,1)]
    foam_cells.update(bubbles)
    occupied.update(foam_cells)
    for z in range(-6,8):
        x=-6
        while x<8:
            if (x,z) in occupied:x+=1;continue
            n=1
            while x+n<8 and n<4 and (x+n,z) not in occupied:n+=1
            c='dark blue' if z < -3 or (z+2*x)%7 else 'dark azure'
            tile(n,1,x,z,1,c);x+=n
    for x,z,t in foam:put('11477',x,z,1,'white',t)
    for x,z in bubbles:put('98138',x,z,1,'white')
    return model

if __name__ == '__main__':
    scene=build()
    check(scene)
    output = Path(__file__).resolve().parent
    scene.write(output / 'model.mpd')
    view(scene, output / 'preview.png', az=35, el=22)
