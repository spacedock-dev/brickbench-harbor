from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view


def wagon():
    w = Assembly('Covered wagon')
    # Two long timber planks, joined by both transverse axle plates.
    floors = [w.add('3795', pose=move(x,0,0) @ spin(UP,90), color='reddish brown') for x in (-20,20)]
    for z in (-50,50):
        axle = w.add('2926', pose=move(0,8,z), color='black')
        for i in (0,1):
            rim = w.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='yellow')
            w.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    # Log-textured sideboards frame the open wagon bed.
    for x in (-30,30):
        for z in (0,40):
            w.add('30136',pose=move(x,-24,z) @ spin(UP,90 if x>0 else -90),color='dark orange')
    w.add('30136',pose=move(0,-24,50),color='dark orange')
    for x in (-30,30):
        w.add('3710',pose=move(x,-8,-80) @ spin(UP,90),color='tan')
    for x in (-30,30):
        for z in (0,40):
            canvas = w.add('60481a',pose=move(x,-72,z-10) @ spin(UP,90 if x>0 else -90),color='white')
            roof = w.add('6215',pose=move(20 if x>0 else -20,-96,z) @ spin(UP,0 if x>0 else 180),color='white')
    for x in (-10,10):
        barrel=w.add('3062b',pose=move(x,-24,30),color='reddish brown')
        w.attach('6141',to=barrel.open[0],by=('tube',0),orient=ID,color='reddish brown')
    # Bench, forward footboard and the seated pioneer.
    bench = w.add('3010',pose=move(0,-24,-30),color='reddish brown')
    for x in (-10,10):
        w.add('3040b',pose=move(x,-24,-50),color='reddish brown')
    body = w.add('3003',pose=move(0,-48,-40),color='blue')
    for x in (-30,30):
        arm=w.add('3005',pose=move(x,-48,-30),color='medium nougat')
    head=w.attach('3003',to=body.stud[0],by=('hole',0),orient=ID,color='medium nougat')
    face=w.attach('99206',to=head.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    for i in (0,1):
        w.attach('98138p07',to=face.open[i],by=('tube',0),color='white')
    band=w.attach('3023b',to=face.stud[0],by=('hole',0),orient=ID,color='tan')
    for i, angle, hole, stud in ((0,-90,1,1),(1,90,0,0)):
        brim=w.attach('60471',to=band.stud[i],by=('hole',hole),orient=spin(UP,angle),color='black')
        w.attach('85984',to=brim.stud[stud],by=('hole',0),orient=spin(UP,90),color='black')
    return w


def build():
    m=Assembly('Pioneer river crossing')
    base=m.add('91405',color='bright green')
    # River runs across the full display, perpendicular to the wagon's route.
    for x in (-80,0,80):
        m.add('3031',pose=move(x,-8,40),color='blue')
    for x in (-140,140):
        m.add('3020',pose=move(x,-8,40) @ spin(UP,90),color='medium azure')
    # The front axle is on the sandy far bank, the rear axle is over blue water.
    for x in (-60,60):
        m.add('3022',pose=move(x,-8,-60),color='tan')
        m.add('3068b',pose=move(x,-16,-60),color='dark tan')
    # White foam at each rear wheel also provides a smooth bearing surface.
    for x in (-50,50):
        m.add('3069b',pose=move(x,-16,40) @ spin(UP,90),color='white')
    # Worn sandy wheel tracks on the far bank.
    for z in (-100,-140):
        m.add('3020',pose=move(0,-8,z),color='tan')
        m.add('3068b',pose=move(0,-16,z),color='dark tan')
    for x in (-60,60):
        m.add('3023b',pose=move(x,-8,-30),color='tan')
    for x in (-120,120):
        m.add('3001',pose=move(x,-24,-40),color='tan')
        m.add('3001',pose=move(x,-24,-100),color='dark tan')
        for z in (-30,-90):
            m.add('3040b',pose=move(x+10,-48,z),color='tan')
    # A wider downstream pool, with curved blue ribbons suggesting flowing water.
    for x in (-100,100):
        m.add('3020',pose=move(x,-8,100),color='medium azure')
    for z in (90,110):
        m.add('3666',pose=move(0,-8,z),color='medium azure')
    for x in (-110,-90,90,110):
        m.add('93273',pose=move(x,-8,40),color='medium azure')
    for x in (-130,130):
        m.add('50950',pose=move(x,-32,30),color='medium azure')
    # Smooth gray outcrops, reeds, and a few wildflowers complete both banks.
    for x,z in ((-140,140),(140,140)):
        rock=m.add('3003',pose=move(x,-24,z),color='dark tan')
        cap=m.attach('14769',to=rock.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    for x,z in ((-150,-150),(150,-150),(-30,150)):
        leaves=m.attach('4727',to=base.stud.near((x,0,z)),by=('tube',0),orient=ID,color='bright green')
        m.attach('33291',to=leaves.open[0],by=('tube',0),orient=ID,color='bright light orange')
    for x,z in ((-70,130),(70,130)):
        flower=m.attach('98262',to=base.stud.near((x,0,z)),by=('tube',0),orient=ID,color='yellow')
        m.attach('33291',to=flower.stud[0],by=('tube',0),orient=ID,color='dark pink')
    m.add(wagon(),pose=move(0,-54,0))
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output_dir = Path(__file__).resolve().parent
    model.write(output_dir / 'model.mpd')
    view(model, output_dir / 'preview.png', az=35, el=25)
    view(model, output_dir / 'back.png', az=210, el=25)
