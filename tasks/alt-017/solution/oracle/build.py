from pathlib import Path

from brickagent import (Assembly, ID, UP, move, spin, check, view, measure,
                        connectors, placement)

# Kestrel twin-engine interceptor. Native X is the fuselage axis; nose is -X.
def wing(side):
    w=Assembly('swept_port_wing' if side>0 else 'swept_starboard_wing')
    t=w.add('3679', color='light bluish gray')
    # Broad inboard panel and a slim outer panel give the wing a tapered planform.
    w.add('3031',pose=move(20,-8,0),color='blue')
    w.add('3034',pose=move(80,-16,0),color='light bluish gray')
    w.add('3020',pose=move(20,-24,0),color='medium azure')
    w.add('87079',pose=move(100,-24,0),color='light bluish gray')
    w.add('2431',pose=move(20,-32,10),color='light bluish gray')
    # Small navigation lamp at the outer trailing corner.
    w.add('6141',pose=move(150,-24,10),color='red' if side>0 else 'dark bluish gray')
    return w,t.hinge[0]

def pilot():
    p=Assembly('brick_built_pilot')
    # Two distinct boots and legs, bridged by the flight-suit torso.
    for x in (-30,30):
        p.add('3004',pose=move(x,0,0)@spin(UP,90),color='black')
        p.add('3004',pose=move(x,-24,0)@spin(UP,90),color='dark blue')
    p.add('3001',pose=move(0,-48,0),color='blue')
    for x in (-10,10):
        face=p.add('47905',pose=move(x,-96,-10),color='red')
        if x<0:
            p.attach('85984',to=face.open[0],by=('hole',0),orient=spin((1,0,0),90),color='black')
    # White rounded helmet, with a dark visor across the front.
    p.add('6215',pose=move(0,-120,0)@spin(UP,-90),color='white')
    # Shoulder extensions and gloves.
    p.add('3001',pose=move(0,-72,-20),color='blue')
    p.add('3005',pose=move(-30,-48,-30),color='medium nougat')
    p.add('3005',pose=move(30,-48,-30),color='medium nougat')
    return p

def build():
    """Return the complete, stock-compliant jet, boarding ladder, and pilot."""
    m=Assembly('KESTREL — twin-engine flight line')
    core=m.add('3029',color='dark bluish gray')
    # Four-wheel undercarriage, with two small retractable-looking struts.
    for x in (-90,70):
        m.add('3004',pose=move(x,8,0)@spin(UP,90),color='light bluish gray')
        axle=m.add('2926',pose=move(x,32,0)@spin(UP,90),color='black')
        for h in axle.hinge:
            rim=m.attach('6014b',to=h,by=('hinge',0),color='yellow')
            m.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    # Front extension, supported by the bridged forward bulkhead.
    m.add('3020',pose=move(-160,0,0),color='medium azure')
    for z in (-20,20):
        m.add('3001',pose=move(-120,-24,z),color='medium azure')
    # Narrow nose and blue radome.
    for z in (-10,10):
        m.add('3004',pose=move(-180,-24,z),color='medium azure')
    sn=m.add('47905',pose=move(-190,-48,-10)@spin(UP,-90),color='black')
    m.attach('3942c',to=sn.open[0],by=('hole',2),orient=spin((0,0,1),-90),color='blue')
    for z in (-30,-10,10,30):
        m.add('93273',pose=move(-120,-24,z)@spin(UP,90),color='medium azure')
    # Open cockpit: low side sills, a deep seat, and a sloped instrument console.
    for z in (-30,30):
        m.add('3010',pose=move(-40,-24,z),color='light bluish gray')
    m.add('3003',pose=move(-40,-24,0),color='dark purple')
    m.add('3004',pose=move(-70,-24,0)@spin(UP,90),color='black')
    m.add('3040b',pose=move(-70,-48,-10)@spin(UP,90),color='black')
    m.add('3040b',pose=move(-70,-48,10)@spin(UP,90),color='black')
    m.add('3004',pose=move(-30,-48,0)@spin(UP,90),color='dark blue')
    # Raised canopy carried on a real locking hinge at the rear of the cockpit.
    m.add('3003',pose=move(0,-24,0),color='blue')
    hp=m.add('92582',pose=move(0,-32,0),color='black')
    can=m.attach('60471',to=hp.hinge[0],by=('hinge',0),orient=spin((0,0,1),-45)@spin(UP,-90),color='black')
    m.attach('87544',to=can.stud[0],by=('hole',0),orient=can.pose, color='trans clear')
    # Upper engine deck and blue fairings.
    for z in (-20,20):
        m.add('3001',pose=move(60,-24,z),color='light bluish gray')
        m.add('50950',pose=move(50,-48,z+(-10 if z<0 else 10))@spin(UP,90),color='medium azure')
    # Wing roots are reinforced by 3x3 gray plates; rotation occurs at turntables.
    for s in (-1,1):
        m.add('11212',pose=move(-10,-32,s*50),color='dark bluish gray')
        root=m.add('3680',pose=move(0,-40,s*80),color='blue')
        w,join=wing(s)
        m.attach(w,to=root.hinge[0],by=join,orient=spin(UP,s*60))
    # Twin rear-facing exhaust stacks; round gray ends read as nozzle rims.
    for z in (-20,20):
        mount=m.add('47905',pose=move(90,-48,(-30 if z<0 else 30))@spin(UP,90),color='black')
        engine=m.attach('3941',to=mount.open[0],by=('hole',0 if z<0 else 1),orient=spin((0,0,1),90),color='dark purple')
        second=m.attach('3941',to=engine.stud[0],by=('hole',0),orient=spin((0,0,1),90),color='dark purple')
        end=m.attach('14769',to=second.stud[0],by=('hole',0),orient=spin((0,0,1),90),color='dark bluish gray')
    m.add('3460',pose=move(110,8,0)@spin(UP,90),color='medium azure')
    # Tall swept fin and small stabilizers at the tail.
    for z in (-10,10):
        m.add('3004',pose=move(80,-48,z),color='dark blue')
        m.add('60481a',pose=move(90,-96,z)@spin(UP,90),color='white')
    # A vertical boarding ladder with handrails above the cockpit sill.
    m.add('3023b',pose=move(-70,-32,-40)@spin(UP,90),color='dark azure')
    m.add('3023b',pose=move(-70,-40,-60)@spin(UP,90),color='dark azure')
    ladder_mount=m.add('47905',pose=move(-70,-64,-70)@spin(UP,90),color='black')
    lc=m.attach('61252',to=ladder_mount.open[0],by=('hole',0),orient=spin((0,0,1),90),color='light bluish gray')
    # Slide along the vertical rail so the ladder and tyres share one ground plane.
    nominal=placement(lc.clip[0],connectors('60621','bar')[0],orient=ID)
    rail_slide=nominal.t[1]+measure('60621')[1][1]-measure(m)[1][1]
    m.attach('60621',to=lc.clip[0],by=('bar',0),orient=ID,slide=rail_slide,color='light bluish gray')
    # Pilot beside the foot of the ladder. All free-standing models share the floor.
    p=pilot()
    floor=measure(m)[1][1]
    m.add(p,pose=move(-135,floor-measure(p)[1][1],-155)@spin(UP,35))
    return m

if __name__=='__main__':
    model=build()
    output=Path(__file__).resolve().parent
    check(model)
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=35,el=28)
