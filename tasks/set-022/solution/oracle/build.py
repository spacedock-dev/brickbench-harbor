"""Last Stop: a connected, minifigure-scale elevated railway rescue diorama."""
from brickagent import Assembly, ID, UP, Pose, move, spin, check, view
import numpy as np

SILVER='metallic silver'
GRAY='light bluish gray'
DARK='dark bluish gray'

def put(a, stem, x, y, z, c, turn=0):
    return a.add(stem, pose=move(x,y,z) @ spin(UP,turn), color=c)

def passenger(i=0):
    a=Assembly('commuter_%02d'%i)
    hip=a.add('3815b',color=['dark blue','dark brown','black','dark bluish gray'][i%4])
    right=a.attach('3816c',to=hip.hinge[0],by=('hinge',0),color=['dark blue','dark brown','black','dark bluish gray'][i%4])
    a.attach('3817c',to=hip.hinge[1],by=('hinge',0),color=['dark blue','dark brown','black','dark bluish gray'][i%4])
    shirt=['973p6j','973pax','973','973','973'][i%5]
    t=a.attach(shirt,to=hip.fixed[1],by=('fixed',0),color=['sand blue','white','dark red','tan','dark green'][i%5])
    for stem,k,angle in [('3818',0,180),('3819',1,180)]:
        arm=a.attach(stem,to=t.hinge[k],by=('hinge',0),yaw=angle,color=['sand blue','white','dark red','tan','dark green'][i%5])
        a.attach('3820',to=arm.hinge[1],by=('hinge',0),color='yellow')
    head=a.attach(['3626cp03','3626cp80','3626bp8h','3626cp8s'][i%4],to=t.pin[0],by=('socket',0),color='yellow')
    a.attach(['3901','43751','3901','42444'][i%4],to=head.open[0],color=['black','reddish brown','dark brown','dark tan'][i%4])
    return a,right.hole[2]

def frame(x,y,z):
    """A proper orientation given orthonormal columns."""
    return Pose(tuple(np.column_stack((x,y,z)).ravel()))

def superhero():
    f=Assembly('Spider_Man__straining_against_the_train')
    hip=f.add('3815b',pose=spin((1,0,0),-15),color='blue')
    foot=None
    for stem,i in [('3816c',0),('3817c',1)]:
        leg=f.attach(stem,to=hip.hinge[i],by=('hinge',0),orient=ID,color='blue')
        if i==0: foot=leg.hole[2]
    torso=f.attach('973pbv',to=hip.fixed[1],by=('fixed',0),color='red')
    hands=[]
    for i in [0,1]:
        side=-1 if i==0 else 1
        upper=f.attach('62691',to=torso.hinge[i],by=('hinge',0),yaw=180,color='red')
        forward=np.array(upper.clip[0].axis)
        outward=np.array([float(side),0,0])
        upper_bar=f.attach('87994',to=upper.clip[0],by=('bar',0),slide=26,orient=frame(outward,forward,np.cross(outward,forward)),color='red')
        elbow=f.attach('11090',to=upper_bar.bar[0],by=('clip',0),slide=-24,orient=frame(np.cross(outward,forward),outward,forward),color='red')
        vertical=np.array([0.,-np.cos(np.radians(20)),np.sin(np.radians(20))])
        forearm=f.attach('87994',to=elbow.clip[1],by=('bar',0),slide=-26,orient=frame(np.cross(outward,vertical),outward,vertical),color='red')
        hand=f.attach('11090',to=forearm.bar[0],by=('clip',0),slide=-24,orient=frame(np.cross(vertical,outward),vertical,outward),color='red')
        hands.append(hand.clip[1])
    f.attach('3626cp20',to=torso.pin[0],by=('socket',0),color='red')
    return f,foot,hands

def web_fan(model,hand,side,building_copy,anchor_refs):
    """Three clamped, straight web strands splay from each wrist into a facade web patch."""
    from scipy.optimize import brentq
    up=-np.array(hand.axis);up/=np.linalg.norm(up)
    z=np.array([0.,0.,1.]);z-=up*np.dot(z,up);z/=np.linalg.norm(z)
    shaft=model.attach('87994',to=hand,by=('bar',0),slide=-26,orient=frame(np.cross(up,z),up,z),color='white')
    origin=np.array(shaft.pose.t)
    across=np.array([float(side),0,0]);across-=up*np.dot(across,up);across/=np.linalg.norm(across)
    back=np.cross(up,across)
    if back[2]<0: back=-back
    for i,(t,stem,total) in enumerate([(14,'76270',361),(34,'57539',401),(54,'76270',361)]):
        joint=origin+t*up
        def ray(theta): return np.cos(theta)*across+np.sin(theta)*back
        theta=brentq(lambda angle:(joint+total*ray(angle))[0]-side*254,0,np.pi/2)
        direction=ray(theta)
        holder=model.attach('11090',to=shaft.bar[0],by=('clip',0),slide=30-t,orient=frame(np.cross(direction,up),direction,up),color='white')
        if stem=='76270':
            normal=np.cross(direction,up)
            model.attach(stem,to=holder.clip[1],by=('bar',0),slide=-166,orient=frame(normal,direction,up),color='white')
        else:
            model.attach(stem,to=holder.clip[1],by=('bar',0),slide=-6,orient=frame(direction,up,np.cross(direction,up)),color='white')
    # A web net, attached through its central bar clip, spreads the load across the masonry.
    wall_connector=building_copy.connector(anchor_refs[-30])
    down=np.array([0.,1.,0.]);normal=np.array([float(side),0,0])
    stem=model.attach('87994',to=wall_connector,by=('post',1),orient=frame(down,normal,np.cross(down,normal)),color='white')
    model.attach('90981',to=stem.bar[0],by=('clip',0),slide=-15,orient=frame(down,normal,np.cross(down,normal)),color='white')


def building(side):
    """Three floors of framed windows, striped stonework, cornice and roof machinery."""
    a=Assembly('west_brownstone' if side<0 else 'east_sandstone')
    cx=side*360
    anchors={}
    wall='dark orange' if side<0 else 'tan'
    trim='tan' if side<0 else 'light bluish gray'
    # Footprint on the shared pavement. Eight by sixteen studs.
    for z in [-80,0,80,160]:
        put(a,'3035',cx,-16,z,DARK) # 8x4 strips
    # perimeter courses, interrupted by windows on the front and inner walls
    for level in range(3):
        bottom=-16-level*128
        for row in range(5):
            top=bottom-24*(row+1)
            # front facade: two paired window openings, each 2 studs wide
            if row in (1,2):
                for dx in [-70,-10,10,70]:
                    put(a,'3005',cx+dx,top,-110,wall)
                if row==1:
                    for dx in [-40,40]:
                        put(a,'60592c01',cx+dx,top-24,-110,'black')
            else:
                if row==0:
                    for dx in range(-70,80,20):
                        h=put(a,'87087' if dx in [-50,30] else '3005',cx+dx,top,-110,trim if dx in [-50,30] else wall)
                        if dx in [-50,30]: a.attach('3069b',to=h.open[0],by=('hole',0),color=trim)
                else:
                    for dx in [-60,-20,20,60]:
                        put(a,'98283' if row==3 else '3004',cx+dx,top,-110,trim if row==4 else wall)
            # inner side, three pairs of windows separated by brick piers
            inner=cx-side*70
            wincenters=[-60,20,100]
            occupied={v+d for v in wincenters for d in [-10,10]}
            for zz in range(-90,190,20):
                if row in (1,2) and zz in occupied: continue
                anchor=level==2 and row==3 and zz==-30
                decorated=level==0 and row==0 and zz in [-90,-10,70,150,170]
                h=put(a,'87087' if decorated or anchor else '3005',inner,top,zz,trim if row==4 else wall,90 if side<0 else 270)
                if anchor: anchors[zz]=h.open[0]
                if level==0 and row==0 and zz in [-90,-10,70,150,170]: a.attach('3070b',to=h.open[0],color=trim)
            if row==1:
                for zz in wincenters:
                    put(a,'60592c01',inner,top-24,zz,'black',90)
            # outer wall and rear wall, staggered bricks for texture
            outer=cx+side*70
            for zz in [-80,-40,0,40,80,120,160]:
                put(a,'98283' if row%2==0 else '3004',outer,top,zz,wall,90)
            if row in (1,2):
                for dx in [-70,-10,10,70]: put(a,'3005',cx+dx,top,190,wall)
                if row==1:
                    for dx in [-40,40]: put(a,'60592c01',cx+dx,top-24,190,'black')
            else:
                for dx in [-60,-20,20,60]: put(a,'98283' if row==3 else '3004',cx+dx,top,190,wall)
        # floor rims bridge piers and the entire perimeter
        for zz in [-80,0,80,160]:
            put(a,'3035',cx,bottom-128,zz,trim)
    # stepped cornice, parapet and contrasting coping
    for zz in range(-100,200,40):
        for dx in [-70,70]:
            put(a,'3004',cx+dx,-424,zz,trim,90)
            put(a,'3069b',cx+dx,-432,zz,GRAY,90)
    for dx in [-40,0,40]:
        for zz in [-110,190]:
            put(a,'3004',cx+dx,-424,zz,trim)
            put(a,'3069b',cx+dx,-432,zz,GRAY)
    for zz in [0,80]:
        put(a,'3001',cx,-424,zz,GRAY)
        put(a,'3020',cx,-432,zz,GRAY)
        for dx in [-20,20]:
            for dz in [-10,10]: put(a,'2412b',cx+dx,-440,zz+dz,DARK)
    return a,anchors

def train():
    a=Assembly('silver_R_line_train')
    # Four hidden attachment towers sit directly on the rail seats.
    for zz in [-70,90]:
        for xx in [-50,50]:
            put(a,'3005',xx,-224,zz,'black')
            put(a,'3005',xx,-248,zz,'black')
            put(a,'3024',xx,-256,zz,'black')
    # Actual axle-mounted flanged rail wheels, with two bogies.
    for zz in [-140,180]:
        mount=put(a,'32064b',-10,-240,zz,'black',90)
        ax=a.attach('3706',to=mount.cross[0],by=('axle',0),orient=ID,color='black')
        for side in [-1,1]:
            a.attach('55423',to=ax.axle[0],by=('cross',0),slide=side*53.75,orient=spin(UP,90 if side<0 else 270),color='black')
        put(a,'3023',-10,-248,zz,'black',90)
        put(a,'3023',-10,-256,zz,'black',90)
    for zz in [-70,90]:
        for xx in [-50,50]: put(a,'3024',xx,-264,zz,'black')
    for zz in [-140,180]: put(a,'3023',-10,-264,zz,'black',90)
    # Strong overlapping 10-wide floor; the split is bridged by wall courses.
    for xx in [-60,60]:
        for zz in [-120,40,200]: put(a,'3035',xx,-272,zz,DARK,90)
    for zz in [-120,40,200]: put(a,'3832' if zz==-120 else '3034',0,-272,-140 if zz==-120 else zz,DARK,90)
    for zz in [0,160]: put(a,'3020',0,-280,zz,DARK)
    # Brushed silver lower flanks and blue transit stripe.
    for side in [-1,1]:
        xx=side*90
        for zz in range(-180,281,40):
            put(a,'3004',xx,-296,zz,SILVER,90)
            put(a,'3023',xx,-304,zz,'dark blue',90)
            put(a,'3023',xx,-312,zz,SILVER,90)
        # Four broad open train windows, allowing faces to read clearly.
        for zz in [-140,-20,100,220]:
            put(a,'4033',xx,-384,zz,SILVER,90)
        for zz in [-190,-90,-70,30,50,150,170,270]:
            for yy in [-336,-360,-384]: put(a,'3005',xx,yy,zz,SILVER)
    # Front: a silver bumper and two panoramic windows behind the hero.
    for xx in range(-70,80,20):
        h=put(a,'87087' if xx in [-70,-50,50,70] else '3005',xx,-296,-190,SILVER)
        if xx in [-70,70]: a.attach('6141',to=h.open[0],by=('tube',0),color='trans clear')
        if xx in [-50,50]: a.attach('2412b',to=h.open[0],by=('hole',0 if xx<0 else 1),color=DARK)
        put(a,'3024',xx,-304,-190,'dark blue')
        put(a,'3024',xx,-312,-190,SILVER)
    for xx in [-40,40]: put(a,'4033',xx,-384,-190,SILVER)
    
    # Front step supports hero's boots, with headlamps and a ribbed pilot.
    step=put(a,'3022',0,-280,-220,DARK)
    # Rear bulkhead and roof rails.
    for xx in range(-70,80,20):
        put(a,'3005',xx,-296,270,SILVER)
        put(a,'3024',xx,-304,270,'dark blue')
        put(a,'3024',xx,-312,270,SILVER)
    for xx in [-40,40]: put(a,'4033',xx,-384,270,SILVER)
    put(a,'3795',0,-392,260,SILVER)
    for side in [-1,1]:
        for zz in range(-180,281,40): put(a,'3023',side*90,-392,zz,SILVER,90)
    for xx in [-60,60]:
        for zz in [-120,40,200]: put(a,'3035',xx,-400,zz,GRAY,90)
    for zz in [-120,40,200]: put(a,'3034',0,-400,zz,GRAY,90)
    put(a,'3795',0,-392,-180,SILVER)
    # Curved silver roof edges; long central ribs and ventilators.
    for zz in range(-180,281,40):
        for side in [-1,1]:
            # two stud deep curved shoulders, slope faces outward
            put(a,'15068',side*80,-400,zz,SILVER,270 if side<0 else 90)
        if zz not in [-140,-100,20,60,180,220]:
            for xx in [-40,0,40]: put(a,'3022' if xx==0 and zz==-180 else '3068b',xx,-408,zz,SILVER)

    for zz in [-120,40,200]:
        put(a,'3795',0,-408,zz,SILVER)
        for xx in [-20,20]:
            holder=put(a,'3022',xx,-416,zz,GRAY)
            for slot in [0,1]: a.attach('2412b',to=holder.stud[slot],by=('hole',0),color=DARK)
    # Route marker over the front windows.
    s=put(a,'87087',-10,-432,-190,SILVER)
    a.attach('3070bp02',to=s.open[0],color='white')
    # Commuters densely occupy the front and both banks of windows.
    for i,(xx,zz,angle) in enumerate([(-50,-150,0),(30,-150,0),(-50,-10,270),(50,-30,90),(-50,110,270),(50,90,90),(-50,230,270),(50,210,90),(-10,-70,0)]):
        f,foot=passenger(i)
        # shift the foot hole (local x=-10,z=-1.25) to an exact floor stud
        # local minifig front points -Z
        orientation=spin(UP,angle)
        target=(xx,-272,zz)
        shift=np.array(target)-np.array(orientation(foot.at))
        a.add(f,pose=move(*shift) @ orientation)
    return a,step

def streetlamp(model,x,z):
    base=put(model,'3022',x,-16,z,'black')
    top=base.stud[0]
    for _ in range(5):
        stem=model.attach('3062b',to=top,by=('tube',0),color='black')
        top=stem.open[0]
    globe=model.attach('3062b',to=top,by=('tube',0),color='trans yellow')
    model.attach('4740',to=globe.open[0],by=('tube',0),color='black')


def build():
    model=Assembly('LAST_STOP__elevated_train_rescue')
    # Fifteen plates establish one level ground; plates above stitch their seams.
    for x in [-320,0,320]:
        for z in [-320,-160,0,160,320]: put(model,'92438',x,0,z,'black')
    for x in [-400,-240,-80,80,240,400]:
        for z in [-320,-160,0,160,320]: put(model,'41539',x,-8,z,DARK)
    for x in [-160,160]:
        for z in [-340,-180,-20,140,300]: put(model,'87079',x,-16,z,DARK)
    for z in [-240,-80,80,240]:
        put(model,'87079',20,-16,z,DARK,90)
    for x in range(-180,181,40):
        for z in range(-380,381,40):
            seam_x=abs(x) in [140,180] and z in [-340,-180,-20,140,300]
            seam_z=x==20 and z in [-260,-220,-100,-60,60,100,220,260]
            footing=abs(x)==100 and any(abs(z-zz)<40 for zz in [-200,-40,120,280])
            if not (seam_x or seam_z or footing or (z==-340 and x in [-20,60])): put(model,'3068b',x,-16,z,DARK)
    rubble=put(model,'3022',-20,-16,-340,DARK)
    chunk=model.attach('3039',to=rubble.stud[0],by=('hole',0),orient=ID,color=GRAY)
    model.attach('85984',to=chunk.stud[0],by=('hole',0),orient=ID,color=DARK)
    timber=put(model,'3022',60,-16,-340,DARK)
    for slot in [0,1]: model.attach('2412b',to=timber.stud[slot],by=('hole',0),orient=ID,color='reddish brown')
    # The pavement under each block is eight studs wide.
    for x in [-360,360]:
        for z in [-320,320]: put(model,'41539',x,-16,z,GRAY)
    for x in [-230,230]:
        for j,z in enumerate(range(-380,381,40)):
            put(model,'3069b',x,-16,z,'white' if j%2==0 else DARK,90)
    for x in [-210,210]:
        for z in range(-380,381,40): put(model,'3069b',x,-16,z,GRAY,90)
    for x in [-460,-420,-380,-340,-300,-260,260,300,340,380,420,460]:
        for z in range(-380,381,40):
            if 280<abs(x)<440 and -120<z<200: continue
            if abs(x)==260 and z==-300: continue
            raised=280<abs(x)<440 and (z<=-260 or z>=260)
            put(model,'3068b',x,-24 if raised else -16,z,'black' if abs(x)==460 else GRAY)
    for side in [-1,1]: streetlamp(model,side*260,-300)
    # Exposed columns and stone footings: a viaduct reaching the damaged end.
    for z in [-200,-40,120,280]:
        for x in [-100,100]:
            put(model,'3020',x,-16,z,DARK,90)
            for k in range(6): put(model,'3003',x,-40-24*k,z,DARK)
            put(model,'3003',x,-184,z,DARK)
    # Deck is 14 studs wide and 30 studs long.
    for z in [-180,-20,140,300]:
        for x in [-80,80]: put(model,'3036',x,-192,z,DARK,90)
        if z!=-180: put(model,'3034',0,-192,z,DARK,90)
    # steel fascia, rivet-like round tiles, and rail sleepers
    for x in [-130,130]:
        for z in range(-230,311,20):
            rivet=(z+230)%80==0
            holder=put(model,'87087' if rivet else '3005',x,-216,z,DARK,90 if x>0 else 270)
            if rivet: model.attach('98138',to=holder.open[0],color=GRAY)
    for z in range(-220,301,40):
        put(model,'3034',0,-200,z,'reddish brown')
    # two rails: tiles except directly under the undercarriage anchor seats.
    for x in [-50,50]:
        for z in range(-210,311,20):
            put(model,'3024',x,-208,z,GRAY)
            if z not in [-110,50]: put(model,'3070b',x,-216,z,SILVER)
            else: put(model,'3024',x,-216,z,GRAY)
    # Broken end: irregular hanging beams and snapped wooden ties.
    for x in [-90,-50,10,70,110]:
        put(model,'3710' if x==10 else '3023',x,-208 if x==10 else -200,-240 if x==10 else -260,'reddish brown',90)
    # Seat the train on the rails, with its nose at the track's broken edge.
    car,step=train()
    car_copy=model.add(car,pose=move(0,-16,-40))
    hero,foot,hands=superhero()
    hero_copy=model.attach(hero,to=car_copy.connector(step.stud[0]),by=foot,orient=ID)
    # City buildings share the paved base and flank both sides of the track.
    for side in [-1,1]:
        block,anchor_refs=building(side)
        placed=model.add(block)
        web_fan(model,hero_copy.connector(hands[0 if side<0 else 1]),side,placed,anchor_refs)
    return model

if __name__=='__main__':
    model=build()
    check(model)
    from pathlib import Path
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=28,el=23,width=1800,height=1200)
