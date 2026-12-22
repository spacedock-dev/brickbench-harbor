"""The Jolly Jig: a theatrical pirate ship with a permanently mounted dancing cast."""
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

class Builder:
    """Grid placement with an exact, recorded join wherever a supporting stud exists."""
    def __init__(self, model):
        self.m = model
        self.studs = {}
    @staticmethod
    def key(p): return tuple(round(v, 6) for v in p)
    def put(self, stem, x, y, z, color, rot=ID, foundation=False):
        pose = move(x, y, z) @ rot
        support = None
        for hole in connectors(stem, 'hole') + connectors(stem, 'tube'):
            target = self.studs.get(self.key(pose(hole.at)))
            if target is not None and pose.dir(hole.axis) == target.axis:
                support = (target, hole)
                break
        if support:
            obj = self.m.attach(stem, to=support[0], by=support[1], orient=rot, color=color)
        else:
            if not foundation:
                raise ValueError(f'No support for {stem} at {x,y,z}')
            obj = self.m.add(stem, pose=pose, color=color)
        for s in obj.stud + obj.open:
            self.studs[self.key(s.at)] = s
        return obj
    def stud(self,x,y,z): return self.studs[self.key((x,y,z))]

def footprint(stage):
    cells=set()
    for x in range(-15,15):
        if x < -13: w=2
        elif x < -11: w=4
        elif x < 11: w=5
        else: w=4
        if stage==0:
            w-=1
            if x < -13: continue
        for z in range(-w,w): cells.add((x,z))
    return cells

def surface(b, cells, y, color, vertical=False, foundation=False):
    """Tile a stud footprint with ordinary plates, alternating seam directions."""
    remaining=set(cells)
    choices=[(4,2,'3020'),(2,2,'3022'),(2,1,'3023'),(1,1,'3024')]
    if vertical: choices=[(2,4,'3020'),(2,2,'3022'),(1,2,'3023'),(1,1,'3024')]
    while remaining:
        x,z=min(remaining)
        for dx,dz,p in choices:
            region={(x+i,z+j) for i in range(dx) for j in range(dz)}
            if region<=remaining:
                rot=spin(UP,90) if vertical and dx!=dz else ID
                b.put(p,20*(x+(dx-1)/2),y,20*(z+(dz-1)/2),color,rot,foundation)
                remaining-=region
                break

def brick_rows(b,cells,y,color):
    # Long bricks bridge the seams in the preceding plate layer.
    remaining=set(cells)
    for z in sorted({z for x,z in cells}):
        row=sorted(x for x,zz in cells if zz==z)
        i=0
        while i<len(row):
            n=4 if i+4<=len(row) else 2 if i+2<=len(row) else 1
            stem={4:'3010',2:'3004',1:'3005'}[n]
            b.put(stem,20*(row[i]+(n-1)/2),y,20*z,color)
            i+=n

def dancer(label,torso_id,shirt,pants,head_id,hat,hatcolor,arms,short=False,beard=False,scarf=False):
    a=Assembly(label)
    if short:
        hips=a.add('41879b',color=pants)
        foot=hips.hole[0]
    else:
        hips=a.add('3815b',color=pants)
        right=a.attach('3816',to=hips.hinge[0],by=('hinge',0),color=pants)
        left=a.attach('3817',to=hips.hinge[1],by=('hinge',0),color=pants)
        foot=right.hole[2]
    torso=a.attach(torso_id,to=hips.fixed[0] if short else hips.fixed[1],by=('fixed',0),color=shirt)
    for arm,slot,swing in [('3818',0,arms[0]),('3819',1,arms[1])]:
        limb=a.attach(arm,to=torso.hinge[slot],by=('hinge',0),yaw=swing,color=shirt)
        a.attach('3820',to=limb.hinge[1],by=('hinge',0),color='yellow')
    if beard: a.add('6132',pose=move(0,-32,0),color='black')
    if scarf: a.add('30133',pose=move(0,-32,0)@spin(UP,180),color='bright pink')
    head=a.attach(head_id,to=torso.pin[0],by=('socket',0),yaw=0,color='yellow')
    a.attach(hat,to=head.open[0],by=connectors(hat,'hole')[0] if connectors(hat,'hole') else connectors(hat,'tube')[0],color=hatcolor)
    return a,foot

def build():
    m=Assembly('THE JOLLY JIG - Pirate Dance Ship')
    b=Builder(m)
    low=footprint(0); deck=footprint(1)
    surface(b,low,104,'dark brown',foundation=True)
    brick_rows(b,low,80,'dark brown')
    surface(b,low,72,'black',vertical=True)
    # The flared hull uses inverted slopes on both sides, rather than square steps.
    inner=set(low)
    for x in range(-13,15,2):
        zs=sorted(z for xx,z in low if xx==x)
        if not zs: continue
        for z,rot in [(zs[0],ID),(zs[-1],spin(UP,180))]:
            b.put('3660b',20*(x+.5),48,20*z,'reddish brown',rot)
            inner.discard((x,z));inner.discard((x+1,z))
    brick_rows(b,inner,48,'reddish brown')
    surface(b,deck,40,'dark orange')
    # Upper wooden hull band. Side studs carry gold portholes and decorative badges.
    for x,z in sorted(deck):
        boundary=(x-1,z) not in deck or (x+1,z) not in deck or (x,z-1) not in deck or (x,z+1) not in deck
        if boundary:
            if (x,z-1) not in deck:
                block=b.put('87087' if x%4==3 and -10<x<10 else '3005',20*x,16,20*z,'reddish brown')
                
                if x%4==3 and -10<x<10:
                    spacer=m.attach('6141',to=block.open[0],by=('tube',0),color='reddish brown')
                    rim=m.attach('4740',to=spacer.stud[0],by=('tube',0),color='pearl gold')
                    m.attach('6141',to=rim.open[0],by=('tube',0),color='trans light blue')
            elif (x,z+1) not in deck:
                block=b.put('87087' if x%4==3 and -10<x<10 else '3005',20*x,16,20*z,'reddish brown',spin(UP,180))
                
                if x%4==3 and -10<x<10:
                    spacer=m.attach('6141',to=block.open[0],by=('tube',0),color='reddish brown')
                    rim=m.attach('4740',to=spacer.stud[0],by=('tube',0),color='pearl gold')
                    m.attach('6141',to=rim.open[0],by=('tube',0),color='trans light blue')
            else: b.put('3005',20*x,16,20*z,'reddish brown')
    interior={p for p in deck if all((p[0]+dx,p[1]+dz) in deck for dx,dz in [(-1,0),(1,0),(0,-1),(0,1)])}
    brick_rows(b,interior,16,'reddish brown')
    surface(b,deck,8,'black',vertical=True)
    surface(b,deck,0,'dark tan')
    # Individual wooden floorboards, left open at the mounting positions.
    mounts={(-4,-2),(-3,-2),(0,-2),(1,-2),(-8,1),(-7,1),(4,0),(5,0),(8,-2),(9,-2)}
    mounts|={(x,z) for x in range(-1,2) for z in range(2,5)}
    mounts|={(x,z) for x in range(-11,-6) for z in range(-3,-1)}
    mounts|={(x,z) for x in [6,7,9,10] for z in [2,3]}
    mounts|={(x,z) for x in range(10,14) for z in range(-1,2)}
    boundary={p for p in deck if any((p[0]+dx,p[1]+dz) not in deck for dx,dz in [(-1,0),(1,0),(0,-1),(0,1)])}
    for z in range(-5,5):
        xs=sorted(x for x,zz in deck if zz==z and (x,z) not in boundary|mounts)
        while xs:
            x=xs.pop(0)
            if x+1 in xs:
                xs.remove(x+1); b.put('3069b',20*(x+.5),-8,20*z,'tan' if (x+z)%4 else 'dark tan')
            else: b.put('3070b',20*x,-8,20*z,'tan')
    # Rail posts and bright wooden handrails. The front railing stays low for the cast.
    for z in [-5,4]:
        for x in range(-10,11,2):
            if z==4 and x in [-2,0]:continue
            if (x,z) not in boundary: continue
            post=b.put('3062b',20*x,-24,20*z,'dark orange')
            b.put('6141',20*x,-32,20*z,'pearl gold')
        for x in range(-10,10,2):
            if z==4 and x in [-2,0]:continue
            if (x,z) not in boundary or (x+1,z) not in boundary:continue
            # 1x2 rail spans the post at the left, with the neighboring post carrying the next rail.
            b.put('3069b',20*(x+.5),-40,20*z,'bright light orange')
    # Cap the bow/stern edges in the same warm wooden palette.
    for x,z in sorted(boundary):
        if -10<=x<=10 and z in [-5,4]:continue
        b.put('3005',20*x,-24,20*z,'dark orange')
        b.put('3024' if x==-15 else '3070b',20*x,-32,20*z,'bright light orange')
    # Layered bowsprit makes the narrow bow read as a sailing vessel.
    b.put('3666',-330,-40,-20,'reddish brown')
    b.put('3666',-330,-48,-20,'dark orange')
    b.put('6141',-380,-56,-20,'pearl gold')
    # Mast step, cylindrical lower mast, cross spar, sail wall, and cylindrical upper mast.
    b.put('3022',-10,-8,70,'reddish brown')
    mast=b.put('3941',-10,-32,70,'reddish brown')
    for y in range(-56,-153,-24):mast=b.put('3941',-10,y,70,'reddish brown')
    # Crossbar bridges the mast to a thin brick-built sail in front of it.
    b.put('4282',-10,-160,50,'reddish brown')
    b.put('4282',-10,-168,50,'reddish brown')
    # Sail bottom at -168, seven brick courses. Slim red stripes echo classic pirate ships.
    for row in range(7):
        half=5 if row in [0,6] else 6 if row in [1,5] else 7
        x=-half
        while x<half:
            n=2 if row in [1,2] and x in [-half,half-2] else 1
            c='dark red' if x in [-4,-3,2,3] else 'white'
            b.put('3004' if n==2 else '3005',20*(x+(n-1)/2),-192-24*row,40,c)
            x+=n
    # Top spar and mast continue behind the sail, keeping all components physically fixed.
    for y in range(-192,-337,-24): b.put('3941',-10,y,70,'reddish brown')
    b.put('4282',-10,-344,50,'reddish brown')
    b.put('4282',-10,-352,50,'reddish brown')
    for y in [-376,-400]: b.put('3941',-10,y,70,'reddish brown')
    b.put('4032a',-10,-408,70,'pearl gold')
    pole=b.put('3957a',-20,-416,60,'black')
    # A large printed skull-and-crossbones flag; rotated into the sail's display plane.
    m.attach('53912p30',to=pole.bar[0],by=('clip',0),slide=36,orient=spin(UP,90),color='white')
    # A stud-connected, curved-lid treasure chest with gold straps and a front lock.
    b.put('3020',-170,-8,-50,'black')
    b.put('3010',-170,-32,-40,'reddish brown')
    for x in [-200,-180,-160,-140]:
        body=b.put('87087' if x==-180 else '3005',x,-32,-60,'reddish brown')
        if x==-180: m.attach('6141',to=body.open[0],by=('tube',0),color='pearl gold')
    for x in [-190,-150]:
        b.put('30165',x,-56,-50,'reddish brown')
        b.put('3069b',x,-64,-50,'pearl gold')
    
    for x in [6,9]:
        b.put('2489',20*(x+.5),-40,50,'reddish brown')
    # The elevated stern wheel completes the ship silhouette.
    for x in [10,12]: b.put('3004',20*(x+.5),-24,0,'dark red')
    b.put('3020',230,-32,10,'reddish brown')
    b.put('3700',230,-56,0,'reddish brown')
    wheelbase=b.put('3700',230,-80,0,'reddish brown')
    m.attach('4790',to=wheelbase.socket[0],by=('pin',0),orient=spin((1,0,0),90),color='reddish brown')
    # Cast: tall captain, pink-haired striped pirate, and three colorful young dancers.
    cast=[
      ('Captain Blackbeard','973p36','dark red','black','3626cp30','2528a','black',(280,120),False,True,False,-4,-2),
      ('Pink Pearl','973p31','white','bright pink','3626bp40','64807','bright pink',(270,90),False,False,True,0,-2),
      ('Blue Pip','973p32','blue','blue','3626bp07','2543','bright light blue',(280,120),True,False,False,-8,1),
      ('Lime Lou','973p3a','lime','dark green','3626bp05','2544','lime',(270,90),True,False,False,4,0),
      ('Sunny Sam','973p33','bright light orange','dark purple','3626cp8b','2543','dark purple',(270,90),True,False,False,8,-2),
    ]
    for label,t,s,p,h,hat,hc,arms,short,beard,scarf,x,z in cast:
        fig,foot=dancer(label,t,s,p,h,hat,hc,arms,short,beard,scarf)
        m.attach(fig,to=b.stud(20*x,0,20*z),by=foot,orient=ID)
    return m

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=25,el=25,width=1600,height=1100)
