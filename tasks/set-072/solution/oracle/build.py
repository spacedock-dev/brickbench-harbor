"""Midnight Mise en Place — a brick-built kitchen for two tiny cooks.
Native LDraw coordinates, -Y up. All measurements are in LDU.
The blue-gray rat measures 130 LDU without its white toque; the
stockpot is 260 LDU tall, exactly twice the rat body height.
"""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts, connectors

X=(1,0,0); Z=(0,0,1)
FRONT=spin(X,90)


def put(a, stem, x, y, z, c, rotation=ID):
    return a.add(stem, pose=move(x,y,z) @ rotation, color=c)


def rat(label, fur, cook=False):
    a=Assembly(label)
    pink='light pink'
    for x in (-20,20):
        put(a,'3623',x,-8,0,pink,spin(UP,90))
    low=put(a,'6222',0,-32,0,fur)
    high=put(a,'6222',0,-56,0,fur)
    put(a,'11833',0,-64,0,fur)
    belly_pin=a.attach('4274',to=high.socket[1],by=('pin',0),align=((-1,0,0),(0,0,1)),color=fur)
    spacer=a.attach('6141',to=belly_pin.open[0],by=('tube',0),orient=FRONT,color=fur)
    a.attach('4740' if cook else '43898',to=spacer.stud[0],by=('tube',0),orient=FRONT,color='light bluish gray' if cook else 'dark tan')
    put(a,'3020',0,-72,0,fur)
    lower=[]; upper=[]
    for x in (-30,-10,10,30):
        lower.append(put(a,'87087',x,-96,-10,fur))
        upper.append(put(a,'87087' if abs(x)==30 else '3005',x,-120,-10,fur))
    put(a,'3010',0,-96,10,fur)
    for x in (-10,10):
        put(a,'3005',x,-120,10,fur)
    # Eyes are spaced wide enough to read clearly in the full kitchen.
    for eye in (upper[0],upper[-1]):
        white=a.attach('6141',to=eye.open[0],by=('tube',0),orient=FRONT,color='white')
        a.attach('98138p07',to=white.stud[0],by=('tube',0),color='white')
    face=a.attach('87580',to=lower[1].open[0],by=('hole',0),orient=FRONT,color=fur)
    muzzle_base=a.attach('6141',to=face.open[0],by=('tube',0),orient=FRONT,color=fur)
    snout=a.attach('3942c',to=muzzle_base.stud[0],by=('tube',0),orient=FRONT,color='light bluish gray' if cook else 'dark tan')
    nose=a.attach('85861',to=snout.open[0],by=('tube',0),color='black')
    whisker_mount=a.attach('48729b',to=nose.clip[0],by=('bar',0),orient=FRONT @ spin(UP,90),color='black')
    a.attach('87994',to=whisker_mount.clip[0],by=('bar',0),orient=spin(Z,90),color='black')
    for side in (-1,1):
        ear=put(a,'87087',side*30,-120,10,fur,spin(UP,side*90))
        orient=spin(Z,side*90)
        dish=a.attach('4740',to=ear.open[0],by=('tube',0),orient=orient,color=fur)
        a.attach('98138',to=dish.open[0],by=('tube',0),color=pink)
    if cook:
        paws=[]
        for side,b in ((-1,lower[0]),(1,lower[-1])):
            socket=b.open[0]
            for i in range(2):
                pad=a.attach('6141',to=socket,by=('tube',0),orient=FRONT,color=fur)
                socket=pad.stud[0]
            shoulder=a.attach('87580',to=socket,by=('hole',3 if side<0 else 1),orient=FRONT,color=fur)
            target=shoulder.open[0]
            for i in range(3):
                arm=a.attach('6141',to=target,by=('tube',0),orient=FRONT,color=fur if i<2 else pink)
                target=arm.stud[0]
            paws.append(a.attach('2555',to=target,by=('hole',0),orient=FRONT @ spin(UP,90),color=pink))
        shaft=a.attach('76260',to=paws[0].clip[0],by=('bar',0),orient=spin(Z,90),slide=70,color='reddish brown')
        a.spoon_contact=(shaft.bar[0],paws[1].clip[0])
        a.attach('31990',to=shaft.bar[0],by=('clip',0),orient=spin(Z,90) @ spin(UP,90),slide=78,color='reddish brown')
        put(a,'11833',0,-128,0,'white')
        for x in (-20,20):
            for z in (-20,20):
                put(a,'3941',x,-152,z,'white')
                put(a,'3941',x,-176,z,'white')
        for x in (-20,20):
            for z in (-20,20):
                dome=put(a,'30367a',x,-200,z,'white')
                a.attach('98138',to=dome.open[0],by=('tube',0),color='white')
    else:
        # A low, curved crown and broad haunches distinguish the cheese thief.
        for x in (-20,20):
            put(a,'15068',x,-120,0,fur)
        for side,index in ((-1,0),(1,3)):
            pin=a.attach('4274',to=low.socket[index],by=('pin',0),align=((-1,0,0),(-side,0,0)),color=fur)
            spacer=a.attach('6141',to=pin.open[0],by=('tube',0),orient=spin(Z,side*90),color=fur)
            a.attach('4740',to=spacer.stud[0],by=('tube',0),orient=spin(Z,side*90),color=fur)
    rear=a.attach('4274',to=low.socket[2],by=('pin',0),align=((-1,0,0),(0,0,-1)),color=fur)
    clip=a.attach('2555',to=rear.open[0],by=('hole',0),orient=spin(X,-90) @ spin(UP,90),color=pink)
    a.attach('88704',to=clip.clip[0],by=('bar',1),orient=spin(Z,-90),color=pink)
    return a


def chef():
    return rat('Blue-gray chef','sand blue',True)

def stool():
    a=Assembly('Oak stool with rungs')
    for x in (-40,40):
        for z in (-40,40):
            for layer in range(7):
                put(a,'3003',x,-24*(layer+1)-(8 if layer>=3 else 0),z,'reddish brown')
    # Rungs span opposing legs, at exactly the same stud height.
    for z in (-30,50):
        put(a,'3666',0,-80,z,'dark brown')
    for z in (-50,30):
        for x in (-40,40):
            put(a,'3023',x,-80,z,'reddish brown')
    put(a,'3958',0,-184,0,'dark brown')
    put(a,'3958',0,-192,0,'medium nougat')
    return a


def pot():
    a=Assembly('The enormous stockpot')
    # The four curved quadrants have a common center; their stud coordinates
    # match the floor and each successive ring exactly.
    for angle in (0,90,180,270):
        rot=spin(UP,angle)
        # Quarter base plate: its square corner is translated to the origin.
        put(a,'30565',0,-8,0,'dark bluish gray',rot @ move(40,0,-40))
        for k in range(10):
            put(a,'48092',0,-32-24*k,0,'light bluish gray' if k>0 else 'dark bluish gray',rot)
        for x,z in ((10,-70),(50,-50),(70,-10)):
            put(a,'6141',0,-256,0,'flat silver',rot @ move(x,0,z))
    # Concealed pedestal carries the simmering soup just below the open lip.
    for k in range(9):
        put(a,'3003',0,-24*(k+1)-8,0,'dark bluish gray')
    put(a,'3022',0,-232,0,'dark bluish gray')
    put(a,'3022',0,-240,0,'dark bluish gray')
    soup=put(a,'11213',0,-248,0,'orange')
    for i,st in enumerate(soup.stud):
        if i%3==0:
            a.attach('98138',to=st,by=('tube',0),color='dark orange')
        elif i in (7,16,19):
            a.attach('24866',to=st,by=('tube',0),color='dark green')
    # Side handles mounted on two little towers outside the curved wall.
    for side in (-1,1):
        put(a,'3024',side*90,-8,10,'dark bluish gray')
        for k in range(8):
            put(a,'3005',side*90,-24*(k+1)-8,10,'dark bluish gray')
        put(a,'30236',side*90,-224,0,'light bluish gray',spin(UP,-90 if side<0 else 90))
    return a


def hungry_rat():
    a=rat('Brown cheese thief','reddish brown')
    # A wedge of cheese and two protective paws in front of the round rat.
    for x in (-40,40):
        paw=put(a,'3005',x,-24,-60,'reddish brown')
        a.attach('11477',to=paw.stud[0],by=('hole',1),orient=spin(UP,180),color='light pink')
    put(a,'3022',10,-8,-90,'bright light orange')
    wedge=put(a,'3039',10,-32,-80,'yellow')
    for st in wedge.stud:
        a.attach('98138',to=st,by=('tube',0),color='dark orange')
    return a

def tomato(label='Heirloom tomato'):
    a=Assembly(label)
    put(a,'11833',0,-8,0,'red')
    put(a,'87081',0,-32,0,'red')
    for x in (-20,20):
        for z in (-20,20):
            put(a,'30367a',x,-56,z,'red')
    bridge=put(a,'3623',0,-64,-20,'dark green')
    a.attach('30176',to=bridge.stud[1],by=('tube',0),color='dark green')
    return a


def carrot(label='Giant carrot'):
    a=Assembly(label)
    root=put(a,'4032a',0,-8,0,'dark green')
    axle=a.attach('30374',to=root.cross[0],by=('bar',0),orient=ID,slide=34,color='orange')
    tip=a.attach('4589',to=axle.bar[0],by=('cross',0),orient=spin(X,180),slide=-9,color='orange')
    mid=a.attach('3942c',to=tip.tube[0],by=('open',0),orient=spin(X,180),color='orange')
    top=a.attach('3943b',to=mid.hole[0],by=('stud',0),orient=spin(X,180),color='orange')
    spacer=a.attach('4032a',to=top.hole[3],by=('stud',0),orient=spin(X,180),color='dark green')
    foliage=a.attach('2417',to=spacer.tube[0],by=('open',7),orient=spin(X,180),color='dark green')
    stalk=a.attach('30374',to=foliage.clip[7],by=('bar',0),orient=ID,slide=-30,color='dark green')
    a.attach('30176',to=stalk.bar[0],by=('clip',0),orient=ID,slide=35,color='green')
    a.attach('30176',to=stalk.bar[0],by=('clip',0),orient=spin(UP,160),slide=5,color='dark green')
    return a


def kitchen():
    a=Assembly('French kitchen counter and backsplash')
    mounts=[]
    pan_x=(-220,-80,80,220)
    for k in range(17):
        y=-24*(k+1)
        if k==14:
            for x in range(-320,301,20):
                b=put(a,'87087' if x in pan_x else '3005',x,y,200,'tan')
                if x in pan_x: mounts.append(b)
        else:
            for i in range(8):
                put(a,'3010',-290+80*i,y,200,'dark turquoise' if k<9 else 'tan')
    for x in (-320,300):
        for k in range(17):
            put(a,'3005',x,-24*(k+1),180,'dark brown')
    for i in range(4):
        put(a,'3460',-250+160*i,-416,200,'dark brown')
    # Copper frying pans hang by their handles against the cream wall.
    for mount,stem in zip(mounts,('3960','43898','3960','43898')):
        pad=a.attach('6141',to=mount.open[0],by=('tube',0),orient=FRONT,color='copper')
        dish=a.attach(stem,to=pad.stud[0],by=('tube',0),orient=FRONT,color='copper')
        boss=a.attach('6141',to=(dish.stud or dish.open)[0],by=('tube',0),color='copper')
        handle=a.attach('3710',to=boss.stud[0],by=('hole',0),orient=FRONT @ spin(UP,90),color='dark brown')
        a.attach('2431',to=handle.stud[0],by=('hole',0),orient=FRONT @ spin(UP,90),color='dark brown')
    for x in (-90,70,270):
        for z in (70,150):
            for k in range(8):
                put(a,'3003',x,-24*(k+1),z,'dark brown')
    # Front and rear wooden aprons; open space underneath for the second rat.
    for z in (60,160):
        for x in (-10,150):
            put(a,'3008',x,-216,z,'reddish brown')
        put(a,'3010',270,-216,z,'reddish brown')
    put(a,'3027',70,-224,110,'medium nougat')
    put(a,'3032',270,-224,110,'medium nougat',spin(UP,90))
    for x in range(-70,291,40):
        for z in (70,110,150):
            occupied=abs(x-10)<40 or abs(x-130)<40
            put(a,'3022' if occupied else '3068b',x,-232,z,'medium nougat')
    return a


def build():
    scene=Assembly('Midnight Mise en Place')
    scene.add(stool(),pose=move(-150,0,-30))
    chef_unit=chef()
    chef_copy=scene.add(chef_unit,pose=move(-160,-192,-20))
    scene.spoon_contact=tuple(chef_copy.connector(c) for c in chef_unit.spoon_contact)
    scene.add(pot(),pose=move(10,0,-70))
    scene.add(kitchen())
    scene.add(hungry_rat(),pose=move(180,0,100))
    scene.add(tomato(),pose=move(10,-232,110))
    scene.add(tomato('Second ripe tomato'),pose=move(130,-232,110))
    scene.add(carrot(),pose=move(-150,0,-190))
    scene.add(carrot('Second giant carrot'),pose=move(-270,0,-150))
    # Reserve studs only where an actual downward-facing underside lands.
    # The exposed floor is tiled; every leg and vegetable root remains seated.
    needed=set()
    for leaf in parts(scene):
        for kind in ('hole','tube'):
            for c in connectors(leaf.stem,kind):
                x,y,z=leaf.pose(c.at)
                origin=leaf.pose((0,0,0))
                axis=tuple(v-o for v,o in zip(leaf.pose(c.axis),origin))
                if abs(y)<1e-6 and axis[1]>.99:
                    needed.add((round(x,6),round(z,6)))
    floor=Assembly('Warm chequered kitchen floor')
    for x in (-170,150):
        for z in (-170,-10,150):
            put(floor,'92438',x,8,z,'dark brown')
    for ix,x in enumerate(range(-310,311,40)):
        for iz,z in enumerate(range(-230,231,40)):
            shade='tan' if (ix+iz)%2==0 else 'dark tan'
            cells=[(x+dx,z+dz) for dx in (-10,10) for dz in (-10,10)]
            covered=[q in needed for q in cells]
            if all(covered) or not any(covered):
                put(floor,'3022' if all(covered) else '3068b',x,0,z,shade)
            else:
                for (sx,sz),seated in zip(cells,covered):
                    put(floor,'3024' if seated else '3070b',sx,0,sz,shade)
    scene.add(floor)
    return scene


if __name__=='__main__':
    model=build()
    check(model,contacts=[model.spoon_contact])
    model.write('model.mpd')
    view(model,'preview.png',az=25,el=24,width=1600,height=1200)
