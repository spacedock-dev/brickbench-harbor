from brickagent import Assembly, ID, UP, move, spin, check, measure

AZ = "medium azure"


def rot(a):
    return spin(UP, a)


def _apply(R, x, z):
    r = R.rot
    return (r[0] * x + r[2] * z, r[6] * x + r[8] * z)


def put(asm, stem, cx, cz, top, R=ID, color=None):
    """Seat a part so its footprint centre is at (cx, cz) and its underside rests at height y=top."""
    lo, hi = measure(stem)
    bx, bz = (lo[0] + hi[0]) / 2, (lo[2] + hi[2]) / 2
    rx, rz = _apply(R, bx, bz)
    return asm.add(stem, pose=move(cx - rx, top - hi[1], cz - rz) @ R, color=color)


def teapot():
    t = Assembly("teapot")
    put(t, "3020", 0, 0, 0, color=AZ)                       # foot
    put(t, "3020", 0, 0, -8, color=AZ)
    y = -16                                                 # base 4x2 hides the SNOT
    lug = put(t, "47905", -30, 10, y, R=rot(90), color="red")
    put(t, "4070", -10, 10, y, R=rot(90), color="green")    # takes the lug's inner stud
    put(t, "3005", 10, 10, y, color="light bluish gray")
    socket = put(t, "4070", 30, 10, y, R=rot(-90), color="green")
    put(t, "3010", 0, -10, y, color=AZ)
    y -= 24                                                 # belly flares out
    for x in (-20, 20):
        put(t, "3660b", x, -20, y, color=AZ)
        put(t, "3660b", x, 20, y, R=rot(180), color=AZ)
    y -= 24                                                 # domed shoulders with the spout root
    for k in (0, 2, 3):
        t.add("3045", pose=rot(90 * k) @ move(10, y - 24, -10), color=AZ)
    put(t, "3040b", 10, 20, y, R=rot(180), color=AZ)
    put(t, "54200", 30, 30, y, R=rot(180), color=AZ)
    put(t, "3665a", 40, 10, y, R=rot(90), color=AZ)
    y -= 24                                                 # spout tip and lid
    put(t, "3040b", 60, 10, y, R=rot(-90), color=AZ)
    put(t, "14769", 0, 0, y, color="dark bluish gray")
    t.attach("3659", to=lug.open.near((-50, -30, 10)), by=("hole", 0),
             orient=spin((0, 0, 1), -90), color="red")
    return t, socket.hole[0]


def cake_plate():
    c = Assembly("cake")
    plate = c.add("15397", color="medium lavender")
    layer = c.attach("3023b", to=plate.stud[2], by=("hole", 0), orient=rot(-90), color="tan")
    layer = c.attach("3023b", to=layer.stud[0], by=("hole", 0), orient=rot(-90), color="orange")
    icing = c.attach("3040b", to=layer.stud[0], by=("hole", 1), orient=ID, color="white")
    c.attach("6141", to=icing.stud[0], color="red")
    return c


def build():
    scene = Assembly("tea tray")
    scene.add("3028", color="bright green")
    for x, a in ((-110, 90), (110, 90)):
        put(scene, "3659", x, 0, 0, R=rot(a), color="red")
    tp, socket = teapot()
    pot = scene.add(tp, pose=move(-20, 0, 0))
    scene.add(cake_plate(), pose=move(-70, -8, -30))
    # the fallen cup, its dome plugged into the teapot base, lies in a blue puddle
    scene.attach("30367c", to=pot.connector(socket), by=("open", 0), color="white")
    for cx, cz, stem, col, R in ((40, -30, "3710", "blue", ID),
                                 (90, -20, "3710", "blue", rot(90)),
                                 (60, -10, "3023b", "dark azure", ID),
                                 (60, 10, "3023b", "dark azure", ID),
                                 (60, -50, "3023b", "dark azure", ID)):
        put(scene, stem, cx, cz, 0, R=R, color=col)
    # upright cup on its saucer
    put(scene, "14769", 80, 40, 0, color="dark bluish gray")
    scene.add("30367c", pose=move(80, -12, 40) @ spin((1, 0, 0), 180), color="white")
    return scene


if __name__ == "__main__":
    m = build()
    check(m)
    m.write("model.mpd")
