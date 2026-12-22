"""A quiet bench in Hallownest. Built with genuine LDraw elements."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure

X=(1,0,0)
Z=(0,0,1)

def build():
    m=Assembly('The quiet bench')
    # Two bonded layers form a 20 x 12 stud stone display plinth.
    for x in [-160,-80,0,80,160]:
        m.add('3029',pose=move(x,8,0)@spin(UP,90),color='black')
    tops=[]
    for z in [-60,60]:
        tops.append(m.add('3036',pose=move(0,0,z),color='dark bluish gray'))
    for x in [-140,140]:
        for z in [-80,0,80]:
            tops.append(m.add('3032',pose=move(x,0,z),color='dark bluish gray'))
    def floor(x,z):
        return min((c for p in tops for c in p.stud),key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
    occupied=set()
    def reserve(x,z): occupied.add((x,z))
    def ground(stem,x,z,color='black',by=('hole',0),orient=ID):
        p=m.attach(stem,to=floor(x,z),by=by,orient=orient,color=color)
        # Reserve the footprint on the pavement.
        lo,hi=measure(p)
        for xx in range(-190,200,20):
            for zz in range(-110,120,20):
                if lo[0]-.1 <=xx<=hi[0]+.1 and lo[2]-.1<=zz<=hi[2]+.1: reserve(xx,zz)
        return p
    # Four slender cast-iron feet, joined by a long seat.
    legs=[]
    for x in [-90,90]:
        for z in [-10,10]:
            foot=ground('6141',x,z,by=('tube',0))
            leg=m.attach('3062b',to=foot.stud[0],by=('tube',0),orient=ID,color='black')
            legs.append(leg)
    seat=m.attach('2445',to=legs[0].open[0],by=('hole',2),orient=ID,color='black')
    # Native arch has a rounded, stepped upper edge.
    back=m.attach('6108',to=seat.stud.near((-110,-40,10)),by=('hole',0),orient=ID,color='black')
    # Smooth central crest, rounded shoulders of the backrest.
    for i in [0,4]:
        m.attach('93273',to=back.stud[i],by=('hole',2),orient=spin(UP,-90),color='black')
    for i in [8,9,10,11]:
        m.attach('98138',to=back.stud[i],by=('tube',0),orient=ID,color='black')
    # A rounded armrest and smooth tiles finish the seat.
    for x in [-110]:
        end=m.attach('3062b',to=seat.stud.near((x,-40,-10)),by=('tube',0),orient=ID,color='black')
        m.attach('98138',to=end.open[0],by=('tube',0),orient=ID,color='black')
    for x in [-90,-70,-50,-30,-10,50,70]:
        m.attach('3070b',to=seat.stud.near((x,-40,-10)),by=('hole',0),orient=ID,color='black')
    # The small knight: seated cloak, short dangling boots, oversized mask.
    # Body mounts directly to the seat. Its front is negative Z.
    hips=[]
    for x in [10,30]:
        hip=m.attach('87087',to=seat.stud.near((x,-40,-10)),by=('hole',0),orient=ID,color='black')
        hips.append(hip)
        bootplate=m.attach('3023',to=hip.open[0],by=('hole',1),orient=spin(X,90)@spin(UP,90),color='black')
        for j in [0,1]:
            m.attach('98138',to=bootplate.stud[j],by=('tube',0),color='black')
    neck=m.attach('11211',to=hips[0].stud[0],by=('hole',0),orient=ID,color='black')
    front=m.attach('3020',to=neck.open[0],by=('hole',2),orient=spin(X,90),color='black')
    for i,stem in [(0,'29120'),(6,'29119')]:
        m.attach(stem,to=front.stud[i],by=('hole',1),orient=spin(X,90)@spin(UP,180),color='black')
    for i in [2,4]:
        m.attach('11477',to=front.stud[i],by=('hole',1),orient=spin(X,90)@spin(UP,180),color='black')
    for i in [1,7]:
        m.attach('25269',to=front.stud[i],by=('hole',0),orient=spin(X,90),color='black')
    # Head core and a four-stud-wide face.
    head=m.attach('22885',to=neck.stud[0],by=('hole',0),orient=ID,color='white')
    face=m.attach('3020',to=head.open[0],by=('hole',2),orient=spin(X,90),color='white')
    # Top row: white jumpers give a white border around round black eye holes.
    for idx in [1,5]:
        jumper=m.attach('15573',to=face.stud[idx],by=('hole',0),orient=spin(X,90),color='white')
        m.attach('98138',to=jumper.open[0],by=('tube',0),color='black')
    # A narrow, flush chin steps down between the two round cheeks.
    jaws=[]
    for idx in [2,4]:
        jaw=m.attach('3023',to=face.stud[idx],by=('hole',1),orient=spin(X,90)@spin(UP,90),color='white')
        jaws.append(jaw)
    m.attach('15068',to=jaws[0].stud[0],by=('hole',2),orient=spin(X,90),color='white')
    for idx,angle in [(0,0),(6,90)]:
        m.attach('25269',to=face.stud[idx],by=('hole',0),orient=spin(X,90)@spin(UP,angle),color='white')
    crown=m.attach('3710',to=head.stud[0],by=('hole',1),orient=ID,color='white')
    for idx in [0,3]:
        root=m.attach('85861',to=crown.stud[idx],by=('tube',0),orient=ID,color='white')
        m.attach('11089',to=root.clip[0],by=('bar',0),orient=spin(UP,90 if idx==0 else -90),color='white')
    # Oversized silver nail leans at the near end of the seat.
    holder=m.attach('61252',to=seat.stud.near((90,-40,-10)),by=('hole',0),orient=ID,color='black')
    pivot=m.attach('32828',to=holder.clip[0],by=('bar',0),orient=spin(X,20)@spin(UP,180),color='black')
    grip=m.attach('60897',to=pivot.open[0],by=('hole',0),orient=spin(X,20),color='black')
    nail_hilt=m.attach('64567a',to=grip.clip[0],by=('bar',0),orient=spin(X,20),slide=-5,color='light bluish gray')
    m.attach('98137',to=nail_hilt.clip[0],by=('bar',0),orient=spin(X,20)@spin(UP,90),slide=12,color='light bluish gray')
    m.attach('85861',to=nail_hilt.open[1],by=('tube',0),orient=spin(X,200),color='light bluish gray')
    # Fluted streetlamp rising behind the left side of the bench.
    pedestal=ground('4032a',-170,50,by=('hole',0))
    post=m.attach('2039',to=pedestal.stud[0],by=('hole',0),orient=ID,color='black')
    scrollbase=m.attach('3023',to=post.open[0],by=('hole',1),orient=ID,color='black')
    scrollroot=m.attach('85861',to=scrollbase.stud[0],by=('tube',0),orient=ID,color='black')
    m.attach('1997',to=scrollroot.clip[0],by=('bar',0),orient=spin(UP,90),color='black')
    collar=m.attach('3062b',to=scrollbase.stud[1],by=('tube',0),orient=ID,color='black')
    arm=m.attach('6060',to=collar.open[0],by=('hole',2),orient=spin(UP,-90),color='black')
    pan=m.attach('4032a',to=arm.stud[0],by=('hole',0),orient=ID,color='black')
    light=m.attach('3941',to=pan.stud[0],by=('hole',0),orient=ID,color='trans yellow')
    adapter=m.attach('18674',to=light.stud[0],by=('hole',0),orient=ID,color='black')
    capneck=m.attach('6141',to=adapter.open[0],by=('tube',0),orient=ID,color='black')
    roof=m.attach('43898',to=capneck.stud[0],by=('tube',0),orient=ID,color='black')
    finial=m.attach('4589',to=roof.open[0],by=('tube',0),orient=ID,color='black')
    m.attach('98138',to=finial.open[0],by=('tube',0),orient=ID,color='pearl gold')
    # Pale fungi clustered beside the right bench leg.
    for x,z,h,cap in [(150,30,24,'4740'),(170,-30,8,'4740'),(70,-70,16,'43898')]:
        stem=ground('6141',x,z,color='tan',by=('tube',0))
        for _ in range(h//8-1):
            stem=m.attach('6141',to=stem.stud[0],by=('tube',0),orient=ID,color='tan')
        mushroom=m.attach(cap,to=stem.stud[0],by=('tube',0),orient=ID,color='white')
        m.attach('98138',to=mushroom.open[0],by=('tube',0),orient=ID,color='white')
    for x,z,angle in [(130,10,0),(150,-70,0),(-110,70,180)]:
        ground('32607',x,z,color='olive green',by=('tube',0),orient=spin(UP,angle))
    for x,z in [(-130,-30),(-150,-10)]:
        ground('49307',x,z,color='dark bluish gray',by=('hole',0))
    # Subdued masonry, with black border and a few weathered blue-gray stones.
    for x in range(-190,200,20):
        for z in range(-110,120,20):
            if (x,z) in occupied: continue
            shade='black' if abs(x)==190 or abs(z)==110 else ('sand blue' if ((x//20)*7+(z//20)*13+(x//20)*(z//20)*3)%23==0 else 'dark bluish gray')
            m.attach('3070b',to=floor(x,z),by=('hole',0),orient=ID,color=shade)
    return m

if __name__=='__main__':
    scene=build()
    check(scene)
    output = Path(__file__).resolve().parent
    scene.write(output / 'model.mpd')
    view(scene, output / 'preview.png', az=25, el=20)
    view(scene, output / 'back.png', az=210, el=25)
