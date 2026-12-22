"""The Princess and the Pea — a brick-built storybook display."""
from brickagent import Assembly, ID, UP, move, spin, check, view


def mattress(label, shade):
    unit = Assembly(label)
    for x in (-40, 40):
        for z in (-20, 20):
            unit.add('3001', pose=move(x, 0, z), color=shade)
    return unit


def ladder():
    unit = Assembly('Royal climbing ladder')
    pivot = unit.add('60471', color='black')
    for x in (-30, 30):
        unit.add('3460', pose=move(x, 0, -70) @ spin(UP, 90), color='medium azure')
        unit.add('3666', pose=move(x, 0, -210) @ spin(UP, 90), color='medium azure')
    for z, shade in zip((0, -80, -120, -180, -220),
                        ('blue', 'tan', 'blue', 'tan', 'blue')):
        unit.add('3710', pose=move(0, -8, z), color=shade)
    unit.add('3020', pose=move(0, -8, -150), color='medium azure')
    for x in (-30,30):
        unit.add('3023b',pose=move(x,0,-290) @ spin(UP,90),color='dark azure')
    unit.add('3020',pose=move(0,-8,-270),color='medium azure')
    unit.add('3710',pose=move(0,-8,-300),color='magenta')
    return unit, pivot.hinge[0]


def build():
    scene = Assembly('The Princess and the Pea')
    floor = scene.add('91405', color='bright green')
    scene.attach('3029', to=floor.stud.near((-110,0,-70)), by=('hole',0), orient=ID, color='dark bluish gray')
    # Carved purple feet and a wooden bed platform.
    for x in (-60, 60):
        for z in (-60, -20):
            scene.add('3941', pose=move(x,-32,z), color='dark purple')
    for z in (-60, -20):
        scene.add('3034', pose=move(0,-40,z), color='light bluish gray')
        for x in (-60,60):
            scene.add('3004', pose=move(x,-64,z-10 if z == -60 else z+10), color='medium nougat')
    scene.add('33291', pose=move(-10,-48,-70), color='bright green')
    # Eight individual, full-width mattresses, counted from the pea upward.
    shades = ('dark azure', 'bright pink', 'bright light orange', 'dark green',
              'dark purple', 'lime', 'medium azure', 'red')
    for i, shade in enumerate(shades):
        scene.add(mattress(f'Mattress {i+1} — {shade}',shade), pose=move(0,-88-24*i,-40))
    top = -256
    scene.add('3020',pose=move(-80,top-8,-40) @ spin(UP,90),color='tan')
    head=top-8
    # White pillow, golden hair, and an expressive sleeping face.
    for x in (-70,-50):
        scene.add('3004', pose=move(x,head-24,-40) @ spin(UP,90), color='white')
    scene.add('3003', pose=move(-60,head-48,-40), color='medium nougat')
    for z in (-50,-30):
        scene.add('98138p0c', pose=move(-70,head-56,z) @ spin(UP,90), color='white')
    for z in (-70,-10):
        scene.add('3004', pose=move(-60,head-24,z), color='bright light yellow')
    scene.add('3010', pose=move(-90,head-24,-40) @ spin(UP,90), color='bright light yellow')
    # Crown at the head: a raised gold circlet and three sparkling points.
    for z in (-70,-10):
        scene.add('3005', pose=move(-90,head-48,z), color='yellow')
        scene.add('6141', pose=move(-90,head-56,z), color='trans orange')
    scene.add('3004',pose=move(-90,head-48,-40) @ spin(UP,90),color='bright light yellow')
    scene.add('3004',pose=move(-90,head-72,-40) @ spin(UP,90),color='bright light yellow')
    for z in (-50,-30):
        scene.add('6141',pose=move(-90,head-80,z),color='dark purple')
    # Lavender gown, white collar and cuffs, and a flared magenta hem.
    scene.add('3003', pose=move(-20,top-24,-40), color='bright pink')
    for z in (-70,-10):
        scene.add('3005', pose=move(-30,top-24,z), color='medium nougat')
        scene.add('3069b', pose=move(-20,top-32,z), color='white')
    for x in (20,60):
        scene.add('3003', pose=move(x,top-24,-40), color='bright pink')
    scene.add('3069b',pose=move(-20,top-32,-30),color='white')
    for x in (10,50):
        scene.add('3039', pose=move(x,top-48,-40) @ spin(UP,90), color='medium lavender')
    for z in (-70,-10):
        scene.add('3040b', pose=move(30,top-24,z) @ spin(UP,90), color='magenta')
    # Royal headboard: open panels, a golden crest and flanking posts.
    for z in (-60,-20):
        scene.add('60593', pose=move(-110,-80,z) @ spin(UP,90), color='tan')
    scene.add('3010', pose=move(-110,-104,-40) @ spin(UP,90), color='bright light yellow')
    for z in (-70,-10):
        scene.add('3005', pose=move(-110,-128,z), color='magenta')
    scene.add('3005', pose=move(-110,-128,-50), color='bright pink')
    scene.add('3005', pose=move(-110,-128,-30), color='bright pink')
    scene.add('33291', pose=move(-110,-136,-50), color='bright light orange')

    scene.add('15332', pose=move(110,-56,-40) @ spin(UP,90), color='white')
    scene.add('3010', pose=move(110,-80,-40) @ spin(UP,90), color='bright light yellow')
    # Four log-carved corner posts with rounded gold caps.
    for x in (-100,100):
        for z in (-90,10):
            for y in (-24,-48):
                scene.add('30136', pose=move(x,y,z), color='dark orange')
            scene.add('6091', pose=move(x-10,-64,z) @ (spin(UP,180) if z>0 else ID), color='tan')
    # A hinged ladder is structurally joined to the highest mattress.
    scene.add('3710',pose=move(70,top-8,20) @ spin(UP,90),color='orange')
    mount=scene.add('92582',pose=move(60,top-16,40) @ spin(UP,90),color='black')
    unit, joint = ladder()
    scene.attach(unit,to=mount.hinge[0],by=joint,orient=spin((1,0,0),110.5))
    # A little garden around the raised storybook display.
    for x,z in ((-130,110),(130,-130),(-130,-130)):
        stem=scene.attach('4727',to=floor.stud.near((x,0,z)),by=('tube',0),orient=ID,color='bright green')
        scene.attach('33291',to=stem.open[0],by=('tube',0),orient=ID,color='dark pink')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=35,el=40,width=1600,height=1200)
