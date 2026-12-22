"""The Still: a neighborhood pub constructed inside an industrial shed.
Coordinates are studs horizontally and plate courses vertically above the plinth.
"""
from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, check, view, parts

BROWN='reddish brown'; DARK='dark brown'; GREEN='dark green'
GRAY='light bluish gray'; STEEL='dark bluish gray'

def put(a, part, x, z, bottom, thick=1, color=GRAY, turn=0):
    return a.add(part, pose=at(x=x,y=-(bottom+thick),z=z) @ spin(UP,turn), color=color)

def cells(x0,x1,z0,z1):
    return {(x,z) for x in range(x0,x1) for z in range(z0,z1)}

def stool():
    a=Assembly('oxblood_bar_stool')
    b=put(a,'87580',0,0,0,color='black')
    s=a.attach('3062b',to=b.open[0],by=('tube',0),orient=ID,color='pearl dark gray')
    r=a.attach('6141',to=s.open[0],by=('tube',0),orient=ID,color='pearl gold')
    seat=a.attach('4032a',to=r.stud[0],by=('tube',0),orient=ID,color='dark red')
    a.attach('14769',to=seat.stud[0],by=('hole',0),orient=ID,color='dark red')
    return a

def chair():
    a=Assembly('wooden_chair')
    p=put(a,'3022',0,0,0,color=DARK)
    p=a.attach('3003',to=p.stud[0],by=('hole',0),orient=ID,color=DARK)
    a.attach('4079',to=p.stud[0],by=('hole',0),orient=ID,color='dark red')
    return a

def person(title, torso, shirt, head, hair, trousers='dark blue', arms=(180,180)):
    a=Assembly(title)
    hips=a.add('3815b',color=trousers)
    left=a.attach('3816',to=hips.hinge[0],by=('hinge',0),color=trousers)
    a.attach('3817',to=hips.hinge[1],by=('hinge',0),color=trousers)
    body=a.attach(torso,to=hips.fixed[1],by=('fixed',0),color=shirt)
    for part,i in [('3818',0),('3819',1)]:
        arm=a.attach(part,to=body.hinge[i],by=('hinge',0),yaw=arms[i],color=shirt)
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    face=a.attach(head,to=body.pin[0],by=('socket',0),color='yellow')
    a.attach(hair,to=face.open[0],color='black' if 'bartender' in title else BROWN)
    return a,left.hole[2]

def build():
    model=Assembly('THE_STILL_warehouse_pub')
    floor=Assembly('concrete_plinth_and_inlaid_timber_floor')
    # Two interlocked layers, with staggered seams, form a rigid display base.
    for x in range(-24,25,8):
        for z in range(-20,21,8): put(floor,'41539',x,z,0,color=STEEL)
    for x in [-26,-20,-12,-4,4,12,20,26]:
        for z in [-22,-16,-8,0,8,16,22]:
            w=4 if abs(x)==26 else 8; d=4 if abs(z)==22 else 8
            p={(8,8):'41539',(4,8):'3035',(8,4):'3035',(4,4):'3031'}[(w,d)]
            put(floor,p,x,z,1,color=GRAY,turn=90 if (w,d)==(4,8) else 0)
    # Timber platform: narrow plank tiles read as parquet, rather than raw studs.
    for x in [-14,-6,2,10]:
        for z in range(-15,12,2): put(floor,'3034',x,z,2,color=BROWN)
    reserved=set()
    reserved|=cells(-18,14,-15,-13) # rear replica wall and exposed framing
    reserved|=cells(-18,-16,-13,12) # left return
    reserved|=cells(13,14,-13,-6)|cells(13,14,-6,-2)|cells(13,14,-2,0)|cells(13,14,4,12)
    reserved|=cells(-14,10,-6,-4) # bar counter
    reserved|=cells(-14,10,-12,-10) # back bar cabinetry
    for x in [-11,-7,-3,1,5,9]: reserved|=cells(x-1,x+1,-1,1)
    table_positions=[(-9,7),(5,7)]
    chair_positions=[]
    for x,z in table_positions:
        reserved|=cells(x-1,x+1,z-1,z+1)
        for cx,cz,t in [(x-4,z,90),(x+4,z,-90),(x,z+4,0)]:
            reserved|=cells(cx-1,cx+1,cz-1,cz+1); chair_positions.append((cx,cz,t))
    for x,z in [(-5,-8),(0,3),(-9,3)]: reserved|=cells(x-1,x+1,z-1,z+1)
    # Plant and jukebox mounts.
    reserved|=cells(10,12,2,4)|cells(-16,-14,1,4)
    for z in range(-16,12):
        for x in range(-18,14,4):
            group=[(xx,z) for xx in range(x,x+4)]
            c=BROWN if (z+x//4)%7 else 'dark orange'
            if not any(p in reserved for p in group):
                put(floor,'2431p03' if (z+x)%5==0 else '2431',x+2,z+.5,3,color=c)
            else:
                for xx,zz in group:
                    if (xx,zz) not in reserved: put(floor,'3070b',xx+.5,zz+.5,3,color=c)
    # Concrete slabs with subtle wear and dark expansion joints.
    column_centers=[(-25,-20),(25,-20),(-25,12),(25,12)]
    industrial_reserved=set()
    for x,z in column_centers: industrial_reserved|=cells(x-2,x+2,z-2,z+2)
    for x in range(-28,28,2):
        for z in range(-24,24,2):
            occupied=cells(x,x+2,z,z+2)
            if occupied & cells(-18,14,-16,12): continue
            if occupied & industrial_reserved:
                for xx,zz in occupied-industrial_reserved: put(floor,'3070b',xx+.5,zz+.5,2,color=GRAY)
            else:
                c='dark bluish gray' if (z==18 or x==18) else ('dark tan' if (x*13+z*7)%89==0 else GRAY)
                put(floor,'3068b',x+1,z+1,2,color=c)
    model.add(floor)

    walls=Assembly('replica_pub_walls_with_raw_timber_backs')
    # Rear interior, walnut wainscot below bottle green plaster.
    for layer in range(9):
        for x in range(-16,14,4):
            put(walls,'30137' if layer<3 else '3010',x,z=-13.5,bottom=3+3*layer,thick=3,color=DARK if layer<3 else GREEN)
    # Outer studwork is conspicuously unpainted, with exposed cavities.
    for x in range(-16,14,4):
        put(walls,'3010',x,-14.5,3,3,'tan')
        put(walls,'3010',x,-14.5,27,3,'tan')
    for x in [-17.5,-13.5,-9.5,-5.5,-1.5,2.5,6.5,10.5,13.5]:
        for h in range(6,27,3): put(walls,'3005',x,-14.5,h,3,'tan')
    # Some bays have insulation or sheathing; others expose the inner wall.
    for x in [-11,-3,9]:
        for h in [6,9,12,15]: put(walls,'3004',x,-14.5,h,3,'dark tan')
    # Left wall: a full-height rear return, with an intentional low cutaway at the front.
    for z in range(-11,12,2):
        height=9 if z<1 else 3
        for layer in range(height):
            if layer==6 and z==-5:
                for zz in [z-.5,z+.5]:
                    b=put(walls,'87087' if zz==z-.5 else '3005',-16.5,zz,3+3*layer,3,GREEN,90)
                    if zz==z-.5: walls.attach('14769p0f',to=b.open[0],by=('tube',0),color='white')
            elif layer==5 and z in [-9,-1]:
                for zz in [z-.5,z+.5]:
                    b=put(walls,'87087' if zz==z-.5 else '3005',-16.5,zz,3+3*layer,3,GREEN,90)
                    if zz==z-.5:
                        shade=walls.attach('4740',to=b.open[0],by=('tube',0),color='pearl gold')
                        walls.attach('6141',to=shade.open[0],by=('tube',0),color='trans yellow')
            else: put(walls,'30136' if layer<3 else '3004',-16.5,z,3+3*layer,3,DARK if layer<3 else GREEN,90)
        put(walls,'3069b',-16.5,z,3+3*height,color='tan',turn=90)
        for layer in [0,height-1]: put(walls,'3004',-17.5,z,3+3*layer,3,'tan',90)
    for z in [-12.5,-8.5,-4.5,-.5,3.5,7.5,11.5]:
        height=9 if z<1 else 3
        for h in range(6,3+3*(height-1),3): put(walls,'3005',-17.5,z,h,3,'tan')
    for z,l,part in [(-8,8,'3460'),(-2,4,'3710')]:
        put(walls,part,-17.5,z,30,color='tan',turn=90)
    for z,part in [(4,'3460'),(10,'3710')]:
        put(walls,part,-17.5,z,12,color='tan',turn=90)
    # Close the return at the rear corner and tie the exposed framing to it.
    for h in [3,27]: put(walls,'3005',-17.5,-12.5,h,3,'tan')
    for h in range(3,30,3): put(walls,'3005',-16.5,-12.5,h,3,DARK if h<12 else GREEN)
    put(walls,'3023b',-17,-12.5,30,color='tan')
    put(walls,'3069b',-17,-12.5,31,color='tan')
    # Cornices bridge inner wall to the exposed back framing.
    for x in range(-16,14,4):
        put(walls,'3020',x,-14,30,color=DARK)
        put(walls,'2431',x,-14.5,31,color='tan')
        put(walls,'3710',x,-13.5,31,color='tan')
    # A printed-letter pub sign framed in walnut and brass.
    for x,letter in zip([i+.5 for i in range(-6,2)],'llitseht'):
        b=put(walls,'87087',x,-13.5,32,3,DARK,180)
        walls.attach('3070bpt'+letter,to=b.open[0],by=('hole',0),color='black')
    put(walls,'3008',-2,-14.5,32,3,DARK)
    put(walls,'3034',-2,-14,35,color=DARK)
    for z in [-14.5,-13.5]: put(walls,'4162',-2,z,36,color='pearl gold')
    # Right return and an actual swinging pub door.
    for z in [-12,-10,-8]:
        for layer in range(9): put(walls,'3004',13.5,z,3+3*layer,3,DARK if layer<3 else GREEN,90)
        put(walls,'3069b',13.5,z,30,color='tan',turn=90)
    frame=put(walls,'60596',13.5,-4,3,18,DARK,90)
    door=walls.attach('60623',to=frame.hinge[0],by=('hinge',0),yaw=60,color=BROWN)
    walls.attach('6141',to=door.open[0],by=('tube',0),color='pearl gold')
    for z in [-1.5,-.5]:
        for layer in range(9): put(walls,'3005',13.5,z,3+3*layer,3,DARK if layer<3 else GREEN)
    for layer in range(3): put(walls,'3010',13.5,-4,21+3*layer,3,GREEN,90)
    put(walls,'2431',13.5,-4,30,color='tan',turn=90)
    for z in [5,7,9,11]:
        for layer in range(3): put(walls,'30136',13.5,z,3+3*layer,3,DARK,90)
        put(walls,'3069b',13.5,z,12,color='tan',turn=90)
    model.add(walls)

    furniture=Assembly('furnished_neighborhood_bar')
    # Long timber bar with paneled front, working side and broad polished top.
    for x in range(-13,10,2):
        for layer in range(3):
            put(furniture,'30136',x,-4.5,3+3*layer,3,DARK if layer%2==0 else BROWN)
            put(furniture,'3004',x,-5.5,3+3*layer,3,DARK)
    for x in [-10,-2,6]: put(furniture,'3035',x,-5,12,color=DARK)
    for z in [-6.5,-5.5,-4.5,-3.5]:
        for x in range(-14,10,4):
            # Studded coasters for taps and pints.
            if z==-4.5 and x in [-10,-6,-2,6]:
                for xx in range(x,x+4):
                    part='3024' if xx in [-8,-4,0,6,8] else '3070b'
                    put(furniture,part,xx+.5,z,13,color=DARK if part=='3024' else BROWN)
            else: put(furniture,'2431p03',x+2,z,13,color=BROWN)
    # Bottle cabinet: three open bays, glass shelves and a crown.
    for x in range(-13,10,2):
        for layer in range(3): put(furniture,'3003',x,-11,3+3*layer,3,DARK)
    for x in [-10,-2,6]: put(furniture,'3034',x,-11,12,color=BROWN)
    for x in [-13.5,-6.5,1.5,9.5]:
        for h in [13,16,21,24,29]: put(furniture,'3005',x,-11.5,h,3,DARK)
        for h in [19,27]: put(furniture,'3024',x,-11.5,h,color=DARK)
    for h in [20,28]:
        for x in [-10,-2,6]: put(furniture,'3034',x,-11,h,color=BROWN)
    for h in [13,21]:
        for i,x in enumerate([-12.5,-10.5,-8.5,-4.5,-2.5,-.5,3.5,5.5,7.5]):
            put(furniture,'95228',x,-10.5,h,6,['trans green','trans brown','trans clear'][i%3])
    # Six comfortable bar stools.
    s=stool()
    for x in [-11,-7,-3,1,5,9]: furniture.add(s,pose=at(x=x,y=-3,z=0))
    ch=chair()
    for x,z,t in chair_positions: furniture.add(ch,pose=at(x=x,y=-3,z=z)@spin(UP,t))
    # Bistro tables with mounted drinks on a central coaster.
    for x,z in table_positions:
        p=put(furniture,'87580',x,z,3,color='black')
        for _ in range(2): p=furniture.attach('3062b',to=p.open[0],by=('tube',0),orient=ID,color='black')
        top=furniture.attach('3031',to=p.open[0],by=('tube',4),orient=ID,color=DARK)
        for zz in [-1.5,.5,1.5]: put(furniture,'2431p03',x,z+zz,11,color=BROWN)
        put(furniture,'3069b',x-1,z-.5,11,color=BROWN)
        put(furniture,'3070b',x+1.5,z-.5,11,color=BROWN)
        coaster=put(furniture,'6141',x+.5,z-.5,11,color='tan')
        furniture.attach('2343',to=coaster.stud[0],by=('tube',0),orient=ID,color='trans clear')
    # Counter taps and glasses seated on coasters.
    for x in [-7.5,-3.5]:
        p=put(furniture,'6141',x,-4.5,14,color='pearl gold')
        furniture.attach('4599a',to=p.stud[0],by=('tube',0),orient=ID,color='pearl gold')
    for x in [.5,8.5]:
        p=put(furniture,'6141',x,-4.5,14,color='tan')
        furniture.attach('2343',to=p.stud[0],by=('tube',0),orient=ID,color='trans yellow')
    # Compact vintage jukebox, with a gold dome and a printed selection panel.
    put(furniture,'3021',-15,2.5,3,color='black',turn=90)
    put(furniture,'3003',-15,2,4,3,'dark red')
    for h,p,c in [(7,'2412b','pearl gold'),(10,'3069bp80','black')]:
        put(furniture,'3004',-15,1.5,h,3,'dark red')
        holders=[put(furniture,'87087',x,2.5,h,3,'dark red',180) for x in [-15.5,-14.5]]
        furniture.attach(p,to=holders[1].open[0],by=('hole',0),color=c)
    put(furniture,'30367a',-15,2,13,3,'pearl gold')
    put(furniture,'98138',-15,2,16,color='trans orange')
    # A leafy pot softens the entrance corner.
    pot=put(furniture,'3941',11,3,3,3,'dark tan')
    rim=furniture.attach('18674',to=pot.stud[0],by=('hole',0),orient=ID,color='tan')
    foliage=furniture.attach('30176',to=rim.open[0],by=('tube',0),orient=spin(UP,180),color='green')
    furniture.attach('30176',to=foliage.open[0],by=('tube',0),orient=spin(UP,90),color='green')
    # People are connected to two-stud pads inset among the floorboards.
    characters=[(-5,-8,180,'bartender','973pc8','white','3626bpa3','3901',(180,215)),
                (0,3,0,'regular_in_leather_jacket','973p28','black','3626bp01','3901',(180,180)),
                (-9,3,180,'neighbor_in_knit_sweater','973p9c','dark blue','3626bpa6','62696',(180,180))]
    for x,z,turn,title,torso,shirt,head,hair,arms in characters:
        pad=put(furniture,'3022',x,z,3,color=BROWN)
        fig,foot=person(title,torso,shirt,head,hair,arms=arms)
        furniture.attach(fig,to=pad.stud[2 if turn==180 else 0],by=foot,orient=spin(UP,turn))
    model.add(furniture)

    warehouse=Assembly('exposed_warehouse_steelwork')
    # Bolt-down base plates, tall flanged columns, and collar plates.
    for x,z in column_centers:
        put(warehouse,'3031',x,z,2,color=STEEL)
        for dx in [-1.5,1.5]:
            for dz in [-1.5,1.5]: put(warehouse,'98138',x+dx,z+dz,3,color='pearl dark gray')
        for layer in range(18):
            h=3+3*layer
            put(warehouse,'3003',x,z,h,3,STEEL)
            for dx in [-1.5,1.5]: put(warehouse,'3004',x+dx,z,h,3,STEEL,90)
        put(warehouse,'3031',x,z,57,color=STEEL)
    # Open lattice roof girders. Studded verticals support the upper chords.
    for z in [-20,12]:
        for x in [-24,-16,-8,0,8,16,24]: put(warehouse,'3007',x,z,58,3,STEEL)
        for x in range(-26,28,4):
            f=put(warehouse,'3185',x,z-.5,61,6,STEEL)
        for x in range(-27,28,4):
            for h in [61,64]: put(warehouse,'3005',x+.5,z+.5,h,3,STEEL)
        for x in [-24,-16,-8,0,8,16,24]: put(warehouse,'3007',x,z,67,3,STEEL)
        # Stagger the cap seams so every girder segment locks to its neighbors.
        for x in [-26,-20,-12,-4,4,12,20,26]:
            put(warehouse,'3020' if abs(x)==26 else '3034',x,z,70,color='black')
    # Longitudinal purlins connect the two frames, exposing the volume above the pub.
    for x in [-25.5,-16.5,-8.5,.5,8.5,16.5,25.5]:
        for z in [-12,4]: put(warehouse,'2465',x,z,71,3,STEEL,90)
        for z in [-16,-8,0,8]: put(warehouse,'3460',x,z,74,color='black',turn=90)
    # A strip of intact corrugated roofing survives over the far edge.
    for x in [-24,-16,-8,0,8,16,24]:
        put(warehouse,'3035',x,-20,75,color=STEEL)
        for xx in range(x-4,x+4): put(warehouse,'2431',xx+.5,-20,76,color=STEEL,turn=90)
    model.add(warehouse)
    return model

if __name__=='__main__':
    model=build()
    check(model)
    assert 400 <= len(parts(model)) <= 4000
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=210, el=23, width=1600, height=1200)
    view(model, output / 'back.png', az=30, el=25, width=1600, height=1200)
