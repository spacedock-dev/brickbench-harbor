"""Walk the Plank — a brick-built pirate vignette."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, catalog
import numpy as np
from pathlib import Path


def put(a, stem, color, x=0, y=0, z=0, rot=ID):
    """Seat planned grid placements by an exact connector whenever possible."""
    pose=move(x,y,z) @ rot
    for h in connectors(stem):
        if h.type not in ('hole','tube','post'): continue
        hp=np.array(pose.matrix) @ np.array((*h.at,1))
        ha=np.array(pose.matrix)[:3,:3] @ np.array(h.axis)
        for child in reversed(a.children):
            if isinstance(child.what, Assembly): continue
            for kind in ('stud','open'):
                for s in child.connectors(kind):
                    if np.linalg.norm(hp[:3]-s.at)<1e-6 and np.linalg.norm(ha-s.axis)<1e-6:
                        try: return a.attach(stem,to=s,by=(h.type,int(h.address.split('[')[1][:-1])),orient=rot,color=color)
                        except ValueError: pass
    return a.add(stem,pose=pose,color=color)


def pirate():
    p=Assembly('Captain at the edge')
    # Two boots, separated by daylight, firmly gripping the narrow plank.
    for x in (-30,30):
        put(p,'3004','black',x,0,0,spin(UP,90))
        put(p,'3004','dark red',x,-24,0,spin(UP,90))
    put(p,'3001','red',0,-48,0)
    put(p,'3001','red',0,-72,0)
    # White shirt showing between the open red jacket, and a gold belt buckle.
    sh=put(p,'44728','white',0,-80,10,spin(UP,180))
    p.attach('3069b',to=sh.open[2],by=('hole',0),color='white')
    # Shoulders and arms held out for balance.
    put(p,'3004','red',0,-96,-10)
    for x,turn in ((-30,-90),(30,90)):
        shoulder=put(p,'47905','red',x,-96,10,spin(UP,90))
        target=shoulder.open[0] if x>0 else shoulder.open[1]
        arm=p.attach('3004',to=target,by=('hole',0),orient=spin((0,0,1),turn),color='red')
        palm=p.attach('3005',to=arm.stud[0],by=('hole',0),orient=spin((0,0,1),turn),color='yellow')
    # Classic yellow face with a black eye-patch strap.
    put(p,'3001','yellow',0,-120,0)
    for x in (-30,30): put(p,'3005','yellow',x,-144,10)
    for x in (-10,10):
        eye=put(p,'47905','black',x,-144,10)
        if x<0:
            p.attach('98138p07',to=eye.open[1],by=('tube',0),color='white')
            p.attach('3004',to=eye.open[0],by=('hole',0),orient=spin((1,0,0),90),color='bright light yellow')
        else: p.attach('85984',to=eye.open[1],by=('hole',0),color='black')
    # Wide bicorne hat with a raised central crown and sloped corners.
    put(p,'2456','black',0,-168,0)
    for x in (-20,20):
        put(p,'3002','black',x,-192,10,spin(UP,90))
        if x<0: put(p,'85984','black',x,-192,10)
    for x,angle in ((-50,-90),(50,90)):
        put(p,'3040b','black',x,-192,10,spin(UP,angle))
    badge=put(p,'44728','white',0,-200,30,spin(UP,180))
    for i in (0,1): p.attach('98138p0c',to=badge.open[i],by=('tube',0),color='white')
    p.attach('3069b',to=badge.open[2],by=('hole',0),color='white')
    return p


def shark():
    s=Assembly('Shark rising with open jaws')
    for level in range(4): put(s,'3001','light bluish gray',0,-24*level,-20)
    for level in range(3): put(s,'3003','dark red',0,-24*level,20)
    # Mouth frame and a projecting lower lip.
    for x in (-30,30):
        for level in range(4): put(s,'3004','light bluish gray',x,-24*level,20,spin(UP,90))
    put(s,'3010','light bluish gray',0,0,50)
    for x,a in ((-30,90),(30,-90)): put(s,'3040b','white',x,-24,50,spin(UP,a))
    # Tapered inverted slopes make a descending upper tooth row.
    for x,a in ((-30,90),(30,-90)): put(s,'3660b','white',x,-96,40,spin(UP,a))
    for x in (-30,30):
        eye=put(s,'47905','black',x,-96,10,spin(UP,90))
        s.attach('98138p07',to=eye.open[0] if x>0 else eye.open[1],by=('tube',0),color='white')
    dorsal=put(s,'99206','light bluish gray',0,-88,-30)
    s.attach('3676',to=dorsal.open[0],by=('hole',0),orient=spin((0,0,1),180) @ spin((1,0,0),90),color='dark bluish gray')
    put(s,'87079','light bluish gray',0,-104,0)
    put(s,'87079','light bluish gray',0,-104,40)
    # Broad, angular pectoral fins at the waterline.
    put(s,'3676','dark bluish gray',-70,0,-10)
    put(s,'3676','dark bluish gray',70,0,-30,spin(UP,180))
    return s


def build():
    scene=Assembly('Walk the Plank')
    base=scene.add('91405',color='bright green')
    # Tiled masonry of blue shades covers the whole foundation. Hull waterline
    # occupies the left-hand six by ten rectangle.
    covered=set()
    def rect(stem,c,i,j,w,d,rot=ID):
        x=-150+20*i+(w-1)*10; z=-150+20*j+(d-1)*10
        put(scene,stem,c,x,-24,z,rot)
        covered.update((ii,jj) for ii in range(i,i+w) for jj in range(j,j+d))
    # Ship waterline: six studs across, ten long.
    for i in (0,4):
        for j in (2,4,6,8):
            if i==0: rect('3001','dark tan',i,j,4,2)
            else: rect('3003','medium nougat',i,j,2,2)
    rect('3002','reddish brown',0,10,3,2)
    rect('3002','reddish brown',3,10,3,2)
    # Pack water bricks into the remaining footprint, keeping a blue border.
    stock=catalog.stock()
    options=[('3001',4,2),('3003',2,2),('3004',1,2)]
    shades=['dark blue','dark azure','blue','medium azure']
    remaining={(p,c):stock[p].get(c,0) for p,w,d in options for c in shades}
    for j in range(16):
        for i in range(16):
            if (i,j) in covered: continue
            chosen=False
            for stem,w,d in options:
                if i+w>16 or j+d>16 or any((ii,jj) in covered for ii in range(i,i+w) for jj in range(j,j+d)): continue
                colors=[c for c in shades if remaining[stem,c]>0]
                if not colors: continue
                c=colors[(i//2+j//2)%len(colors)]
                rect(stem,c,i,j,w,d,spin(UP,90) if stem=='3004' else ID); remaining[stem,c]-=1; chosen=True;break
            if not chosen:
                raise RuntimeError(f'Unable to fill ocean at {i,j}')
    # Tapered hull and the wooden waterline strakes.
    for x in (-140,-100,-60):
        for z in (-70,70): put(scene,'3660b','reddish brown' if x!=-100 else 'tan',x,-48,z,ID if z<0 else spin(UP,180))
    for k,(x,z) in enumerate(( (x,z) for x in (-140,-100,-60) for z in (-40,0,40))):
        if k<4 or k==6: put(scene,'3003','orange' if k<4 else 'medium nougat',x,-48,z)
        put(scene,'3003','dark tan' if k in (0,2,6,8) else 'medium nougat' if k in (1,3,5) else 'dark red' if k==7 else 'dark purple',x,-72,z)
    for z in (0,40): put(scene,'3001','tan',-80,-48,z)
    for x in (-140,-100,-60):
        for z in (-70,70): put(scene,'30136','dark orange',x,-72,z)
    # Deck plates stitch the hull together.
    for z in (-60,60): put(scene,'3795','reddish brown',-100,-80,z)
    for z in (-20,20): put(scene,'3020','tan',-100,-80,z)
    for x in (-150,-50): put(scene,'3710','tan',x,-80,0,spin(UP,90))
    for z in (-40,40): put(scene,'15207','reddish brown',-150,-104,z,spin(UP,90))
    # Stern gallery: arched windows and dark lattice panes.
    for z in (-20,20):
        frame=put(scene,'30044','reddish brown',-130,-144,z,spin(UP,90))
        scene.attach('30046',to=frame.hinge[0],by=('hinge',0),orient=spin(UP,90),color='black')
    put(scene,'3009','dark orange',-130,-168,0,spin(UP,90))
    put(scene,'2456','black',-120,-192,0,spin(UP,90))
    # Two studs wide, with staggered joints and a visibly free outer end.
    for z in (-30,-10):
        for x in (-30,30): put(scene,'3622','tan',x,-104,z)
        for x in (-20,60): put(scene,'3010','reddish brown',x,-128,z)
        for x in (40,80): put(scene,'3023b','tan',x,-136,z)
    fig=pirate(); scene.add(fig,pose=move(60,-160,-20))
    fish=shark(); scene.add(fish,pose=move(80,-48,80))
    # Breaking waves surround the fins without hiding the mouth.
    for x,z,a in ((30,130,0),(130,130,0),(-10,-110,90),(70,-130,180)):
        put(scene,'50950','medium azure',x,-48,z,spin(UP,a))
    for x,z,a in ((-10,130,0),(150,-50,180),(-130,-130,90),(30,-90,0)):
        put(scene,'3045','medium azure',x,-48,z,spin(UP,a))
    for x,z in ((-60,130),(100,-110)): put(scene,'3039','trans clear',x,-48,z)
    display=Assembly('Walk the Plank display')
    display.add(scene,pose=spin(UP,180))
    return display


if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=-25,el=25)
