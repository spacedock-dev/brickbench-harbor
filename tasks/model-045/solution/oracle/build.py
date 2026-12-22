from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

GRAY = 'light bluish gray'


def paperclip():
    m = Assembly('Paperclip — rounded wire and expressive face')
    # The outline is built flat; its front is -Y and its long axis is Z.
    curves = [
        ('48092', 0, -300, 0), ('48092', 0, -300, -90),
        ('3063b', 50, -30, 90), ('3063b', -10, -30, 180),
        ('3063b', 10, -210, 0), ('3063b', -10, -210, -90),
    ]
    for stem, x, z, angle in curves:
        c = m.add(stem, pose=move(x, 0, z) @ spin(UP, angle), color=GRAY)
        for stud in c.stud:
            # The lower ends of the large arch carry the eye bridge.
            if (abs(stud.at[0]) == 70 and stud.at[2] == -310) or (abs(stud.at[0]) == 50 and stud.at[2] == -350):
                continue
            m.attach('98138', to=stud, by=('tube', 0), orient=ID, color=GRAY)
    straight = [
        ('3008', -70, -220, 90), ('3004', -70, -120, 90),
        ('3008', 70, -220, 90), ('3622', 70, -110, 90), ('3004', 70, -60, 90),
        ('3008', -30, -120, 90), ('3622', 30, -170, 90), ('3004', 30, -120, 90),
        ('3004', 20, -10, 0),
    ]
    tiles = {'3008': '4162', '3004': '3069b', '3622': '63864'}
    for stem, x, z, angle in straight:
        b = m.add(stem, pose=move(x, 0, z) @ spin(UP, angle), color=GRAY)
        m.attach(tiles[stem], to=b.stud[0], by=('hole', 0),
                 orient=spin(UP, angle), color=GRAY)
    seams = [
        ((-10,-370),(10,-370)),
        ((-70,-310),(-70,-290)), ((-70,-150),(-70,-130)),
        ((70,-310),(70,-290)), ((70,-150),(70,-130)),
        ((70,-90),(70,-70)), ((30,-150),(30,-130)),
        ((70,-50),(70,-30)), ((50,-10),(30,-10)),
        ((10,-10),(-10,-10)), ((-30,-30),(-30,-50)),
        ((-30,-190),(-30,-210)), ((-10,-230),(10,-230)),
        ((30,-210),(30,-190)),
    ]
    for (x1,z1),(x2,z2) in seams:
        m.add('3023', pose=move((x1+x2)/2,24,(z1+z2)/2) @
              spin(UP, 90 if x1 == x2 else 0), color=GRAY)
    # Rear ball socket is both a structural splice and the display mounting point.
    for x in (10,30):
        m.add('3024', pose=move(x,32,-10), color=GRAY)
    socket = m.add('14418', pose=move(20,40,-10), color=GRAY)
    # A shallow bridge makes both eyes one sturdy module.
    washers = []
    for x in (-70,70):
        washers.append(m.add('3024', pose=move(x,-8,-310), color=GRAY))
    bridge = m.attach('3034', to=washers[0].stud[0], by=('hole',0), orient=ID, color=GRAY)
    m.add('3068b', pose=move(0,-24,-300), color=GRAY)
    for x in (-50,50):
        pad = m.attach('6141', to=bridge.stud.near((x,-16,-310)), by=('tube',0), orient=ID, color='white')
        eye = m.attach('3960', to=pad.stud[0], by=('tube',0), orient=ID, color='white')
        m.attach('14769', to=eye.stud[0], by=('tube',0), orient=ID, color='black')
    # Brows are raised off the arch on small hidden stalks and turned on a stud.
    for x, angle in ((-50,-12),(50,12)):
        stalk = m.add('3023', pose=move(x,-8,-360) @ spin(UP,90), color=GRAY)
        m.attach('63864', to=stalk.stud.near((x,-8,-370)), by=('hole',1),
                 orient=spin(UP,angle), color='black')
    return m, socket.ball[0]


def build():
    scene = Assembly('A little help with your paperwork')
    # A thin sheet with its front-right corner folded back.
    bases = [
        ('92438',-80,0), ('41539',80,-80),
        ('3036',60,80), ('3795',140,60),
    ]
    for stem,x,z in bases:
        scene.add(stem, pose=move(x,0,z) @ spin(UP, 0 if stem == '41539' else 90), color='white')
    scene.add('26601', pose=move(140,0,140) @ spin(UP,90), color='white')
    # Tile the entire sheet; the tiling bridges all four underlying plates.
    # One-stud-wide text rows interrupt the otherwise smooth white surface.
    occupied = set()
    for z, start, length in ((-10,-70,6),(30,-70,5),(70,-70,4)):
        ids = {6:'6636',5:None,4:'2431'}
        if length == 5:
            scene.add('63864', pose=move(start+20,-8,z), color=GRAY)
            scene.add('3069b', pose=move(start+70,-8,z), color=GRAY)
        else:
            scene.add(ids[length], pose=move(start+(length-1)*10,-8,z), color=GRAY)
        occupied.update((start+i*20,z) for i in range(length))
    # Reserve four studs for the discreet mounting pedestal at the rear.
    mount_cells = {(-10,-110),(10,-110),(-10,-90),(10,-90)}
    occupied.update(mount_cells)
    # Pack remaining surface into long white tiles without covering text or mount.
    for z in range(-150,151,20):
        x = -150
        while x <= 150:
            if (x,z) in occupied or (x >= 130 and z >= 130):
                x += 20
                continue
            run = 0
            while x+run*20 <=150 and (x+run*20,z) not in occupied and not (x+run*20>=130 and z>=130):
                run += 1
            for length, stem in ((8,'4162'),(6,'6636'),(4,'2431'),(3,'63864'),(2,'3069b'),(1,'3070b')):
                while run >= length:
                    scene.add(stem, pose=move(x+(length-1)*10,-8,z), color='white')
                    x += length*20
                    run -= length
    scene.add('26601', pose=move(140,-8,140) @ spin(UP,90), color=GRAY)
    scene.add('35787', pose=move(140,-16,140), color='white')
    # Thin underside splices and matching corner feet keep the sheet rigid and level.
    for x,z,stem in ((0,-80,'3034'),(0,80,'3034'),(120,60,'3020'),(120,130,'3710'),(-140,-140,'3022'),(140,-140,'3022'),(-140,140,'3022')):
        scene.add(stem, pose=move(x,8,z), color='white')
    pedestal = scene.add('3003', pose=move(0,-24,-100), color='white')
    pedestal = scene.attach('3003', to=pedestal.stud[0], by=('hole',0), orient=ID, color='white')
    ball = scene.attach('22890', to=pedestal.stud[0], by=('hole',0), orient=spin(UP,90), color=GRAY)
    clip, joint = paperclip()
    lean = spin((0,0,1),8) @ spin((1,0,0),-102)
    scene.attach(clip, to=ball.ball[0], by=joint, orient=lean)
    display = Assembly('Paperclip and folded sheet')
    display.add(scene, pose=spin(UP,180))
    return display


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=24, width=1400, height=1200)
