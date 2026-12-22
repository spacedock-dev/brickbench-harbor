"""Shorebound Longship — a compact Viking coastal display."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

TURN = spin(UP, 90)

def build():
    scene = Assembly('Shorebound Longship')
    scene.add('91405', color='bright green')
    # Every cell of the foundation is covered by the sea or sand.
    def surface(stem, col, x, z, rot=ID):
        return scene.add(stem, color=col, pose=move(x, -24, z) @ rot)
    for j,z in enumerate(range(-140,141,40)):
        surface('3001', 'blue' if j<6 else 'dark azure', -120,z)
        if j<4:
            surface('3001','medium azure',-40,z)
        elif j<6:
            surface('3001','dark azure',-40,z)
        else:
            surface('3002','blue',-50,z)
            surface('3004','dark blue',-10,z,TURN)
    # Broad dune bands, with finer pieces at the near edge.
    for j,z in enumerate((-140,-100,-60)):
        surface('3001','dark tan',40,z)
        surface('3001','tan' if j<2 else 'dark tan',120,z)
    for j,z in enumerate((-20,20,60)):
        for i,x in enumerate((20,60,100,140)):

            if j==2 and i==3:
                surface('3004','medium nougat',x,z-10)
                surface('3004','medium nougat',x,z+10)
            else:
                surface('3003','dark tan' if j==0 else 'medium nougat',x,z)
    for z in (90,110):
        surface('3622','tan',30,z)
        surface('3622','tan',90,z)
        surface('3004','tan',140,z)
    for j,z in enumerate((130,150)):
        for i,x in enumerate((20,60,100,140)):
            surface('3004','tan' if i==0 else 'medium nougat',x,z)

    ship = Assembly('Longship')
    ship.add('3029',color='dark bluish gray')
    # Lapstrake hull: narrow ends and an outward-flaring middle.
    for z in (-30,30):
        for x in (-80,80):
            ship.add('3010',color='reddish brown',pose=move(x,-24,z))
        for x in (-20,20):
            ship.add('3660b',color='reddish brown',pose=move(x,-24,z) @ (ID if z<0 else spin(UP,180)))
    for z in (-40,40):
        ship.add('3795',color='reddish brown',pose=move(0,-32,z))
    for z in (-40,40):
        for x in (-50,50):
            ship.add('30136',color='dark orange',pose=move(x,-56,z) @ TURN)
    # Upright side studs carry convex white and riveted metal shields.
    for x in (-90,90):
        for z in (-30,30):
            ship.add('3005',color='dark red',pose=move(-70 if x<0 else 70,-48,z))
            holder=ship.add('47905',color='red' if x<0 else 'black',pose=move(x,-48,z))
            target=holder.open[0 if z<0 else 1]
            corner=('hole',(0 if x<0 else 2) + (1 if z>0 else 0))
            if x>0:
                shield=ship.attach('30367c',to=target,by=corner,color='white')
                ship.attach('6141',to=shield.open[0],by=('tube',0),color='red')
            else:
                disc=ship.attach('3680',to=target,by=corner,color='blue')
                ship.attach('3679',to=disc.hinge[0],by=('hinge',0),orient=disc.pose,color='light bluish gray')
        # Two thwarts support the resting oar.
        ship.add('3710',color='orange',pose=move(x,-56,0) @ TURN)
    for z in (-50,50):
        mount=ship.add('30414',color='tan',pose=move(0,-56,z) @ (ID if z<0 else spin(UP,180)))
        ship.attach('14769',to=mount.open[1],by=('hole',0),color='dark bluish gray')
    # Wooden deck ends and a low tiled central walkway.
    for x in (-90,90):
        ship.add('3002',color='reddish brown',pose=move(x,-24,0))
    for x in (-40,40):
        ship.add('3068b',color='dark tan',pose=move(x,-8,0))
    # The oar spans both benches; its broad tan paddle sits toward the stern.
    ship.add('3022',color='tan',pose=move(-80,-64,0))
    for x in (-40,0):
        ship.add('3023b',color='tan',pose=move(x,-64,-10))
    ship.add('3710',color='tan',pose=move(60,-64,-10))
    for x in (-60,20):
        ship.add('2431',color='light bluish gray',pose=move(x,-72,-10))

    # Raised dragon bow, rising above the sand and curling forward.
    ship.add('3660b',color='tan',pose=move(110,-48,0) @ TURN)
    ship.add('3003',color='medium nougat',pose=move(120,-72,0))
    ship.add('30136',color='dark orange',pose=move(130,-96,0) @ TURN)
    for z in (-10,10):
        head=ship.add('47905',color='black',pose=move(130,-120,z) @ TURN)
        outside=head.open[0]
        ship.attach('98138p07',to=outside,by=('tube',0),color='white')
        ship.add('3040b',color='reddish brown',pose=move(130,-144,z) @ TURN)
    # A smaller upswept stern.
    ship.add('3660b',color='tan',pose=move(-110,-48,0) @ spin(UP,-90))
    for z in (-10,10):
        ship.add('3005',color='medium nougat',pose=move(-130,-72,z))
        ship.add('3040b',color='medium nougat',pose=move(-130,-96,z) @ spin(UP,-90))

    # Central mast stands behind a four-stripe brick-built sail.
    mast=ship.add('3062b',color='dark orange',pose=move(10,-24,10))
    for _ in range(2):
        mast=ship.attach('3062b',to=mast.open[0],by=('tube',0),orient=ID,color='dark orange')
    # The crosspiece carries all four stripes, including the cantilevered tips.
    for z in (-30,30):
        ship.add('3002',color='reddish brown',pose=move(0,-96,z) @ TURN)
    for col,z in enumerate((-60,-20,20,60)):
        for row in range(2 if col in (0,3) else 4):
            ship.add('3004' if col!=3 else '2877',color=('red' if col%2==0 else 'white'),pose=move(-10,-120-24*row,z) @ TURN)
    ship.add('60481a',color='red',pose=move(-10,-192,-50))
    ship.add('60481a',color='white',pose=move(-10,-192,50) @ spin(UP,180))
    for row in range(4):
        ship.add('3005',color='medium nougat',pose=move(10,-120-24*row,10))
    ship.add('3009',color='dark orange',pose=move(-10,-216,0) @ TURN)
    ship.add('3062b',color='dark orange',pose=move(10,-216,10))
    ship.add('6141',color='reddish brown',pose=move(10,-224,10))

    scene.add(ship,pose=move(0,-32,0))
    # Thin foam and little blue wave crests enliven the exposed water.
    for x,z in ((-120,-110),(-100,110),(-40,110)):
        scene.add('3069b',color='white',pose=move(x,-32,z))
    for x,z in ((-140,-50),(-100,90),(-60,-130),(-20,130)):
        scene.add('3023b',color='dark azure',pose=move(x,-32,z))
    for x,z in ((-100,-150),(-100,150),(-40,-110)):
        scene.add('3710',color='blue',pose=move(x,-32,z))
    # Low sandy ripples and small coastal vegetation frame the bow.
    for x,z in ((100,100),(120,-100)):
        scene.add('3020',color='tan',pose=move(x,-32,z))
    for x,z in ((50,130),(150,50),(50,-110),(150,-50)):
        scene.add('3040b',color='tan',pose=move(x,-48,z))
    for x,z in ((110,150),(150,-150)):
        scene.add('4727',color='bright green',pose=move(x,-48,z))
    return scene

if __name__ == '__main__':
    model=build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model, destination / 'preview.png', az=215, el=28)
    view(model, destination / 'back.png', az=35, el=32)
