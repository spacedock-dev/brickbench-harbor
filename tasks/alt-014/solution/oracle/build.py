from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view, measure
import math

R90 = spin(UP, 90)
R180 = spin(UP, 180)

def put(a, p, c, x=0, y=0, z=0, r=ID):
    return a.add(p, color=c, pose=move(x,y,z) @ r)

def car():
    a=Assembly('Red island runabout')
    for x in (-40,40):
        for z in (-20,20): put(a,'3001','red',x,0,z)
    for x in (-50,50):
        axle=put(a,'2926','black',x,24,0,R90)
        for i in (0,1):
            rim=a.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='yellow')
            a.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    for z in (-20,20):
        put(a,'3039','trans clear',10,-24,z,R90)
        put(a,'3039','blue',-10,-24,z,spin(UP,-90))
        for x in (-10,10): put(a,'3004','black',x,-48,z,R90)
        put(a,'30165','red',60,-24,z,R90)
        put(a,'3003','red',-60,-24,z)
    for z in (-30,30):
        put(a,'3069b','white',60,-32,z)
        put(a,'54200','trans red',-70,-24,z)
    put(a,'3069b','white',0,-56,-30)
    return a

def build():
    m=Assembly('Island link ferry and landing')
    boat=Assembly('Blue ferry')
    # Solid low hull. Crossmembers and the deck tie the two sides together.
    for z in (-60,60):
        for i,x in enumerate((-120,-40,40,120)):
            put(boat,'3001','blue' if i<3 else 'dark azure',x,32,z)
    for x in (-80,80): put(boat,'2456','black',x,32,0)
    put(boat,'3003','dark red',0,32,0)
    for z in (-70,70):
        for x in (-140,-40,0,40,80,140): put(boat,'3004','dark blue',x,8,z)
        for x in (-110,110): put(boat,'3005','light bluish gray',x,8,z)
    for x in (-130,-50,30,110): put(boat,'3010','light bluish gray',x,8,0,R90)
    put(boat,'3029','dark bluish gray',40,0,0)
    for z in (-40,40): put(boat,'3031','blue',-120,0,z)
    for z in (-60,60):
        put(boat,'3034','light bluish gray',80,0,z)
        for x in (-40,): put(boat,'3020','medium azure',x,0,z)
    # Elevated aft wheelhouse: white supports and a compact glazed cabin.
    for x in (-140,-100):
        for z in (-30,30): put(boat,'3245c','light bluish gray',x,-48,z)
    put(boat,'3032','yellow',-120,-56,0)
    # An angled black instrument console is visible through the front window.
    put(boat,'3003','yellow',-100,-80,0)
    for z in (-10,10): put(boat,'85984','black',-100,-80,z)
    for z in (-30,30):
        put(boat,'3004','white',-120,-80,z)
        put(boat,'60592','white',-120,-128,z)
    for x in (-170,-70):
        put(boat,'3004','white',x,-80,0,R90)
        put(boat,'60592','black',x,-128,0,R90)
    for x in (-160,-80):
        for z in (-30,30):
            put(boat,'3004','light bluish gray',x,-80,z)
            put(boat,'3245c','light bluish gray',x,-128,z)
    # Roof, bridge visor, aerial and amber warning beacon.
    for z in (-20,20): put(boat,'3020','medium azure',-120,-136,z)
    for x in (-170,-70): put(boat,'3710','blue',x,-136,0,R90)
    put(boat,'3710','orange',-120,-144,-30)
    put(boat,'3957b','light bluish gray',-130,-144,-10)
    put(boat,'6141','trans orange',-110,-144,10)
    # Deck safety rails leave the central vehicle lane open.
    for z in (-70,70):
        put(boat,'15332','white',-120,-48,z)
    # The bow hinge mounts face forward.
    mounts=[]
    for z in (-60,60):
        pedestal=put(boat,'30367c','white',160,-24,z)
        mounts.append(boat.attach('30387', to=pedestal.open[0], by=('post',1), orient=ID, color='yellow'))
    # The short apron continues the vehicle lane between the hinge rails.
    for z in (-30,30): put(boat,'3460','medium azure',120,-8,z)
    for x in (160,200): put(boat,'87079','light bluish gray',x,-16,0,R90)
    # Rubber fenders protect each side of the hull at the landing.
    for z, orient in ((-70,ID),(70,R180)):
        holder=put(boat,'2458','dark bluish gray',-80,8,z,orient)
        rim=boat.attach('55981',to=holder.pin[0],by=('socket',0),slide=10,color='black')
        boat.attach('58090',to=rim.fixed[0],by=('fixed',0),color='black')
    # Wide, lowered ramp with gray central tread.

    ramp=Assembly('Lowered loading ramp')
    for z in (-50,50): put(ramp,'3666','medium azure',80,8,z)
    # Two 2x6 plates make a six-stud-long, four-stud-wide bed.
    for z in (-20,20): put(ramp,'3795','reddish brown',80,8,z)
    # Cross straps hold the outer lanes to the bed.
    put(ramp,'3710','tan',70,16,-20,R90)
    put(ramp,'3023b','tan',70,16,40,R90)
    for z in (-20,20): put(ramp,'87079','light bluish gray',80,0,z)
    for z in (-50,50): put(ramp,'2431','light bluish gray',80,0,z)
    ramp_h=[]
    for z in (-60,60): ramp_h.append(put(ramp,'60471','black',30,0,z,spin(UP,-90)))
    ramp_copy=boat.attach(ramp,to=mounts[0].hinge[0],by=ramp_h[0].hinge[0],orient=spin((0,0,1), math.degrees(math.asin(70 / math.hypot(130,14)) - math.atan2(14,130))))
    # Vehicle's wheel treads rest on the open deck.
    vehicle=car()
    cb=measure(vehicle)
    put(boat,vehicle,None,20,-cb[1][1]-4,0)
    # Verify the second hinge where the two-sided ramp closes its loop.
    check(boat, contacts=[(mounts[1].hinge[0], ramp_copy.connector(ramp_h[1].hinge[0]))], stability=False)
    m.add(boat)
    # Shore paving sits under the lowered ramp tip. Ground matches hull bottom.
    land=Assembly('Grassy ferry landing')
    put(land,'3028','bright green',320,48,0,R90)
    for z in (-40,40):
        put(land,'3020','tan',300,40,z)
    for z in (-20,20):
        for x in (280,320): put(land,'3068b','dark tan',x,32,z)
    for z in (-70,70):
        put(land,'3622','tan',310,24,z)
        put(land,'2431','green',320,16,z)
    for z in (-90,90):
        put(land,'3062b','reddish brown',290,24,z)
        put(land,'6141','reddish brown',290,16,z)
        put(land,'4727','bright green',350,24,z+20 if z>0 else z-20)
    m.add(land)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=30, el=25)
