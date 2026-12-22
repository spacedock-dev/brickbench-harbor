"""Little green interplanetary parcel courier on its gray service cradle."""
from brickagent import Assembly, ID, UP, spin, check, view


def build():
    ship = Assembly('Green delivery spaceship')
    axial = spin((0, 0, 1), -90)
    rings = [ship.add('6222', pose=axial, color='green')]
    for i in range(1, 7):
        previous_studs = rings[-1].open if i-1 in (0, 3, 4) else rings[-1].stud
        stem = '6222' if i in (3, 4) else '87081'
        rings.append(ship.attach(stem, to=previous_studs[3], by=('hole', 3), orient=axial, color='green'))
    # Four rounded corner bricks form a closed, stud-free hemispherical nose.
    for index in (3,4,7,8):
        ship.attach('3005', to=rings[-1].stud[index], by=('hole',0), orient=axial, color='green')
    for index, angle in [(0,0),(6,90),(11,180),(5,270)]:
        ship.attach('5906', to=rings[-1].stud[index], by=('hole',1), orient=axial @ spin(UP,angle), color='green')

    # Raised cockpit: green sill, a continuous smoked window belt, curved roof.
    pin = ship.attach('4274', to=rings[4].socket[3], by=('pin', 0), align=((1,0,0), UP), color='green')
    sill = ship.attach('3020', to=pin.open[0], by=('tube', 1), orient=ID, color='green')
    windows = []
    for i in (0, 1, 4, 5):
        windows.append(ship.attach('3004', to=sill.stud[i], by=('hole', 0), orient=ID, color='black'))
    # Fill the elevated underside of each curved roof panel.
    ship.attach('3023', to=windows[0].stud[1], by=('hole',0), orient=spin(UP,90), color='green')
    ship.attach('3023', to=windows[2].stud[0], by=('hole',0), orient=spin(UP,90), color='green')
    # Two curved panels meet at the crown, leaving a clean dark strip below.
    ship.attach('15068', to=windows[1].stud[0], by=('hole', 2), orient=spin(UP, -90), color='green')
    ship.attach('15068', to=windows[2].stud[1], by=('hole', 2), orient=spin(UP, 90), color='green')

    # Three radial swept fins, each secured by a studded Technic socket adapter.
    for socket_index, outward, roll in [(3, UP, ID), (1, (0,0,-1), spin((1,0,0),90)), (2, (0,0,1), spin((1,0,0),-90))]:
        adapter = ship.attach('4274', to=rings[0].socket[socket_index], by=('pin',0), align=((1,0,0), outward), color='green')
        rail = ship.attach('3710', to=adapter.open[0], by=('post',1), orient=roll, color='green')
        fin = ship.attach('2340', to=rail.stud[0], by=('hole',0), orient=roll @ spin(UP,-90), color='red')

        ship.attach('3069b', to=fin.open[0], by=('hole',0), orient=roll, color='red')

    # Postal insignia on both sides identifies the delivery service.
    for socket_index, outward, panel_orient in [(1,(0,0,-1),spin((1,0,0),90)), (2,(0,0,1),spin((1,0,0),-90))]:
        badge_pin = ship.attach('4274', to=rings[4].socket[socket_index], by=('pin',0), align=((1,0,0),outward), color='green')
        ship.attach('3069bp01', to=badge_pin.open[0], by=('hole',1), orient=panel_orient, color='white')

    # A flared metal exhaust bell on the aft end, with an orange inner nozzle.
    bell = ship.attach('3943b', to=rings[0].hole[3], by=('stud',0), orient=axial, color='dark bluish gray')
    engine_axis = ship.attach('3705', to=bell.cross[0], by=('axle',0), orient=ID, slide=-12, color='dark bluish gray')
    aft = axial @ spin((1,0,0),180)
    exhaust = ship.attach('3960', to=engine_axis.axle[0], by=('cross',0), orient=aft, slide=-36, color='dark bluish gray')
    glow = ship.attach('4740', to=exhaust.stud[0], by=('tube',0), orient=aft, color='trans orange')
    ship.attach('98138', to=glow.open[0], by=('tube',0), orient=aft, color='trans orange')

    # Solid, low gray cradle, attached directly to the belly socket.
    cradle_pin = ship.attach('65826', to=rings[3].socket[0], by=('pin',0), align=((1,0,0),(0,1,0)), color='light bluish gray')
    saddle = ship.attach('18674', to=cradle_pin.tube[0], by=('open',0), orient=ID, color='light bluish gray')
    column = ship.attach('3001', to=saddle.hole[0], by=('stud',2), orient=ID, color='light bluish gray')
    base = ship.attach('3032', to=column.hole[0], by=('stud',5), orient=ID, color='dark bluish gray')
    return ship


if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=225, el=22)
