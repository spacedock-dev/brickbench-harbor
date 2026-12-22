"""The Breakfast Buccaneer — a brick-built cereal sea display set.

All dimensions below are in LDraw units. Stud positions are kept in an exact
connector registry, so each structural layer is seated on the previous one.
"""
from pathlib import Path
from functools import lru_cache
import numpy as np
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view

@lru_cache(None)
def cs(stem, kind):
    return connectors(stem, kind)

def key(v):
    return tuple(round(float(a), 7) for a in v)

class Builder:
    def __init__(self, model):
        self.model = model
        self.studs = {}

    def register(self, occ):
        for kind in ('stud', 'open'):
            for c in getattr(occ, kind):
                self.studs[key(c.at)] = c
        return occ

    def put(self, stem, xyz, col, rot=ID, ground=False):
        pose = move(*xyz) @ rot
        for kind in ('hole', 'tube'):
            for i,c in enumerate(cs(stem, kind)):
                p = np.array(pose.matrix) @ np.array((*c.at, 1))
                target = self.studs.get(key(p[:3]))
                if target is not None:
                    # The lookup includes horizontal SNOT studs as well.
                    axis = np.array(rot.matrix)[:3,:3] @ np.array(c.axis)
                    if np.linalg.norm(axis-np.array(target.axis)) > 1e-6:
                        continue
                    occ = self.model.attach(stem, to=target, by=(kind,i), orient=rot, color=col)
                    if np.linalg.norm(np.array(occ.pose.matrix[:3,3])-np.array(xyz)) > 1e-6:
                        raise RuntimeError('Unexpected seating '+stem)
                    return self.register(occ)
        if not ground:
            raise RuntimeError(f'No support for {stem} at {xyz}')
        return self.register(self.model.add(stem, pose=pose, color=col))

    def rect(self, stem, x, z, nx, nz, h, col, turn=False, ground=False):
        return self.put(stem, (20*(x+(nx-1)/2), -h, 20*(z+(nz-1)/2)), col,
                        spin(UP,90) if turn else ID, ground)

    def layer(self, mask, h, col, kind='brick', reverse=False, ground=False, maxlen=8):
        # Alternate directions and seams to knit the disk and hull into a rigid body.
        remain = set(mask)
        tables = {
            'brick': {(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',
                      (6,1):'3009',(8,1):'3008',(2,2):'3003',(3,2):'3002',
                      (4,2):'3001',(6,2):'2456',(8,2):'3007',(6,4):'2356'},
            'plate': {(1,1):'3024',(2,1):'3023b',(3,1):'3623',(4,1):'3710',
                      (6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',
                      (4,2):'3020',(6,2):'3795',(8,2):'3034',(4,4):'3031',(6,4):'3032',(8,4):'3035'},
            'tile': {(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',
                     (6,1):'6636',(8,1):'4162',(2,2):'3068b',(4,2):'87079'},
        }
        choices = sorted(((w,d,s) for (w,d),s in tables[kind].items() if w<=maxlen),
                         key=lambda v:(v[0]*v[1],v[1],v[0]), reverse=True)
        while remain:
            x,z=min(remain, key=lambda p:(p[0],p[1]) if reverse else(p[1],p[0]))
            for w,d,stem in choices:
                nx,nz=(d,w) if reverse else(w,d)
                cells={(x+i,z+j) for i in range(nx) for j in range(nz)}
                if cells<=remain:
                    # Cantilevered perimeter pieces are locked from above by
                    # the crossing seams of the next structural course.
                    self.rect(stem,x,z,nx,nz,h,col,turn=reverse,ground=True)
                    remain-=cells
                    break
            else:raise RuntimeError(f'Cannot pack layer {h}')



def disk(r):
    return {(x,z) for x in range(-23,24) for z in range(-23,24) if x*x+z*z<=r*r}


def cereal():
    unit=Assembly('Golden cereal square')
    b=Builder(unit)
    b.rect('3022',0,0,2,2,8,'yellow',ground=True)
    b.rect('2412b',0,0,2,1,16,'yellow')
    b.rect('2412b',0,1,2,1,16,'yellow')
    return unit, unit.children[0].hole[0]


def spoon():
    unit=Assembly('Polished silver boarding spoon')
    b=Builder(unit)
    hinge=b.rect('3938',0,0,2,1,0,'flat silver',ground=True)
    handle={(x,z) for x in (0,1) for z in range(-3,11)}
    oval={(x,z) for x in range(-3,5) for z in range(-9,-2)
          if ((x-.5)/4)**2+((z+6)/3.7)**2<=1}
    oval.discard((-2,-8))
    oval.discard((3,-8))
    # The first course shares the hinge's stud plane.
    b.layer(handle|oval,8,'flat silver','plate',ground=True,maxlen=6)
    # A recessed center and polished raised edge suggest the spoon's concavity.
    inner={(x,z) for x,z in oval if ((x-.5)/2.8)**2+((z+6)/2.6)**2<1}
    b.layer((handle|oval)-inner,16,'flat silver','plate',reverse=True,maxlen=6)
    b.layer(inner,16,'light bluish gray','tile',maxlen=4)
    b.layer((oval-inner)|handle,24,'flat silver','tile',maxlen=4)
    # Staggered backing strips cross every handle seam.
    for x,segments in [(0,[(-3,3),(1,8),(9,2)]),(1,[(-3,3),(1,4),(5,6)])]:
        for z,n in segments:
            stem={2:'3023b',3:'3623',4:'3710',6:'3666',8:'3460'}[n]
            b.rect(stem,x,z,1,n,0,'flat silver',turn=True,ground=True)
    b.rect('3032',-2,-7,6,4,0,'flat silver',ground=True)
    b.rect('3020',0,-6,2,4,-8,'flat silver',turn=True,ground=True)
    return unit,hinge.hinge[0]


def sail():
    unit=Assembly('Cream square sail with stitched seams')
    b=Builder(unit)
    mask={(x,z) for x in range(10) for z in range(-6,7)
          if abs(z)<=(4 if x in (0,9) else 5 if x in (1,8) else 6)}
    mask-={(1,-5),(9,4)}
    b.layer(mask,0,'tan','plate',ground=True,maxlen=6)
    b.layer(mask,8,'white','plate',reverse=True,maxlen=6)
    border={(x,z) for x,z in mask if x in(0,9) or (x,z-1) not in mask or (x,z+1) not in mask}
    b.layer(mask-border,16,'white','tile',maxlen=4)
    b.layer(border,16,'tan','tile',maxlen=4)
    anchor=next(c for p in unit.children for c in p.hole if key(c.at)==(0.0,8.0,0.0))
    return unit,anchor


def pirate_flag():
    unit=Assembly('Jolly Roger mosaic flag')
    b=Builder(unit)
    mask={(x,z) for x in range(6) for z in range(10) if not(x in(0,5) and z==9)}
    b.layer(mask,0,'black','plate',ground=True,maxlen=6)
    b.layer(mask,8,'black','plate',reverse=True,maxlen=6)
    # A white skull, separate eye sockets, tooth row and crossed white bones.
    white={(1,z) for z in range(3,7)}|{(2,z) for z in range(2,8)}|{(3,z) for z in range(3,7)}
    white-={(2,3),(2,6)}
    white|={(4,2),(4,7),(5,3),(5,6),(4,4),(4,5)}
    b.layer(white,16,'white','tile',maxlen=2)
    b.layer(mask-white,16,'black','tile',maxlen=4)
    anchor=next(c for p in unit.children for c in p.hole if key(c.at)==(0.0,8.0,0.0))
    return unit,anchor


def captain():
    fig=Assembly('Captain Crunchbeard')
    hips=fig.add('3815b',color='blue')
    right=fig.attach('3816c',to=hips.hinge[0],by=('hinge',0),color='black')
    fig.attach('3817c',to=hips.hinge[1],by=('hinge',0),color='black')
    torso=fig.attach('973p36',to=hips.fixed[1],by=('fixed',0),color='blue')
    for arm,side,angle in [('3818',0,130),('3819',1,130)]:
        a=fig.attach(arm,to=torso.hinge[side],by=('hinge',0),yaw=angle,color='blue')
        fig.attach('3820',to=a.hinge[1],by=('hinge',0),color='yellow')
    head=fig.attach('3626bpn1',to=torso.pin[0],by=('socket',0),color='yellow')
    # Six-stud blue bicorne, with a high central ridge and polished brim.
    brim=fig.attach('3795',to=head.open[0],by=('tube',2),orient=ID,color='blue')
    left=fig.attach('3039',to=brim.stud[3],by=('hole',0),orient=spin(UP,-90),color='blue')
    right_hat=fig.attach('3039',to=brim.stud[8],by=('hole',0),orient=spin(UP,90),color='blue')
    fig.attach('3068b',to=left.stud[0],by=('hole',1),orient=ID,color='blue')
    for i in (0,10):
        fig.attach('3069b',to=brim.stud[i],by=('hole',0),orient=spin(UP,90),color='blue')
    return fig,right.hole[2]


def build():
    model=Assembly('THE BREAKFAST BUCCANEER')
    b=Builder(model)
    # A tapered bowl: every higher course increases its diameter.
    b.layer(disk(14),8,'white','plate',ground=True)
    for i,r in enumerate((15,16.5,18,19,20,20.8)):
        b.layer(disk(r),32+24*i,'white',reverse=bool(i%2))
    # Milk is slightly recessed under a broad white lip.
    milk=disk(18.5)
    rim=disk(20.8)-milk
    b.layer(rim,176,'white',reverse=False)
    spoon_anchor={(13,15),(14,15)}
    # Two crosswise plates tie the angular perimeter back into the bowl.
    bridge_a={(x,z) for x in(-17,-16) for z in(-11,-10,-9)}
    bridge_b={(x,z) for x in(4,5) for z in(19,20)}
    b.rect('3021',-17,-11,2,3,184,'white',turn=True)
    b.rect('3022',4,19,2,2,184,'white')
    lip=rim|bridge_a|bridge_b
    b.layer(lip-bridge_a-bridge_b,184,'white','plate',reverse=True,maxlen=4)
    b.layer(lip-spoon_anchor,192,'white','tile',maxlen=4)


    def hullmask(level):
        mask=set()
        for x in range(-14,13):
            width=min(5,max(0,x+15),max(0,15-x))
            width=max(0,width-(2-level))
            for z in range(-width,width+1): mask.add((x,z))
        return mask
    # Cereal pieces have real stud connections hidden in the milk.
    cereal_positions=[(-15,7),(-10,11),(-4,13),(3,13),(13,8),(-17,-5),(-11,-12),(-5,-15),
                      (3,-13),(10,-11),(15,-5),(-16,0),(0,9),(6,8)]
    reserved=set(hullmask(0))
    for x,z in cereal_positions:reserved|={(x+i,z+j) for i in range(2) for j in range(2)}
    b.layer(milk-reserved,160,'white','tile',maxlen=4)
    # Deep wooden sides with a warm tan gunwale stripe.
    b.layer(hullmask(0),160,'dark brown','plate',reverse=True,maxlen=6)
    b.layer(hullmask(0),184,'reddish brown',maxlen=6)
    for level,h,col in [(1,208,'reddish brown'),(2,232,'dark brown')]:
        shaping={(x,z) for x in range(-10,10) for z in(-level-3,-level-2,level+2,level+3)}
        shaping &= hullmask(level)
        b.layer(hullmask(level)-shaping,h,col,reverse=bool(level%2),maxlen=6)
        for x in range(-10,10,2):
            for side in(-1,1):
                b.put('3660b',(20*(x+.5),-h,20*side*(level+2)),col,
                      spin(UP,180) if side==1 else ID)

    b.layer(hullmask(2),240,'tan','plate',reverse=True,maxlen=6)

    # Stern cabin and raised quarterdeck. The deck steps up behind the sail.
    quarter={(x,z) for x in range(6,13) for z in range(-3,4) if (x,z) in hullmask(2)}
    b.layer(quarter,264,'reddish brown',maxlen=4)
    b.layer(quarter,288,'reddish brown',reverse=True,maxlen=4)
    b.layer(quarter,296,'tan','plate',maxlen=4)
    # Foredeck, rail and gold-capped posts.
    edges={(x,z) for x,z in hullmask(2) if (x,z+1) not in hullmask(2) or (x,z-1) not in hullmask(2) or x in(-14,12)}
    edges|={(-10,-4),(-12,-2)}
    edges-=quarter
    b.layer(edges,264,'reddish brown',maxlen=4)
    postcells={(x,z) for x in range(-10,6,3) for z in(-5,5)}
    b.layer(edges-postcells-{(-14,0)},272,'dark brown','tile',maxlen=4)
    b.rect('3460',-21,0,8,1,272,'reddish brown')
    b.rect('4162',-21,0,8,1,280,'dark brown')
    for x in range(-10,6,3):
        for z in (-5,5):
            b.put('3005',(20*x,-288,20*z),'reddish brown')
            b.put('6141',(20*x,-296,20*z),'pearl gold')
    qedges={(x,z) for x,z in quarter if z in(-3,3) or x==12}
    b.layer(qedges,320,'reddish brown',maxlen=3)
    b.layer(qedges,328,'dark brown','tile',maxlen=3)

    # Plank finish, leaving sockets for the crew, mast, cereal and wheel.
    deck_cereal=[(-10,-2),(-8,1),(-1,-3),(2,1),(3,-2),(-12,0),
                 (-6,2),(-6,-3),(-3,2),(0,3),(2,-4),(4,2),(-10,2),(-8,-3),(-2,-1)]
    open_deck={(-4,0)}
    for x,z in deck_cereal:open_deck|={(x+i,z+j) for i in range(2) for j in range(2)}
    b.layer(hullmask(2)-quarter-edges-open_deck,248,'tan','tile',maxlen=4)
    qopen={(8,-2),(9,-2),(8,2),(9,2)}
    b.layer(quarter-qedges-qopen,304,'tan','tile',maxlen=3)

    # The elevated helm faces the viewer and leaves the captain's face visible.
    b.rect('3004',8,2,2,1,320,'dark brown')
    b.rect('3004',8,2,2,1,344,'dark brown')
    wheelbase=b.rect('3700',8,2,2,1,368,'dark brown')
    model.attach('52395',to=wheelbase.socket[0],by=('pin',0),orient=spin((1,0,0),90),color='reddish brown')
    fig,foot=captain()
    model.attach(fig,to=b.studs[(160.0,-296.0,-40.0)],by=foot,orient=ID,color='blue')

    # Tall mast, square sail and prominent black skull flag.
    for h in range(264,673,24):
        stem='87087' if h in(504,672) else '3062b'
        b.put(stem,(-80,-h,0),'reddish brown',spin(UP,90) if stem=='87087' else ID)
    cream,cream_hole=sail()
    model.attach(cream,to=b.studs[(-70.0,-494.0,0.0)],by=cream_hole,orient=spin((0,0,1),90))
    flag,flag_hole=pirate_flag()
    model.attach(flag,to=b.studs[(-70.0,-662.0,0.0)],by=flag_hole,orient=spin((0,0,1),90))

    # Identical cereal pieces scattered on the sea and crowded onto the deck.
    corn,hole=cereal()
    for x,z in cereal_positions:
        model.attach(corn,to=b.studs[(20.0*x,-152.0,20.0*z)],by=hole,orient=ID)
    for x,z in deck_cereal:
        model.attach(corn,to=b.studs[(20.0*x,-240.0,20.0*z)],by=hole,orient=ID)

    # Spoon is hinged exactly at the rim and slopes into the bowl.
    socket=b.rect('3937',13,15,2,1,208,'flat silver')
    utensil,pivot=spoon()
    model.attach(utensil,to=socket.hinge[0],by=pivot,orient=spin((1,0,0),3))
    return model

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=42, el=28, width=1600, height=1200)
