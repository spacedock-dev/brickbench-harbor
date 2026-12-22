"""City Escape: an oversized six-wheel truck pursues Sonic down an 18-degree hill."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

X=(1,0,0)
OLIVE='olive green'

def put(a,s,x,y,z,c,rot=ID):
    return a.add(s,pose=move(x,y,z) @ rot,color=c)

def panel(a,x0,x1,z0,z1,y,c):
    """A rectangular stud-grid deck; boundaries are multiples of 20 LDU."""
    for z in range(z0,z1,80):
        dz=min(80,z1-z)
        for x in range(x0,x1,160):
            dx=min(160,x1-x)
            ids={(160,80):'3035',(160,40):'3034',(80,80):'3031',(80,40):'3020',(40,40):'3022',(40,80):'3020'}
            if (dx,dz) in ids:
                r=spin(UP,90) if (dx,dz)==(40,80) else ID
                put(a,ids[dx,dz],x+dx/2,y,z+dz/2,c,r)
            else:
                # 2x2 plates fill narrow remainder strips.
                for zz in range(z,z+dz,40):
                    for xx in range(x,x+dx,40): put(a,'3022',xx+20,y,zz+20,c)

def building(label,wall,trim,foundation,floors):
    a=Assembly(label)
    # Longitudinally and laterally bonded foundation walls.
    for k in range(foundation):
        y=-24*(k+1)
        for z in [-80,80]:
            for x in [-120,-40,40,120]: put(a,'3001',x,y,z,'dark bluish gray')
        for x in [-140,140]:
            for z in [-30,30]: put(a,'3002',x,y,z,'dark bluish gray',spin(UP,90))
    level=-24*foundation
    panel(a,-160,160,-100,100,level-8,trim)
    level-=8
    for floor in range(floors):
        # Four window bays with stone piers, inset dark glass and cream lintels.
        for j in range(4):
            center=-120+80*j
            for row in range(3):
                put(a,'98283',center-20,level-24*(row+1),-90,wall)
            put(a,'3004',center+20,level-24,-90,trim)
            put(a,'3245a',center+20,level-72,-90,'trans light blue')
        for row in range(3):
            yy=level-24*(row+1)
            for x in [-120,-40,40,120]: put(a,'3010',x,yy,90,'trans light blue' if row==1 else wall)
            for x in [-150,150]:
                for z in [-40,40]: put(a,'3010',x,yy,z,'trans light blue' if row==1 else wall,spin(UP,90))
        level-=72
        # Continuous floor beams bond the window bays and rear shell.
        panel(a,-160,160,-100,100,level-8,trim)
        level-=8
        for z in [-90,90]:
            for x in [-120,-40,40,120]: put(a,'3010',x,level-24,z,wall)
        for x in [-150,150]:
            for z in [-40,40]: put(a,'3010',x,level-24,z,wall,spin(UP,90))
        level-=24
        panel(a,-160,160,-100,100,level-8,trim)
        level-=8
    # Roof cornice, parapet, and air-conditioning equipment.
    for z in [-90,90]:
        for x in [-120,-40,40,120]: put(a,'3010',x,level-24,z,trim)
    for x in [-150,150]:
        for z in [-40,40]: put(a,'3010',x,level-24,z,trim,spin(UP,90))
    put(a,'3031',0,level-8,0,trim)
    for x in [-100,100]:
        put(a,'3001',x,level-24,0,'light bluish gray')
        for xx in [x-20,x+20]: put(a,'2412b',xx,level-32,-10,'dark bluish gray')
    return a

def truck():
    a=Assembly('GUN heavy pursuit truck')
    panel(a,-160,160,0,640,0,'black')
    # Staggered plates bridge every chassis seam.
    for z in range(80,640,80):
        for x in [-120,120]: put(a,'3031',x,-8,z,'dark bluish gray')
        put(a,'3035',0,-8,z,'dark bluish gray')
    for z in [20,620]:
        for x in [-120,120]: put(a,'3020',x,-8,z,'dark bluish gray')
        put(a,'3034',0,-8,z,'dark bluish gray')
    # Six huge Technic wheels on individually supported stub axles.
    for z in [120,360,600]:
        for side in [-1,1]:
            mount=put(a,'3700',side*130,8,z,'black',spin(UP,90))
            axle=a.attach('3706',to=mount.socket[0],by=('axle',0),orient=ID,slide=side*45,color='black')
            # axle axis is -X; these slides put the rim at +/-210 LDU.
            rim=a.attach('44772',to=axle.axle[0],by=('cross',0),orient=spin(UP,90),slide=-side*55,color='dark bluish gray')
            a.attach('54120',to=rim.fixed[0],by=('fixed',0),color='black')
    # Armored body: low hood, tall cab, rectangular cargo compartment.
    for row in range(4):
        yy=-32-24*row
        for z in [60,100,140]:
            for x in [-120,-40,40,120]: put(a,'3001',x,yy,z,OLIVE)
        for x in [-140,-100,-60,-20,20,60,100,140]: put(a,'3004',x,yy,30,OLIVE)
        for x in range(-150,160,20): put(a,'87087',x,yy,10,OLIVE)
    panel(a,-160,160,0,160,-112,OLIVE)
    for xx in [-120,-40,40,120]:
        for zz in [20,60,100,140]: put(a,'87079',xx,-120,zz,OLIVE)
    # Grille tiles occupy the middle twelve studs of the nose.
    holders={(p.pose.matrix[0][3],p.pose.matrix[1][3]):p for p in a.children if p.what=='87087'}
    for yy in [-56,-80,-104]:
        for x in [-110,-70,-30,10,50,90]:
            a.attach('2412b',to=holders[x,yy].open[0],by=('hole',0),color='black')
    for x in [-150,150]:
        for yy in [-80,-104]: a.attach('98138',to=holders[x,yy].open[0],by=('tube',0),color='trans yellow')
    for x in [-150,-70,10,90]:
        a.attach('87079',to=holders[x,-32].open[0],by=('hole',1),orient=spin(X,90),color='dark bluish gray')
    # Cab solid lower walls, split glazed front, roof and side windows.
    for row in range(6):
        yy=-32-24*row
        for z in [180,220,260,300]:
            for x in [-120,-40,40,120]: put(a,'3001',x,yy,z,OLIVE)
    panel(a,-160,160,160,320,-160,OLIVE)
    for x in [-120,-40,40,120]:
        for yy in [-184,-208,-232]:
            put(a,'3010',x,yy,310,OLIVE)
        put(a,'3010',x,-184,170,'black')
        put(a,'3245a',x-20,-232,170,'trans black')
        put(a,'3245a',x+20,-232,170,'trans black')
    for xx in [-150,150]:
        for yy in [-184,-208,-232]:
            put(a,'3010',xx,yy,220,OLIVE,spin(UP,90))
            put(a,'3004',xx,yy,280,OLIVE,spin(UP,90))
    panel(a,-160,160,160,320,-240,OLIVE)
    panel(a,-160,160,160,320,-248,OLIVE)
    # Roof marker lights and military grille vents.
    for x in [-130,-90,90,130]: put(a,'98138',x,-256,170,'trans orange')
    for x in [-100,-20,60,140]: put(a,'2412b',x,-256,250,'black')
    for xx in [-120,-40,40,120]:
        for zz in [220,300]: put(a,'87079',xx,-256,zz,OLIVE)
    # Rear armored box; exterior ribs and olive slopes on the top edges.
    for row in range(7):
        yy=-32-24*row
        for z in [340,620]:
            for x in [-120,-40,40,120]: put(a,'3001',x,yy,z,OLIVE)
        for x in [-140,140]:
            for z in [400,480,560]: put(a,'3001',x,yy,z,OLIVE,spin(UP,90))
    panel(a,-160,160,320,640,-184,OLIVE)
    for z in [380,460,540,620]:
        for x in [-140,140]: put(a,'3020',x,-192,z,'dark green',spin(UP,90))
    for z in [360,440,520,600]:
        for x in [-80,0,80]: put(a,'87079',x,-192,z,OLIVE)
    for side in [-1,1]:
        for z in [390,550]:
            h=put(a,'87087',side*150,-216,z,OLIVE,spin(UP,-90 if side<0 else 90))
            a.attach('98138p0g',to=h.open[0],by=('tube',0),color='olive green')
    return a

def sonic():
    a=Assembly('Sonic sprinting')
    hips=a.add('3815b',color='blue')
    right=a.attach('20461bp01',to=hips.hinge[0],by=('hinge',0),yaw=-25,color='blue')
    left=a.attach('20460bp01',to=hips.hinge[1],by=('hinge',0),yaw=-48,color='blue')
    torso=a.attach('973pxg',to=hips.fixed[1],by=('fixed',0),color='blue')
    for stem,i,angle in [('3818',0,225),('3819',1,285)]:
        arm=a.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='blue')
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='white')
    a.attach('26051',to=torso.pin[0],by=('socket',0),color='blue')
    # Plates at the feet make visible red shoes with white soles.
    sole=a.attach('3024',to=right.hole[2],by=('stud',0),color='white')
    sole2=a.attach('3024',to=left.hole[2],by=('stud',0),color='white')
    return a,sole.hole[0]

def taxi(label,c='yellow',wreck=False):
    a=Assembly(label)
    root=put(a,'3035',0,0,0,c,spin(UP,90))
    for z in [-50,50]:
        axle=put(a,'2926',0,8,z,'black')
        for i in [0,1]:
            rim=a.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='light bluish gray')
            a.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
    for z in [-20,20,60]: put(a,'3001',0,-24,z,c)
    put(a,'3010',0,-24,-50,c)
    for x in [-10,10]: put(a,'3005',x,-24,-70,c)
    for z in [-70,70]:
        for x in [-30,30]: put(a,'54200',x,-24,z,c)
    for xx in [-30,30]:
        put(a,'3245a',xx,-72,0,'trans light blue',spin(UP,90))
    put(a,'3020',0,-80,0,c)
    for xx in [-30,30]: put(a,'3069b',xx,-88,0,'black',spin(UP,90))
    put(a,'3022',0,-88,0,'white')
    put(a,'3069b',0,-96,-10,'yellow')
    for x in [-30,30]:
        h=put(a,'87087',x,-24,-70,c)
        a.attach('98138',to=h.open[0],by=('tube',0),color='trans clear')
    return a,root.hole[0]

def street():
    a=Assembly('continuous 18 degree street deck')
    # Two bonded plate layers: upper 8x4, lower 4x8.
    panel(a,-280,280,0,1200,0,'dark bluish gray')
    for x in range(-240,280,80):
        for z in range(80,1200,160): put(a,'3035',x,8,z,'black',spin(UP,90))
        put(a,'3031',x,8,1160,'black')

    for xx in [-120,40,200]:
        for zz in range(160,1200,160): put(a,'3034',xx,16,zz,'black')
    # Sidewalks and dashed double-yellow center line.
    for x in [-260,260]:
        for z in range(40,1200,80):
            if all(abs(z-w)>80 for w in [500,740,980]) and not (x>0 and z in [120,200]): put(a,'3020',x,-8,z,'light bluish gray',spin(UP,90))
    for z in range(40,1200,120):
        for x in [-10,10]: put(a,'3069b',x,-8,z,'yellow',spin(UP,90))
    # Downhill zebra crossing, leaving a studded strip for Sonic.
    for x in [-200,-120,120,200]: put(a,'87079',x,-8,80,'white',spin(UP,90))
    # Supports conceal the secured display connection inside the truck.
    for x in [-40,40]:
        for zz in [520,760,1000]:
            for k in range(5): put(a,'3003',x,-24*(k+1),zz,'black')
            for yy in [-128,-136,-144]: put(a,'3022',x,yy,zz,'black')
    a.add(truck(),pose=move(0,-152,380))
    # Several damaged car remnants remain under and alongside the wheels.
    for side,z in [(-1,520),(1,760),(-1,1000)]:
        cx=side*200
        for dz in [-80,-40,0,40,80]:
            put(a,'3020',cx,-8,z+dz,'yellow')
        for dx in [-30,30]:
            put(a,'54200',cx+dx,-8,z-90,'yellow')
            put(a,'54200',cx+dx,-8,z+90,'yellow',spin(UP,180))
        # Detached hood and glass chunks close to the flattened taxi.
        for dz in [-110,110]: put(a,'3069b',cx,-8,z+dz,'trans light blue')
    # Displaced checkerboard taxi roofs and broken front axles.
    for side,zz in [(-1,520),(1,760),(-1,1000)]:
        cx=side*200
        rx=side*120
        rz=300 if zz==520 else zz
        put(a,'3020',rx,-8,rz,'yellow',spin(UP,90))
        for xx in [rx-10,rx+10]: put(a,'3245a',xx,-56,rz,'trans light blue',spin(UP,90))
        put(a,'3020',rx,-64,rz,'yellow',spin(UP,90))
        for xx in [rx-10,rx+10]:
            for z1 in [rz-30,rz-10,rz+10,rz+30]:
                put(a,'3024',xx,-72,z1,'black' if (int((xx+z1)/20)%2) else 'white')
        put(a,'3069b',rx,-80,rz-10,'yellow')
        put(a,'3020',cx,-8,zz-160,'yellow')
        put(a,'3001',cx,-32,zz-160,'yellow')
        put(a,'3020',cx,-40,zz-160,'yellow')
        wheelbar=put(a,'2926',cx,-48,zz-150,'black')
        for i in [0,1]:
            rim=a.attach('6014b',to=wheelbar.hinge[i],by=('hinge',0),color='light bluish gray')
            a.attach('6015',to=rim.fixed[0],by=('fixed',0),color='black')
    # A surviving yellow cab, with its grille and checkerboard roof sign.
    car,contact=taxi('taxi at the impact zone')
    put(a,'3003',200,-24,160,'dark bluish gray')
    for yy in [-32,-40]: put(a,'3022',200,yy,160,'dark bluish gray')
    a.add(car,pose=move(180,-48,160))
    fig,foot=sonic()
    anchor=put(a,'3024',50,-8,310,'trans clear')
    a.attach(fig,to=anchor.stud[0],by=foot,orient=spin(X,25))
    # Broken light poles: hinged bent shafts anchored to sidewalk studs.
    for xx,zz,angle in [(-260,290,55),(260,350,55),(-260,1150,0),(260,50,0)]:
        base=put(a,'3937',xx,-56,zz,'dark bluish gray')
        # Base lies on a one-brick plinth.
        put(a,'3004',xx,-32,zz,'dark bluish gray')
        head=a.attach('3938',to=base.hinge[0],by=('hinge',0),orient=spin(X,angle),color='dark bluish gray')
        post=a.attach('3062b',to=head.open[0],by=('tube',0),orient=spin(X,angle),color='dark bluish gray')
        for k in range(6): post=a.attach('3062b',to=post.open[0],by=('tube',0),orient=spin(X,angle),color='dark bluish gray')
        lamp=a.attach('3020',to=post.open[0],by=('hole',6 if xx>0 else 0),orient=spin(X,angle),color='black')
        a.attach('3068b',to=lamp.stud[-1],by=('hole',3),orient=spin(X,angle),color='trans yellow')
    for xx in [-230,-70,90,250]: put(a,'4276b',xx,16,20,'black',spin(UP,-90))
    hinge=put(a,'4276b',10,16,20,'black',spin(UP,-90))
    return a,hinge.hinge[0]

def build():
    scene=Assembly('CITY ESCAPE — downhill pursuit')
    # 56 x 64 stud bonded black display foundation.
    panel(scene,-560,560,-40,1240,0,'black')
    for x in range(-520,560,80):
        for z in range(40,1240,160): put(scene,'3035',x,-8,z,'black',spin(UP,90))
    for xx in [-400,-240,-80,80,240,400]:
        for zz in range(120,1240,160): put(scene,'3034',xx,8,zz,'black')
    # Four hinge pedestals tie the slope and foundation into one rigid display.
    for x in [-230,-70,90,250]:
        for k in range(2): put(scene,'3004',x,-32-24*k,-40,'dark bluish gray',spin(UP,90))
    for xx in [-230,-70,90,250]: put(scene,'4275b',xx,-64,-40,'black',spin(UP,90))
    hinge=put(scene,'4275b',10,-64,-40,'black',spin(UP,90))
    # Hidden middle pedestal for the primary authored hinge.
    for yy in [-32,-56]: put(scene,'3004',10,yy,-40,'dark bluish gray',spin(UP,90))
    deck,conn=street()
    scene.attach(deck,to=hinge.hinge[0],by=conn,orient=spin(X,18))
    for side in [-1,1]:
        for j,(z,foundation,floors) in enumerate([(200,5,3),(600,10,4),(1000,15,5)]):
            wall=['sand blue','dark tan','reddish brown'][j] if side<0 else ['tan','sand green','medium nougat'][j]
            house=building(('west' if side<0 else 'east')+f' city block {j+1}',wall,'light bluish gray' if j==2 else 'tan',foundation,floors)
            # Local facade -Z faces the street; bottom studs meet the base grid.
            scene.add(house,pose=move(side*400,-8,z) @ spin(UP,90 if side<0 else -90))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=345,el=38,width=1800,height=1400)
