"""Pond Regatta — a brick-built park vignette, in native LDraw units."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, connectors
import random

X=(1,0,0)
Z=(0,0,1)
FRONT=spin(X,90)
SAIL=spin(Z,180) @ FRONT
PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(4,2):'3020',(6,2):'3795',(8,2):'3034',(10,2):'3832',(12,2):'2445',(4,4):'3031',(6,4):'3032',(8,4):'3035',(10,4):'3030'}
BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(2,2):'3003',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
TILES={(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(6,1):'6636',(8,1):'4162',(2,2):'3068b',(4,2):'87079'}

def rect(a, kind, x, z, w, d, y, c):
    """Rectangle with lower grid corner x,z; origins account for even stud counts."""
    return a.add(kind[(w,d)],pose=move((x+w/2)*20,y,(z+d/2)*20),color=c)

def p(a,s,x,y,z,c,rot=ID):
    return a.add(s,pose=move(x,y,z) @ rot,color=c)

def top(a,s,base,c,by=None,**kw):
    if by is None: by=('hole',0) if len(connectors(s,'hole')) else ('tube',0)
    return a.attach(s,to=base,by=by,color=c,**kw)

def mouse():
    a=Assembly('White mouse skipper')
    foot=p(a,'3023',0,-8,0,'white')
    left=p(a,'87087',-10,-32,0,'white',spin(UP,180))
    p(a,'87087',10,-32,0,'white')
    chest=p(a,'11211',0,-56,0,'white')
    head=p(a,'30414',0,-80,0,'white')
    for i in range(2):
        top(a,'98138p07',head.open[0 if i==0 else 3],'white')
    crown=p(a,'3710',0,-88,0,'white')
    for i in range(2):
        ear=top(a,'87087',crown.stud[0 if i==0 else 3],'white')
        disk=top(a,'4740',ear.open[0],'white')
        top(a,'98138',disk.open[0],'bright pink')
    # Paws reach to the sides and grip upright rigging bars.
    for i in range(2):
        spacer=top(a,'3024',chest.open[i],'white',orient=FRONT)
        spacer=top(a,'3024',spacer.stud[0],'white',orient=FRONT)
        arm=top(a,'6019',spacer.stud[0],'white',orient=spin(Z,90 if i==0 else -90) @ FRONT)
        top(a,'30374',arm.clip[0],'tan',by=('bar',0),orient=ID,slide=0)
    snout=top(a,'3794b',head.open[1],'white',orient=FRONT)
    top(a,'98138',snout.open[0],'bright pink')
    # Narrow tail emerges behind his body.
    top(a,'30374',left.clip[0],'white',by=('bar',0),orient=FRONT,slide=40)
    return a

def yacht(label, hull, skipper=False):
    a=Assembly(label)
    # The lowest plate is seated in the pond's foundation. Upper layers flare out.
    p(a,'3030',0,0,0,hull)
    p(a,'3035',0,-8,0,hull)
    p(a,'3035',0,-16,0,'white')
    p(a,'3035',0,-24,0,'tan')
    # Stepped pointed bow and a rounded stern, rather than a rectangular raft.
    for x,side in [(-100,-1),(100,1)]:
        r=spin(UP,90 if side==1 else -90)
        bow=p(a,'3022',x,-8,0,hull)
        top(a,'3039',bow.stud[0],hull,by=('hole',0 if side<0 else 1),orient=r)
    for z in [-30,30]:
        p(a,'2431',-40,-32,z,'white') if not (skipper and z==-30) else None
        p(a,'2431',40,-32,z,'white')
    # A narrow round mast with forward mounts for both triangular sails.
    for y in [-48,-72,-96,-120,-144,-168]:
        p(a,'3062b',-10,y,10,'reddish brown')
    bridge=p(a,'3023',0,-176,10,'reddish brown')
    jib=p(a,'87087',10,-200,10,'reddish brown')
    p(a,'3062b',-10,-200,10,'reddish brown')
    p(a,'3062b',-10,-224,10,'reddish brown')
    mast=p(a,'87087',-10,-248,10,'reddish brown')
    top(a,'54383',jib.open[0],'white' if skipper else ('yellow' if hull=='dark green' else 'white'),by=('hole',5),orient=SAIL)
    top(a,'3544',mast.open[0],'white',by=('hole',0),orient=SAIL)
    cap=top(a,'6141',mast.stud[0],'pearl gold')
    top(a,'6141',cap.stud[0],hull)
    # Deck cleats and rigging bars remain visibly separate from the white canvas.
    riser=p(a,'3024',30,-32,10,'dark bluish gray')
    cleat=top(a,'4085c',riser.stud[0],'dark bluish gray',orient=spin(UP,180))
    top(a,'30374',cleat.clip[0],'tan',by=('bar',0),orient=ID,slide=36)
    if skipper:
        a.add(mouse(),pose=move(-60,-24,-30))
    else:
        cabin=p(a,'3022',-40,-32,0,hull)
        top(a,'3039',cabin.stud[0],'white')
    return a

def boy(label,shirt,trousers,hair,cheering):
    a=Assembly(label)
    skin='light nougat'
    # Sneakers and separated trouser legs.
    for x in [-40,40]:
        p(a,'3022',x,-8,0,'white')
        shoe=p(a,'3003',x,-32,0,'black')
        for k in range(3):
            p(a,'3003',x,-56-24*k,0,trousers)
    p(a,'3795',0,-112,0,trousers)
    p(a,'3795',0,-120,0,shirt)
    for y in [-144,-168,-192,-216]:
        for z in [-20,20]:
            p(a,'2456',0,y,z,shirt)
    # Sleeve shoulders, attached to the torso by a continuous plate.
    p(a,'3034',0,-224,0,shirt)
    if cheering:
        # One high fist and one enthusiastic outstretched hand.
        for y in [-248,-272]:
            p(a,'3004',-70,y,0,shirt,spin(UP,90))
        fist=p(a,'3022',-80,-280,0,skin)
        p(a,'3003',-80,-304,0,skin)
        p(a,'15068',-80,-304,0,skin)
        p(a,'3004',70,-248,0,shirt,spin(UP,90))
        palm=p(a,'3022',80,-256,0,skin)
        p(a,'3003',80,-280,0,skin)
        p(a,'15068',80,-280,0,skin)
    else:
        # Forearms bend toward the radio, held between both hands.
        for x in [-70,70]:
            for y in [-216,-184]:
                p(a,'3004',x,y,0,shirt,spin(UP,90))
            p(a,'3710',x,-192,-40,skin,spin(UP,90))
            p(a,'3623',-50 if x<0 else 50,-200,-70,skin)
        controller=p(a,'3020',0,-208,-80,'black')
        box=top(a,'3020',controller.stud[0],'dark bluish gray')
        for i in [0,2,4,6]:
            top(a,'98138',box.stud[i],'black')
        for i in [3,5]:
            joy=top(a,'6141',box.stud[i],'black')
            top(a,'4599',joy.stud[0],'black',orient=spin(UP,180))
        top(a,'3957a',box.stud[7],'black')
        top(a,'98138',box.stud[1],'red')
    # Oversize heads create a storybook scale that puts all masts below the boys.
    p(a,'3022',0,-232,0,skin)
    for k,y in enumerate([-256,-280,-304]):
        p(a,'3001',0,y,20,skin)
        if k==1:
            for x in [-30,30]:
                eye=p(a,'87087',x,y,-30,skin)
                top(a,'98138p07',eye.open[0],'white')
            nose=p(a,'11211',0,y,-30,skin)
            nosepad=top(a,'3794b',nose.open[0],skin,orient=FRONT)
            top(a,'3070b',nosepad.open[0],skin)
        else:
            face=p(a,'30414',0,y,-30,skin)
            if k==2:
                top(a,'2431',face.open[0],skin,orient=FRONT)
            if k==0:
                for ix in [0,3]: top(a,'3070b',face.open[ix],skin,orient=FRONT)
                smile=top(a,'3023',face.open[1],'black',orient=FRONT)
                top(a,'3069b',smile.stud[0],'white')
    # Curved fringe, hair cap and rear hair line.
    cap=p(a,'3031',0,-312,0,hair)
    for x in [-20,20]:
        for z in [-20,20]:
            p(a,'15068',x,-312,z,hair,spin(UP,180) if z>0 else ID)
    return a

def bench():
    a=Assembly('Park bench — wood slats and iron legs')
    for x in [-110,110]:
        for y in [-24,-48,-72]:
            p(a,'3004',x,y,0,'black',spin(UP,90))
    p(a,'2445',0,-80,0,'reddish brown')
    for x in [-60,60]:
        for z in [-10]:
            p(a,'6636',x,-88,z,'reddish brown')
    p(a,'4162',0,-88,10,'reddish brown')
    # Back uprights lie behind the seat, slats face the pond.
    for x in [-110,110]:
        # Seat studs support the back uprights.
        for j in range(3):
            post=p(a,'87087',x,-104-24*j,10,'black')
            if j>0: top(a,'6636',post.open[0],'reddish brown',by=('hole',0 if x<0 else -1),orient=FRONT)
    return a

def tree(label,seed):
    a=Assembly(label)
    rng=random.Random(seed)
    trunk=None
    for k in range(10):
        trunk=p(a,'3941',0,-24*(k+1),0,'reddish brown')
    # A spreading, layered crown, rounded with curved slopes and leaf sprays.
    p(a,'3035',0,-248,0,'reddish brown')
    for x in [-40,40]:
        p(a,'3031',x,-256,0,'dark green')
    for x in [-60,-20,20,60]:
        for z in [-20,20]:
            p(a,'3003',x,-280,z,rng.choice(['dark green','green','olive green']))
    p(a,'3035',0,-288,0,'green')
    # Leaf plates radiate from studded edges; different heights keep sprays distinct.
    for x in [-70,70]:
        for z in [-30,30]:
            b=p(a,'3024',x,-296,z,'green')
            leaf=top(a,'2423',b.stud[0],'dark green',by=('tube',1),orient=spin(UP,-90 if x<0 else 90))
            flower=top(a,'6141',leaf.open[2],'olive green',by=('tube',0))
    # Four broad, staggered sprays make a leafy crown with a natural outline.
    p(a,'3031',0,-296,0,'green')
    for x in [-30,30]:
        for z in [-30,30]: p(a,'3062b',x,-320,z,'dark green')
    p(a,'3031',0,-328,0,'green')
    for tier,(x,z) in enumerate([(-30,-30),(30,-30),(30,30),(-30,30)]):
        for k in range(tier): p(a,'3024',x,-336-8*k,z,'green')
        anchor=p(a,'3024',x,-336-8*tier,z,'green')
        leaf=top(a,'2417',anchor.stud[0],['green','dark green','green','olive green'][tier],by=('tube',3),orient=ID)
        for i in [6]:
            bud=top(a,'24866',leaf.open[i],rng.choice(['green','dark green']))
    return a

def build():
    a=Assembly('Pond Regatta — The Little Skipper')
    rng=random.Random(29)
    # 48 x 40 stud foundation: plates bridge all brick seams.
    for z in range(0,40,2):
        for x in range(0,48,8):
            rect(a,BRICKS,x,z,8,2,0,'dark blue')
    spans=[(0,2)]+[(x,4) for x in range(2,46,4)]+[(46,2)]
    # Odd Z offsets bridge the two-stud brick rows into one rigid foundation.
    rows=[(0,1)]+[(z,4) for z in range(1,37,4)]+[(37,2),(39,1)]
    for z,d in rows:
        for x,w in spans:
            if w==2 and d==4:
                for zz in [z,z+2]: rect(a,PLATES,x,zz,2,2,-8,'medium azure')
            else: rect(a,PLATES,x,z,w,d,-8,'medium azure')
    # Three yachts, deliberately separated so each silhouette reads.
    boats=[(20,11,'crimson flagship','dark red',True),(8,21,'emerald radio yacht','dark green',False),(38,19,'blue racing yacht','blue',False)]
    water_occupied=set()
    for bx,bz,label,hull,skip in boats:
        # The lower 10x4 hull plate seats on the pond studs.
        for xx in range(bx-5,bx+5):
            for zz in range(bz-2,bz+2):water_occupied.add((xx,zz))
        a.add(yacht(label,hull,skipper=skip),pose=move(bx*20,-16,bz*20))
    for x in range(48):
        bankedge=28 if x<6 or x>=42 else 26
        for z in range(bankedge):
            if (x,z) in water_occupied:continue
            col='medium azure'
            # Long, directional highlights imply ripples without distracting noise.
            if (z%5==0 and (x+z)%13<5):col='light blue'
            elif (x*3+z*7)%31==0:col='dark azure'
            rect(a,TILES,x,z,1,1,-16,col)
    # Masonry embankment with broad stone coping and a grass strip behind.
    mounted=set()
    for bx,bz,unit in [(17,29,boy('Boy cheering','orange','dark blue','reddish brown',True)),(29,29,boy('Boy with radio controller','medium blue','dark tan','dark brown',False)),(24,36,bench()),(4,35,tree('Left park tree',4)),(43,35,tree('Right park tree',7))]:
        # Keep actual studs exposed under shoes, bench feet and tree trunks.
        if 'Boy' in unit.name:
            for dx in [-3,-2,1,2]:
                for dz in [-1,0]:mounted.add((bx+dx,bz+dz))
        elif 'bench' in unit.name:
            for dx in [-6,5]:
                for dz in [-1,0]:mounted.add((bx+dx,bz+dz))
        else:
            for dx in [-1,0]:
                for dz in [-1,0]:mounted.add((bx+dx,bz+dz))
        a.add(unit,pose=move(bx*20,-40,bz*20))
    mounted.update([(2,31),(46,31)])
    for x in range(0,48,2):
        edge=28 if x<6 or x>=42 else 26
        for z in range(edge,40,2):
            rect(a,BRICKS,x,z,2,2,-32,'light bluish gray' if z<32 else 'dark tan')
            cells={(xx,zz) for xx in range(x,x+2) for zz in range(z,z+2)}
            if not (cells & mounted):
                rect(a,TILES,x,z,2,2,-40,rng.choice(['green','green','dark green']) if z>=34 else rng.choice(['light bluish gray','light bluish gray','very light bluish gray']))
            else:
                for xx,zz in sorted(cells):
                    if (xx,zz) in mounted:
                        rect(a,PLATES,xx,zz,1,1,-40,'green' if zz>=34 else 'light bluish gray')
                    else: rect(a,TILES,xx,zz,1,1,-40,'green' if zz>=34 else 'light bluish gray')
    # Small flower beds at both ends of the promenade.
    for bx in [2,46]:
        for bz in [31]:
            holder=rect(a,PLATES,bx,bz,1,1,-48,'dark green')
            stem=top(a,'3062b',holder.stud[0],'green')
            blossom=top(a,'2423',stem.open[0],'green',by=('tube',1))
            top(a,'24866',blossom.open[2],rng.choice(['yellow','bright pink']),by=('tube',0))
    return a

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model,out / 'preview.png',az=25,el=25,width=1800,height=1200)
    view(model,out / 'back.png',az=210,el=25,width=1600,height=1100)
