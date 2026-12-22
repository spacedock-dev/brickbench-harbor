"""The Sky Garden — a floating castle and its ancient guardian."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view
import math, random

class Builder:
    def __init__(self, model):
        self.m=model; self.studs={}
    def register(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                if all(abs(a-b)<1e-6 for a,b in zip(c.axis,(0,1,0))):
                    self.studs[tuple(round(v,5) for v in c.at)]=c
        return p
    def put(self,stem,x,y,z,col,rot=0):
        ori=spin(UP,rot); pose=move(x,y,z)@ori
        for typ in ('hole','tube'):
            for i,c in enumerate(connectors(stem,typ)):
                if c.axis != (0.,1.,0.): continue
                key=tuple(round(v,5) for v in pose(c.at))
                if key in self.studs:
                    p=self.m.attach(stem,to=self.studs[key],by=(typ,i),orient=ori,color=col)
                    return self.register(p)
        return self.register(self.m.add(stem,pose=pose,color=col))
    def disk(self,r,y,cols,vertical=False,phase=0):
        cells={(i,j) for i in range(-r,r+1) for j in range(-r,r+1) if i*i+j*j <= r*r+1}
        mask={(2*i+di,2*j+dj) for i,j in cells for di in (-1,0) for dj in (-1,0)}
        shift=int(vertical)
        groups={((x+shift)//4,(z+shift)//2) for x,z in mask}
        for gx,gz in sorted(groups):
            todo={(x,z) for x in range(gx*4-shift,gx*4+4-shift) for z in range(gz*2-shift,gz*2+2-shift) if (x,z) in mask}
            while todo:
                x,z=min(todo,key=lambda a:(a[1],a[0]))
                width=1
                while width<4 and (x+width,z) in todo: width+=1
                depth=2 if all((x+t,z+1) in todo for t in range(width)) else 1
                ids={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(1,2):'3023',(2,2):'3022',(3,2):'3021',(4,2):'3020'}
                self.put(ids[width,depth],20*x+10*width,y,20*z+10*depth,cols[(gx*7+gz*11+phase)%len(cols)],90 if width==1 and depth==2 else 0)
                todo-={(x+t,z+u) for t in range(width) for u in range(depth)}
        return cells

def child(name,shirt,pants,hair,head):
    f=Assembly(name)
    legs=f.add('41879b',color=pants)
    t=f.attach(shirt,to=legs.fixed[0],by=('fixed',0),color='medium blue' if 'boy' in name else 'red')
    for arm,swing in [('3818',230),('3819',245)]:
        a=f.attach(arm,to=t.hinge[0 if arm=='3818' else 1],by=('hinge',0),yaw=swing,color='medium blue' if 'boy' in name else 'red')
        f.attach('3820',to=a.hinge[1],by=('hinge',0),color='yellow')
    h=f.attach(head,to=t.pin[0],by=('socket',0),color='yellow')
    f.attach(hair,to=h.open[0],by=('tube',0),color='dark brown' if 'girl' in name else 'reddish brown')
    return f,legs.hole[0]

def build():
    m=Assembly('The Sky Garden'); b=Builder(m); rng=random.Random(53)
    # Interwoven plates form a cloud-shaped display foot.
    b.disk(4,8,['white'],False)
    b.disk(4,0,['white'],True)
    for i in range(-4,5):
        for j in range(-4,5):
            if i*i+j*j<=17 and abs(j)>=3:
                h=24*(2+(i*5+j*3)%3)
                if i*i+j*j<=5: h=min(h,72)
                for y in range(-24,-h,-24): b.put('3941',40*i,y,40*j,'white')
                b.put('30367a',40*i,-h,40*j,'white')
                if (i+j)%3==0: b.put('98138',40*i,-h-8,40*j,'white')
    # Three large rounded cloud lobes conceal the support beneath the rock.
    for cx in (-160,0,160):
        for angle,ox,oz in [(0,10,-10),(90,10,10),(180,-10,10),(270,-10,-10)]:
            b.put('49612',cx+ox,-64,oz,'white',angle)
    b.put('6222',0,-88,0,'reddish brown')
    b.put('3031',0,-96,0,'reddish brown')
    # Island: overlapping strata expand above the root pedestal.
    y=-104
    for r in range(2,8):
        b.disk(r,y,['dark bluish gray','dark tan','dark bluish gray'],False)
        y-=8
        b.disk(r,y,['dark bluish gray'],True)
        for i in range(-r,r+1):
            for j in range(-r,r+1):
                if i*i+j*j<=r*r+1:
                    col=rng.choice(['dark bluish gray','dark bluish gray','dark tan','reddish brown'])
                    b.put('3003',40*i,y-24,40*j,col)
        y-=32
    SURF=y
    b.disk(7,SURF,['olive green','dark green','olive green','sand green'],False,1)
    b.disk(7,SURF-8,['olive green','dark green','olive green'],True,2)
    b.disk(7,SURF-16,['olive green','dark green','olive green'],2,3)
    G=SURF-16
    # Six hanging root tendrils, anchored beyond the rocky lip.
    for x,z,rot,length in [(280,110,0,11),(-280,110,180,9),(50,280,90,12),(-50,280,90,9),(280,-50,0,10),(-280,-50,180,12)]:
        top=b.put('3710',x,G-8,z,'reddish brown',rot)
        # Pick the end furthest from the island centre.
        target=max(top.hole,key=lambda c:c.at[0]**2+c.at[2]**2)
        parent=m.attach('3062b',to=target,by=('open',0),orient=ID,color='dark brown')
        for k in range(length):
            target=parent.tube[0] if parent.what!='30136' else parent.hole[-1]
            stem='30136' if k in (2,6,9) else '3062b'
            parent=m.attach(stem,to=target,by=('stud',0) if stem=='30136' else ('open',0),orient=spin(UP,rot if k<7 else rot+90),color='reddish brown' if k%3 else 'dark brown')
    # Castle ring in staggered, mossy masonry. Front breach opens the garden.
    ring=[]
    for i in range(-5,6):
        for j in range(-5,6):
            d=math.hypot(i,j)
            if 4.35<d<5.65 and not (j>=2 and abs(i)<=4): ring.append((i,j))
    tower_cells=[(-4,-3),(4,-3),(-5,2),(6,2)]
    occupied=set()
    for tx,tz in tower_cells:
        for dx in (-1,0):
            for dz in (-1,0): occupied.add((tx+dx,tz+dz))
    wall_tops=[]
    for i,j in ring:
        if (i,j) in occupied: continue
        ht=1+(i*3+j*7)%4
        if j>0: ht=1+(i+j)%2
        for k in range(ht):
            col=rng.choice(['light bluish gray','light bluish gray','dark bluish gray','sand green'])
            if abs(i)>abs(j):
                for off in (-10,10): p=b.put('98283',40*i+off,G-24*(k+1),40*j,col,90)
            else:
                for off in (-10,10): p=b.put('98283',40*i,G-24*(k+1),40*j+off,col)
        cap=b.put('3022',40*i,G-24*ht-8,40*j,'light bluish gray')
        wall_tops.append(cap)
        if (i+j)%3==0:
            b.put('3005',40*i-10,G-24*ht-32,40*j-10,'light bluish gray')
        else:
            b.put('3070b',40*i-10,G-24*ht-16,40*j+10,'dark tan')
    # Four round turrets, alternating roof heights and weathering bands.
    for n,(tx,tz) in enumerate(tower_cells):
        x=40*tx-20; z=40*tz-20
        foot=b.put('3031',x,G-8,z,'dark bluish gray')
        h=5 if n<2 else 3
        for k in range(h):
            b.put('87081',x,G-8-24*(k+1),z,'light bluish gray' if k%3 else 'sand green',180 if k!=h-2 else 0)
        yy=G-8-24*h
        # Orange conical roof and a dark finial.
        roof=b.put('272',x,yy-72,z,'dark orange' if n==1 else 'orange')
        tip=m.attach('4589',to=roof.stud[0],by=('tube',0),color='orange')
        m.attach('6141',to=tip.open[0],by=('tube',0),color='dark brown')
    # Entry arch, one broken flank; a tiled path wanders into the courtyard.
    for x in (-50,50):
        for k in range(2): b.put('3005',x,G-24*(k+1),230,'light bluish gray')
    b.put('3455',0,G-72,230,'light bluish gray')
    reserved=set()
    for x,z in [(-10,270),(10,250),(10,210),(10,170)]:
        for dx in (-20,0,20):
            b.put('98138',x+dx,G-8,z,'dark tan' if dx==0 else 'light bluish gray')
            reserved.add((x+dx,z))
    # Ancient tree: asymmetrical trunk, log-textured bark and spreading buttresses.
    TX,TZ=-40,-60
    for k in range(10):
        yy=G-24*(k+1)
        width=3 if k<3 else 2
        for i in range(width):
            for j in range(2):
                b.put('3003',TX+40*i-40,yy,TZ+40*j-20,'reddish brown' if (i+j+k)%4 else 'dark brown')
        # textured front face in the lower trunk
        b.put('30137',TX-20,yy,TZ+50,'dark brown' if k%3==0 else 'reddish brown')
    for k in range(10): b.put('30136',TX-70,G-24*(k+1),TZ,'dark brown' if k%4==0 else 'reddish brown',90)
    for x,z,angle in [(60,-60,270),(-40,-160,0)]:
        ori=spin(UP,angle); off=ori((0,0,10))
        b.put('3678b',x+off[0],G-48,z+off[2],'reddish brown',angle)
    # Surface roots pass through low, broken sections of the stone ring.
    for x,z,rot in [(-120,50,0),(-160,50,0),(60,10,0),(100,10,0),(140,10,0)]:
        b.put('3023',x,G-8,z,'reddish brown',rot)
    # Branch arms climb in overlapping steps, distributing a wide layered crown.
    T=G-240
    centre=(TX-20,TZ)
    b.put('3031',centre[0],T-8,centre[1],'reddish brown')
    tips=[]
    for n,(dx,dz) in enumerate([(1,0),(-1,0),(0,1),(0,-1)]):
        level=T-16-8*n
        for t in (1,2):
            x=centre[0]+dx*(120*t-60); z=centre[1]+dz*(120*t-60)
            b.put('3034',x,level,z,'reddish brown',90 if dz else 0)
            ex=centre[0]+dx*120*t; ez=centre[1]+dz*120*t
            b.put('3003',ex,level-24,ez,'reddish brown')
            tips.append((ex,level-24,ez,t))
            level-=32
    diagonal=[]
    # Broad limbs on the two furthest branches carry additional leaf fans.
    for x,yy,z,t in tips:
        if x==centre[0]:
            cap=yy-16 if t==1 else yy-8
            b.put('4282',x,cap,z,'reddish brown')
            for sign in (-1,1):
                dx=x+sign*120
                b.put('3003',dx,cap-24,z,'reddish brown')
                diagonal.append((dx,cap-24,z,0))
    # Interleaved leaf fans make a wide umbrella canopy.
    for n,(x,yy,z,t) in enumerate(tips+diagonal):
        base=yy-16 if t==1 else yy-8
        if not (x==centre[0] and t!=0): b.put('3022',x,base,z,'reddish brown')
        yy=base
        lift=0
        for h in range(24,lift+1,24): b.put('3003',x,yy-h,z,'reddish brown')
        yy-=lift
        for layer in range(6):
            p=b.put('2417',x+10,yy-8*(layer+1),z+10,('dark green' if layer<2 else ('olive green' if layer==5 and n%4==0 else 'green')),0)
        for idx in (0,3,8,11):
            m.attach('24866',to=p.open[idx],by=('tube',0),color='lime' if (n+idx)%3 else 'bright light yellow')
    # Tall central leader.
    yy=T-40
    for k in range(2): b.put('3003',centre[0],yy-24*(k+1),centre[1],'reddish brown')
    for l in range(6): b.put('2417',centre[0]+10,yy-48-8*(l+1),centre[1]+10,['green','olive green','green'][l%3],0)
    # Guardian: small expressive head over a weathered body and long arms.
    robot=Assembly('Garden guardian'); rb=Builder(robot)
    for x in (-20,20):
        rb.put('3020',x,0,10,'dark bluish gray',90)
        for k in range(4): rb.put('3941',x,-24*(k+1),10,'dark tan' if k%2 else 'dark bluish gray')
    rb.put('3034',0,-104,10,'dark bluish gray')
    for k in range(3): rb.put('6222',0,-128-24*k,10,'dark tan')
    rb.put('3034',0,-184,10,'dark bluish gray')
    rb.put('3941',0,-208,10,'dark bluish gray')
    rb.put('3022',0,-216,10,'dark tan')
    for x in (-10,10):
        eye=rb.put('87087',x,-240,0,'dark tan',180)
        robot.attach('98138',to=eye.open[0],by=('tube',0),color='trans light blue')
    rb.put('3022',0,-248,10,'dark tan')
    for sign in (-1,1):
        shoulder=rb.put('22890',sign*60,-192,0,'dark bluish gray',0 if sign==1 else 180)
        ori=spin((0,0,1),sign*72)@spin(UP,180 if sign==1 else 0)
        arm=robot.attach('14418',to=shoulder.ball[0],by=('ball',0),orient=ori,color='dark tan')
        beam=robot.attach('3460',to=arm.open[0],by=('hole',7),orient=ori,color='dark tan')
        panel=robot.attach('3460',to=beam.stud[0],by=('hole',0),orient=ori,color='dark bluish gray')
        hand=robot.attach('3022',to=panel.stud[0],by=('hole',0),orient=ori,color='dark tan')
    m.add(robot,pose=move(0,G-8,90))
    # Two children at the guardian's feet.
    for spec,x,z in [(('Explorer boy','973p99','dark blue','3901','3626cp01'),-60,170),(('Explorer girl','973p3f','tan','3625','3626cp01'),60,170)]:
        f,foot=child(*spec)
        target=b.studs[(x+10,G,z)]
        m.attach(f,to=target,by=foot,orient=spin(UP,180))
    # Wildflowers, fern-like ground cover, and moss across the parapets.
    avoid=[(0,90,110),(-60,170,50),(60,170,50),(TX,TZ,130)]
    for i in range(-13,14,2):
        for j in range(-13,14,2):
            x,z=i*20+10,j*20+10
            if (x/280)**2+(z/280)**2>.88: continue
            if any(math.hypot(x-a,z-c)<rad for a,c,rad in avoid): continue
            if any(abs(x-40*a)<35 and abs(z-40*c)<35 for a,c in ring): continue
            if any(abs(x-(40*a-20))<50 and abs(z-(40*c-20))<50 for a,c in tower_cells): continue
            if z>150 and abs(x)<100: continue
            if (x,z) in reserved or (abs(x)>240 and abs(z) in (50,110)): continue
            key=(x,G,z)
            if key not in b.studs: continue
            stem=m.attach('3062b' if (x,z) in {(110,-90),(190,-170),(150,70),(150,110)} else '4728',to=b.studs[key],by=('tube',0),color='dark green')
            blossom=m.attach('24866',to=stem.open[0],by=('tube',0),color=rng.choice(['white','yellow','bright pink','lavender','orange']))
    # Bark curls over high fragments of the old curtain wall.
    for cap in wall_tops:
        x,yy,z=cap.pose.t
        if yy==G-104 and abs(x)<150 and int((x+z)/40)%3!=0:
            root=m.attach('30136',to=cap.stud[0],by=('hole',0),orient=ID,color='reddish brown')
            m.attach('2423',to=root.stud[0],by=('tube',1),orient=ID,color='dark green')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('model.mpd')
    view(model,'preview.png',az=150,el=30,width=1600,height=1200)
    view(model,'back.png',az=330,el=30,width=1600,height=1200)
