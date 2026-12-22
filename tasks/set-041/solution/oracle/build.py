"""Rolling World — a connected LEGO household-object ball diorama."""
import math
from pathlib import Path
from brickagent import Assembly, Pose, ID, UP, move, spin, check, view


def put(a, stem, xyz=(0,0,0), col='white', rot=ID):
    return a.add(stem, pose=move(*xyz) @ rot, color=col)


def book(col='red'):
    a=Assembly('book_'+col.replace(' ','_'))
    b=put(a,'3020',col=col)
    put(a,'3020',(0,-8,0),'white')
    put(a,'3020',(0,-16,0),'white')
    put(a,'3020',(0,-24,0),col)
    put(a,'87079',(0,-32,0),col)
    return a,b.tube[1]


def chair():
    a=Assembly('red_dining_chair')
    base=put(a,'3031',col='reddish brown')
    for x in [-30,30]:
        for z in [-30,30]:
            put(a,'3005',(x,-24,z),'reddish brown')
            put(a,'3005',(x,-48,z),'reddish brown')
    seat=put(a,'3031',(0,-56,0),'red')
    for x in [-20,20]: put(a,'3068b',(x,-64,-20),'red')
    for y in [-80,-104,-128]:
        put(a,'3010',(0,y,30),'reddish brown')
    put(a,'2431',(0,-136,30),'red')
    return a,base.tube[4]


def television():
    a=Assembly('retro_television')
    base=put(a,'3032',col='dark bluish gray')
    put(a,'3032',(0,-8,0),'black')
    put(a,'87079',(-20,-16,0),'trans light blue')
    for z in [-30,30]: put(a,'3666',(0,-16,z),'black')
    for x in [30,50]:
        put(a,'3023',(x,-16,0),'black',spin(UP,90))
    for z in [-10,10]: put(a,'6141',(50,-24,z),'light bluish gray')
    return a,base.tube[7]


def pan():
    a=Assembly('frying_pan')
    base=put(a,'3666',(40,0,0),'black')
    stand=a.attach('3024',to=base.stud[0],by=('hole',0),color='black')
    a.attach('3960',to=stand.stud[0],by=('tube',0),color='black')
    put(a,'3069b',(80,-8,0),'black')
    return a,base.hole[0]


def umbrella():
    a=Assembly('open_umbrella')
    base=put(a,'4032',col='dark bluish gray')
    rod=a.attach('30374',to=base.cross[0],by=('bar',0),orient=spin((1,0,0),180),slide=38,color='light bluish gray')
    canopy=a.attach('6252',to=rod.bar[0],by=('cross',0),orient=ID,slide=-36,color='bright light orange')
    a.attach('6141',to=canopy.stud[0],by=('tube',0),color='red')
    return a,base.tube[0]


def banana():
    a=Assembly('banana')
    base=put(a,'3023',col='yellow')
    clip=a.attach('4085c',to=base.stud[0],by=('hole',0),color='yellow')
    a.attach('33085',to=clip.clip[0],by=('bar',0),orient=spin((0,0,1),90),color='yellow')
    return a,base.hole[1]


def clock():
    a=Assembly('wall_clock')
    base=put(a,'3024',col='reddish brown')
    a.attach('3960p09',to=base.stud[0],by=('tube',0),color='white')
    return a,base.hole[0]


def radio():
    a=Assembly('small_radio')
    base=put(a,'3020',col='dark orange')
    put(a,'3020',(0,-8,0),'dark orange')
    for x in [-30,-10]:
        put(a,'2412b',(x,-16,0),'light bluish gray',spin(UP,90))
    for z in [-10,10]: put(a,'6141',(30,-16,z),'black')
    return a,base.tube[1]


def cup():
    a=Assembly('coffee_cup')
    base=put(a,'4032',col='white')
    mug=a.attach('3899',to=base.stud[0],by=('tube',0),color='red')
    return a,base.tube[0]


def parcel():
    a=Assembly('striped_storage_box')
    b=put(a,'3020',col='medium nougat')
    put(a,'3001',(0,-24,0),'medium nougat')
    put(a,'3020',(0,-32,0),'dark orange')
    put(a,'87079',(0,-40,0),'tan')
    return a,b.tube[1]


def plant():
    a=Assembly('houseplant')
    b=put(a,'4032',col='reddish brown')
    pot=a.attach('3941',to=b.stud[0],by=('hole',0),color='dark orange')
    stalk=a.attach('4589',to=pot.stud[0],by=('tube',0),color='green')
    leaf=a.attach('2423',to=stalk.open[0],by=('tube',1),color='green')
    return a,b.tube[0]


def build():
    scene=Assembly('ROLLING_WORLD')
    # Dark-edged 32 x 24 floor, assembled from two plate layers.
    for x in [-160,160]:
        for z in [-160,0,160]: put(scene,'92438',(x,8,z),'black')
    for x in range(-280,281,80):
        for z in range(-200,201,80): put(scene,'3031',(x,0,z),'tan')
    # The floor modules share a common ground plane.
    sphere=Assembly('interlocked_patchwork_ball')
    layers=[]
    for l in range(12):
        h=(l+0.5)*24-144
        r=math.sqrt(144**2-h*h)/20
        cells={(i,j) for i in range(-7,7) for j in range(-7,7) if (i+.5)**2+(j+.5)**2 <= r*r}
        layers.append(cells)
    # Reserve only outward-pointing side-stud anchors; no studs inside neighboring cells.
    specs=[('tv',6,-2,'front'),('book_red',3,3,'front'),('book_blue',8,3,'front'),
           ('pan',6,3,'right'),('banana',9,2,'front'),('book_green',4,-2,'back'),
           ('parcel',7,2,'back'),('plant',7,-5,'right'),('umbrella',9,-3,'left'),('clock',9,-4,'front'),
           ('radio',3,-4,'front'),('book_orange',3,-3,'left'),('cup',9,2,'back'),
           ('box2',3,-3,'right')]
    anchors={}; reserved={}
    for label,l,u,side in specs:
        cells=layers[l]
        if side in ('front','back'):
            row=sorted(j for i,j in cells if i==u); ij=(u,row[-1] if side=='front' else row[0])
        else:
            row=sorted(i for i,j in cells if j==u); ij=(row[-1] if side=='right' else row[0],u)
        reserved[(l,*ij)]=(label,side)
    tops={}
    for l,cells in enumerate(layers):
        remain=set(cells)
        for i,j in sorted(cells):
            if (i,j) not in remain: continue
            key=(l,i,j)
            x,z=(i+.5)*20,(j+.5)*20
            y=-24*(l+1)
            # Broad colored patches give the nucleus a recognizable round form.
            val=math.sin(i*.55)+math.cos(j*.6)+math.sin(l*.8)
            col='medium azure' if val < -.4 else ('light aqua' if val<.8 else 'lime')
            if key in reserved:
                label,side=reserved[key]
                angle={'back':0,'right':90,'front':180,'left':-90}[side]
                b=put(sphere,'87087',(x,y,z),col,spin(UP,angle)); anchors[label]=b.open[0]
                remain.remove((i,j)); tops[(l,i,j)]=b.stud[0]; continue
            ni,nj=(i+1,j) if l%2==0 else (i,j+1)
            if (ni,nj) in remain and (l,ni,nj) not in reserved:
                rot=ID if l%2==0 else spin(UP,90)
                b=put(sphere,'3004',((x+(ni+.5)*20)/2,y,(z+(nj+.5)*20)/2),col,rot)
                remain.remove((ni,nj))
                tops[(l,ni,nj)]=b.stud.near(((ni+.5)*20,y,(nj+.5)*20))
            else: b=put(sphere,'3005',(x,y,z),col)
            tops[key]=b.stud.near((x,y,z)); remain.remove((i,j))
    factories={'tv':television,'book_red':lambda:book('red'),'book_blue':lambda:book('blue'),
               'pan':pan,'banana':banana,'book_green':lambda:book('dark green'),
               'parcel':parcel,'plant':plant,'umbrella':umbrella,'clock':clock,'radio':radio,
               'book_orange':lambda:book('orange'),'cup':cup,'box2':parcel}
    for label,l,u,side in specs:
        unit,connector=factories[label]()
        # Surface normals point upward in the submodel's frame.
        rot={'front':spin((1,0,0),-90),'back':spin((1,0,0),90),
             'right':spin((0,0,1),90),'left':spin((0,0,1),-90)}[side]
        spacer=sphere.attach('3005',to=anchors[label],by=('hole',0),orient=rot,color='dark bluish gray')
        if label=='clock': spacer=sphere.attach('3024',to=spacer.stud[0],by=('hole',0),orient=rot,color='reddish brown')
        sphere.attach(unit,to=spacer.stud[0],by=connector,orient=rot)
    stem=sphere.attach('3005',to=tops[(11,-1,0)],by=('hole',0),color='reddish brown')
    unit,c=chair(); sphere.attach(unit,to=stem.stud[0],by=c,orient=spin(UP,-20))
    stem=sphere.attach('3024',to=tops[(10,4,0)],by=('hole',0),color='dark pink')
    unit,c=book('dark pink'); sphere.attach(unit,to=stem.stud[0],by=c,orient=spin(UP,90))
    scene.add(sphere,pose=move(-40,0,0))
    # Traffic cone waiting directly in the path of the ball.
    b=put(scene,'3031',(240,-8,80),'black')
    p=scene.attach('4032',to=b.stud[5],by=('hole',0),color='orange')
    con=scene.attach('98100',to=p.stud[0],by=('hole',0),color='orange')
    ring=scene.attach('4032',to=con.open[0],by=('tube',0),color='white')
    cap=scene.attach('4589',to=ring.stud[0],by=('tube',0),color='orange')
    scene.attach('6141',to=cap.open[0],by=('tube',0),color='orange')
    # Loose white teapot and its lid on the same studded floor.
    teapot=put(scene,'23986',(230,-24,170),'white')
    scene.attach('6141',to=teapot.open[0],by=('tube',0),color='white')
    # Tiny green rolling prince, planted behind and reaching toward the ball.
    prince=Assembly('tiny_green_pusher')
    shoe=put(prince,'3020',col='dark green')
    for x in [-10,10]:
        put(prince,'3005',(x,-24,10),'green')
    body=put(prince,'3020',(0,-32,0),'green')
    torso=[]
    for x in [-10,10]: torso.append(put(prince,'11211' if x==10 else '3004',(x,-56,0),'green',spin(UP,90)))
    neck=put(prince,'2460',(0,-64,0),'green')
    hrot=spin((0,0,1),-90) @ spin((1,0,0),90)
    mid=prince.attach('17485',to=neck.pin[0],by=('socket',0),orient=hrot,color='lime')
    end=prince.attach('3941',to=mid.open[0],by=('hole',0),orient=hrot,color='lime')
    end=prince.attach('4032',to=end.stud[0],by=('hole',0),orient=hrot,color='green')
    other=prince.attach('3941',to=mid.hole[0],by=('stud',0),orient=hrot,color='lime')
    brow=prince.attach('99207',to=other.hole[0],by=('stud',0),orient=hrot,color='green')
    frot=Pose((0,-1,0,0,0,1,-1,0,0))
    face=prince.attach('3022',to=brow.open[1],by=('hole',0),orient=frot,color='tan')
    for i in [0,2]: prince.attach('98138',to=face.stud[i],by=('tube',0),color='black')
    prince.attach('3069b',to=face.stud[1],by=('hole',0),color='red')
    # Both hands meet the lower left surface of the rolling ball.
    for target in torso[1].open:
        arm=prince.attach('3024',to=target,by=('hole',0),orient=spin((0,0,1),90),color='green')
        arm=prince.attach('3005',to=arm.stud[0],by=('hole',0),orient=spin((0,0,1),90),color='green')
        prince.attach('98138',to=arm.stud[0],by=('tube',0),orient=spin((0,0,1),90),color='tan')
    scene.add(prince,pose=move(-220,-8,20))
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=210,el=25)
    view(model,output/'back.png',az=30,el=25)
