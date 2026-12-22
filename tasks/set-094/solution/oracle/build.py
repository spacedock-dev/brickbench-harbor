from brickagent import Assembly, ID, UP, move, spin, check, view, parts, measure
import math
import random
from itertools import product
from pathlib import Path

FWD = spin((1,0,0),90)

def arm(label, fur='dark brown'):
    a=Assembly(label)
    root=a.add('14418',color=fur)
    # Two overlapping plates make the long, muscular forearm.
    ext=a.attach('3710',to=root.open[0],by=('hole',2),orient=ID,color=fur)
    palm=a.attach('3023',to=ext.stud[0],by=('hole',1),orient=ID,color='reddish brown')
    a.attach('3069b',to=palm.stud[0],by=('hole',0),orient=ID,color='dark tan')
    for i in (1,2):
        a.attach('54200',to=ext.stud[i],by=('hole',0),orient=spin(UP,90),color=fur)
    return a,root.ball[0]


def ape(label, pose_kind='standing', fur='dark brown'):
    a=Assembly(label)
    for x in (-30,30):
        foot=a.add('3666' if pose_kind=='kneeling' else '3623',pose=move(x,0,30 if pose_kind=='kneeling' else 0)@spin(UP,90),color=fur)
        # Broad flat toes and bent, powerful legs.
        for xx in (x,):
            a.add('3070b' if pose_kind=='kneeling' else '54200',pose=move(xx,-8 if pose_kind=='kneeling' else 0,-20),color='reddish brown')
        if pose_kind!='kneeling':
            leg=a.add('3004',pose=move(x,-24,10)@spin(UP,90),color=fur)
            a.attach('3004',to=leg.stud[0],by=('hole',0),orient=spin(UP,90),color=fur)
        else:
            # Shins lie along the earth behind the grounded knees.
            a.add('63864',pose=move(x,-8,60)@spin(UP,90),color=fur)
    level=-48 if pose_kind!='kneeling' else 0
    waist=a.add('3020',pose=move(0,level-8,10),color=fur)
    belly=a.attach('30414',to=waist.stud[1],by=('hole',3),orient=spin(UP,180),color=fur)
    chest=a.attach('30414',to=belly.stud[0],by=('hole',0),orient=spin(UP,180),color=fur)
    for back in (belly,chest):
        for i in (0,2):
            a.attach('15208' if back is belly and pose_kind!='kneeling' else '3069b',to=back.open[i],by=('hole',0),orient=spin(UP,180)@FWD,color=fur)
    top_y=level-56
    # Shoulder ball joints, with fur caps over the exposed joint plates.
    joints=[]
    for side in (-1,1):
        orient=ID if side==1 else spin(UP,180)
        joint=a.attach('22890',to=chest.stud[0 if side==1 else 3],by=('hole',1),orient=orient,color=fur)
        joints.append((side,joint))
        a.attach('3069b',to=joint.open[0],by=('hole',0),orient=orient,color=fur)
    # Forward-projecting shaggy chest, two tasselled layers.
    for yy in (level-32,level-56):
        for xx in (-20,20):
            b=a.add('11211',pose=move(xx,yy,0),color=fur)
            a.attach('15208' if yy==level-32 and pose_kind!='kneeling' else '3069b',to=b.open[0],by=('hole',0),orient=FWD,color=fur)
    # Head projects forward of the shoulders: a square muzzle under heavy brows.
    neck=a.add('3710',pose=move(0,top_y-8,0),color=fur)
    for xx in (-30,30):
        b=a.add('87087',pose=move(xx,top_y-32,0),color=fur)
        a.attach('54200',to=b.open[0],by=('hole',0),orient=FWD,color=fur)
    mouth=a.add('11211',pose=move(0,top_y-32,0),color=fur)
    muzzle=a.attach('15573',to=mouth.open[0],by=('hole',0),orient=FWD,color='dark tan')
    a.attach('3070b',to=muzzle.open[0],by=('hole',0),orient=FWD,color='black')
    eyeholder=a.attach('11211',to=mouth.stud[0],by=('hole',0),orient=ID,color=fur)
    for i in (0,1):
        a.attach('98138p0b',to=eyeholder.open[i],by=('tube',0),orient=FWD,color='dark tan')
    # Rounded rear skull, with fur hanging from the nape.
    for yy in (top_y-56,):
        skull=a.add('30414',pose=move(0,yy,20)@spin(UP,180),color=fur)
        for i in (0,2):
            a.attach('15208',to=skull.open[i],by=('hole',0),orient=spin(UP,180)@FWD,color=fur)
    # Hair crest and sloping temples.
    cap=a.attach('3020',to=eyeholder.stud[0],by=('hole',2),orient=ID,color=fur)
    for i in range(8):
        a.attach('54200',to=cap.stud[i],by=('hole',0),orient=ID if i%2==0 else spin(UP,180),color=fur)
    for side,joint in joints:
        unit,socket=arm(label+'_arm_'+str(side),fur)
        if pose_kind=='raised':
            # Arm local -X points out and up, forming a broad V.
            orient=spin((0,0,1),55 if side==-1 else 125)
        elif pose_kind=='kneeling' and side==-1:
            orient=spin(UP,45) @ spin((1,0,0),90)
        else:
            orient=spin((0,0,1),(-150 if pose_kind=='kneeling' else -110) if side==1 else -70) @ (spin((1,0,0),180) if side==1 else ID)
        a.attach(unit,to=joint.ball[0],by=socket,orient=orient)
    return a



def monolith():
    a=Assembly('The monolith')
    for layer in range(20):
        yy=-24*(layer+1)
        for side in (-1,1):
            orient=ID if side==-1 else spin(UP,180)
            if layer in (0,5,10,15):
                for xx in (-40,40):
                    b=a.add('30414',pose=move(xx,yy,side*10)@orient,color='black')
                    if xx==(-40 if side==-1 else 40):
                        tile_orient=FWD if side==-1 else spin((1,0,0),-90)
                        a.attach('6320',to=b.open[0],by=('hole',0 if side==-1 else 47),orient=tile_orient,color='black')
            else:
                a.add('3008',pose=move(0,yy,side*10),color='black')
    a.add('4162',pose=move(0,-488,-10),color='black')
    a.add('4162',pose=move(0,-488,10),color='black')
    return a



def cliff_half(label,lift=0,crest=0,col='dark bluish gray'):
    a=Assembly(label)
    base=None
    for i in range(lift):
        base=a.add('3001',pose=move(0,-24*(i+1),0),color=col)
    if base is None:
        panel=a.add('47847',pose=move(0,-144,0),color=col)
    else:
        panel=a.attach('47847',to=base.stud[0],by=('hole',0),orient=ID,color=col)
    top=panel
    for i in range(max(0,crest-1)):
        top=a.attach('3003',to=top.open[0] if i==0 else top.stud[0],by=('hole',1 if i==0 else 0),orient=ID,color=col)
    peak=a.attach('3678' if crest else '3039',to=top.open[0] if top is panel else top.stud[1],by=('hole',1),orient=ID,color='light bluish gray')
    for c in peak.stud:
        a.attach('54200',to=c,by=('hole',0),orient=spin(UP,90),color=col)
    for i in (2,3):
        a.attach('54200',to=panel.open[i],by=('hole',0),orient=spin(UP,90 if i==2 else -90),color=col)
    return a


def cliff(label,lift=0,crest=0,col='dark bluish gray'):
    a=Assembly(label)
    half=cliff_half(label+' rock face',lift,crest,col)
    a.add(half)
    a.add(half,pose=move(0,0,40)@spin(UP,180))
    return a


def boulder(label,seed=0):
    a=Assembly(label)
    foot=a.add('3031',color='dark bluish gray')
    for j,(x,z) in enumerate(((-20,-20),(20,-20),(-20,20),(20,20))):
        height=1+(seed+j*2)%3
        for k in range(1,max(1,height-1)):
            a.add('3003',pose=move(x,-24*k,z),color='dark bluish gray' if k==1 else 'light bluish gray')
        angle=((seed+j)%4)*90
        a.add('3039' if height==1 else '3678',pose=move(x,-24*height,z)@spin(UP,angle)@move(0,0,10),color='light bluish gray' if (seed+j)%3 else 'dark tan')
    return a

def build():
    scene=Assembly('Dawn of discovery')
    # A two-course interlocked display foundation, 40 by 32 studs.
    for x in (-320,-160,0,160,320):
        for z in (-240,-80,80,240):
            scene.add('41539',pose=move(x,0,z),color='black')
    for x,w in ((-360,4),(-240,8),(-80,8),(80,8),(240,8),(360,4)):
        for z,d in ((-300,2),(-240,4),(-160,4),(-80,4),(0,4),(80,4),(160,4),(240,4),(300,2)):
            stem={(8,4):'3035',(4,4):'3031',(8,2):'3034',(4,2):'3020'}[w,d]
            scene.add(stem,pose=move(x,-8,z),color='dark tan')
    # Warm mineral ground. Deliberate patches, rather than a noisy checkerboard.
    for ix,x in enumerate(range(-360,361,80)):
        for iz,z in enumerate(range(-280,281,80)):
            col='tan' if (ix+2*iz)%7 in (0,1) else 'dark tan'
            if z>120 and x>40: col='light bluish gray' if (ix+iz)%3 else 'dark bluish gray'
            scene.add('3031',pose=move(x,-16,z),color=col)
    foundation_count=len(parts(scene))
    scene.add(monolith(),pose=move(0,-16,20))
    figures=[('First touch','kneeling',-100,-90,180,'dark brown'),
             ('Wonder','raised',-220,-190,0,'reddish brown'),
             ('Watcher','standing',180,-150,0,'dark brown'),
             ('Elder','standing',-270,60,90,'dark brown'),
             ('Young ape','standing',230,80,-90,'reddish brown')]
    for label,kind,x,z,yaw,fur in figures:
        scene.add(ape(label,kind,fur),pose=move(x,-24,z)@spin(UP,yaw))
    # An uneven ridge on the far side of the slab.
    for i,(x,z,lift,crest) in enumerate(((-160,240,0,0),(-80,260,1,1),(0,220,0,2),(80,260,2,0),(160,240,1,2),(240,240,0,0),(320,260,2,1))):
        scene.add(cliff('Cliff '+str(i),lift,crest,'dark bluish gray' if i%3 else 'light bluish gray'),pose=move(x,-16,z))
    for i,(x,z) in enumerate(((-340,-240),(-340,-100),(-340,200),(-240,220),(-140,140),(-60,140),(20,140),(100,180),(340,140),(340,-240),(340,-80),(60,-260),(-100,-280),(120,0))):
        scene.add(boulder('Boulder '+str(i),i),pose=move(x,-24,z))
    # Low, irregular gravel beds and flat dust patches knit the rocks together.
    reserved=[]
    for p in parts(scene)[foundation_count:]:
        lo,hi=measure(p.stem)
        corners=[p.pose(q) for q in product(*zip(lo,hi))]
        boxlo=tuple(min(q[k] for q in corners) for k in range(3))
        boxhi=tuple(max(q[k] for q in corners) for k in range(3))
        if boxhi[1]>-42:
            reserved.append((boxlo[0],boxhi[0],boxlo[2],boxhi[2]))
    rng=random.Random(2001)
    for x in range(-380,381,40):
        for z in range(-300,301,40):
            if any(x+20>l+.1 and x-20<r-.1 and z+20>f+.1 and z-20<b-.1 for l,r,f,b in reserved):
                continue
            channel=abs(x-(40+55*math.sin(z/85)))<45 and z<-40
            shade='dark tan' if z<100 else 'dark bluish gray'
            if channel: shade='reddish brown'
            choice=rng.random()
            if choice<.37 or channel:
                scene.add('3068b' if channel else '35787',pose=move(x,-24,z)@spin(UP,rng.randrange(4)*90),color=shade if choice<.28 or channel else 'tan')
            elif choice<.60:
                scene.add('3069b',pose=move(x,-24,z-10),color=shade)
                scene.add('54200',pose=move(x+10,-16,z+10)@spin(UP,rng.randrange(4)*90),color=shade)
            elif choice<.77:
                scene.add('15068',pose=move(x,-16,z)@spin(UP,90*(rng.randrange(4))),color=shade)
            elif choice<.94:
                for xx,zz in ((x-10,z-10),(x+10,z+10)):
                    scene.add('54200',pose=move(xx,-16,zz)@spin(UP,rng.randrange(4)*90),color=shade)
            else:
                scene.add('98138',pose=move(x-10,-24,z-10),color='light bluish gray')
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    out=Path(__file__).resolve().parent
    model.write(out/'model.mpd')
    view(model,out/'preview.png',az=25,el=22,width=1600,height=1100)
