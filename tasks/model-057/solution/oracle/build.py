"""The Silent Vault: a cutaway, stud-connected suspension diorama."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def make_spy():
    fig = Assembly('Suspended spy')
    hips = fig.add('3815b', color='black')
    for stem, index in [('3816', 0), ('3817', 1)]:
        fig.attach(stem, to=hips.hinge[index], by=('hinge', 0), color='black')
    torso = fig.attach('973', to=hips.fixed[1], by=('fixed', 0), color='black')
    harness = fig.attach('42446', to=torso.fixed[2], by=('fixed', 0), color='black')
    back_rotation = spin((1,0,0), -90)
    shoulders = fig.attach('3666', to=harness.open[0], by=('post',2), orient=back_rotation, color='black')
    for sign, index in ((1,5),(-1,0)):
        fig.attach('1126', to=shoulders.stud[index], by=('hole',2 if sign == 1 else 0), orient=back_rotation, color='black')
        fig.attach('6141', to=shoulders.hole[index], by=('stud',0), orient=back_rotation, color='black')
    back = fig.attach('87580', to=shoulders.stud[2], by=('hole',0), orient=back_rotation, color='black')
    head = fig.attach('3626bp81', to=torso.pin[0], by=('socket',0), slide=8, yaw=20, color='light nougat')
    fig.attach('3901', to=head.open[0], color='dark brown')
    return fig, back.clip[0]


def build():
    scene = Assembly('THE SILENT VAULT')
    studs = {}
    def register(occ):
        for kind in ('stud', 'open'):
            for c in getattr(occ, kind):
                studs[tuple(round(v, 7) for v in c.at)] = c
        return occ
    def seat(stem, x, y, z, color='white', rotation=ID):
        # Author a real join wherever a grid-seated part has a receiver.
        holes = connectors(stem, 'hole')
        pose = move(x, y, z) @ rotation
        for i, h in enumerate(holes):
            key = tuple(round(v, 7) for v in pose(h.at))
            if key in studs:
                return register(scene.attach(stem, to=studs[key], by=('hole', i), orient=rotation, color=color))
        return register(scene.add(stem, pose=pose, color=color))

    # A dark display plinth, with the room's white floor inset one stud.
    seat('91405', 0, 8, 0, 'black')
    seat('91405', 0, 0, 0, 'dark bluish gray')
    for x in range(-100, 121, 40):
        for z in range(-100, 121, 40):
            if not (x in (-20, 20) and z == -100): seat('3068b', x, -8, z)
    for v in range(-100, 101, 40):
        seat('3069b', 130, -8, v, rotation=spin(UP, 90))
        seat('3069b', v, -8, 130)
    seat('3070b', 130, -8, 130)
    for v in range(-120, 121, 40):
        seat('3069b', 150, -8, v, 'black', spin(UP, 90))
    for v in range(-120, 121, 40):
        seat('3069b', v, -8, 150, 'black')
    seat('3070b', 150, -8, 150, 'black')

    # White back and side walls. Broad tall bricks give clean vault surfaces.
    for x, stem in [(-100, '3754'), (20, '3754'), (120, '3010')]:
        if stem == '3754':
            seat(stem, x, -120, -150)
        else:
            for y in (-24, -48, -72, -96, -120): seat(stem, x, y, -150)
    for z in (-80, 40):
        seat('3754', -150, -120, z, rotation=spin(UP, 90))
    for y in (-144, -168, -192):
        for x in (-80, 80): seat('3008', x, y, -150)
        for z in (-80, 40): seat('3009', -150, y, z, rotation=spin(UP, 90))
    # Thin pilasters and low skirting make the white walls feel architectural.
    for x in (-130, 130):
        for y in range(-24, -193, -24): seat('3005', x, y, -130, 'light bluish gray')
    for x in (-80, 0, 80): seat('3010', x, -24, -130)
    for z in (-80, 0, 80): seat('3010', -130, -24, z, rotation=spin(UP, 90))

    # Tile caps finish the skirting, exposed wall ends, and display border.
    for x in (-80, 0, 80): seat('2431', x, -32, -130)
    for z in (-80, 0, 80): seat('2431', -130, -32, z, rotation=spin(UP,90))
    seat('3070b', -130, -8, 130)
    for z in (110, 130, 150): seat('3070b', -150, -8, z, 'black')
    seat('3070b', -150, -200, 90)
    seat('2431', 120, -200, -150)

    # Partial ceiling: an actual four-stud-square opening remains at its center.
    seat('3028', -100, -200, -40, rotation=spin(UP, 90))
    seat('3958', 20, -200, -100)
    seat('3795', 60, -200, 20, rotation=spin(UP, 90))
    seat('3020', 0, -200, 60)
    # A second course joins the cantilevered hatch edges to the supported deck.
    seat('3020', -60, -208, -40, rotation=spin(UP, 90))
    seat('3022', -60, -208, 20)
    seat('3020', 60, -208, -20, rotation=spin(UP, 90))
    seat('3034', 0, -208, 60)
    # Hatch rim and clean roof tiles.
    for x in (-50, 50):
        for z in (-20, 20): seat('3069b', x, -216, z, 'dark bluish gray', spin(UP, 90))
    seat('2431', 0, -216, 50, 'dark bluish gray')
    seat('3020', 0, -208, -40, 'black')
    seat('3070b', -10, -216, -50, 'black')
    for z in (-100, -60, -20, 20, 60):
        for x in (-140, -100): seat('3068b', x, -208, z)
    for x in (-20, 20, 60):
        for z in (-140, -100): seat('3068b', x, -208, z)
    for x in (-140, -100): seat('3068b', x, -208, -140)
    for z in (-140,-100): seat('3068b', -60, -208, z)
    seat('2431', 0, -216, 70)
    for x in (-60,60): seat('3068b', x, -216, 60)
    seat('2431', -70, -216, -40, rotation=spin(UP,90))
    seat('3069b', -70, -216, 20, rotation=spin(UP,90))
    seat('2431', 70, -216, -20, rotation=spin(UP,90))
    seat('3070b', 70, -208, 30)
    # Suspension clamp is tucked into the rear edge of the open hatch.
    seat('3024', 10, -216, -30, 'black')
    clamp = seat('4085c', 10, -224, -30, 'black', spin(UP, 180))
    cable = scene.attach('76260', to=clamp.clip[0], by=('bar', 0), orient=ID, slide=-76, color='black')
    fig, harness_clip = make_spy()
    scene.attach(fig, to=cable.bar[0], by=harness_clip, orient=spin(UP,-35) @ spin((1,0,0),90), slide=-78)

    # Hinged lid stands open above the ceiling, with an inset gray seal.
    hinge_base = seat('3937', 0, -224, -70, 'dark bluish gray')
    hinge_top = scene.attach('3938', to=hinge_base.hinge[0], by=('hinge', 0), orient=spin((1, 0, 0), 70), color='dark bluish gray')
    lid_rotation = spin((1, 0, 0), 70) @ spin(UP, 90)
    lid = scene.attach('3032', to=hinge_top.open[0], by=('hole', 2), orient=lid_rotation, color='white')
    for idx in (0, 8, 16):
        scene.attach('3068b', to=lid.stud[idx], by=('hole', 0), orient=lid_rotation, color='white')
        scene.attach('3068b', to=lid.stud[idx+2], by=('hole', 0), orient=lid_rotation, color='white')

    # One floor-mounted workstation, facing the approaching spy.
    # Leave its footprint untiled: feet and plinth attach directly to the floor plate.
    # A narrow column carries a generous keyboard shelf and a vertical monitor.
    terminal = Assembly('Vault terminal')
    foot = terminal.add('3020', color='light bluish gray')
    col = terminal.attach('3003', to=foot.stud[2], by=('hole', 0), color='white')
    col2 = terminal.attach('3003', to=col.stud[0], by=('hole', 0), color='white')
    desk = terminal.attach('3020', to=col2.stud[0], by=('hole', 2), color='light bluish gray')
    terminal.attach('3069bpc0', to=desk.stud[1], by=('hole', 0), color='white')
    terminal.attach('3069b', to=desk.stud[5], by=('hole', 0), color='white')
    # Screen studs face the room, and the printed green display stays singular.
    mount = terminal.attach('3004', to=desk.stud[0], by=('hole', 0), color='white')
    snot1 = terminal.attach('87087', to=mount.stud[0], by=('hole', 0), orient=spin(UP, 180), color='white')
    snot2 = terminal.attach('87087', to=mount.stud[1], by=('hole', 0), orient=spin(UP, 180), color='white')
    screen = terminal.attach('3022', to=snot1.open[0], by=('hole', 0), orient=spin((1,0,0), -90), color='black')
    terminal.attach('3068bp7d', to=screen.stud[0], by=('hole', 0), orient=spin((1,0,0),-90), color='black')
    # Grid position aligns the pedestal under the terminal with the baseplate.
    scene.add(terminal, pose=move(0, -8, -100))
    display = Assembly('The Silent Vault')
    display.add(scene, pose=spin(UP, 180))
    return display


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(str(output / 'model.mpd'))
    view(model, str(output / 'preview.png'), az=30, el=18)
