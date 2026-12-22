"""The Gong Keeper — a brick-built red dragon display."""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts, measure
import numpy as np

RED='red'; PALE='tan'; GOLD='metallic gold'; WOOD='reddish brown'
RX=spin((1,0,0),90)

def top(a, stem, support, i=0, by=('hole',0), orient=ID, color=RED):
    return a.attach(stem,to=(support.stud if len(support.stud) else support.open)[i],by=by,orient=orient,color=color)

def add_tail(a, hip):
    # Smooth macaroni bricks make a continuous three-quarter coil around the feet.
    coil=[]
    for angle in (90,180,270):
        b=a.add('48092',pose=move(0,-32,0)@spin(UP,angle),color=RED)
        if angle!=270:
            a.attach('27507',to=b.stud[0],by=('hole',0),orient=spin(UP,angle),color=RED)
        else:
            for i in (0,2):
                top(a,'98138',b,i,by=('tube',0),color=RED)
        for i in range(3):
            if angle==90 and i==0:
                continue
            pt=b.hole[i].at
            a.add('6141',pose=move(pt[0],-8,pt[2]),color=RED)
        coil.append(b)
    # The tail rises at the back to meet the haunch.
    base=a.add('3005',pose=move(10,-24,30),color=RED)
    base=top(a,'3005',base)
    top(a,'49307',base,by=('hole',0),color=RED)
    # A slim upturned tip finishes the open end of the coil.
    tipbase=top(a,'85861',coil[-1],1,by=('tube',0),color=RED)
    a.attach('40379',to=tipbase.open[0],by=('post',0),orient=RX,color=RED)

def add_arms(a, cap):
    shoulders=[]
    for side,i in [(-1,0),(1,2)]:
        if side==-1:
            shelf=top(a,'3623',cap,i,by=('hole',2),orient=spin(UP,90),color=RED)
            p=top(a,'60478',shelf,0,by=('hole',0),orient=spin(UP,180),color=RED)
        else:
            p=top(a,'60478',cap,i,by=('hole',0),orient=ID,color=RED)
        shoulders.append(p)
    def limb(target, angle):
        return a.attach('30377',to=target,by=('clip',0),orient=spin((0,0,1),angle)@spin(UP,90),color=RED)
    upper=limb(shoulders[1].bar[0],-55)
    palm=a.attach('32828',to=upper.clip[1],by=('bar',0),orient=spin(UP,90),color=RED)
    fingers=top(a,'3023',palm,0,color=RED)
    wrap=top(a,'3023',fingers,0,by=('hole',0),orient=spin(UP,90),color=RED)
    top(a,'11477',wrap,1,by=('hole',1),orient=ID,color=RED)
    top(a,'15070',wrap,0,color=PALE,orient=ID)
    top(a,'15070',fingers,1,color=PALE,orient=ID)
    upper=a.attach('30377',to=shoulders[0].bar[0],by=('clip',0),orient=spin((0,0,1),-45)@spin(UP,-90),color=RED)
    elbow=a.attach('32828',to=upper.clip[1],by=('bar',0),orient=spin(UP,90),color=RED)
    fore_root=top(a,'60478',elbow,0,by=('hole',1),color=RED)
    top(a,'3069b',fore_root,0,by=('hole',0),orient=ID,color=RED)
    fore=limb(fore_root.bar[0],-90)
    hand=a.attach('32828',to=fore.clip[1],by=('bar',0),orient=spin((0,0,1),-48)@spin(UP,90),color=RED)
    grip=top(a,'15712',hand,0,color=RED,orient=spin((0,0,1),-48)@spin(UP,90))
    handle=a.attach('30374',to=grip.clip[0],by=('bar',0),orient=spin((0,0,1),42),slide=14,color=WOOD)
    hammer=a.attach('87087',to=handle.bar[0],by=('clip',0),orient=spin((0,0,1),42)@RX,slide=36,color='dark tan')
    face=top(a,'3062b',hammer,0,by=('tube',0),orient=spin((0,0,1),42)@RX,color='dark tan')
    top(a,'98138',face,0,by=('tube',0),orient=spin((0,0,1),42)@RX,color='black')
    return shoulders[1]

def dragon():
    a=Assembly('dragon')
    ankles=[]
    for x in (-30,30):
        foot=a.add('3021',pose=move(x,-8,0),color=RED)
        claws=top(a,'27261',foot,2,color=PALE)
        # A rounded instep behind the ivory toes.
        for i in (() if x==-30 else (1,)):
            top(a,'54200',foot,i,color=RED,orient=spin(UP,180))
        shin=top(a,'3005',foot,3,color=RED)
        shin=top(a,'3005',shin)
        ankles.append(shin)
    hip=top(a,'3020',ankles[0],by=('hole',1))
    pelvis=top(a,'3003',hip,2)
    # The belly has regular horizontal ribs; back plates soften the spine.
    last=pelvis
    rows=[]
    for j in range(5):
        front=top(a,'11211',last,0)
        back=[]
        for side in (-1,1):
            target=last.stud.near((side*10,front.pose.t[1]+24,10)) if j==0 else rows[-1][1][0 if side==-1 else 1].stud[0]
            b=a.attach('26604',to=target,by=('hole',0),orient=spin(UP,180 if side==-1 else 90),color=RED)
            if j in (0,2,4):
                a.attach('11477',to=b.open[1 if side==-1 else 0],by=('hole',1),orient=spin((0,0,1),side*90)@spin(UP,-side*90),color=RED)
            back.append(b)
        a.attach('3069b',to=back[0].open[0],by=('hole',0),orient=spin((1,0,0),-90),color='dark red')
        a.attach('3069b',to=front.open[0],by=('hole',0),orient=RX,color=PALE)
        rows.append((front,back))
        last=front
    last=top(a,'3022',last,0,by=('hole',0))
    neck_support=add_arms(a,last)
    add_tail(a,hip)
    # Slender rising neck, with a pale throat.
    neck=top(a,'11211',neck_support,0,by=('hole',1))
    a.attach('3069b',to=neck.open[0],by=('hole',0),orient=RX,color=PALE)
    neck=top(a,'11211',neck,0)
    a.attach('3069b',to=neck.open[0],by=('hole',0),orient=RX,color=PALE)
    # Head: rounded skull, long muzzle, bright eyes and branching little antlers.
    h=Assembly('head')
    skull=h.add('3020',pose=spin(UP,90),color=RED)
    eye_lift=h.attach('3004',to=skull.stud.near((-10,0,-10)),by=('hole',0),orient=ID,color=RED)
    eye_lift=top(h,'3023',eye_lift)
    eye_lift=top(h,'3023',eye_lift)
    eye_base=h.attach('3023',to=eye_lift.stud[0],by=('hole',0),orient=ID,color=RED)
    for i in (0,1):
        b=top(h,'87087',eye_base,i)
        eye=h.attach('6141',to=b.open[0],by=('tube',0),orient=RX,color='white')
        h.attach('98138p07',to=eye.stud[0],by=('tube',0),orient=RX,color='white')
        top(h,'49307',b,by=('hole',0),color=RED,orient=spin(UP,180))
    for z in (10,30):
        row=h.attach('3004',to=skull.stud.near((-10,0,z)),by=('hole',0),orient=ID,color=RED)
        row=top(h,'3004',row)
        row=top(h,'3023',row)
        row=top(h,'3023',row)
        for i in (0,1):
            if z==10:
                top(h,'54200',row,i,color=RED,orient=spin(UP,180))
            else:
                cap=top(h,'85861',row,i,by=('tube',0),color=RED)
                h.attach('99249',to=cap.open[0],by=('post',0),orient=spin(UP,90),color=PALE)
    jaw=h.attach('3020',to=skull.stud.near((-10,0,-30)),by=('hole',7),orient=spin(UP,90),color=PALE)
    mouth=top(h,'3023',jaw,0,color='dark red',orient=ID,by=('hole',1))
    for i in (0,1):
        nose=top(h,'87087',mouth,i,color=RED)
        top(h,'25269',nose,by=('hole',0),color='black',orient=spin(UP,180 if i else 90))
        adapter=h.attach('48729b',to=nose.clip[0],by=('bar',0),orient=spin((0,0,1),90 if i==0 else -90)@RX,color=PALE)
        h.attach('1997',to=adapter.clip[0],by=('bar',0),orient=spin(UP,90 if i==0 else -90)@spin((1,0,0),-90),color=PALE)
    bridge=top(h,'3023',jaw,2,color=RED,by=('hole',1))
    top(h,'15068',bridge,0,by=('hole',2),orient=ID,color=RED)
    pivot=top(a,'6141',neck,0,by=('tube',0))
    a.attach(h,to=pivot.stud[0],by=skull.hole[3],orient=spin(UP,18),color=RED)
    return a

def gong():
    a=Assembly('gong_frame')
    posts=[]
    for x in (-70,70):
        foot=a.add('3020',pose=move(x,-8,0)@spin(UP,90),color=WOOD)
        p=top(a,'3004',foot,2,orient=spin(UP,90),color=WOOD)
        for j in range(8):
            p=top(a,'30136',p,0,orient=spin(UP,90),color=WOOD)
        collar=top(a,'3023',p,orient=spin(UP,90),color=GOLD)
        posts.append(collar)
    beam=top(a,'3008',posts[0],0,by=('hole',0),color=WOOD)
    # Hanging clip at the beam's midpoint, directed toward the audience.
    holder=top(a,'4081b',beam,3,color=GOLD)
    disc=a.attach('18675',to=holder.clip[0],by=('bar',0),orient=RX@spin(UP,180),color=GOLD)
    for i in range(8):
        top(a,'3069b',holder if i==3 else beam,0 if i==3 else i,by=('hole',0),orient=spin(UP,90),color=WOOD)
    return a

def pave(scene):
    """Fit a quiet tiled courtyard around the actual footprints of the build."""
    from itertools import product
    blocked=set()
    for p in parts(scene):
        if p.stem=='3036' and p.pos[1]==-8:
            continue
        corners=np.asarray(list(product(*zip(*measure(p.stem)))))
        world=np.asarray([p.pose(tuple(c)) for c in corners])
        lo=world.min(0); hi=world.max(0)
        if lo[1]<-8.5 and hi[1]>-15.5:
            for x in range(-150,151,20):
                for z in range(-110,111,20):
                    if lo[0]<x+9.5 and hi[0]>x-9.5 and lo[2]<z+9.5 and hi[2]>z-9.5:
                        blocked.add((x,z))
    available={(x,z) for x in range(-150,151,20) for z in range(-110,111,20)}-blocked
    # A dark frame and gold corner accents keep the presentation compact.
    for x,z in sorted(tuple(available)):
        if abs(x)==150 or abs(z)==110:
            scene.add('3070b',pose=move(x,-16,z),color=GOLD if abs(x)==150 and abs(z)==110 else 'dark brown')
            available.remove((x,z))
    for x in range(-130,131,40):
        for z in range(-90,91,40):
            cells={(x,z),(x+20,z),(x,z+20),(x+20,z+20)}
            if cells<=available:
                scene.add('3068b',pose=move(x+10,-16,z+10),color='sand green')
                available-=cells
    for x,z in sorted(available):
        scene.add('3070b',pose=move(x,-16,z),color='sand green')

def build():
    scene=Assembly('The Gong Keeper')
    # Two courses with crossed seams make one rigid 16 x 12 display plinth.
    bases=[]
    for z in (-60,60):
        bases.append(scene.add('3027',pose=move(0,0,z),color='black'))
    for x in (-80,80):
        for z in (-60,60):
            scene.add('3036',pose=move(x,-8,z),color='dark brown')
    d=dragon()
    scene.add(d,pose=move(-80,-8,0))
    scene.add(gong(),pose=move(70,-8,40))
    pave(scene)
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=20,el=18)
    view(model,output/'back.png',az=210,el=22)
