"""The Last Page — a cliffside timber library. Native coordinates are LDraw LDU."""
from math import atan2, degrees
from random import Random
from functools import lru_cache
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, compatible, parts, check, view

X, Y, Z = (1,0,0), (0,1,0), (0,0,1)

@lru_cache(None)
def native(stem, kind):
    return connectors(stem,kind)

def key(p):
    return tuple(round(v,6) for v in p)

class Builder:
    """Seat grid masonry using actual connector coordinates, including rotated parts."""
    def __init__(self, assembly):
        self.a=assembly
        self.studs={}
    def register(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                self.studs[key(c.at)]=c
        return p
    def put(self,stem,x,y,z,color,rot=ID):
        pose=move(x,y,z) @ rot
        p=None
        for typ in ('hole','tube'):
            for i,c in enumerate(native(stem,typ)):
                target=self.studs.get(key(pose(c.at)))
                if target is not None and compatible(target,c):
                    p=self.a.attach(stem,to=target,by=(typ,i),orient=rot,color=color)
                    if max(abs(a-b) for a,b in zip(p.pose.t,pose.t))>1e-6:
                        raise ValueError(f'Unexpected seat {stem} {p.pose.t} != {pose.t}')
                    break
            if p is not None:break
        if p is None:p=self.a.add(stem,pose=pose,color=color)
        return self.register(p)
    def rect(self,stem,x0,z0,nx,nz,y,color):
        return self.put(stem,20*(x0+(nx-1)/2),y,20*(z0+(nz-1)/2),color)

BRICKS={1:'3005',2:'3004',3:'3622',4:'3010',6:'3009',8:'3008'}
TILES={1:'3070b',2:'3069b',3:'63864',4:'2431',6:'6636',8:'4162'}



def librarian_figure():
    fig=Assembly('The keeper of the cliffside library')
    hips=fig.add('3815b',color='dark brown')
    right=fig.attach('3816',to=hips.hinge[0],by=('hinge',0),color='dark brown')
    fig.attach('3817',to=hips.hinge[1],by=('hinge',0),color='dark brown')
    torso=fig.attach('973p9c',to=hips.fixed[1],by=('fixed',0),color='dark tan')
    for arm,index,angle in [('3818',0,215),('3819',1,235)]:
        a=fig.attach(arm,to=torso.hinge[index],by=('hinge',0),yaw=angle,color='dark tan')
        fig.attach('3820',to=a.hinge[1],by=('hinge',0),color='yellow')
    head=fig.attach('3626bp0e',to=torso.pin[0],by=('socket',0),yaw=-10,color='yellow')
    fig.attach('61183',to=head.open[0],by=('tube',0),color='light bluish gray')
    return fig,right.hole[2]

def build():
    rng=Random(47)
    model=Assembly('The Last Page - Cliffside Library')
    b=Builder(model)
    # A double-layered 48 x 32 stud ocean plinth, cross-bonded at every seam.
    for sx in (-24,-8,8):
        for sz in (-16,0):b.rect('91405',sx,sz,16,16,0,'black')
    for sx in range(-24,24,8):b.rect('3035',sx,-2,8,4,-8,'dark blue')
    for sz in range(-16,16,2):
        if sz in (-2,0):continue
        for sx,n in [(-24,8),(-16,16),(0,16),(16,8)]:
            b.rect('4282' if n==16 else '3034',sx,sz,n,2,-8,'dark blue')

    # Tall jointed timber piers; the three tiers are 8-stud socket spans.
    # 6-8-10 triangles give exact two-ended diagonal connections.
    pier=[]
    for side in (-1,1):
        row=[]
        for xx in (10,170,330):
            foot=b.put('3700',xx,-32,side*100,'dark brown')
            pin=model.attach('2780',to=foot.socket[0],by=('pin',0),align=(X,(0,0,side)),color='black')
            tiers=[]
            beam=model.attach('40490',to=pin.pin[1],by=('socket',0),orient=spin(X,90),color='dark brown')
            tiers.append(beam)
            for tier,sgn in [(1,side),(2,-side)]:
                p=model.attach('2780',to=beam.socket[-1],by=('pin',0),align=(X,(0,0,sgn)),color='black')
                beam=model.attach('40490',to=p.pin[1],by=('socket',0),orient=spin(X,90),color='dark brown')
                tiers.append(beam)
            p=model.attach('2780',to=beam.socket[-1],by=('pin',0),align=(X,(0,0,-side)),color='black')
            cap=model.attach('3700',to=p.pin[1],by=('socket',0),orient=ID,color='dark brown')
            b.register(cap)
            row.append(tiers)
        pier.append(row)
    # Cross braces stop one hole short of each vertical joint, leaving room for its collar.
    contacts=[]
    angle=degrees(atan2(160,120))
    for side,row in zip((-1,1),pier):
        pins={}
        def node_pin(column,tier,index):
            node=(column,tier,index)
            if node not in pins:
                pins[node]=model.attach('6558',to=row[column][tier].socket[index],by=('pin',0),align=(X,(0,0,side)),color='black')
            return pins[node]
        for j in range(2):
            for tier in range(3):
                for start,end,offset,theta in [(1,7,0,angle),(7,1,-20,180-angle)]:
                    p=node_pin(j,tier,start)
                    brace=model.attach('32525',to=p.pin[1],by=('socket',0),orient=spin(Z,theta) @ spin(X,90),slide=offset,color='reddish brown')
                    q=node_pin(j+1,tier,end)
                    contacts.append((brace.socket[-1],q.pin[1]))
    toes={(x,z) for x in (-22,-21,-18,-17,-14,-13,-10,-9) for z in (-11,-10,-9)}
    foam={(x,-12+(x%3==0)) for x in range(-23,-8)} | {(-7,z) for z in range(-8,8,2)}
    # Ocean: long flat streaks alternate blues; small white crests wrap the rocks.
    feet={(x,z) for x in (0,1,8,9,16,17) for z in (-6,-5,5,6)}
    for sz in range(-16,16):
        sx=-24
        while sx<24:
            if (-23<=sx<=-8 and -8<=sz<=7) or (sx,sz) in feet or (sx,sz) in toes:
                sx+=1;continue
            if (sx,sz) in foam:
                b.put('98138',sx*20,-16,sz*20,'white');sx+=1;continue
            candidates=[n for n in (2,4,6) if sx+n<=24 and all(not(-23<=u<=-8 and -8<=sz<=7) and (u,sz) not in feet and (u,sz) not in toes and (u,sz) not in foam for u in range(sx,sx+n))]
            n=rng.choice(candidates) if candidates else 1
            c=rng.choices(['dark blue','blue','dark turquoise','medium azure'],[65,17,15,3])[0]
            b.rect(TILES[n],sx,sz,n,1,-16,c)
            sx+=n
    # Gray strata: staggered solid masonry with broken sloping faces.
    rock_mounts=[]
    facets={5:[(-22,'3037'),(-15,'3298')],8:[(-20,'3678b'),(-11,'3678b')],11:[(-23,'3298'),(-17,'3037')],14:[(-20,'3678b'),(-11,'3298')],17:[(-23,'3037'),(-15,'3678b')],19:[(-18,'3298')]}
    back_facets={3:[(-20,'3037'),(-12,'3298')],7:[(-22,'3678b'),(-15,'3298')],11:[(-19,'3037'),(-11,'3678b')],15:[(-23,'3298'),(-16,'3678b')]}
    for course in range(20):
        yy=-32-24*course
        for zz in range(-8,8,2):
            if zz==-8 and course in facets:
                anchors=dict(facets[course])
                for ux in range(-23,-7):
                    h=b.put('87087' if ux in anchors else '3005',ux*20,yy,-160,'dark bluish gray')
                    if ux in anchors:rock_mounts.append((anchors[ux],h,spin(X,90)))
                for ux in (-23,-19,-15,-11):b.rect('3010',ux,-7,4,1,yy,'dark bluish gray')
                continue
            if zz==6 and course in back_facets:
                anchors=dict(back_facets[course])
                for ux in range(-23,-7):
                    h=b.put('87087' if ux in anchors else '3005',ux*20,yy,140,'dark bluish gray',spin(UP,180))
                    if ux in anchors:rock_mounts.append((anchors[ux],h,spin(X,-90)))
                for ux in (-23,-19,-15,-11):b.rect('3010',ux,6,4,1,yy,'dark bluish gray')
                continue
            xx=-23
            while xx<=-8:
                remaining=-7-xx
                n=min(remaining,rng.choice([2,3,4]))
                if n==1:stem='3004'; nx,nz=1,2;rot=spin(UP,90)
                else:stem={2:'3003',3:'3002',4:'3001'}[n];nx,nz=n,2;rot=ID
                cc=rng.choices(['dark bluish gray','light bluish gray','dark gray','sand blue'],[58,32,7,3])[0]
                if xx+n==-7 and n>=3 and course%4 in (1,2):
                    # High studs on the landward end, nose over the drop.
                    if n==4:
                        b.put('3004',xx*20,yy,(zz+.5)*20,cc,spin(UP,90))
                        xx+=1;n=3
                    b.put('3298',xx*20,yy,(zz+.5)*20,cc,spin(UP,90))
                else:
                    b.put(stem,(xx+(nx-1)/2)*20,yy,(zz+(nz-1)/2)*20,cc,rot)
                xx+=n
    for i,(stem,h,orient) in enumerate(rock_mounts):
        index=2 if stem=='3298' else 1
        shade='light bluish gray' if i%3 else 'dark bluish gray'
        face=model.attach(stem,to=h.open[0],by=('hole',index),orient=orient,color=shade)
        model.attach('2431' if stem=='3037' else '3069b',to=face.stud[0],by=('hole',0),orient=orient,color=shade)
    for xx in (-22,-18,-14,-10):
        b.put('3298',(xx+.5)*20,-32,-180,'dark bluish gray')
        b.put('3678b',(xx+.5)*20,-80,-180,'light bluish gray')
    # Cliff top and narrow strip of wind-scoured turf.
    for zz in range(-8,8):
        for xx in (-23,-19,-15,-11):
            if xx==-11 and zz in (-5,5):
                b.put('3024',xx*20,-496,zz*20,'dark tan')
            else:b.rect('3710',xx,zz,4,1,-496,'dark tan')
    grass={(-22,-7),(-21,5),(-14,-7),(-22,1),(-17,7)}
    bird=(-20,-4)
    for zz in range(-8,8):
        for xx in range(-23,-10,2):
            n=min(2,-10-xx)
            if any((u,zz) in grass or (u,zz)==bird for u in range(xx,xx+n)):
                for u in range(xx,xx+n):
                    if (u,zz) in grass or (u,zz)==bird:continue
                    b.put('3070b',u*20,-504,zz*20,'dark tan')
            else:b.rect(TILES[n],xx,zz,n,1,-504,rng.choice(['dark tan','dark tan','olive green','tan']))
    for xx,zz in sorted(grass):b.put('15279',xx*20,-496,zz*20,'olive green')
    perch=b.put('6141',bird[0]*20,-504,bird[1]*20,'dark tan')
    model.attach('12891',to=perch.stud[0],by=('tube',0),orient=spin(UP,30),color='white')
    # Two transverse foundation rails embedded in the cliff, plus a fully bonded deck.
    for zz in (-5,5):
        for xx in range(-10,22):
            if xx in (0,1,8,9,16,17):continue
            b.put('3005',xx*20,-512,zz*20,'dark brown')
    # Floor 32 x 14, aligned to the cap studs at y=-512.
    for zz in (-7,-1,5):
        nz=6 if zz!=5 else 2
        for xx in (-10,6):
            b.rect('3027' if nz==6 else '4282',xx,zz,16,nz,-520,'reddish brown')
    # Planked open floor; leave the studs needed by furniture and walls uncovered.
    # House envelope: x=-10..20, z=-6..6. The near library wall is deliberately open.
    wallcells={(x,6) for x in range(-10,21)} | {(x,z) for x in (-10,20) for z in range(-6,7)}
    furniture={(x,z) for x in range(-6,18) for z in (4,5)}
    furniture|={(x,z) for x in range(4,9) for z in range(-3,0)}
    furniture|={(x,z) for x in range(-7,-2) for z in range(-3,1)}
    furniture|={(x,-4) for x in (13,14)} | {(0,-3)}
    for zz in range(-7,7):
        xx=-10
        while xx<22:
            if (xx,zz) in wallcells or (xx,zz) in furniture:xx+=1;continue
            opts=[n for n in (2,4) if xx+n<=22 and all((u,zz) not in wallcells and (u,zz) not in furniture for u in range(xx,xx+n))]
            n=rng.choice(opts) if opts else 1
            b.rect(TILES[n],xx,zz,n,1,-528,rng.choice(['dark tan','tan','reddish brown','dark tan']))
            xx+=n
    # Rear plank wall: bookcases sit in front of its lower half.
    for k in range(8):
        xx=-10
        while xx<21:
            n=min(4,21-xx)
            b.rect('30137' if n==4 else BRICKS[n],xx,6,n,1,-544-24*k,rng.choice(['dark tan','dark tan','reddish brown','tan']))
            xx+=n
    # Landward end, weathered timber with a small entrance opening.
    for k in range(8):
        for zz in range(-6,6):
            if -1<=zz<=1 and k<6:continue
            if k==6 and -2<=zz<=3:continue
            if k in (1,5) and zz in (-5,-2,3):
                h=b.put('87087',-200,-544-24*k,zz*20,'dark tan',spin(UP,-90))
                model.attach('2431p03',to=h.open[0],by=('hole',0),orient=spin(Z,-90),color='dark tan')
            else:b.put('3005',-200,-544-24*k,zz*20,'dark tan')
    b.put('3009',-200,-688,10,'dark brown',spin(UP,90))
    # Outward gable: two tall windows separated by thin wooden uprights.
    for zz in (-5,1):
        for dz in range(4):b.put('3005',400,-544,(zz+dz)*20,'reddish brown')
        b.put('6160c01',400,-688,(zz+1.5)*20,'dark brown',spin(UP,90))
        b.put('30137',400,-712,(zz+1.5)*20,'dark tan',spin(UP,90))
    for zz in (-6,-1,0,5):
        for k in range(8):
            if k in (1,5):
                holder=b.put('87087',400,-544-24*k,zz*20,'dark brown',spin(UP,90))
                model.attach('2431p03' if k==1 else '63864p04',to=holder.open[0],by=('hole',3 if k==1 else 2),orient=spin(Z,90),color='dark tan')
            else:b.put('3005',400,-544-24*k,zz*20,'dark brown')
    # Stepped timber gables, with a single peak stud for the ridge.
    for xx in (-10,20):
        for k in range(6):
            half=max(0,5-k)
            for zz in range(-half,half+1):b.put('3005',xx*20,-736-24*k,zz*20,'dark tan')
    # Steep 45-degree LEGO slopes form a 50-degree architectural pitch in LDraw units.
    # Each higher course seats on the high row of the slope beneath it.
    for xx in (-10,-2,6,14):b.rect('3460',xx,6,8,1,-720,'dark brown')
    b.rect('3460',-10,-6,8,1,-720,'dark brown')
    b.rect('3710',18,-6,4,1,-720,'dark brown')
    for course in range(6):
        for xx in range(-10,22,4):
            b.put('3037',(xx+1.5)*20,-744-24*course,(6-course)*20,
                  'dark blue' if (xx//4+course)%7 else 'sand blue',spin(UP,180))
        for xx in (-10,-6,18):
            b.put('3037',(xx+1.5)*20,-744-24*course,(-6+course)*20,
                  'dark blue' if (xx//4+course)%7 else 'sand blue')
    # Bonded central timber ridge and double slopes bridge the cutaway.
    for xx in (-10,6):b.rect('4282',xx,0,16,2,-872,'dark brown')
    for xx in (-10,-6,-2,2,6,10,14,18):
        b.put('3041',xx*20+30,-896,10,'dark blue')
    # Three wall-wide bookcases with 54 individually colored book spines.
    palette=['dark red','dark green','dark blue','reddish brown','tan','sand blue','black','dark orange']
    for case,xx in enumerate((-6,2,10)):
        for tier in range(4):
            shelf=-528-56*tier
            b.rect('3034',xx,4,8,2,shelf,'reddish brown')
            if tier==3:continue
            for edge in (xx,xx+7):
                for k in (1,2):b.put('3004',edge*20,shelf-24*k,90,'dark brown',spin(UP,90))
            for j in range(1,7):
                cc=palette[(j*3+tier*2+case)%len(palette)]
                holder=b.put('87087',(xx+j)*20,shelf-24,100,cc)
                for k in range(1,1+(j+tier)%3):b.put('3024',(xx+j)*20,shelf-24-8*k,100,cc if k==1 else 'tan')
                model.attach('3069b',to=holder.open[0],by=('hole',2),orient=spin(Z,90) @ spin(X,90),color=cc)
    # A reading table, a mug and a printed nautical chart, all seated on the open floor.
    for xx in (4,8):
        for zz in (-3,-1):
            b.put('3062b',xx*20,-544,zz*20,'dark brown')
            b.put('3062b',xx*20,-568,zz*20,'dark brown')
    for zz in (-3,-2,-1):
        b.rect('3710',4,zz,4,1,-576,'reddish brown')
        b.put('3024',160,-576,zz*20,'reddish brown')
    b.rect('3020',4,-3,4,2,-584,'dark tan')
    b.put('3023',160,-584,-50,'dark tan',spin(UP,90))
    b.rect('3710',4,-1,4,1,-584,'dark tan')
    b.put('3024',160,-584,-20,'dark tan')
    b.put('3068bp32',110,-592,-50,'tan')
    b.put('3899',160,-608,-40,'white',spin(UP,-90))
    b.put('3023',80,-592,-30,'dark green',spin(UP,90))
    b.put('3023',80,-600,-30,'tan',spin(UP,90))
    b.put('3069b',80,-608,-30,'dark green',spin(UP,90))
    for xx,zz in [(4,-3),(7,-3),(8,-3),(7,-2),(5,-1),(6,-1),(7,-1),(8,-1)]:
        b.put('3070b',xx*20,-592,zz*20,'dark tan')
    # Armchair and a warm brass floor lamp in the landward reading nook.
    b.rect('3003',-5,-2,2,2,-544,'dark red')
    b.rect('4079',-5,-2,2,2,-552,'dark red')
    for xx in (-6,-3):
        b.put('3004',xx*20,-544,-30,'dark red',spin(UP,90))
        b.put('3023',xx*20,-552,-30,'dark red',spin(UP,90))
        b.put('3069b',xx*20,-560,-30,'reddish brown',spin(UP,90))
    for xx in range(-7,-2):
        for zz in (-3,0):b.put('3070b',xx*20,-528,zz*20,'dark orange' if xx%2 else 'dark red')
    b.put('6141',0,-528,-60,'black')
    for yy in (-552,-576,-600):b.put('3062b',0,yy,-60,'pearl gold')
    b.put('3942c',0,-648,-60,'tan')
    b.put('98138',0,-656,-60,'pearl gold')
    librarian,sole=librarian_figure()
    model.attach(librarian,to=b.studs[key((260,-520,-80))],by=sole,orient=ID)
    model.required_contacts=contacts
    return model

if __name__=='__main__':
    model=build()
    check(model,contacts=model.required_contacts)
    assert 400 <= len(parts(model)) <= 4000
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=35,el=22,width=1800,height=1400)
    view(model,output / 'back.png',az=210,el=24,width=1600,height=1200)
