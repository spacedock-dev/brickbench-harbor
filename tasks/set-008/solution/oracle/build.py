"""The Rambling Hearth -- a walking, inhabited castle on a wildflower hill.

All dimensions are native LDraw units. The floor is supported by four pinned,
bent Technic legs. Roof turrets use real hinges; the kitchen wall swings open.
"""
import math
import random
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

X = (1, 0, 0)
Z = (0, 0, 1)
FLOOR = -64 - 24 - 80 * math.sin(math.radians(60)) - 120 * math.sqrt(8/9) - 8


def put(m, stem, x, y, z, c, r=ID):
    return m.add(stem, pose=move(x,y,z) @ r, color=c)


def terrain():
    m = Assembly('Wildflower hillside')
    rng = random.Random(22)
    # Two staggered courses connect the entire presentation base.
    for x in range(-320, 321, 160):
        for z in range(-280, 281, 80):
            put(m,'3035',x,0,z,'dark green')
    # 40 x 32 studs; seams of this layer cross those in the foundation.
    z0=-320
    for depth in [1]+[2]*15+[1]:
        x0=-400
        for width in [2]+[4]*9+[2]:
            stem={(2,1):'3023',(4,1):'3710',(2,2):'3022',(4,2):'3020'}[width,depth]
            put(m,stem,x0+width*10,-8,z0+depth*10,'green')
            x0+=width*20
        z0+=depth*20
    # Stepped hill, with outward facing slopes along its flanks.
    for z in range(-220,221,40):
        for x in range(-280,281,80):
            put(m,'3001',x,-32,z,'dark green' if rng.random()<.3 else 'green')
    for z in range(-140,181,40):
        for x in range(-200,201,80):
            put(m,'3001',x,-56,z,'green')
    # Ramp courses soften the terraces.
    for x in range(-280,281,80):
        put(m,'3037',x,-32,270,'green',spin(UP,180))
        put(m,'3037',x,-32,-270,'dark green')
    for x in range(-200,201,80):
        put(m,'3037',x,-56,230,'green',spin(UP,180))
        put(m,'3037',x,-56,-190,'green')
    for z in range(-220,221,80):
        put(m,'3037',-350,-32,z,'green',spin(UP,90))
        put(m,'3037',350,-32,z,'green',spin(UP,-90))
    for z in range(-100,181,80):
        put(m,'3037',-270,-56,z,'green',spin(UP,90))
        put(m,'3037',270,-56,z,'green',spin(UP,-90))
    # Black tiled rim gives the landscape a finished exhibition edge.
    for x in range(-320,321,160):
        for z in [-310,310]: put(m,'4162',x,-16,z,'black')
    for z in range(-220,221,160):
        for x in [-390,390]: put(m,'4162',x,-16,z,'black',spin(UP,90))
    # Low grass patches and scattered flowers. Keep the mechanical foot areas clear.
    for x in range(-350,351,40):
        for z in range(-270,271,40):
            if abs(x)>310 or abs(z)>230: continue
            if abs(x)<240 and -160<z<200:
                h=-56
                if (abs(x+160)<70 or abs(x-140)<70) and (abs(z+80)<70 or abs(z-120)<70): continue
                # Low plants fit beneath the high belly of the castle.
            elif abs(x)<320 and abs(z)<240: h=-32
            else: h=-8
            # Avoid terrace ramp footprints.
            if (230<=abs(x)<=290) or (170<=abs(z)<=250): continue
            if rng.random()<.58:
                p=put(m,'6141',x,h-8,z,rng.choice(['lime','green','dark green','olive green']))
                if rng.random()<.35:
                    m.attach('15279',to=p.stud[0],by=('tube',0),color='green')
                elif rng.random()<.42:
                    m.attach('33291',to=p.stud[0],by=('tube',0),color=rng.choice(['yellow','white','bright light orange']))
    # Uneven exposed stones near the path.
    for x,z in [(-300,180),(-300,-180),(300,180),(300,-180)]:
        p=put(m,'3022',x,-40,z,'dark bluish gray')
        m.attach('3039',to=p.stud[0],by=('hole',0),color='light bluish gray',orient=ID)
    return m


def leg(back=False):
    m=Assembly('Rear bent leg' if back else 'Front bent leg')
    foot=m.add('3031',color='dark bluish gray')
    # A two-toed boot, with the ankle at the rear edge.
    mount=m.attach('3700',to=foot.stud[4],by=('hole',2),orient=spin(UP,90),color='dark bluish gray')
    for sx in [-20,20]:
        put(m,'3039',sx,-24,30,'dark bluish gray',spin(UP,180))
    p=m.attach('2780',to=mount.socket[0],by=('pin',0),align=((1,0,0),X),color='black')
    theta=120 if back else 60
    r=spin(X,theta) @ spin(Z,90)
    shin=m.attach('32316',to=p.pin[1],by=('socket',0),orient=r,color='dark bluish gray')
    knee=m.attach('2780',to=shin.socket[-1],by=('pin',0),align=((1,0,0),X),color='black')
    theta2=math.degrees(math.acos(1/3 if back else -1/3))
    r2=spin(X,theta2) @ spin(Z,90)
    thigh=m.attach('32524',to=knee.pin[1],by=('socket',0),orient=r2,color='light bluish gray')
    hip=m.attach('2780',to=thigh.socket[-1],by=('pin',1),align=((1,0,0),X),color='black')
    mount2=m.attach('3700',to=hip.pin[0],by=('socket',0),orient=spin(UP,90),color='dark bluish gray')
    return m


def old_woman():
    m=Assembly('The keeper with her broom')
    skirt=m.add('36036',color='sand blue')
    torso=m.attach('973p4m',to=skirt.fixed[1],by=('fixed',0),color='sand blue')
    hands=[]
    for arm,i,angle in [('3818',0,225),('3819',1,245)]:
        a=m.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=angle,color='sand blue')
        hands.append(m.attach('3820',to=a.hinge[1],by=('hinge',0),color='light nougat'))
    head=m.attach('3626cpbk',to=torso.pin[0],by=('socket',0),color='light nougat')
    m.attach('99240',to=head.open[0],by=('tube',0),color='light bluish gray')
    m.attach('4332',to=hands[0].clip[0],by=('bar',0),slide=38,flip=False,yaw=10,color='reddish brown')
    return m, skirt.hole[0]


def fire():
    m=Assembly('Orange hearth spirit')
    hearth=m.add('3022',color='dark bluish gray')
    for z in [-10,10]:
        p=put(m,'87087',10,-24,z,'orange',spin(UP,90))
        m.attach('98138p07',to=p.open[0],by=('tube',0),color='white')
        # The top stud grips the flame's post. Its native flame points along +Z.
        tip=m.attach('85861',to=p.stud[0],by=('tube',0),color='orange')
        m.attach('6126b',to=tip.open[0],by=('post',0),orient=spin(UP,90) @ spin(X,90),color='orange' if z<0 else 'bright light orange')
    # Golden lower glow and firewood behind the eyes.
    for z in [-10,10]: put(m,'6141',-10,-8,z,'trans yellow')
    return m, hearth.hole[0]


def turret(label, courses, wall_color, roof_color):
    m=Assembly(label)
    hinge=m.add('3938',color='dark bluish gray')
    neck=m.attach('3004',to=hinge.open[0],by=('hole',0),orient=ID,color=wall_color)
    collar=m.attach('60474',to=neck.stud[0],by=('hole',3),orient=ID,color='dark bluish gray')
    last=collar
    for i in range(courses):
        last=m.attach('6222',to=last.stud[3] if i==0 else last.open[3],by=('hole',3),orient=ID,color=wall_color if i%3 else 'dark tan')
        if i in [1,3]:
            pin=m.attach('4274',to=last.socket[2],by=('pin',0),align=((1,0,0),(0,0,1)),color='light bluish gray')
            rim=m.attach('4740',to=pin.open[0],by=('tube',0),color='dark bluish gray')
            m.attach('98138',to=rim.open[0],by=('tube',0),color='trans light blue')
    roof=m.attach('3943b',to=last.open[3],by=('hole',3),orient=ID,color=roof_color)
    cap=m.attach('3942c',to=roof.stud[0],by=('hole',0),orient=ID,color=roof_color)
    fin=m.attach('4589',to=cap.open[0],by=('tube',0),orient=ID,color='pearl gold')
    m.attach('30374',to=fin.open[0],by=('post',1),orient=ID,color='pearl gold')
    return m, hinge.hinge[0]


def chimney(label, height, c, lean=0):
    m=Assembly(label)
    bottom=m.add('4032a',color='dark bluish gray')
    last=bottom
    for i in range(height):
        last=m.attach('92947' if i in [0,height-1] else '6143',to=last.stud[0],by=('hole',0),orient=ID,color=c)
        if i==height-2:
            last=m.attach('4032a',to=last.stud[0],by=('hole',0),orient=ID,color='black')
    cap=m.attach('18674',to=last.stud[0],by=('hole',0),orient=ID,color='black')
    m.attach('68547',to=cap.open[0],by=('post',0),orient=spin(UP,lean),color='light bluish gray')
    return m, bottom.hole[0]


def swing_wall():
    m=Assembly('Opened kitchen wall')
    hinge=m.add('2430',color='dark bluish gray')
    sill=m.attach('3666',to=hinge.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    # Six studs wide, with a cream window in its middle.
    for k in range(5):
        y=-8-24*(k+1)
        for x in [20,60,100]:
            if x==60 and k in [2,3]: continue
            put(m,'30136',x,y,10,'dark brown' if k in [0,4] else 'dark tan')
    put(m,'60592',60,-104,10,'tan')
    put(m,'3666',60,-136,10,'reddish brown')
    return m,hinge.hinge[0]


def castle():
    m=Assembly('Rusty wandering castle')
    rng=random.Random(12)
    floor=[]
    for z in [-80,80]:
        floor.append(put(m,'41539',-120,0,z,'dark bluish gray'))
        floor.append(put(m,'41539',40,0,z,'dark bluish gray'))
        floor.append(put(m,'3035',160,0,z,'dark bluish gray',spin(UP,90)))
    # Cross-braced second floor course. Broad exposed wooden boards in the kitchen.
    finish=[]
    for z in range(-140,141,40):
        for x in range(-160,161,80):
            finish.append(put(m,'3020',x,-8,z,'dark tan' if x>=0 else 'dark brown'))
    # Front hull: individual stud bricks permit accurately mounted rivets and portholes.
    eye_mounts=[]; jaw_mount=None; nose_mount=None; cheek_mounts=[]; rivet_mounts=[]
    for k in range(7):
        y=-8-24*(k+1)
        for x in range(-150,151,20):
            s='3005'; r=ID
            if (x==-70 and k==4) or (x==70 and k==3): s='87087';r=spin(UP,180)
            if k==0 and x==-110: s='87087';r=spin(UP,180)
            if k==3 and x==-10: s='87087';r=spin(UP,180)
            if x in [-150,150] and k in [1,3,5]: s='87087';r=spin(UP,180)
            if x in [-130,130] and k in [1,3,6]: s='87087';r=spin(UP,180)
            patch = 'dark orange' if (x<-90 or (x>90 and k<3)) else ('dark red' if -30<x<50 and k>2 else 'reddish brown')
            p=put(m,s,x,y,150,patch,r)
            if (x==-70 and k==4) or (x==70 and k==3): eye_mounts.append(p)
            if k==0 and x==-110: jaw_mount=p
            if k==3 and x==-10: nose_mount=p
            if x in [-150,150] and k in [1,3,5]: cheek_mounts.append((p,x))
            if x in [-130,130] and k in [1,3,6]: rivet_mounts.append(p)
    # Side front cheeks, weathered panels and narrowing brow.
    for x in [-180,180]:
        for k in range(4):
            put(m,'3003',x,-32-24*k,140,'reddish brown' if k%2 else 'dark orange')
    for x in range(-120,121,80):
        put(m,'3037',x,-200,150,'reddish brown',spin(UP,180))
    # Glass portholes read as the castle's wide eyes.
    front=spin(X,-90)
    for p in eye_mounts:
        ring=m.attach('3960',to=p.open[0],by=('tube',0),orient=front,color='copper')
        glass=m.attach('4740',to=ring.stud[0],by=('tube',0),orient=front,color='trans light blue')
        m.attach('98138',to=glass.open[0],by=('tube',0),orient=front,color='black')
    for p,x in cheek_mounts:
        m.attach('15068',to=p.open[0],by=('hole',2 if x>0 else 3),orient=front,color='dark orange' if x>0 else 'reddish brown')
    for p in rivet_mounts:
        rivet=m.attach('6141',to=p.open[0],by=('tube',0),orient=front,color='pearl gold')
        m.attach('98138',to=rivet.stud[0],by=('tube',0),orient=front,color='dark bluish gray')
    # Lower jaw: a long bolted metal lip with a row of grille teeth.
    mouth=m.attach('2445',to=jaw_mount.open[0],by=('hole',0),orient=front,color='dark bluish gray')
    for i in range(6):
        for row in [0,1]:
            m.attach('2412b',to=mouth.stud[4*i+row],by=('hole',0),orient=front,color='light bluish gray' if row==1 else 'black')
    # Nose projecting above the jaw, made from rusty tapering armor.
    m.attach('4740',to=nose_mount.open[0],by=('tube',0),orient=front,color='dark orange')
    # Seven-course back and left walls, woven with masonry and timber.
    for k in range(7):
        y=-32-24*k
        for x in range(-180,181,40):
            if x==180:
                put(m,'3005',170,y,-150,'dark tan')
                continue
            put(m,'30136' if k in [2,5] else '98283',x,y,-150,'dark brown' if k in [2,5] else rng.choice(['dark tan','tan','dark bluish gray']))
        for z in range(-120,101,40):
            if k==3 and z==0:
                boiler_mount=put(m,'11211',-190,y,z,'dark brown',spin(UP,-90))
            else:
                put(m,'3004',-190,y,z,'dark red' if k%3 else 'reddish brown',spin(UP,90))
        # Far jamb of the open kitchen; the front cheek is its other jamb.
        put(m,'3004',190,y,-140,'dark brown',spin(UP,90))
    # An oversized, asymmetrical boiler bulges from the old port wall.
    sideways=spin(Z,-90)
    flange=m.attach('4032a',to=boiler_mount.open[1],by=('hole',0),orient=sideways,color='dark bluish gray')
    drum=m.attach('6222',to=flange.stud[0],by=('hole',3),orient=sideways,color='dark orange')
    dome=m.attach('3943b',to=drum.open[3],by=('hole',3),orient=sideways,color='reddish brown')
    rim=m.attach('4032a',to=dome.stud[0],by=('hole',0),orient=sideways,color='copper')
    m.attach('15535',to=rim.stud[0],by=('hole',0),orient=sideways,color='dark bluish gray')
    # Roof deck is kept over the far half, so the near kitchen remains visible.
    put(m,'41539',-120,-184,-80,'dark bluish gray')
    put(m,'3036',-120,-184,60,'dark bluish gray')
    put(m,'3035',40,-184,-120,'dark bluish gray')
    put(m,'3035',160,-184,-80,'dark bluish gray',spin(UP,90))
    # Narrow, tiled red gable over the old left cabin.
    for z in [-120,-40,40]:
        for x,r in [(-130,spin(UP,-90)),(-110,spin(UP,90))]:
            put(m,'3037',x,-208,z,'dark red',r)
        put(m,'3020',-120,-216,z,'dark red',spin(UP,90))
        for dz in [-30,-10,10,30]: put(m,'3069b',-120,-224,z+dz,'reddish brown')
    # The hearth's eyes and its flame tips face the open right side.
    spirit,anchor=fire()
    hearth=m.attach(spirit,to=min((c for p in finish for c in p.stud),key=lambda c:sum((a-b)**2 for a,b in zip(c.at,(150,-8,-10)))),by=anchor,orient=ID)
    # Pan held securely by a clip, immediately above the flame tips.
    support=put(m,'3005',130,-32,-10,'dark bluish gray')
    for _ in range(4):
        support=m.attach('3005',to=support.stud[0],by=('hole',0),color='dark bluish gray')
    clip=m.attach('6019',to=support.stud[0],by=('hole',0),orient=spin(UP,180),color='black')
    pan=m.attach('4528',to=clip.clip[0],by=('bar',0),orient=spin(UP,90),color='black')
    # Kitchen counter, basin, kettle, and shelf.
    for z in [-80,-40,0]:
        put(m,'3003',-20,-32,z,'tan')
        put(m,'3022',-20,-40,z,'dark brown')
    kettlebase=put(m,'6141',-30,-48,-90,'black')
    kettle=m.attach('4589',to=kettlebase.stud[0],by=('tube',0),color='black')
    m.attach('6141',to=kettle.open[0],by=('tube',0),color='light bluish gray')
    mugbase=put(m,'3024',-10,-48,-10,'dark tan')
    m.attach('3899',to=mugbase.stud[0],by=('tube',0),color='white')
    # Door arch at the near front, rotated to look onto the hillside.
    for z in [30,130]:
        for k in range(5):
            if z==130 and k<4: continue
            put(m,'3005',190,-32-24*k,z,'dark brown')
    put(m,'3307',190,-176,80,'tan',spin(UP,90))
    woman,anchor=old_woman()
    m.attach(woman,to=min((c for p in finish for c in p.stud),key=lambda c:sum((a-b)**2 for a,b in zip(c.at,(190,-8,70)))),by=anchor,orient=spin(UP,90))
    # Actual vertical hinge: the six-stud wall stands swung open alongside the kitchen.
    h=put(m,'2429',200,-16,-80,'dark bluish gray',spin(UP,90))
    panel,anchor=swing_wall()
    m.attach(panel,to=h.hinge[0],by=anchor,orient=ID)
    # Roof turrets tilt independently on real 1x2 hinges.
    for label,x,z,y,courses,c,roof,tilt in [
        ('Leaning ochre tower',-180,-70,-256,5,'tan','sand green',10),
        ('Crooked red turret',-20,-110,-184,4,'dark red','dark bluish gray',13),
        ('Little patched turret',-180,90,-256,3,'dark tan','dark blue',8)]:
        # First turret pedestals clear the cabin roof.
        if y==-256:
            for h in [-208,-232,-256]: put(m,'3941',x,h,z+10,c)
        base=put(m,'3937',x,y-24,z,'dark bluish gray')
        tower,anchor=turret(label,courses,c,roof)
        m.attach(tower,to=base.hinge[0],by=anchor,orient=spin(X,tilt))
    # Tall chimneys crowd the rear, with sculpted curling smoke.
    for label,x,z,height,c,rot in [
        ('Tall iron chimney',150,-130,8,'dark bluish gray',65),
        ('Copper boiler chimney',70,-110,6,'reddish brown',-25),
        ('Slender soot chimney',150,-50,5,'black',25)]:
        # A small riser seats each round stack on a supported roof stud.
        riser=put(m,'3022',x-10,-192,z+10,'dark bluish gray')
        stack,anchor=chimney(label,height,c,rot)
        m.attach(stack,to=riser.stud[0],by=anchor,orient=ID)
    return m


def build():
    model=Assembly('THE RAMBLING HEARTH')
    model.add(terrain())
    for x in [-160,140]:
        for z in [-80,120]:
            model.add(leg(back=z<0),pose=move(x,-64,z))
    model.add(castle(),pose=move(0,FLOOR,0))
    display=Assembly('The Rambling Hearth - complete set')
    display.add(model,pose=spin(UP,-90))
    return display


if __name__ == '__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=55,el=23,width=1600,height=1200)
    view(model,Path(__file__).with_name('kitchen.png'),az=-5,el=15,width=1600,height=1200)
