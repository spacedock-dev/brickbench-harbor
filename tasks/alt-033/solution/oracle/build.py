"""Sentinel on Small Street — a stock-constrained LEGO city diorama."""
from brickagent import Assembly, ID, UP, move, spin, check, view

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)
BACK = spin(UP, 180)

def put(a, part, color, x, y, z, rot=ID):
    return a.add(part, color=color, pose=move(x, y, z) @ rot)

def car():
    a = Assembly('scarlet compact car')
    # The central clutch block locks the car to the robot's palm, clear of its tyres.
    anchor = put(a, '3022', 'tan', 0, 0, 0)
    put(a, '3003', 'red', 0, -24, 0)
    for z in (-30, 30):
        axle = put(a, '2926', 'black', 0, -32, z)
        for i in (0, 1):
            rim = a.attach('6014b', to=axle.hinge[i], by=('hinge', 0), color='yellow')
            a.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')
    # Plate bridges the central support to both wheel holders.
    put(a, '3020', 'medium azure', 0, -32, 0)
    put(a, '3031', 'bright green', 0, -40, 0)
    for z in (-20, 20):
        put(a, '3001', 'red', 0, -64, z)
    put(a, '3039', 'trans clear', 0, -88, -10)
    put(a, '3039', 'trans clear', 0, -88, 10, BACK)
    put(a, '87079', 'light bluish gray', 0, -96, 0, TURN)
    # Low curved fenders flank the narrow glazed passenger cabin.
    for x in (-30, 30):
        put(a, '85984', 'red', x, -64, 0, TURN)
    return a, anchor.hole[0]

def robot():
    a = Assembly('Sentinel robot')
    for x in (-60, 60):
        put(a, '3031', 'blue', x, -8, 0)
        put(a, '3001', 'blue', x, -32, 20)
        for dx in (-20, 20):
            # Slopes have their origin on the upper stud row, ten LDU aft of centre.
            put(a, '3039', 'blue', x + dx, -32, -10)
        for y in (-56, -80, -104):
            put(a, '3002', 'black', x, y, 10, TURN)
        put(a, '2877', 'white', x, -128, -10)
        for z in (10, 30):
            put(a, '3004', 'black', x, -128, z)
        put(a, '3003', 'yellow', x, -152, 0)
        for y in (-176, -200):
            put(a, '3003', 'medium azure', x, y, 0)
    put(a, '3034', 'light bluish gray', 0, -208, 0)
    put(a, '2456', 'black', 0, -232, 0)
    for y, col in ((-256, 'medium azure'), (-280, 'medium azure'), (-328, 'blue')):
        for x in (-40, 40):
            put(a, '3001', col, x, y, 0)
    for x in (-40, 40):
        armor = put(a, '30414', 'blue', x, -304, -10)
        put(a, '3010', 'orange', x, -304, 10)
        panel = a.attach('3020', to=armor.open[0], by=('hole', 0), orient=FRONT, color='medium azure')
        a.attach('14769', to=panel.stud[2], by=('hole', 0), orient=FRONT, color='dark bluish gray')
        lamp = 0 if x < 0 else 6
        a.attach('6141', to=panel.stud[lamp], by=('tube', 0), orient=FRONT, color='trans orange')
    put(a, '3034', 'light bluish gray', 0, -336, 0)
    for x in (-100, 100):
        put(a, '3001', 'light bluish gray', x, -360, 0)
        put(a, '3037', 'yellow', x, -384, 10)
    for x in (-120, 120):
        for y in (-336, -312):
            put(a, '3003', 'blue', x, y, 0)
        put(a, '3003', 'yellow', x, -288, 0)
    # Left closed fist; right forearm reaches forward beneath an open palm.
    put(a, '3003', 'dark tan', -120, -264, 0)
    put(a, '3001', 'light bluish gray', 120, -264, -20, TURN)
    palm = put(a, '3032', 'yellow', 120, -272, -80)
    # Curled finger ends make the hand's silhouette legible.
    for x in (90, 150):
        for z in (-110, -90):
            put(a, '3005', 'yellow', x, -296, z)
    vehicle, clutch = car()
    a.attach(vehicle, to=palm.stud.near((110, -272, -110)), by=clutch, orient=ID)
    # Narrow mechanical neck and a broad helmet with a black, expressive face.
    put(a, '3003', 'dark purple', 0, -360, 0)
    put(a, '3031', 'blue', 0, -368, 0)
    for z in (-20, 20):
        put(a, '3001', 'dark azure', 0, -392, z)
    faces = []
    for x in (-30, -10, 10, 30):
        faces.append(put(a, '47905', 'black', x, -416, -30))
    for f in (faces[0], faces[-1]):
        a.attach('98138p07', to=f.open[0], by=('tube', 0), orient=FRONT, color='white')
    a.attach('3069b', to=faces[1].open[0], by=('hole', 0), orient=FRONT, color='white')
    put(a, '3001', 'dark azure', 0, -416, 20)
    roof = put(a, '3037', 'yellow', 0, -440, -10)
    put(a, '3037', 'yellow', 0, -440, 10, BACK)
    for i in (0, 3):
        a.attach('3957b', to=roof.stud[i], by=('tube', 0), orient=ID, color='blue')
    return a

def townhouse():
    a = Assembly('cream corner office')
    for z in (-20, 20):
        put(a, '3001', 'tan', 0, -24, z)
    put(a, '60598', 'white', 0, -96, -20)
    for y in (-48, -72, -96):
        for x in (-30, 30):
            put(a, '3004', 'medium nougat', x, y, 20, TURN)
        put(a, '3004', 'tan', 0, y, 30)
    for z in (-20, 20):
        put(a, '3020', 'tan', 0, -104, z)
    put(a, '2431', 'light bluish gray', 0, -112, -30)
    put(a, '2431', 'green', 0, -112, 30)
    for x in (-20, 20):
        put(a, '3068b', 'dark tan', x, -112, 0)
    return a

def warehouse():
    a = Assembly('orange brick workshop')
    for z in (-30, 30):
        put(a, '3009', 'dark orange', 0, -24, z)
    put(a, '3001', 'dark tan', 0, -24, 0)
    for x in (-50, 50):
        put(a, '3004', 'bright light yellow', x, -24, 0, TURN)
    for x in (-20, 20):
        put(a, '60592', 'black', x, -72, -30)
    for y in (-48, -72, -96):
        for x in (-50, 50):
            for z in (-20, 20):
                put(a, '3004', 'orange', x, y, z, TURN)
        put(a, '3010', 'bright light yellow', 0, y, 30)
    put(a, '3010', 'orange', 0, -96, -30)
    for z in (-20, 20):
        put(a, '3795', 'reddish brown', 0, -104, z)
    put(a, '2431', 'light bluish gray', 0, -112, -30)
    for x in (-20, 20):
        put(a, '3068b', 'dark tan', x, -112, 0)
    for x in (-20, 20):
        put(a, '2877', 'white', x, -128, 30)
    return a

def build():
    scene = Assembly('SENTINEL — Small Street')
    scene.add(robot())
    scene.add(townhouse(), pose=move(-240, 0, -10))
    scene.add(warehouse(), pose=move(260, 0, 30))
    return scene

if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=25, el=18, width=1500, height=1200)
