"""A long, low railway stake wagon carrying two overhanging timber logs."""
from pathlib import Path

from brickagent import Assembly, ID, UP, Pose, move, spin, check, view

# Turn the two rounded lobes of a log brick into parallel horizontal trunks.
# Successive bricks grow toward -X and +X respectively.
LOG_NEG = Pose((0, 1, 0, 0, 0, 1, 1, 0, 0))
LOG_POS = Pose((0, -1, 0, 0, 0, 1, -1, 0, 0))


def build_wagon():
    wagon = Assembly('Timber stake wagon')
    spine = wagon.add('2456', pose=move(0, 8, 0), color='black')
    deck = wagon.attach('3029', to=spine.stud[0], by=('hole', 13),
                        orient=ID, color='dark bluish gray')
    # Wood-faced end panels finish the exposed flat deck.
    for x in (-100, 100):
        for z in (-20, 20):
            wagon.attach('3068b', to=deck.stud.near((x-10, 0, z-10)),
                         by=('hole', 0), orient=ID, color='dark tan')
    # The two transverse axle plates connect directly to the deck underside.
    for x in (-70, 70):
        axle = wagon.add('2926', pose=move(x, 8, 0) @ spin(UP, 90), color='black')
        for i in range(2):
            rim = wagon.attach('6014b', to=axle.hinge[i], by=('hinge', 0), color='yellow')
            wagon.attach('87697', to=rim.fixed[0], by=('fixed', 0), color='black')
    # Coupling pins project from the end beams below the timber load.
    for x, turn in ((-110, -90), (110, 90)):
        wagon.add('2458', pose=move(x, 8, 0) @ spin(UP, turn),
                  color='dark bluish gray')
    # Mirrored stakes have black sockets and narrower gray upper sections.
    for x in (-60, 60):
        outer = 0 if x < 0 else 1
        for z in (-30, 30):
            foot = wagon.attach('3004', to=deck.stud.near((x-10, 0, z)),
                                by=('hole', 0), orient=ID, color='black')
            wagon.attach('3005', to=foot.stud[outer], by=('hole', 0),
                         orient=ID, color='light bluish gray')
    wagon.attach('2431', to=deck.stud.near((-30, 0, -30)),
                 by=('hole', 0), orient=ID, color='light bluish gray')
    # The central saddle is also the connection between the two load halves.
    holders = []
    for z in (-10, 10):
        pad = wagon.attach('3023b', to=deck.stud.near((-10, 0, z)),
                           by=('hole', 0), orient=ID, color='tan')
        holders.append(wagon.attach('47905', to=pad.stud[1],
                                     by=('hole', 0), orient=spin(UP, 90), color='black'))
    for orientation, side, index in ((LOG_NEG, 1, 0), (LOG_POS, 0, 1)):
        log = wagon.attach('30136', to=holders[0].open[side],
                           by=('hole', index), orient=orientation, color='dark orange')
        for _ in range(3):
            log = wagon.attach('30136', to=log.stud[index], by=('hole', index),
                               orient=orientation, color='dark orange')
        for i in range(2):
            end = wagon.attach('3062b', to=log.stud[i], by=('tube', 0),
                               orient=orientation, color='dark orange')
            if side == 1:
                wagon.attach('3062b', to=end.open[0], by=('tube', 0),
                             orient=orientation, color='reddish brown')
    wagon.attach('2431', to=holders[0].stud[0], by=('hole', 1),
                 orient=spin(UP, 90), color='light bluish gray')
    return wagon


def build():
    scene = Assembly('Timber wagon on rails')
    track = Assembly('Short railway display')
    # Two broad, smooth rails sit on timber sleepers. Their plate thickness
    # keeps the display low and lets the wagon silhouette take precedence.
    for x in (-40, 40):
        track.add('3795', pose=move(x, 0, 0) @ spin(UP, 90), color='reddish brown')
    for z in (-40, 40):
        rail = track.add('3034', pose=move(0, -8, z), color='light bluish gray')
        for column in (0, 4):
            track.attach('87079', to=rail.stud[2*column], by=('hole', 0),
                         orient=ID, color='light bluish gray')
    # Rail surface is y=-16; wheel bottoms are y=38 before translation.
    scene.add(track)
    scene.add(build_wagon(), pose=move(0, -54, 0))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model, Path(__file__).with_name('preview.png'), az=35, el=32)
