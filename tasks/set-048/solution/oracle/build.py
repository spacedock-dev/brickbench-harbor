"""Nighthawks: a brick-built painting of a quiet corner diner.

Coordinates are native LDraw units; the tiled display is 48 by 32 studs.
Nested subassemblies preserve the facade, interior, figures, and display base.
"""
from brickagent import Assembly, ID, UP, at, move, spin, check, view


def minifigure(label, torso, clothes, head, hair, hair_color, seated=False, head_turn=0, arms=(220,140)):
    f = Assembly(label)
    hips = f.add('3815b', color=clothes)
    legs = []
    for stem, index in [('3816',0), ('3817',1)]:
        opts = {'orient':spin((1,0,0),-90)} if seated else {'orient':ID}
        legs.append(f.attach(stem, to=hips.hinge[index], by=('hinge',0), color=clothes, **opts))
    body = f.attach(torso, to=hips.fixed[1], by=('fixed',0), color=clothes)
    hands=[]
    for stem, index in [('3818',0), ('3819',1)]:
        arm = f.attach(stem, to=body.hinge[index], by=('hinge',0), yaw=arms[index], color=clothes)
        hands.append(f.attach('3820', to=arm.hinge[1], by=('hinge',0), color='yellow'))
    face = f.attach(head, to=body.pin[0], by=('socket',0), yaw=head_turn, color='yellow')
    f.attach(hair, to=face.open[0], color=hair_color)
    if label=='red_haired_woman':
        f.attach('3899',to=hands[0].clip[0],by=('bar',1),color='white')
    return f, legs[0].hole[0] if seated else legs[0].hole[2]


def diagonal_frontage():
    """An eighteen-stud glass ribbon; one round stud mounts its angled frame."""
    a=Assembly('diagonal_glass_and_cornice')
    base=[]
    for x in (2.5,8.5,14.5):
        b=a.add('3666',pose=at(x=x),color='dark green');base.append(b)
        sill=a.attach('3666',to=b.stud[0],by=('hole',0),orient=ID,color='dark green')
        pane=a.attach('59349',to=sill.stud[0],by=('hole',0),orient=ID,color='trans clear')
        p=pane
        for row in range(5):
            p=a.attach('3666',to=p.open[0] if p.what=='59349' else p.stud[0],by=('hole',0),orient=ID,color='dark red')
    # The offset cap locks adjacent panels into a single rigid ribbon.
    for x,n,stem in [(1.5,4,'3710'),(6.5,6,'3666'),(12.5,6,'3666'),(16.5,2,'3023')]:
        a.add(stem,pose=move(x*20,-176,0),color='dark green')
        a.add({'4':'2431','6':'6636','2':'3069b'}[str(n)],pose=move(x*20,-184,0),color='dark green')
    return a,base[0].hole[0]


def build():
    scene=Assembly('NIGHTHAWKS - a three-dimensional painting')
    foundation=Assembly('bonded_black_display_plinth')
    for x in (-20,-12,-4,4,12,20):
        for z in (-12,-4,4,12):
            foundation.add('41539',pose=at(x=x,z=z),color='black')
    xspans=[(-22,4),(-16,8),(-8,8),(0,8),(8,8),(16,8),(22,4)]
    zspans=[(-14,4),(-8,8),(0,8),(8,8),(14,4)]
    for x,w in xspans:
        for z,d in zspans:
            stem = '41539' if (w,d)==(8,8) else '3031' if (w,d)==(4,4) else '3035'
            rot=spin(UP,90) if (w,d)==(4,8) else ID
            foundation.add(stem,pose=at(x=x,y=-1,z=z)@rot,color='black')
    scene.add(foundation)

    # Floor studs that will receive furniture or masonry are kept exposed.
    reserved=set()
    def reserve_rect(xlo,xhi,zlo,zhi):
        for ix in range(-24,24):
            for iz in range(-16,16):
                x,z=ix+.5,iz+.5
                if xlo<x<xhi and zlo<z<zhi:reserved.add((x,z))
    reserve_rect(-21,-20,-10,6)
    reserve_rect(-21,17,-10,-9)
    reserve_rect(-21,3,5,6)
    reserve_rect(-16,4,-1,1)
    reserve_rect(4,6,-7,-1)
    reserve_rect(-16,-9,-8,-7)
    reserve_rect(-18,-16,-1,1)
    reserve_rect(4,6,-1,1)
    reserve_rect(4,6,-9,-7)
    stool_positions=[(-13.5,3.5),(-2.5,-3.5),(1.5,-3.5)]
    for p in stool_positions:reserved.add(p)
    # Two feet of the standing attendant.
    reserved.update([(-8.5,-2.5),(-9.5,-2.5)])
    reserved.add((3.5,4.5))

    # A stepped warm floor lies under the continuous diagonal sill.
    floor_studs={}
    street=Assembly('empty_midnight_street_and_sidewalk')
    floor=Assembly('warm_ochre_diner_floor')
    for x in range(-23,24,2):
        for z in range(-15,16,2):
            inside=(-21<=x<=17 and -9<=z<=5 and x+z<=9)
            if inside:
                p=floor.add('3022',pose=move(x*20,-16,z*20),color='dark bluish gray' if x+z==8 or x==-21 else 'dark tan')
                for s in p.stud:
                    floor_studs[(round(s.at[0]/20,3),round(s.at[2]/20,3))]=s
                cells=[(x+dx,z+dz) for dx in (-.5,.5) for dz in (-.5,.5)]
                if not any(c in reserved for c in cells):
                    if x+z==8:
                        floor.add('35787',pose=move(x*20,-24,z*20),color='tan')
                        floor.add('35787',pose=move(x*20,-24,z*20)@spin(UP,180),color='dark bluish gray')
                    else:
                        floor.attach('3068b',to=p.stud[0],by=('hole',0),orient=ID,color='tan')
                else:
                    for c in cells:
                        if c not in reserved:
                            floor.attach('3070b',to=p.stud.near((c[0]*20,-16,c[1]*20)),by=('hole',0),orient=ID,color='dark bluish gray' if c[0]<-21 or c[0]+c[1]>8 else 'tan')
            else:
                border=(abs(x)==23 or abs(z)==15)
                sidewalk=(z<9 and x>-23 and x<23) or (x<-17 and z<13)
                col='black' if border else 'dark bluish gray' if sidewalk else 'dark blue'
                # Reflected shop light forms a narrow, restrained band on the pavement.
                if z==7 and -19<=x<=1:col='light bluish gray'
                street.add('3068b',pose=move(x*20,-16,z*20),color=col)
    floor_copy=scene.add(floor)
    scene.add(street)
    studs={p:floor_copy.connector(c) for p,c in floor_studs.items()}

    # Five thin plate courses form a readable, low Art Deco sign band.
    frontage=Assembly('straight_picture_window_and_mosaic_sign')
    for x in (-18,-12,-6,0):
        b=frontage.add('3009',pose=move(x*20,-40,110),color='dark green')
        frontage.attach('59349',to=b.stud[0],by=('hole',0),orient=ID,color='trans clear')
    font={'D':['110','101','101','101','110'],
          'I':['1','1','1','1','1'],
          'N':['10001','11001','10101','10011','10001'],
          'E':['111','100','110','100','111'],
          'R':['110','101','110','101','101']}
    word=['0'.join(font[c][r] for c in 'DINER')[::-1] for r in range(5)]
    for row in range(5):
        for col in range(24):
            x=-20.5+col
            lit=2<=col<21 and word[row][col-2]=='1'
            frontage.add('3024',pose=move(x*20,-168-8*(4-row),110),color='white' if lit else 'dark red')
    # Offset long plates bind all twenty-four mosaic columns.
    for x in (-18,-12,-6,0):
        frontage.add('3666',pose=move(x*20,-208,110),color='dark green')
        frontage.add('6636',pose=move(x*20,-216,110),color='dark green')
    scene.add(frontage)
    # A round stud mounts the diagonal facade at forty-five degrees.
    pivot=scene.attach('6141',to=studs[(3.5,4.5)],by=('tube',0),orient=ID,color='dark green')
    diagonal,join=diagonal_frontage()
    scene.attach(diagonal,to=pivot.stud[0],by=join,orient=spin(UP,-45))

    walls=Assembly('cream_interior_and_green_corner_masonry')
    # Back wall, with a pale interior and a dark green upper crown.
    for row in range(8):
        for x in (-18,-12,-6,0,6,12):
            col='light yellow' if row<7 else 'dark green'
            if row==0:col='dark green'
            walls.add('3009',pose=move(x*20,-40-24*row,-190),color=col)
    # The left return closes the broad end of the wedge.
    for row in range(8):
        for z in (-6,0,4):
            stem='3009' if z!=4 else '3004'
            walls.add(stem,pose=move(-410,-40-24*row,z*20)@spin(UP,90),color='dark green' if row in (0,7) else 'light yellow')
    for z,stem in ((-6,'6636'),(0,'6636'),(4,'3069b')):
        walls.add(stem,pose=move(-410,-216,z*20)@spin(UP,90),color='dark green')
    # The rear wall extends to the narrow tip.
    for row in range(8):
        walls.add('3004',pose=move(320,-40-24*row,-190),color='dark green')
    # Rear roof strip and three downturned pendants, above the open interior.
    for x in (-18,-12,-6,0,6):
        walls.add('3666',pose=move(x*20,-216,-190),color='dark green')
        roof=walls.add('3032',pose=move(x*20,-224,-160),color='dark green')
        for z in (-9,-7):
            for tx in (x-2,x,x+2):
                walls.add('3068b',pose=move(tx*20,-232,z*20),color='dark green')
        if x in (-12,-6,0):
            rod=walls.attach('3062b',to=roof.hole.near((x*20,-216,-150)),by=('open',0),orient=ID,color='white')
            shade=walls.attach('4740',to=rod.tube[0],by=('open',0),orient=ID,color='white')
            walls.attach('6141',to=shade.tube[0],by=('stud',0),orient=ID,color='trans yellow')
    walls.add('3460',pose=move(260,-216,-190),color='dark green')
    walls.add('3460',pose=move(260,-224,-190),color='dark green')
    walls.add('4162',pose=move(260,-232,-190),color='dark green')
    scene.add(walls)

    counter=Assembly('pale_wraparound_counter')
    for x in (-14,-10,-6,-2,2):
        counter.add('3020',pose=move(x*20,-24,0),color='dark tan')
        b=counter.add('3001',pose=move(x*20,-48,0),color='dark tan')
        p=counter.attach('3020',to=b.stud[0],by=('hole',0),orient=ID,color='tan')
        counter.attach('3020',to=p.stud[0],by=('hole',0),orient=ID,color='white')
    for x in range(-15,4,2):
        stem='87580' if x in (-13,-3,1) else '3068b'
        tile=counter.add(stem,pose=move(x*20,-72,0),color='white')
        if stem=='87580':
            counter.attach('3899',to=tile.open[0],by=('tube',0),orient=spin(UP,90),color='white')
    for z in (-2,-4,-6):
        counter.add('3022',pose=move(100,-24,z*20),color='dark tan')
        b=counter.add('3003',pose=move(100,-48,z*20),color='dark tan')
        p=counter.attach('3022',to=b.stud[0],by=('hole',0),orient=ID,color='tan')
        p=counter.attach('3022',to=p.stud[0],by=('hole',0),orient=ID,color='white')
        counter.attach('3068b',to=p.stud[0],by=('hole',0),orient=ID,color='white')
    for x,z in ((-17,0),(5,0),(5,-8)):
        b=counter.add('4032a',pose=move(x*20,-24,z*20),color='dark tan')
        b=counter.attach('3941',to=b.stud[0],by=('hole',0),orient=ID,color='dark tan')
        b=counter.attach('4032a',to=b.stud[0],by=('hole',0),orient=ID,color='tan')
        b=counter.attach('4032a',to=b.stud[0],by=('hole',0),orient=ID,color='white')
        counter.attach('14769',to=b.stud[0],by=('hole',0),orient=ID,color='white')
    scene.add(counter)

    # Three occupied stools; each sitter joins the two exposed seat studs.
    specifications=[
        ('solitary_patron','973p18','dark blue','3626bpa3','61506','dark brown',0,0),
        ('red_haired_woman','973','red','3626bp08','20877','dark orange',180,-12),
        ('man_beside_her','973p18','black','3626bpa3','61506','black',180,12)]
    for (x,z),spec in zip(stool_positions,specifications):
        label,torso,col,head,hair,hcol,turn,ht=spec
        base=scene.attach('6141',to=studs[(x,z)],by=('tube',0),orient=ID,color='light bluish gray')
        post=scene.attach('3062b',to=base.stud[0],by=('tube',0),orient=ID,color='light bluish gray')
        seat=scene.attach('3023',to=post.open[0],by=('post',0),orient=ID,color='dark red')
        fig,seat_join=minifigure(label,torso,col,head,hair,hcol,True,ht)
        scene.attach(fig,to=seat.stud[0] if turn==0 else seat.stud[1],by=seat_join,orient=spin(UP,turn))
    server,foot=minifigure('white_uniformed_night_server','973','white','3626bpa3','98381','white',False,0,(215,145))
    standing=scene.attach('3023',to=studs[(-8.5,-2.5)],by=('hole',1),orient=ID,color='tan')
    scene.attach(server,to=standing.stud[1],by=foot,orient=spin(UP,180))

    station=Assembly('coffee_urns_and_back_service_shelf')
    station.add('3666',pose=move(-260,-24,-150),color='dark tan')
    shelf=station.add('3009',pose=move(-260,-48,-150),color='dark tan')
    shelf=station.attach('3666',to=shelf.stud[0],by=('hole',0),orient=ID,color='white')
    for x in (-14,-11):
        b=station.add('4032a',pose=move(x*20,-64,-140),color='black')
        drum=station.attach('3941',to=b.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
        cap=station.attach('18674',to=drum.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
        station.attach('4740',to=cap.open[0],by=('tube',0),orient=ID,color='light bluish gray')
    scene.add(station)
    display=Assembly("Nighthawks - Midnight Diner")
    display.add(scene,pose=spin(UP,180))
    return display


if __name__=='__main__':
    model=build()
    validated=check(model)
    assert 400 <= len(validated) <= 4000
    model.write('model.mpd')
    view(model,'preview.png',az=15,el=12,width=1800,height=1100)
    view(model,'interior.png',az=35,el=55,width=1800,height=1100)
