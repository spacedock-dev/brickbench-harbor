"""The Maelstrom: two rival pirate ships on a descending ocean vortex."""
from brickagent import Assembly, ID, UP, Pose, move, spin, check, view, parts
import math

SNOT_SAIL = Pose((0,1,0, 0,0,1, 1,0,0))

def put(a, stem, x=0,y=0,z=0,c='black',r=ID):
    return a.add(stem, pose=move(x,y,z) @ r, color=c)

def pirate(index=0, ghost=False, climbing=False):
    a=Assembly(('Wraith' if ghost else 'Pirate')+str(index)+(' climbing' if climbing else ''))
    hips=a.add('3815b',color='dark brown' if ghost else 'black')
    right=a.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='dark brown' if ghost else 'black')
    a.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='dark brown' if ghost else 'black')
    torso=a.attach(['973p36','973p31','973p33','973p39'][index%4],to=hips.fixed[1],by=('fixed',0),color='tan' if ghost else ['dark red','white','red','dark blue'][index%4])
    hands=[]
    for stem, shoulder, swing in [('3818',0,220 if climbing else 135),('3819',1,235 if climbing else 225)]:
        arm=a.attach(stem,to=torso.hinge[shoulder],by=('hinge',0),yaw=swing,color='tan' if ghost else ['dark red','white','red','dark blue'][index%4])
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='light bluish gray' if ghost else 'yellow'))
    head=a.attach('3626cp30' if index%3==0 else '3626bpa3',to=torso.pin[0],by=('socket',0),color='light bluish gray' if ghost else 'yellow')
    a.attach('2544' if index%2 else '2528a',to=head.open[0],color='dark brown' if ghost else 'black')
    if not climbing and index in (0,2):
        a.attach('2530',to=hands[0].clip[0],by=('bar',0),color='light bluish gray')
    return a, right.hole[2], hands[0].clip[0]

def sail(label, width=12, height=10, ghost=False):
    """Smooth shaped cloth, staggered backing ribs, wooden yards and torn hems."""
    a=Assembly(label)
    cloth='tan' if ghost else 'black'
    rows=height//2
    rowparts={2:'3022',4:'3020',6:'3795',8:'3034',10:'3832',12:'2445'}
    for j in range(rows):
        w=width-4 if j==0 else (width-2 if j==rows-1 else width)
        if ghost and j==rows-1:w=width-4
        offset=20 if ghost and j==rows-1 else 0
        z=(j-(rows-1)/2)*40
        backing=put(a,rowparts[w],offset,8,z,cloth)
        for i in range(w//2):
            x=offset+(i-(w//2-1)/2)*40
            if ghost and j==rows-1:
                put(a,'3069b',x,0,z-10,cloth)
                if i%2==0:
                    put(a,'3069b',x-10,0,z+20,cloth,spin(UP,90))
                    put(a,'3070b',x+10,0,z+10,cloth)
            else:
                put(a,'3068b',x,0,z,'dark tan' if ghost and (i+j)%8==0 else cloth)
        # Spars extend past the shoulders of each sail.
        if j==0:
            put(a,'60479' if width==12 else '3460',0,8,z-30,'dark brown' if ghost else 'reddish brown')
    ribs=[]
    for j in range(rows-1):
        x=-10 if j%2==0 else 10
        z=(j-(rows-1)/2)*40+(0 if j==0 else 20)
        rib=put(a,'3710',x,16,z,cloth,spin(UP,90))
        ribs.append(rib)
    anchor=min((h for r in ribs for h in r.hole),key=lambda h:h.at[0]**2+h.at[2]**2)
    return a,anchor

def ship(ghost=False):
    a=Assembly('The Drowned Mariner' if ghost else 'The Black Tempest')
    hull='dark brown' if ghost else 'black'
    trim='dark tan' if ghost else 'pearl gold'
    # Keel: continuous plates across the hull, overlapped by transverse ribs.
    for x in (-200,):
        put(a,'3035',x,40,0,hull)
    put(a,'3031',160,40,0,hull)
    put(a,'3031',240,40,0,hull)
    put(a,'3031',-80,40,0,hull)
    for z in (-30,30):put(a,'3710',0,40,z,hull)
    # Lower outward-sloping hull sides, six studs across amidships.
    for x in range(-220,261,40):
        for z in (-10,10):
            if (x,z)!=(20,10) and x!=60:put(a,'3004',x,16,z,hull)
        put(a,'3660b',x,16,-30,hull)
        if x not in (60,100):put(a,'3660b',x,16,30,hull,spin(UP,180))
    # Bow narrows to a knife edge.
    for x in (-260,300):
        put(a,'3003',x,16,0,hull)
    # Two timber courses give the ship a substantial, tapered hull below its deck.
    for yy in (-8,-32):
        for xx in (-220,-140,-60,20,100,180):
            for zz in (-40,0,40):
                if ghost and yy==-8 and zz:
                    # Dense, irregular mineral crust down at the old ship's waterline.
                    sign=1 if zz>0 else -1
                    put(a,'3010',xx,yy,sign*30,hull)
                    for ox in (-30,-10,10,30):
                        p=put(a,'87087' if ox in (-30,10) else '3005',xx+ox,yy,sign*50,hull,spin(UP,180) if sign>0 else ID)
                        if ox in (-30,10):
                            shell=a.attach('6141',to=p.open[0],by=('tube',0),color='white' if xx%160 else 'tan')
                            a.attach('98138',to=shell.stud[0],by=('tube',0),color='light bluish gray' if ox<0 else 'tan')
                else:put(a,'3001',xx,yy,zz,hull)
        for xx in (260,300):put(a,'3003',xx,yy,0,hull)
    # Tapered upper hull. Pair interior bricks; side studs carry crust and shrouds.
    shrouds={}
    def breadth(x):
        return 2 if x < -250 else (4 if x<=210 else (3 if x==230 else (2 if x<=270 else 1)))
    for x in range(-270,311,40):
        for z in range(-70,71,20):
            available=[xx for xx in (x,x+20) if xx<=310 and abs(z)<breadth(xx)*20]
            special=lambda xx: (z==-70 and xx in (-70,170)) or (ghost and abs(z)==breadth(xx)*20-10 and xx%60==30)
            if x==290:
                if available:put(a,'3040b',290,-56,z,hull,spin(UP,90))
            elif len(available)==2 and not any(special(xx) for xx in available):
                put(a,'3004',x+10,-56,z,hull if not ghost or (x+z)%80 else 'olive green')
            else:
                for xx in available:
                    if special(xx):
                        p=put(a,'87087',xx,-56,z,hull,ID if z<0 else spin(UP,180))
                        if z==-70 and xx in (-70,170):shrouds[xx]=p
                        elif ghost:
                            b=a.attach('6141',to=p.open[0],by=('tube',0),color='light bluish gray')
                            if xx%120==30:a.attach('98138',to=b.stud[0],by=('tube',0),color='tan')
                    else:put(a,'3005',xx,-56,z,hull)
    # Deck plates bridge the dense hull courses.
    deck=[]
    for x in (-220,-140,-60,20,100,180):
        for z in (-40,40):
            deck.append(put(a,'3031',x,-64,z,'reddish brown' if ghost else 'dark tan'))
    for x,z,w in [(-280,-20,2),(-280,20,2),(260,-20,2),(260,20,2),(300,0,2)]:
        deck.append(put(a,'3022',x,-64,z,'dark tan' if ghost else 'reddish brown'))
    deck.append(put(a,'3666',230,-64,0,'dark tan',spin(UP,90)))
    deck.append(put(a,'3710',280,-72,-10,'reddish brown'))
    deck.append(put(a,'3710',280,-72,10,'reddish brown'))
    def stud(x,z):
        return min((s for p in deck for s in p.stud),key=lambda s:(s.at[0]-x)**2+(s.at[2]-z)**2+s.at[1]*0.0001)
    # A gold / aged rim along the entire rail line.
    for z in (70,):
        for x in range(-150,211,40):
            put(a,'3023',x+10,-72,z,trim)
    # Cannons: the inner-facing battery is prominently spaced between the masts.
    for x in (-40,60,240):
        a.attach('2527c01',to=stud(x-10,50),by=('hole',0),orient=spin(UP,180),color='dark bluish gray' if ghost else 'black')
    # Outer railing in four-stud spans, with a few battle gaps on the old ship.
    for x in (-70,50,170):
        if ghost and x==20: continue
        a.attach('4873',to=stud(x-50,-70),by=('tube',0),color='dark brown' if ghost else 'black')
    # Forecastle and captain's gallery, raised at the stern.
    for x in (-260,-220,-180):
        for z in (-40,0,40):
            put(a,'3003',x,-88,z,hull)
    for x in (-260,-220,-180):
        for z in (-40,0,40):
            put(a,'3022',x,-96,z,'dark tan' if ghost else 'reddish brown')
    # Gallery windows and hanging lanterns.
    for z in (-70,70):
        for x in (-230,-190):
            p=put(a,'87087',x,-88,z,hull,ID if z<0 else spin(UP,180))
            a.attach('3069b',to=p.open[0],by=('hole',0),color='trans yellow' if not ghost else 'trans green')
    # Two tall masts, with two square sails and a crows-nest each.
    for mi,mx in enumerate((-120,120)):
        prev=None
        for k in range(20):
            y=-88-24*k
            if k in (8,17):
                # side-stud blocks at the sail attachment heights
                for xx in (-10,10):
                    for zz in (-10,10):
                        side=-10 if ghost else 10
                        p=put(a,'87087' if xx==side and zz==-10 else '3005',mx+xx,y,zz,'dark brown',spin(UP,-90 if ghost else 90))
                        if xx==side and zz==-10:
                            sa,anchor=sail(('Pale' if ghost else 'Black')+str(mi)+'_'+str(k),width=12 if k==8 else 8,height=10 if k==8 else 6,ghost=ghost)
                            clothpose=(SNOT_SAIL if ghost else spin(UP,180) @ SNOT_SAIL) @ (spin(UP, 7 if mi==0 else -8) if ghost else ID)
                            # Cloth angles are around its stud axis, so obey the joint freedom.
                            a.attach(sa,to=p.open[0],by=anchor,orient=clothpose)
            else:
                prev=put(a,'3941',mx,y,0,'dark brown' if ghost else 'reddish brown')
        # Round lookout platform at the upper mast tip.
        top=-64-24*20
        platform=put(a,'3022',mx,top-8,0,hull)
        pole=put(a,'3062b',mx-10,top-32,-10,hull)
        flagpole=a.attach('30374',to=pole.clip[0],by=('bar',0),orient=ID,slide=40,color=hull)
        a.attach('2335p30',to=flagpole.bar[0],by=('clip',0),orient=ID,slide=24,color='dark tan' if ghost else 'black')
    # Shrouds are clipped to the exterior hull, beyond the deck and gun carriages.
    for mi,mx in enumerate((-120,120)):
        spacer=shrouds[mx+50].open[0]
        for _ in range(3):
            panel=a.attach('6141',to=spacer,by=('tube',0),orient=spin((1,0,0),90),color=hull)
            spacer=panel.stud[0]
        holder=a.attach('4085c',to=spacer,by=('hole',0),orient=spin((1,0,0),90) @ spin(UP,180),color=hull)
        net=a.attach('6057',to=holder.clip[0],by=('bar',5),orient=spin(UP,-90) @ spin((1,0,0),-105 if ghost else -75),color='dark brown' if ghost else 'black')
        fig,foot,hand=pirate(5+mi,ghost,True)
        a.attach(fig,to=net.bar[30+2*mi],by=hand,yaw=0)
    # Crew crowd the rail and raised quarterdeck.
    for i,(x,z,y,angle) in enumerate([(-220,-10,-96,0),(-120,-50,-64,0),(0,-50,-64,0),(120,-50,-64,0),(260,-10,-64,0)]):
        fig,foot,hand=pirate(i,ghost)
        if y==-64:
            a.attach(fig,to=stud(x-10,z),by=foot,orient=spin(UP,angle))
        else:
            put(a,fig,x,y-40,z+1.25,'black',spin(UP,angle))
    bow=a.attach('87087',to=stud(310,10),by=('hole',0),orient=spin(UP,90),color=hull)
    a.attach('30374',to=bow.clip[0],by=('bar',0),orient=spin((0,0,1),-90),slide=40,color='dark brown' if ghost else 'reddish brown')
    # A friction ball underneath the keel carries the dramatic display angle.
    mount=put(a,'14418',0,40,10,hull)
    return a,mount.ball[0]

def ocean():
    a=Assembly('Spiralling ocean')
    cells={}
    for x in range(-640,641,80):
        for z in range(-640,641,80):
            r=math.hypot(x,z)
            if r>660: continue
            floor=put(a,'3031',x,0,z,'black')
            cells[x,z]=floor
    # Plates below the floor bind adjacent panels without intersecting one another.
    for x,z in cells:
        if (x+80,z) in cells:put(a,'3022',x+40,8,z,'black')
        if x==0 and (x,z+80) in cells:put(a,'3022',x,8,z+40,'black')
    surfaces={}
    for (x,z),floor in cells.items():
        r=math.hypot(x,z)
        k=0 if r<110 else min(6,max(1,math.ceil((r-110)/100)))
        level=0
        while level<k-1:
            height=3 if k-1-level>=3 else 1
            level+=height
            put(a,'30145' if height==3 else '3003',x,-24*level,z,'dark blue')
        if k:
            for dz in (-20,20):put(a,'3001',x,-24*k,z+dz,'dark blue')
        surfaces[x,z]=put(a,'3031',x,-24*k-8,z,'black' if k==0 else ('dark blue' if r<280 else 'blue'))
    # Continuous blue rim encloses the hidden pillars beneath the ocean.
    wall={}
    for x,z in cells:
        k=min(6,max(1,math.ceil((math.hypot(x,z)-110)/100)))
        for dx,dz in ((80,0),(-80,0),(0,80),(0,-80)):
            if (x+dx,z+dz) in cells:continue
            for t in (-30,-10,10,30):
                point=(x+(30 if dx>0 else -30) if dx else x+t,
                       z+(30 if dz>0 else -30) if dz else z+t)
                wall[point]=k-1
    while wall:
        x,z=min(wall);h=wall[x,z]
        axis=(1,0) if wall.get((x+20,z))==h else (0,1)
        count=2 if wall.get((x+20*axis[0],z+20*axis[1]))==h else 1
        for i in range(count):del wall[x+20*i*axis[0],z+20*i*axis[1]]
        xx=x+10*(count-1)*axis[0];zz=z+10*(count-1)*axis[1]
        rotation=ID if axis[0] else spin(UP,90)
        if h==5:
            put(a,'2454b' if count==2 else '2453b',xx,-120,zz,'blue',rotation)
        else:
            for level in range(h):put(a,'3004' if count==2 else '3005',xx,-24*(level+1),zz,'blue',rotation)
    def water_stud(x,z):
        cell=(80*round(x/80),80*round(z/80))
        if cell not in surfaces:return None
        return surfaces[cell].stud.near((x,0,z))
    foam=set();glints=set()
    for phase,target in [(0,foam),(math.pi,foam),(1.0,glints)]:
        for n in range(560):
            t=n/559
            radius=115+515*t
            theta=phase+math.pi*5.0*t
            x=20*round((radius*math.cos(theta)-10)/20)+10
            z=20*round((radius*math.sin(theta)-10)/20)+10
            if water_stud(x,z) and not ((40<x<120 and -520<z<-440) or (-100<x<-20 and 460<z<540)):target.add((x,z))
    for x,z in sorted(foam):
        p=water_stud(x,z)
        a.attach('98138',to=p,by=('tube',0),color='white')
    glints={pt for pt in glints if (pt[0]+pt[1])%60!=0}
    for x,z in sorted(glints-foam):
        p=water_stud(x,z)
        a.attach('6141',to=p,by=('tube',0),color='medium azure')
    # Smooth two-stud water patches between the churning foam streaks.
    for x,z in cells:
        r=math.hypot(x,z)
        for dx in (-20,20):
            for dz in (-20,20):
                sq={(x+dx+i,z+dz+j) for i in (-10,10) for j in (-10,10)}
                if sq & (foam|glints) or ((x,z) in ((80,-480),(-80,480))):continue
                if r<110:col='black'
                elif r<280:col='dark blue'
                elif (x+z+dx+dz)%80==0:continue
                else:col='blue' if (x+z+dx+dz)%160 else 'dark azure'
                a.attach('3068b',to=water_stud(x+dx-10,z+dz-10),by=('hole',0),color=col)
    return a,surfaces

def build():
    scene=Assembly('MAELSTROM — Duel at the Abyss')
    sea,surfaces=ocean()
    sea_occ=scene.add(sea)
    for ghost,z,yaw in [(False,-480,0),(True,480,180)]:
        ship_def,anchor=ship(ghost)
        surface=surfaces[-80 if ghost else 80,z]
        tower=Assembly('Hidden ship cradle '+str(ghost))
        root=tower.add('3003',color='dark blue')
        # Two brick heights clear the rising water beneath the bow and stern.
        upper=tower.attach('3003',to=root.stud[0],by=('hole',0),color='dark blue')
        ball=tower.attach('22890',to=upper.stud[0],by=('hole',0),orient=ID if ghost else spin(UP,180),color='dark blue')
        target=surface.stud.near((-70 if ghost else 70,0,z+10 if ghost else z-10))
        pillar=scene.attach(tower,to=sea_occ.connector(target),by=root.hole[0])
        scene.attach(ship_def,to=pillar.connector(ball.ball[0]),by=anchor,orient=spin(UP,yaw) @ spin((1,0,0),-22))
    return scene

if __name__=='__main__':
    model=build()
    print('Piece count:',len(parts(model)))
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=30,el=42,width=1800,height=1300)
    view(model,'/work/back.png',az=210,el=35,width=1800,height=1300)
