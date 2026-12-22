"""The Drowned Captain — brick-built display statue."""
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, placement, check, view, parts
import numpy as np
from pathlib import Path

X=(1,0,0); Z=(0,0,1)

def build():
    m=Assembly('The Drowned Captain')
    studs={}
    def remember(p):
        for c in (*p.stud,*p.open):
            key=tuple(round(v,6) for v in c.at)
            studs.setdefault(key,[]).append(c)
        return p
    def P(s,x,y,z,c='dark brown',r=ID):
        pose=move(x,y,z)@r
        for h in connectors(s):
            if h.kind!='hole': continue
            key=tuple(round(v,6) for v in pose(h.at))
            for t in studs.get(key,[]):
                if not compatible(t,h): continue
                try:
                    q=placement(t,h,orient=r)
                    if np.max(np.abs(q.matrix-pose.matrix))<1e-7:
                        return remember(m.attach(s,to=t,by=h,orient=r,color=c))
                except ValueError: pass
        return remember(m.add(s,pose=pose,color=c))
    def A(s,to,by,c='sand green',r=None,**kw):
        return remember(m.attach(s,to=to,by=by,color=c,orient=r,**kw))
    R=spin(UP,90)
    F=spin(X,90) # studded surface faces the viewer (-Z)
    # Compact two-layer museum plinth; the staggered upper layer locks the seam.
    for x in [-60,60]: P('3036',x,0,0,'black',R)
    P('3036',0,-8,0,'dark bluish gray')
    for x in [-100,100]: P('3795',x,-8,0,'dark bluish gray',R)
    for z in [-70,70]: P('60479',0,-8,z,'black')
    for x in [-110,-90,90,110]: P('6636',x,-16,0,'black',R)
    for z in [-70,70]:
        for x in [-80,0,80]: P('2431',x,-16,z,'black')
    # Flush stone surface within the black plinth border, leaving the boot sockets open.
    for x in [-60,-20,20,60]:
        for z in [-40,0,40]:
            if x<0 and z<40: continue
            P('3068b',x,-16,z,'dark bluish gray')
    for x in [-70,-10]: P('2431',x,-16,-20,'dark bluish gray',R)
    # Human boot: extended toe, sole, tall shaft and a cuff.
    P('3020',-40,-16,-20,'black',R)
    P('3003',-40,-40,0,'black')
    P('15068',-40,-16,-40,'black')
    P('3003',-40,-64,0,'black')
    P('3003',-40,-88,0,'dark brown')
    P('3022',-40,-96,0,'reddish brown')
    # Pelvis bridges from the boot into the coat. The second leg is a tapered shell.
    P('3020',0,-104,0,'black')
    pelvis=P('30414',0,-128,-10,'black')
    P('3010',0,-128,10,'black')
    P('3020',0,-136,0,'dark brown')
    P('3020',0,-144,0,'dark brown')
    # The shell leg is a tapered horn hung from the front of the pelvis.
    knee=A('4733',pelvis.open[3],('hole',0),'dark tan',spin(X,90))
    A('98138',knee.open[0],('tube',0),'dark tan',F)
    A('11089',knee.open[2],('post',0),'dark tan',spin(Z,180))
    # Split, flared tails, three bricks tall, plus a continuous rear coat skirt.
    for x in [-90,90]: P('3684c',x,-144,0,'dark brown',spin(UP,90 if x<0 else -90))
    for x in [-60,-20,20,60]: P('3684c',x,-144,30,'dark brown',spin(UP,180))
    # Lower torso, with front studs reserved for encrustation and coat buttons.
    P('3030',0,-152,0,'dark brown')
    front=[]
    back=[]
    shoulders=[]
    for y in [-176,-200,-224,-248]:
        front.append(P('30414',-40,y,-30,'dark brown'))
        front.append(P('30414',40,y,-30,'dark brown'))
        if y==-248:
            P('3001',0,y,0,'dark brown')
            for side in [-1,1]:
                for z in [-10,10]: P('3005',side*50,y,z,'dark brown')
                P('3005',side*70,y,10,'dark brown')
                shoulders.append((side,P('87087',side*70,y,-10,'dark brown',spin(UP,90*side))))
        else: P('3007',0,y,0,'dark brown')
        for x in [-40,40]: back.append(P('30414',x,y,30,'dark brown',spin(UP,180)))
    P('3035',0,-256,0,'dark brown')
    for x in [-40,40]: P('3068b',x,-264,0,'dark brown')
    for x in [-70,70]: P('3069b',x,-264,0,'dark brown',R)
    for z in [-30,30]: P('4162',0,-264,z,'dark brown')
    # Coat opening, rolled lapels and spaced, weathered brass buttons.
    for row in range(3):
        for side in [0,1]:
            p=front[2*row+side]
            A('3070b',p.open[3 if side==0 else 0],('hole',0),'black',F)
            A('98138',p.open[2 if side==0 else 1],('tube',0),'pearl gold',F)
    for row in [0,2]:
        for side in [0,1]:
            A('11477',front[2*row+side].open[1 if side==0 else 2],('hole',1),'dark brown',F)
    for side in [0,1]:
        A('11477',front[6+side].open[0 if side==0 else 3],('hole',1),'reddish brown',F)
    # Uneven clusters of hollow barnacles on mossy patches of the coat.
    for row,side,j,cc in [(0,0,0,'tan'),(0,1,3,'dark tan'),(1,0,0,'tan'),(2,1,3,'tan')]:
        p=front[2*row+side]
        b=A('24866',p.open[j],('tube',0),'olive green',F)
        A('85861',b.open[0],('tube',0),cc,F)
    # Shaped rear coat panels and salt-crusted lower seams.
    B=spin(X,-90)
    for side in [0,1]:
        b=A('6141',back[6+side].open[2],('tube',0),'dark brown',B)
        A('93606',b.stud[0],('hole',4),'dark brown',B)
    for i in [0,1]:
        for j in [1,2]:
            A('3070b',back[i].open[j],('hole',0),'olive green' if (i+j)%3==0 else 'dark brown',B)
    for i,j in [(0,3),(1,0),(3,3)]:
        b=A('6141',back[i].open[j],('tube',0),'olive green',B)
        A('85861',b.stud[0],('tube',0),'dark tan',B)
    # Shoulders and hanging sleeves, one at each side of the coat.
    for side,s in shoulders:
        arm_r=spin(Z,side*90)
        spacer=A('6141',s.open[0],('tube',0),'black',arm_r)
        if side>0: spacer=A('6141',spacer.stud[0],('tube',0),'dark brown',arm_r)
        shoulder=A('4733',spacer.stud[0],('hole',0),'dark brown',arm_r)
        if side<0:
            crust=A('24866',shoulder.open[2],('tube',0),'olive green',F)
            A('85861',crust.open[0],('tube',0),'tan',F)
        down=shoulder.open[1 if side<0 else 4]
        inv=spin(X,180)
        sleeve=A('3003',down,('hole',2 if side<0 else 0),'dark brown',inv)
        cuff=A('3022',sleeve.stud[0],('hole',0),'reddish brown',inv)
        if side>0:
            hand=A('30165',cuff.stud[0],('hole',0),'sand green',inv)
            for k in [0,1]: A('87747',hand.open[k],('post',0),'sand green',inv)
        else:
            palm=A('3795',cuff.stud[0],('hole',10),'dark tan',inv)
            for k in [0,2,4,6]: A('24201',palm.hole[k],('open',0),'dark tan',inv)
            # The hooked jaws face one another across a generous opening.
            for k,angle in [(1,-90),(11,90)]:
                h=A('32828',palm.stud[k],('tube',0),'dark tan',inv@spin(UP,90))
                A('92220',h.bar[0],('clip',0),'dark tan',spin(Z,angle)@spin(UP,angle))
            for k in [0,8]: A('15068',palm.stud[k],('hole',2),'dark tan',inv)
            A('30602',palm.stud[4],('hole',0),'dark tan',inv)
    # Neck, cheeks and broad, watchful eyes.
    P('3003',0,-280,0,'sand green')
    P('3035',0,-288,0,'sand green')
    P('2431',0,-296,30,'sand green')
    for x in [-70,-50,50,70]: P('63864',x,-296,10,'sand green',R)
    face=P('30414',0,-312,-30,'sand green')
    P('3001',0,-312,0,'sand green')
    P('3001',0,-336,0,'sand green')
    eyes=P('30414',0,-336,-30,'sand green')
    for side in [-1,1]:
        p=P('87087',side*50,-336,-30,'sand green')
        A('98138',p.open[0],('tube',0),'sand green',F)
    P('3032',0,-344,0,'sand green')
    # Four thin hanging facial tentacles and two heavier sweeping tendrils.
    for j in range(4):
        A('43892',face.open[j],('post',0),'sand green',spin(UP,180))
    for j in [0,3]:
        b=A('6141',eyes.open[j],('tube',0),'sand green',F)
        A('98138pa2',b.stud[0],('tube',0),'yellow',F)
    # Two thicker tendrils turn inwards and curl over the chest.
    for side in [-1,1]:
        cheek=P('87087',side*70,-312,-30,'sand green')
        spacer=A('6141',cheek.open[0],('tube',0),'sand green',F)
        spacer=A('6141',spacer.stud[0],('tube',0),'sand green',F)
        
        turn=spin(Z,side*15)
        root=A('4733',spacer.stud[0],('hole',0),'sand green',turn@F)
        A('98138',root.open[0],('tube',0),'sand green',turn@F)
        A('37297',root.open[2],('hole',0),'sand green',turn)
    # Broad weather-beaten bicorne: a curved bow and stern brim, an uneven crown.
    P('3035',0,-352,0,'black')
    for x in [-100,100]: P('3020',x,-352,0,'black',R)
    P('3030',0,-360,0,'dark brown')
    for x in [-110,110]: P('3710',x,-360,0,'dark brown',R)
    for x in [-110,110]:
        P('11477',x,-360,-20,'dark brown')
        P('11477',x,-360,20,'dark brown',spin(UP,180))
    for x in [-60,-20,20,60]:
        if abs(x)==60: P('3039',x,-384,-30,'dark brown')
        P('3039',x,-384,30,'dark brown',spin(UP,180))
    badge=P('30414',0,-384,-30,'dark brown')
    A('3068bp9b',badge.open[1],('hole',0),'tan',F)
    P('3001',0,-384,0,'black')
    P('3020',0,-392,0,'dark brown')
    for x in [-30,-10,10,30]: P('11477',x,-392,0,'dark brown')
    for x in [-60,60]:
        P('15068',x,-384,-20,'dark brown')
        P('15068',x,-384,20,'dark brown',spin(UP,180))
    for x in [-90,90]:
        P('11477',x,-360,-20,'reddish brown' if x<0 else 'dark brown')
        P('11477',x,-360,20,'dark brown',spin(UP,180))
    return m

if __name__ == "__main__":
    model = build()
    assert len(parts(model)) <= 400
    check(model)
    folder = Path(__file__).resolve().parent
    model.write(folder / "model.mpd")
    view(model, folder / "preview.png", az=25, el=15, width=1200, height=1200)
    view(model, folder / "back.png", az=210, el=20, width=1200, height=1200)
