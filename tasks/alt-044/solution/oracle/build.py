"""The Bullion Vault — an open steel safe with two stacks of gold bars."""
from brickagent import Assembly, ID, UP, move, spin, check, view

GRAY = 'light bluish gray'
DARK = 'dark bluish gray'
BLACK = 'black'


def build():
    model = Assembly('The Bullion Vault')
    base = model.add('3029', pose=move(0, 0, 0), color=DARK)

    # The floor is extended forward; rear floor plates are tied to the plinth.
    floor_front = model.attach('3034', to=base.stud.near((-70, 0, -30)),
                               by=('hole', 1), orient=ID, color=GRAY)
    floor_middle = model.attach('3034', to=base.stud.near((-70, 0, -10)),
                                by=('hole', 0), orient=ID, color=GRAY)
    rear_floor = []
    for x in (-40, 40):
        rear_floor.append(model.attach('3031', to=base.stud.near((x-30, 0, 30)),
                                        by=('hole', 0), orient=ID, color='blue'))

    # Two columns of double-height bricks on each side make a deep, heavy casing.
    pillars = {}
    for x in (-70, 70):
        for z, floor in ((-40, floor_front), (0, floor_middle)):
            low = model.attach('3245c', to=floor.stud.near((x, -8, z-10)),
                               by=('hole', 0), orient=spin(UP, 90), color=GRAY)
            high = model.attach('3245c', to=low.stud[0], by=('hole', 0),
                                orient=spin(UP, 90), color=GRAY)
            pillars[x,z] = high

    # Dark backing contrasts strongly with the bright bullion.
    back = []
    for x, floor in zip((-30, 30), rear_floor):
        lower = model.attach('3002', to=floor.stud.near((x-20, -8, 30)),
                             by=('hole', 0), orient=ID, color=BLACK)
        for _ in range(3):
            lower = model.attach('3002', to=lower.stud[0], by=('hole', 0),
                                 orient=ID, color=BLACK)
        back.append(lower)
    rear_sides = []
    for x, floor in zip((-70, 70), rear_floor):
        lower = model.attach('3004', to=floor.stud.near((x, -8, 30)),
                             by=('hole', 0), orient=spin(UP, 90), color=GRAY)
        for _ in range(3):
            lower = model.attach('3004', to=lower.stud[0], by=('hole', 0),
                                 orient=spin(UP, 90), color=GRAY)
        rear_sides.append(lower)

    # Interlocking cornice joins the side columns and rear wall.
    for x in (-70, 70):
        model.attach('3010', to=pillars[x,-40].stud[0], by=('hole', 0),
                     orient=spin(UP, 90), color=GRAY)
    for z in (-40, 0):
        model.add('2456', pose=move(0, -128, z), color=BLACK)
    for x in (-40, 40):
        model.add('3001', pose=move(x, -128, 40), color=GRAY)

    for x in (-40, 40):
        for z in (-40, 0):
            model.add('87079', pose=move(x, -136, z), color=GRAY)

    # Two separate piles of bullion, with thin separators and bevelled top bars.
    for x in (-40, 40):
        tray = model.attach('3022', to=floor_middle.stud.near((x-10, -8, -10)),
                            by=('hole', 0), orient=ID, color='tan')
        bar = model.attach('3001', to=tray.stud[2],
                           by=('hole', 4), orient=spin(UP, 90), color='yellow')
        separator = model.attach('3020', to=bar.stud[0], by=('hole', 0),
                                 orient=spin(UP, 90), color='tan')
        bar = model.attach('3001', to=separator.stud[0], by=('hole', 0),
                           orient=spin(UP, 90), color='yellow')
        model.attach('3037', to=bar.stud[0], by=('hole', 0),
                     orient=spin(UP, 90), color='yellow')

    # The entire door is a reusable subassembly on a real turntable hinge.
    door = Assembly('Armoured door')
    pivot = door.add('3679', color=GRAY)
    rows = []
    for level in range(3):
        if level != 1:
            rows.append(door.add('3001', pose=move(-80 if level == 2 else -40, -24*(level+1), 0), color=GRAY))
        else:
            door.add('3010', pose=move(-40, -48, 10), color=GRAY)
            pin = door.add('2458', pose=move(-60, -48, -10), color=DARK)
            for x in (-30, -10):
                door.add('3005', pose=move(x, -48, -10), color=GRAY)
        for x in ((-30, -10) if level == 2 else (-110, -90)):
            door.add('3004', pose=move(x, -24*(level+1), 0) @ spin(UP, 90),
                     color=DARK if level != 1 else BLACK)
    door.add('2431', pose=move(-60, -80, -10), color=GRAY)
    release = door.attach('44728', to=rows[1].stud[5], by=('hole', 0),
                          orient=spin(UP, 180), color='white')
    door.attach('14769', to=release.open[0], by=('hole', 2),
                orient=spin((1, 0, 0), -90), color=DARK)
    door.attach('55981', to=pin.pin[0], by=('socket', 0),
                orient=ID, seat='center', slide=9, color=BLACK)

    hinge_sill = model.attach('11212', to=floor_front.stud.near((50, -8, -50)),
                               by=('hole', 8), orient=ID, color=DARK)
    hinge_base = model.attach('3680', to=hinge_sill.stud.near((50, -16, -90)),
                              by=('hole', 0), orient=ID, color='blue')
    model.attach(door, to=hinge_base.hinge[0], by=pivot.hinge[0],
                 orient=spin(UP, 145))
    return model


if __name__ == '__main__':
    model = build()
    check(model)
    from pathlib import Path
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=-15, el=22)
    view(model, output / 'exterior.png', az=100, el=23)
