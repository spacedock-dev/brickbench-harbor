"""Red Ribbon cruiser: a display bicycle built with standard LDraw parts."""
import math
from pathlib import Path
import numpy as np
from brickagent import Assembly, Pose, ID, UP, move, spin, check, view, parts

Z=(0,0,1)

def basis(x,y,z):
    return Pose(tuple(np.array([x,y,z],float).T.ravel()))

def tube_orientation(d):
    # The transverse pin bore is X; the tube socket points along -Z.
    x=np.array(Z,float); z=-np.array(d,float); y=np.cross(z,x)
    return basis(x,y,z)

def axle_orientation(d):
    x=-np.array(d,float)
    ref=np.array(Z,float) if abs(x[2])<.9 else np.array((0,1,0),float)
    z=np.cross(x,ref); z/=np.linalg.norm(z); y=np.cross(z,x)
    return basis(x,y,z)

def build():
    m=Assembly('Red Ribbon Cruiser')
    nodes={'rear':(-200,0),'crank':(-20,20),'saddle':(-90,-210),'head':(120,-180),'front':(200,0)}
    hubs={}
    hub_z={'rear':0,'front':0,'crank':0,'saddle':25,'head':10}
    hub_parts={'rear':'44294','front':'44294','crank':'3707','saddle':'3705','head':'32073'}
    for key,(x,y) in nodes.items():
        hubs[key]=m.add(hub_parts[key],pose=move(x,y,hub_z[key])@axle_orientation(Z),color='light bluish gray')
    for key in ('rear','front'):
        wheel=m.attach('2903',to=hubs[key].axle[0],by=('cross',0),orient=ID,color='white')
        m.attach('6596',to=wheel.fixed[0],by=('fixed',0),color='black')
    def tube(a,b,z,accent=False):
        p=np.array((*nodes[a],z),float); q=np.array((*nodes[b],z),float)
        d=(q-p)/np.linalg.norm(q-p); L=np.linalg.norm(q-p)
        m.attach('32013',to=hubs[a].axle[0],by=('socket',0),orient=tube_orientation(d),slide=z-hub_z[a],color='red')
        m.attach('32013',to=hubs[b].axle[0],by=('socket',0),orient=tube_orientation(-d),slide=z-hub_z[b],color='red')
        # Axles seat in both end fittings, with an overlap of at least 4 LDU.
        stem=max([(140,'44294'),(160,'3707'),(180,'60485'),(200,'3737'),(240,'3708')],key=lambda pair: pair[0] if pair[0]<=L-20 else -1)[1]
        rod=m.add(stem,pose=move(*((p+q)/2))@axle_orientation(d),color='red')
        span=L-60
        n=int(span//40)
        for i in range(n):
            offset=(i-(n-1)/2)*40
            m.attach('6538a',to=rod.axle[0],by=('cross',0),orient=tube_orientation(d),slide=offset,color='white' if accent and i==n-1 else 'red')
        return rod
    tube('rear','crank',35)
    tube('rear','saddle',55)
    tube('crank','saddle',15,True)
    tube('saddle','head',-5,True)
    tube('crank','head',-25,True)
    tube('head','front',45,True)
    # Broad curved fenders, their center stripes and hidden far-side stays.
    for key in ('rear','front'):
        x,y=nodes[key]
        orient=spin((1,0,0),90)
        stay=m.attach('32063',to=hubs[key].axle[0],by=('socket',0),orient=orient,slide=-60,color='metallic silver')
        pin=m.attach('3704',to=stay.socket[5],by=('axle',0),orient=axle_orientation(Z),slide=-10,color='light bluish gray')
        bracket=m.attach('3700',to=pin.axle[0],by=('socket',0),orient=ID,slide=10,color='red')
        deck=m.attach('3020',to=bracket.open[0],by=('hole',1),orient=spin(UP,90),color='red')
        for dz,c in [(-20,'red'),(0,'white'),(20,'red')]:
            target=deck.stud.near((x-10,-138,dz))
            pad=m.attach('6141',to=target,by=('tube',0),color=c)
            pad=m.attach('6141',to=pad.stud[0],by=('tube',0),color=c)
            arch=m.attach('6184',to=pad.stud[0],by=('hole',0),orient=ID,color=c)
            for j,stud in enumerate(arch.stud):
                if key=='front' and dz==0 and j==1:
                    badge=m.attach('6141',to=stud,by=('tube',0),color='metallic silver')
                    m.attach('3918',to=badge.stud[0],by=('hole',0),orient=spin(UP,90),color='metallic silver')
                else: m.attach('3070b',to=stud,by=('hole',0),color=c)
    # Seat post and sculpted black saddle.
    seatbase=m.attach('32013',to=hubs['saddle'].axle[0],by=('socket',0),orient=tube_orientation(UP),slide=35-hub_z['saddle'],color='light bluish gray')
    seatpost=m.attach('3705',to=seatbase.cross[0],by=('axle',0),orient=axle_orientation(UP),slide=30.5,color='light bluish gray')
    seatmount=m.attach('4032a',to=seatpost.axle[0],by=('cross',0),orient=ID,slide=32,color='black')
    seatcap=m.attach('4032a',to=seatmount.stud[0],by=('hole',0),color='black')
    saddle=m.attach('3020',to=seatcap.stud[0],by=('hole',4),orient=ID,color='black')
    # Two curved shells slope down toward the nose and rear of the saddle.
    for idx,angle in [(1,-90),(6,90)]:
        m.attach('15068',to=saddle.stud[idx],by=('hole',2),orient=spin(UP,angle),color='black')
    # Steering stem, broad silver crossbar, swept grips.
    stemfoot=m.attach('32013',to=hubs['head'].axle[0],by=('socket',0),orient=tube_orientation(UP),slide=15-hub_z['head'],color='white')
    stem=m.attach('32073',to=stemfoot.cross[0],by=('axle',0),orient=axle_orientation(UP),slide=45.5,color='light bluish gray')
    handle_adapter=m.attach('6536',to=stem.axle[0],by=('cross',0),orient=basis((0,1,0),(-1,0,0),(0,0,1)),slide=40,color='metallic silver')
    crossbar=m.attach('3706',to=handle_adapter.socket[0],by=('axle',0),orient=axle_orientation(Z),color='metallic silver')
    for side in (-1,1):
        o=basis((0,-side,0),(1,0,0),(0,0,side))
        bend=m.attach('32192',to=crossbar.axle[0],by=('cross',1),orient=o,slide=side*55.5,color='metallic silver')
        d=np.array((-1,0,side),float)/math.sqrt(2)
        # Bar axes are unconstrained in roll: keep the plume's fan vertical.
        bo=basis((0,1,0),-d,np.cross((0,1,0),-d))
        grip=m.attach('30374',to=bend.cross[0],by=('bar',0),orient=bo,slide=35,color='metallic silver')
        # The three-feather element makes three separate red ribbons at each end.
        py=-d; pz=np.array((0,1,0),float); px=np.cross(py,pz)
        m.attach('30127',to=grip.bar[0],by=('clip',0),orient=basis(px,py,pz),slide=34,color='red')
    # Oversized headlamp: silver reflector, white lens and pale blue center.
    lamp_adapter=m.attach('6536',to=stem.axle[0],by=('cross',0),orient=basis((0,1,0),(0,0,-1),(-1,0,0)),slide=-10,color='light bluish gray')
    lamp_shaft=m.attach('32073',to=lamp_adapter.socket[0],by=('axle',0),orient=axle_orientation((1,0,0)),slide=40,color='light bluish gray')
    lamp_o=spin((0,0,1),90)
    reflector=m.attach('3960',to=lamp_shaft.axle[0],by=('cross',0),orient=lamp_o,slide=46,color='metallic silver')
    lamp_spacer=m.attach('6141',to=reflector.stud[0],by=('tube',0),orient=lamp_o,color='metallic silver')
    lens=m.attach('43898',to=lamp_spacer.stud[0],by=('tube',0),orient=lamp_o,color='white')
    m.attach('6141',to=lens.open[0],by=('tube',0),orient=lamp_o,color='trans very light blue')
    # Crank, opposed pedals, and the small display support.
    m.attach('3648b',to=hubs['crank'].axle[0],by=('cross',0),orient=ID,slide=-45,color='light bluish gray')
    for side in (-1,1):
        o=basis((0,-side,0),(0,0,-1),(side,0,0))
        arm=m.attach('6632',to=hubs['crank'].axle[0],by=('cross',0),orient=o,slide=side*75,color='light bluish gray')
        pedalaxle=m.attach('3704',to=arm.cross[1],by=('axle',0),orient=axle_orientation(Z),slide=side*10,color='light bluish gray')
        pedal=m.attach('3700',to=pedalaxle.axle[0],by=('socket',0),orient=ID,slide=side*10,color='black')
        m.attach('3069b',to=pedal.open[0],by=('hole',0),color='black')
    standfoot=m.attach('32013',to=hubs['crank'].axle[0],by=('socket',0),orient=tube_orientation((0,1,0)),slide=55,color='black')
    leg=m.attach('4519',to=standfoot.cross[0],by=('axle',0),orient=axle_orientation((0,1,0)),slide=31.003,color='black')
    m.attach('4032a',to=leg.axle[0],by=('cross',0),orient=ID,slide=25.5,color='black')
    return m

if __name__ == "__main__":
    model = build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / "model.mpd")
    view(model, destination / "preview.png", az=145, el=22)
    view(model, destination / "back.png", az=-25, el=20)
