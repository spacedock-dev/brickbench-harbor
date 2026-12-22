"""Rosewater Dream House: an open-front, three-storey LEGO playset."""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts, connectors


def put(m, stem, x, y, z, c, rot=0):
    orientation=spin(UP,rot)
    cs=connectors(stem,'hole') or connectors(stem,'tube')
    if cs:
        cx,cy,cz=(orientation @ move(*cs[0].at)).t
        x += (10-(x+cx)%20)%20
        z += (10-(z+cz)%20)%20
    return m.add(stem, pose=move(x,y,z) @ orientation, color=c)


def figure(label, woman=False, angle=180):
    f=Assembly(label)
    hips=f.add('3815b',color='bright pink' if woman else 'medium azure')
    right=f.attach('3816c',to=hips.hinge[0],by=('hinge',0),yaw=0 if woman else -20,color='bright pink' if woman else 'medium azure')
    f.attach('3817c',to=hips.hinge[1],by=('hinge',0),yaw=0 if woman else 20,color='bright pink' if woman else 'medium azure')
    torso=f.attach('973pdg6' if woman else '973',to=hips.fixed[1],by=('fixed',0),color='bright pink' if woman else 'light nougat')
    for stem,i,angle in [('3818',0,210 if woman else angle),('3819',1,230 if woman else angle)]:
        arm=f.attach(stem,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='bright pink' if woman else 'light nougat')
        f.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light nougat')
    head=f.attach('3626bp08' if woman else '3626bpa5',to=torso.pin[0],by=('socket',0),color='light nougat')
    f.attach('40251' if woman else '3901',to=head.open[0],by=('tube',0),color='yellow' if woman else 'reddish brown')
    return f,right


def house():
    h=Assembly('Three storey pink house')
    for level in range(3):
        y=-8-152*level
        for x in [-120,120]:
            for z in [-60,60]:put(h,'3028',x,y,z,'white')
            put(h,'2445',x,y,140,'white') # 2 x 12 balcony slab
        # Brick-built pink window walls, with white sills and lintels.
        for course in range(6):
            yy=y-24*(course+1)
            for x in [-220,-100,20,140,220]:
                # Four 4-stud windows separated by two-stud piers.
                if x in [-220,220]:put(h,'3004',x,yy,-110,'bright pink')
            for x in [-100,20,140]:put(h,'3004',x,yy,-110,'bright pink')
            # Rear corners and left side give the open-front house its silhouette.
            for z in [-60,20]:put(h,'3010',-230,yy,z,'bright pink',90)
            for z in [-60]:put(h,'3010',230,yy,z,'bright pink',90)
        # Window openings are 4 studs wide and six bricks tall.
        for x in [-160,-40,80]:put(h,'57894',x,y-144,-110,'white')
        # Last bay is an accent wall for furnishings.
        for k in range(6):
            if level==2 and k==3:
                holder=put(h,'87087',170,y-24*(k+1),-110,'bright pink',180)
                put(h,'3005',190,y-24*(k+1),-110,'bright pink')
                panel=h.attach('3022',to=holder.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='pearl gold')
                h.attach('3068bpfn',to=panel.stud[0],by=('hole',0),orient=spin((1,0,0),-90),color='bright pink')
            else:put(h,'3004',180,y-24*(k+1),-110,'bright pink')
        # White cylindrical veranda columns with squared bases and capitals.
        for x in [-220,220]:
            put(h,'3022',x,y-8,120,'white')
            for k in range(5):put(h,'3941',x,y-8-24*(k+1),120,'white')
            put(h,'3022',x,y-136,120,'white')
            put(h,'3022',x,y-144,120,'white')
        # Open balcony railings; doorway gaps align between floors.
        if level:
            for x in [-140,0,140]:put(h,'30077',x,y-48,150,'white')
            for x in [-190,-90,-50,50,90,190]:put(h,'98138',x,y-56,150,'dark pink')
        # Recessed ceiling and pink edge band.

    # Roof: rear canopy, front cornice and ornamental crenellated gable.
    for x in [-120,120]:
        put(h,'3028',x,-464,-60,'white')
        put(h,'2445',x,-464,140,'white')
        put(h,'60479',x,-472,150,'dark pink')
        # rear roof slopes sit directly on the canopy
    for x in range(-220,221,40):
        put(h,'3039',x,-488,-100,'dark pink',180)
        put(h,'3039',x,-488,-40,'bright pink')
    # Stepped central crest above the white portico.
    for i,w in enumerate([12,8,4]):
        for x in range(-w*10+20,w*10,40):put(h,'3003',x,-496-24*i,140,'bright pink')
    put(h,'3022',0,-552,140,'white')
    crest=put(h,'87087',-10,-576,150,'bright pink',180)
    h.attach('39739',to=crest.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='pearl gold')
    return h


def furnishings():
    f=Assembly('Furnished rooms')
    # Kitchen on ground floor: ivory cabinets, a pastel fridge and a breakfast island.
    for x in [60,100,140,180]:
        put(f,'3003',x,-32,-70,'white');put(f,'3003',x,-56,-70,'white')
        put(f,'3022' if x in [60,140] else '3068b',x,-64,-70,'medium lavender')
    for x in [70,90]:put(f,'98138',x,-72,-70,'black')
    sink=put(f,'3022',140,-72,-70,'light bluish gray')
    put(f,'3068b',140,-80,-70,'medium azure')
    for k in range(4):put(f,'3003',200,-32-24*k,-30,'medium azure')
    put(f,'3068b',200,-112,-30,'white')
    # Breakfast bar and two stools.
    for x in [80,140]:put(f,'3003',x,-32,30,'bright pink');put(f,'3003',x,-56,30,'bright pink')
    put(f,'3034',120,-64,30,'white')
    for x in [70,130]:
        put(f,'3062b',x,-32,90,'white');put(f,'3062b',x,-56,90,'white')
        put(f,'3022',x+10,-64,80,'dark pink')
    for x in [70,150]:
        cup=put(f,'6141',x,-72,30,'dark pink')
        f.attach('3899',to=cup.stud[0],by=('tube',0),color='white')
    # Lounge, two-seat sofa with side tables.
    put(f,'3036',-120,-16,-10,'dark pink')
    for x in [-160,-120,-80]:
        put(f,'3003',x,-40,-10,'bright pink');put(f,'3068b',x,-48,-10,'medium lavender')
        put(f,'3004',x,-40,-50,'dark pink');put(f,'3004',x,-64,-50,'dark pink')
    for x in [-190,-50]:put(f,'3004',x,-40,-10,'dark pink',90)
    put(f,'3020',-120,-16,70,'medium lavender')
    for x in [-140,-100]:put(f,'3062b',x+10,-40,70,'white')
    put(f,'3020',-120,-48,70,'white')
    put(f,'3068bpfn',-120,-56,70,'bright pink')
    # Middle floor: writing desk, swivel chair and craft shelves.
    for x in [-180,-100]:put(f,'3003',x,-184,-60,'white');put(f,'3003',x,-208,-60,'white')
    put(f,'3034',-140,-216,-60,'medium lavender')
    put(f,'3022',-140,-224,-60,'white')
    put(f,'3068b',-140,-232,-60,'black')
    put(f,'3003',-140,-184,20,'dark pink');put(f,'3021',-140,-192,30,'bright pink',90)
    put(f,'3004',-140,-216,50,'bright pink')
    for x in [60,180]:
        for yy in [-184,-216,-240,-272]:put(f,'3004',x,yy,-70,'white',90)
    for yy in [-192,-248]:
        put(f,'3034',120,yy,-70,'medium lavender')
        for x,c in [(90,'medium azure'),(110,'dark pink'),(150,'yellow')]:put(f,'3005',x,yy-24,-70,c)
    # Art studio table with a colorful palette.
    put(f,'3003',80,-184,50,'white');put(f,'3003',80,-208,50,'white')
    put(f,'3031',80,-216,50,'white')
    for x,z,c in [(50,30,'medium azure'),(70,30,'dark pink'),(90,30,'yellow'),(110,30,'lime')]:put(f,'98138',x,-224,z,c)
    # Top-floor bedroom. Wide bed with pale quilt and paired pillows.
    for x in [-140,-60]:put(f,'3003',x,-336,-20,'white')
    put(f,'3036',-100,-344,-40,'dark pink')
    for x in [-160,-120,-80,-40]:
        for z in [-20,20]:put(f,'3068b',x,-352,z,'bright pink' if z==0 else 'medium lavender')
    for x in [-160,-120,-80,-40]:put(f,'3068b',x,-352,-60,'white')
    for x in [-160,-120,-80,-40]:put(f,'3004',x,-368,-90,'dark pink')
    # Bedside tables and lamps.
    for x in [-200,0]:
        put(f,'3003',x,-336,-40,'white');put(f,'3022',x,-344,-40,'dark pink')
        stand=put(f,'3062b',x+10,-368,-30,'pearl gold')
        shade=f.attach('3942c',to=stand.open[0],by=('tube',0),color='white')
    # Dressing table, stool and perfume bottles.
    for x in [100,180]:put(f,'3003',x,-336,-60,'white');put(f,'3003',x,-360,-60,'white')
    put(f,'3034',140,-368,-60,'medium lavender')
    for x in [110,170]:put(f,'6141',x,-376,-70,'trans light blue')
    put(f,'3003',140,-336,30,'dark pink');put(f,'3068b',140,-344,30,'bright pink')
    # Small rugs at each room's open threshold.
    for yy in [-16,-168,-320]:
        for x in [-40,0,40]:put(f,'3068b',x,yy,100,'medium lavender' if x%80==0 else 'bright pink')
    return f


def pool_and_slide(scene):
    p=Assembly('Pool and spiral waterslide')
    water=put(p,'91405',420,-8,200,'medium azure')
    # Tiled water, with exposed anchor studs under the floating mattress and slide foot.
    for x in range(280,561,40):
        for z in range(60,341,40):
            if (380 <= x <= 500 and 260 <= z <= 340) or (x in [280,320,440] and z==100):continue
            put(p,'3068b',x,-16,z,'trans light blue')
    for x in [250,590]:
        for z in [110,270]:
            if x==250 and z==110:
                put(p,'3622',x,-24,170,'white',90);put(p,'63864',x,-32,170,'bright pink',90)
            else:
                put(p,'3008',x,-24,z,'white',90)
                put(p,'4162',x,-32,z,'bright pink',90)
    for z in [30,370]:
        for x in [330,490]:
            put(p,'3008',x,-24,z,'white')
            put(p,'4162',x,-32,z,'bright pink')
        put(p,'3005',590,-24,z,'white');put(p,'3070b',590,-32,z,'bright pink')
    # Entry bridge from the bedroom. All four upper holes are seated in one narrow plate.
    entry=put(p,'3034',240,-320,80,'white')
    upper=p.attach('11267',to=entry.stud.near((250,-320,90)),by=('hole',0),orient=ID,color='bright pink')
    # Intermediate pier: the two chutes share a pair of plates eight LDU apart.
    for x in [430,450]:
        for k in range(6):put(p,'3005',x,-8-24*(k+1),110,'white')
        put(p,'3024',x,-160,110,'white')
    mid=put(p,'3710',440,-168,110,'white')
    lower=p.attach('11267',to=mid.stud[-1],by=('hole',0),orient=spin(UP,180),color='bright pink')
    put(p,'3710',280,-16,90,'medium azure')
    foot=put(p,'3710',280,-24,90,'medium azure')
    # A lounge float holds the man face up, using the real holes on the backs of his legs.
    raft=put(p,'3032',440,-16,300,'yellow') # 4 x 6
    # Yellow float has unobstructed studs for the reclining figure.
    man,leg=figure('Man relaxing on floating mattress')
    p.attach(man,to=raft.stud.near((430,-16,260)),by=leg.hole[1],orient=spin((1,0,0),-70))
    woman,leg=figure('Blonde woman at bedroom slide entrance',True)
    p.attach(woman,to=upper.stud[1],by=leg.hole[2],orient=spin(UP,180))
    scene.add(p)


def puppy_area():
    p=Assembly('Puppy bed and matching miniature waterslide')
    # Six-stud basin with a glossy blue four-stud water surface.
    put(p,'3958',-60,-8,320,'medium azure') # plate 6x6
    for x in [-80,-40]:
        for z in [300,340]:put(p,'3068b',x,-16,z,'trans light blue')
    for z in [270,370]:
        put(p,'3009',-60,-32,z,'white');put(p,'6636',-60,-40,z,'bright pink')
    for x in [-110,-10]:
        if x==-110:
            for z in [290,350]:put(p,'3005',x,-32,z,'white')
        else:
            put(p,'3010',x,-32,320,'white',90);put(p,'2431',x,-40,320,'bright pink',90)
    # Raised pet bed with cushion, bolster and puppy waiting at its slide.
    for x in [-240,-200]:
        for k in range(2):put(p,'3003',x,-24-24*k,320,'white')
    put(p,'3031',-220,-56,320,'dark pink');put(p,'3031',-220,-64,320,'bright pink')
    cushion=put(p,'3022',-220,-72,320,'medium lavender')
    p.attach('98386p01',to=cushion.stud[1],by=('hole',0),orient=spin(UP,90),color='tan')
    put(p,'3010',-220,-88,290,'dark pink')
    put(p,'3004',-250,-88,330,'dark pink',90)
    # Smooth miniature two-stage slope, with matching pink sidewalls.
    for x,top in [(-150,-64),(-110,-40)]:
        for z in [310,330]:
            if top==-64:put(p,'3024',x,-8,z,'white')
            put(p,'3024',x,-16,z,'white')
            if top==-64:put(p,'3005',x,-40,z,'white')
        put(p,'3039',x,top,320,'bright pink',-90)
    for z in [310,330]:put(p,'3623',-170,-72,z,'bright pink')
    # Raised smooth rails make this visibly a miniature of the pink waterslide.
    for z in [290,350]:
        put(p,'3005',-150,-24,z,'white');put(p,'3005',-150,-48,z,'white')
        put(p,'3024',-150,-56,z,'dark pink')
        put(p,'3040b',-150,-80,z,'dark pink',-90)
        put(p,'3040b',-110,-56,z,'dark pink',-90)
    # Dog bowl and bone on its little terrace.
    dish=put(p,'4032',-280,-8,320,'dark pink')
    p.attach('98138p12',to=dish.stud[0],by=('tube',0),color='white')
    return p


def garden():
    g=Assembly('Flower garden and terrace')
    # Front path, in alternating porcelain and blush tiles.
    for i,x in enumerate(range(-260,221,40)):
        for j,z in enumerate([410,450]):
            if j==0 and x in [-20,20]:continue
            put(g,'3068b',x,-8,z,'white' if (i+j)%2==0 else 'bright pink')
    put(g,'3020',0,-8,420,'white')
    for x,c in [(-20,'white'),(20,'bright pink')]:put(g,'3068b',x,-16,420,c)
    # Flower boxes flanking the portico.
    for x in [-200,180]:
        put(g,'3020',x,-8,210,'dark pink')
        for xx in [x-30,x+10]:
            s=put(g,'3062b',xx,-32,210,'green')
            bloom=g.attach('33291',to=s.open[0],by=('tube',0),color='dark pink' if xx%40==10 else 'yellow')
    # Low evergreen shrubs anchor the house to its lawn.
    for x,z in [(-290,-90),(-290,130),(610,410)]:
        base=put(g,'3022',x-10,-8,z-10,'green')
        g.attach('6064b',to=base.stud[-1],by=('hole',0),color='green')
    return g


def build():
    scene=Assembly('Rosewater Dream House')
    for x in [-160,160,480]:
        for z in [0,320]:put(scene,'91405',x,0,z,'light green')
    scene.add(house())
    scene.add(furnishings())
    pool_and_slide(scene)
    scene.add(puppy_area())
    scene.add(garden())
    return scene


if __name__=='__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=155,el=25,width=1800,height=1400)
