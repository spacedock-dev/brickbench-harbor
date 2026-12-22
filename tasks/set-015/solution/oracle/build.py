"""Tank over a crushed lime car in a schoolyard: spectators behind a rope, school behind them."""

import numpy as np
from brickagent import *
from brickagent.physics import _mesh

# ---- from tankcore ------------------------------------------------------------
OL = "olive green"

DG = "dark bluish gray"

BK = "black"

def rect(a, stem, cx, cz, ytop, color, along="x"):
    """Place a rectangular part with its top face at ytop, centred at (cx, cz); along= long axis."""
    (x0, _, z0), (x1, _, z1) = measure(stem)
    pose = move(cx, ytop, cz)
    if along == "z" and (x1 - x0) > (z1 - z0) or along == "x" and (x1 - x0) < (z1 - z0):
        pose = pose @ spin(UP, 90)
    return a.add(stem, pose=pose, color=color)

def loop(nstraight=20, bar_index=None):
    """Closed 3873 tread loop; returns assembly and the 3249 bar connector."""
    m = Assembly("tread")
    turns = [0] * nstraight + [-22.5] * 8 + [0] * nstraight + [-22.5] * 8
    first = m.add("3249" if bar_index == 0 else "3873", color=BK)
    prev, bar = first, (first.bar[0] if bar_index == 0 else None)
    for i, t in enumerate(turns[1:], start=1):
        stem = "3249" if i == bar_index else "3873"
        prev = m.attach(stem, to=prev.hinge[0], by=("hinge", 1), yaw=t, color=BK)
        if i == bar_index:
            bar = prev.bar[0]
    return m, bar

# ---- from tank1 ------------------------------------------------------------
def core():
    t = Assembly("tank")
    # fender layer, top y=0
    rect(t, "3027", 0, 0, 0, OL)
    for sx in (-1, 1):
        rect(t, "3032", sx*200, 0, 0, OL, along="z")
        for sz in (-1, 1):
            rect(t, "3032", sx*180, sz*100, 0, OL)
    for sz in (-1, 1):
        rect(t, "3029", 0, sz*100, 0, OL)
    walls = {}
    for sz in (-1, 1):
        z = sz*50
        # layer A (top 8): gap for clip at x in [20,40]
        rect(t, "3009", -100, z, 8, DG); rect(t, "3004", -20, z, 8, DG)
        clip = t.add("60476", pose=move(10, 8, z) @ spin(UP, 90 if True else 0), color=DG)
        walls[sz] = clip
        rect(t, "3010", 80, z, 8, DG); rect(t, "3622", 150, z, 8, DG)
        rect(t, "3005", -170, z, 8, DG)
        # layer B plates
        for ytop in (32, 40):
            rect(t, "3460", -100 if ytop == 32 else -80, z, ytop, DG)
            rect(t, "3460", 80 if ytop == 32 else 100, z, ytop, DG)
            rect(t, "3623" if ytop == 32 else "3623", -150 if ytop==40 else 190-20, z, ytop, DG) if False else None
        # layer C technic bricks
        tb1 = rect(t, "3702", -100, z, 48, DG)
        tb2 = rect(t, "3700", 0, z, 48, DG)
        tb3 = rect(t, "3702", 100, z, 48, DG)
        walls[(sz, 'tb')] = (tb1, tb2, tb3)
    return t, walls

# ---- from tank3 ------------------------------------------------------------
def running_gear(t, w):
    for sz in (1, -1):
        L, bar = loop(20, 39 if sz == 1 else 35)
        t.attach(L, to=w[sz].clip[0], by=bar, orient=spin(UP, 90 if sz == 1 else -90), slide=-12.4 * sz)
        tbs = w[(sz, 'tb')]
        for x in (-160, -80, 0, 80, 160):
            tb = min(tbs, key=lambda b: min(abs(s.at[0] - x) for s in b.socket))
            sock = tb.socket.near((x, 58, sz * 50))
            if abs(x) == 160:
                ax = t.attach("4519", to=sock, by=("axle", 0), slide=-25 * sz, color=DG)
                sp = t.attach("32007", to=ax.axle[0], by=("socket", 0), slide=-13 * sz * (1 if ax.axle[0].axis[2] < 0 else -1), color=DG)
                pass  # print('sprocket', np.round(sp.socket[0].at, 1))
            else:
                ax = t.attach("3705", to=sock, by=("axle", 0), slide=-30 * sz, color=DG)
                for zc in (70, 106):
                    d = (zc * sz - ax.axle[0].at[2]) * (-1 if ax.axle[0].axis[2] < 0 else 1)
                    rw = t.attach("4185", to=ax.axle[0], by=("cross", 0), slide=d, color=DG)
                    pass  # print('wheel', np.round(rw.cross[0].at, 1))
    return t

# ---- from upper ------------------------------------------------------------
def upper(t):
    for sz in (-1, 1):
        z = sz * 90
        rect(t, "3008", -160, z, -24, OL); rect(t, "3008", 0, z, -24, OL); rect(t, "3009", 140, z, -24, OL)
    rect(t, "3008", -230, 0, -24, OL, along="z")
    for z, st in ((-60, "3037"), (0, "3039"), (60, "3037")):
        t.add(st, pose=move(210, -24, z) @ spin(UP, 90), color=OL)
    for x, st in ((-180, "3033"), (-60, "3033"), (60, "3033"), (160, "3030")):
        rect(t, st, x, 0, -32, OL, along="z")
    # slope top row tiles
    rect(t, "6636", 210, -40, -32, OL, along="z"); rect(t, "2431", 210, 60, -32, OL, along="z")
    # engine grilles
    for x in (-230, -210, -190, -170):
        for z in (-80, -40, 0, 40, 80):
            rect(t, "2412b", x, z, -40, DG, along="z")
    for x in (-140, -100, -60):
        for z, st in ((-60, "87079"), (20, "87079"), (80, "3068b")):
            rect(t, st, x, z, -40, OL, along="z")
    for z in (50, 70, 90, -50, -70, -90):
        rect(t, "2431", 0, z, -40, OL)
    for z in (-80, -40, 0, 40, 80):
        rect(t, "87079", 80, z, -40, OL)
    for z in (-80, -40, 40, 80):
        rect(t, "87079", 160, z, -40, OL)
    rect(t, "3068b", 140, 0, -40, OL)
    ring = t.add("3403c01", pose=move(0, -56, 0), color=DG)
    return ring

def turret(t, top=True):
    y0 = -64  # base plate top
    base = rect(t, "3033", 0, -20, y0, OL); rect(t, "3832", 0, 60, y0, OL)
    for sz in (-1, 1):
        rect(t, "3008", -20, sz * 70, y0 - 24, OL)
        t.add("3038", pose=move(70, y0 - 24, sz * 50) @ spin(UP, 90), color=OL)
    rect(t, "3009", -90, 0, y0 - 24, OL, along="z")
    rect(t, "3004", 70, 0, y0 - 24, OL, along="z")
    jumper = rect(t, "3794b", 90, 0, y0 - 8, OL, along="z")
    mant = t.attach("87087", to=jumper.open[0], by=("hole", 0), orient=spin(UP, 90), color=OL)
    p = mant
    conn = mant.open[0]
    for i in range(6):
        p = t.attach("3062b", to=conn, by=("tube", 0), color=OL)
        conn = p.open[0]
    if top:
        rect(t, "41539", -20, 0, y0 - 32, OL); rect(t, "3460", 70, 0, y0 - 32, OL, along="z")
    return base

# ---- from detail ------------------------------------------------------------
TILESET = [((4, 4), "1751"), ((2, 4), "87079"), ((4, 2), "87079"), ((1, 8), "4162"), ((8, 1), "4162"), ((2, 2), "3068b"),
           ((1, 6), "6636"), ((6, 1), "6636"), ((1, 4), "2431"), ((4, 1), "2431"), ((1, 3), "63864"), ((3, 1), "63864"),
           ((1, 2), "3069b"), ((2, 1), "3069b"), ((1, 1), "3070b")]

def tile_grid(a, x0, x1, z0, z1, ytop, color, holes=(), tiles=TILESET):
    """Cover the stud rectangle [x0,x1]x[z0,z1] (LDU, multiples of 20) with tiles, skipping hole rectangles."""
    nx, nz = (x1 - x0) // 20, (z1 - z0) // 20
    free = np.ones((nx, nz), bool)
    for hx0, hx1, hz0, hz1 in holes:
        free[max(0, (hx0 - x0) // 20):max(0, (hx1 - x0) // 20), max(0, (hz0 - z0) // 20):max(0, (hz1 - z0) // 20)] = False
    for i in range(nx):
        for j in range(nz):
            if not free[i, j]:
                continue
            for (w, h), stem in tiles:
                if i + w <= nx and j + h <= nz and free[i:i + w, j:j + h].all():
                    free[i:i + w, j:j + h] = False
                    rect(a, stem, x0 + 20 * i + 10 * w, z0 + 20 * j + 10 * h, ytop, color, along="x" if w >= h else "z")
                    break

def headlight(a, x, z, ytop, facing, body=OL, lens="trans clear"):
    """1x1 headlight brick (top at ytop) with a round tile lens; facing=+1 for +X, -1 for -X."""
    hb = a.add("4070", pose=move(x, ytop, z) @ spin(UP, 90 * facing), color=body)
    a.attach("98138", to=hb.open[0], by=("tube", 0), color=lens)
    return hb

# ---- from detail3 ------------------------------------------------------------
def turret_top(t):
    """Top plates at y=-96 over x[-100,80] z[-80,80], leaving a 2x2 commander opening at x[-80,-40] z[20,60]."""
    y = -96
    rect(t, "3034", -20, -60, y, OL)
    for z in (-30, -10, 10, 70):
        rect(t, "3460", -20, z, y, OL)
    rect(t, "3023b", -90, 40, y, OL, along="z")
    rect(t, "3021", -10, 40, y, OL)
    rect(t, "3022", 40, 40, y, OL)
    rect(t, "3460", 70, 0, y, OL, along="z")

def tank_details2(t, turret_base, swing=(230, 180), head_yaw=0):
    for sz in (-1, 1):
        z = sz * 130
        for x in range(-160, 161, 80):
            rect(t, "2653", x, z, 8, OL)
        for x in (-210, 210):
            rect(t, "3005", x, z, 8, OL)
        for x, st in ((-140, "3460"), (0, "3666"), (140, "3460")):
            rect(t, st, x, z, 32, DG)
        rect(t, "3001", -200, sz * 120, -24, OL)
        rect(t, "87079", -200, sz * 120, -32, DG)
        tile_grid(t, -160, 220, sz * 120 - 20, sz * 120 + 20, -8, OL)
        headlight(t, 230, sz * 130, -24, 1)
        rect(t, "3070b", 230, sz * 110, -8, OL)
        # rear lights on the fender tail
    rect(t, "4150", 180, 0, -40, DG)
    turret_top(t)
    rect(t, "4150", -60, -40, -104, OL)
    rect(t, "3633", -90, -40, -120, DG, along="z")
    t.add("2569", pose=move(-70, -104, -70), color=BK)
    t.add("2569", pose=move(-90, -104, 70), color=BK)
    tile_grid(t, -100, 80, -80, 80, -104, OL,
              holes=((-80, -40, 20, 60), (-80, -40, -60, -20), (-100, -80, -80, 0), (-80, -60, -80, -60), (-100, -80, 60, 80)))
    # commander standing on the turret floor, emerging from the opening
    cmd, foot = fig("973", OL, OL, head="3626bpa3", hat="87998", hatc=OL, item=("30162", BK), arm_swing=swing, head_yaw=head_yaw, name="commander")
    t.attach(cmd, to=turret_base.stud.near((-70, -64, 30)), by=foot, orient=ID)
    return t

# ---- from car2 ------------------------------------------------------------
LIME = "lime"

SV = "flat silver"

TLB = "trans light blue"

def wheel(c, row_studs, x, side, th):
    """Hinged, splayed wheel on the chassis edge row; side=-1 for -Z, +1 for +Z."""
    stud = row_studs.near((x - 10 * (1 if side < 0 else -1), -8, side * 50))
    h1 = c.attach("60471", to=stud, by=("hole", 0), orient=ID if side < 0 else spin(UP, 180), color=BK)
    h2 = c.attach("44567b", to=h1.hinge[0], by=("hinge", 0), yaw=180 + th, color=BK)
    wp = c.attach("21445", to=h2.stud[1], by=("hole", 0), yaw=270, color=BK)
    rim = c.attach("50944", to=wp.hinge[0], by=("hinge", 0), color=SV)
    c.attach("50951", to=rim.fixed[0], by=("fixed", 0), color=BK)

# ---- from car3 ------------------------------------------------------------
def car():
    c = Assembly("crushed car")
    ch = rect(c, "3033", 0, 0, -8, BK)
    for side in (-1, 1):
        z = side * 50
        wheel(c, ch.stud, 80, side, 35)
        wheel(c, ch.stud, -80, side, 20)
        rect(c, "3666", 0, z, -16, LIME)
        rect(c, "6111", 0, z, -40, LIME)
    # front: bumper, headlights, grille
    rect(c, "3710", 90, 0, -16, BK, along="z")
    for z in (-30, 30):
        headlight(c, 90, z, -40, 1, body=BK)
    rect(c, "2877", 90, 0, -40, BK, along="z")
    # rear: bumper, tail lights
    rect(c, "3710", -90, 0, -16, BK, along="z")
    rect(c, "3010", -90, 0, -40, LIME, along="z")
    # black bonnet: plates, then a curved nose
    rect(c, "3795", 80, 0, -48, BK, along="z"); rect(c, "3666", 50, 0, -48, BK, along="z")
    rect(c, "3666", 50, 0, -56, BK, along="z"); rect(c, "6636", 50, 0, -64, BK, along="z")
    for z in range(-50, 51, 20):
        c.add("11477", pose=move(80, -48, z) @ spin(UP, 90), color=BK)
    # crushed roof, broken screens
    rect(c, "3958", -20, 0, -48, LIME)
    rect(c, "3666", -90, 0, -48, LIME, along="z")
    for z in (-50, 50):
        rect(c, "98138", -90, z, -56, "trans red")
    rect(c, "6636", 30, 0, -56, TLB, along="z")
    rect(c, "6636", -70, 0, -56, TLB, along="z")
    return c

# ---- from school6 ------------------------------------------------------------
WALL = "dark red"

TRIM = "white"

ROOF = "dark bluish gray"

PLINTH = "dark bluish gray"

BRICKS = {8: "3008", 6: "3009", 4: "3010", 3: "3622", 2: "3004", 1: "3005"}

PLATES = {8: "3460", 6: "3666", 4: "3710", 3: "3623", 2: "3023b", 1: "3024"}

TILES1 = {8: "4162", 6: "6636", 4: "2431", 3: "63864", 2: "3069b", 1: "3070b"}

def fill(a, lo, hi, fixed, ytop, color, along, table, stagger=False):
    """Fill [lo, hi] with 1-wide parts; never leaves a lone 1x1 at the far end, so corners bond."""
    x, first = lo, True
    while x < hi:
        n = (hi - x) // 20
        sizes = [s for s in (8, 6, 4, 3, 2, 1) if s <= n and (n - s != 1 or s == n)]
        s = sizes[0]
        if stagger and first and n > 3:
            s = 2
        first = False
        c = x + 10 * s
        rect(a, table[s], c if along == "x" else fixed, fixed if along == "x" else c, ytop, color, along=along)
        x += 20 * s

def course(a, lo, hi, fixed, ytop, color, along, holes=(), stagger=False, table=BRICKS):
    segs = [(lo, hi)]
    for ha, hb in holes:
        new = []
        for sa, sb in segs:
            if hb <= sa or ha >= sb: new.append((sa, sb)); continue
            if sa < ha: new.append((sa, ha))
            if hb < sb: new.append((hb, sb))
        segs = new
    for sa, sb in segs:
        fill(a, sa, sb, fixed, ytop, color, along, table, stagger)

def box_courses(s, X0, X1, ZF, ZB, ytop, odd, color, front_holes=(), table=BRICKS):
    fx0, fx1 = (X0, X1) if not odd else (X0 + 20, X1 - 20)
    course(s, fx0, fx1, ZF, ytop, color, "x", front_holes, odd, table)
    course(s, fx0, fx1, ZB, ytop, color, "x", [h for h in front_holes if h not in ((-40, 40), (-60, 60), (-20, 20))], odd, table)
    sz0, sz1 = (ZF + 10, ZB - 10) if not odd else (ZF - 10, ZB + 10)
    for xs in (X0 + 10, X1 - 10):
        course(s, sz0, sz1, xs, ytop, color, "z", (), False, table)

PLATES2 = {8: "3034", 6: "3795", 4: "3020", 3: "3021", 2: "3022", 1: "3023b"}

def fill2(a, lo, hi, zc, ytop, color, w):
    """Row of w-deep plates along x centred at zc."""
    table = PLATES if w == 1 else PLATES2
    fill(a, lo, hi, zc, ytop, color, "x", table, False)

def entrance(s, ZF):
    """Steps, school plaque on an up-bracket in the first band, clock gable on the parapet."""
    rect(s, "3795", 0, ZF - 30, -8, "tan")
    rect(s, "69729", 0, ZF - 30, -16, "tan")
    br = s.add("7452", pose=move(0, -152, ZF), color=TRIM)
    plaque = None
    for yaw in (0, 90, 180, 270):
        try:
            trial = Assembly("t"); b2 = trial.add("7452", color=TRIM)
            p = trial.attach("87079df5", to=b2.open[0], by=("hole", 0), yaw=yaw)
            (lo, hi) = measure(trial)
            if hi[0] - lo[0] <= 80.5 and not clashes(trial):
                plaque = yaw; break
        except Exception as e:
            pass
    return br, plaque

def school(X0=-320, X1=320, ZF=370, ZB=470):
    s = Assembly("school")
    win_x = [-220, -100, 100, 220]
    for storey in range(2):
        base = -storey * 152
        for c in range(6):
            ytop = base - 24 * (c + 1)
            odd = (c + storey) % 2 == 1
            holes = [(-40, 40)] if storey == 0 else []
            if c in (1, 2, 3):
                holes += [(x - 40, x + 40) for x in win_x]
            color = PLINTH if (storey == 0 and c == 0) else WALL
            box_courses(s, X0, X1, ZF, ZB, ytop, odd, color, holes)
        for x in win_x:
            s.add("4033c01", pose=move(x, base - 96, ZF), color=TRIM)
            s.add("4033c01", pose=move(x, base - 96, ZB) @ spin(UP, 180), color=TRIM)
        if storey == 0:
            frame = s.add("60596", pose=move(0, -144, ZF), color=TRIM)
            s.attach("60623", to=frame.hinge[0], by=("hinge", 0), color="dark blue")
        # white plate band over the whole wall ring (ties storeys together)
        box_courses(s, X0, X1, ZF, ZB, base - 152, storey == 0, TRIM, [(-20, 20)] if storey == 0 else (), PLATES)
    # roof deck over the whole footprint, then parapet and cap
    top = -304
    for x in (-220, -20, 180):
        rect(s, "3033", x, (ZF + ZB) / 2, top - 8, ROOF)
    rect(s, "3795", 300, (ZF + ZB) / 2, top - 8, ROOF, along="z")
    box_courses(s, X0, X1, ZF, ZB, top - 32, False, WALL)
    box_courses(s, X0, X1, ZF, ZB, top - 40, True, TRIM, [(-60, 60)], TILES1)
    br, yaw = entrance(s, ZF)
    if yaw is not None:
        s.attach("87079df5", to=br.open[0], by=("hole", 0), yaw=yaw, color="white")
    # clock gable on the front parapet (parapet cap tiles top at -344)
    y0 = -336
    rect(s, "3009", 0, ZF, y0 - 24, WALL)
    s.add("3245bp07", pose=move(0, y0 - 72, ZF), color="white")
    for sx in (-1, 1):
        rect(s, "3004", sx * 40, ZF, y0 - 48, WALL)
        s.add("3040b", pose=move(sx * 30, y0 - 72, ZF) @ spin(UP, 90 * sx), color=TRIM)
        s.add("3040b", pose=move(sx * 10, y0 - 96, ZF) @ spin(UP, 90 * sx), color=TRIM)
    return s

# ---- from rope4 ------------------------------------------------------------
def barrier(n=4, spacing=200, rope="red", post="black"):
    """Stanchions spaced along +X, first base centred at origin on a stud corner of a surface at y=0."""
    s = Assembly("barrier")
    tops = []
    for i in range(n):
        base = s.add("18674", pose=move(i * spacing, -8, 0), color="dark bluish gray")
        p = base
        for _ in range(3):
            p = s.attach("3062b", to=p.open[0], by=("tube", 0), color=post)
        tops.append(p)
    ropes = []
    for i in range(n - 1):
        if i == 0:
            r = s.attach("76384", to=tops[0].open[0], by=("tube", 0), orient=ID, color=rope)
            ropes.append((r, tops[1].open[0], r.tube[1]))
        else:
            prev = ropes[-1][0]
            if i % 2 == 1:   # upper rope on top of the previous rope's far end
                r = s.attach("76384", to=prev.stud[1], by=("tube", 0), orient=ID, color=rope)
                ropes.append((r, None, None))
            else:            # lower rope: previous (upper) rope's far end sits on this rope's near stud
                r = s.attach("76384", to=tops[i].open[0], by=("tube", 0), orient=ID, color=rope)
                ropes.append((r, None, None))
    return s

# ---- from figs3 ------------------------------------------------------------
def fig(torso, tc, legc, head="3626bpa3", hat="3901", hatc="dark brown", arms=None, arm_swing=(180, 180),
        short=False, item=None, hand=0, head_yaw=0, hipc=None, handc="yellow", name="fig"):
    """Minifigure; returns (assembly, the left leg's bottom hole for standing on a stud)."""
    f = Assembly(name)
    if short:
        hips = f.add("41879a", color=legc)
        foot = hips.hole[0]
    else:
        hips = f.add("3815b", color=hipc or legc)
        leg = f.attach("3816c", to=hips.hinge[0], by=("hinge", 0), color=legc)
        f.attach("3817c", to=hips.hinge[1], by=("hinge", 0), color=legc)
        foot = leg.hole[2]
    t = f.attach(torso, to=hips.fixed[1], by=("fixed", 0), color=tc)
    hands = []
    for (arm, s), sw in zip((("3818", 0), ("3819", 1)), arm_swing):
        l = f.attach(arm, to=t.hinge[s], by=("hinge", 0), yaw=sw, color=arms or tc)
        hands.append(f.attach("3820", to=l.hinge[1], by=("hinge", 0), color=handc))
    h = f.attach(head, to=t.pin[0], by=("socket", 0), yaw=head_yaw, color="yellow")
    if hat:
        f.attach(hat, to=h.open[0], color=hatc)
    if item:
        f.attach(item[0], to=hands[hand].clip[0], by=("bar", 0), color=item[1])
    return f, foot

# ---- from decor2 ------------------------------------------------------------
def seat(s, base, stem, x, z, color, yaw=0):
    """Seat a part centred at (x, z) on the baseplate: by a corner hole, or by the tube for 1x1 parts."""
    holes = connectors(stem, "hole")
    downs = [i for i, c in enumerate(holes) if abs(c.axis[1] - 1) < 1e-6]
    if downs:
        y = max(holes[i].at[1] for i in downs)
        i = min((i for i in downs if abs(holes[i].at[1] - y) < 1e-6), key=lambda i: (holes[i].at[0], holes[i].at[2]))
        R = np.reshape(spin(UP, yaw).matrix, (4, 4))[:3, :3] if yaw else np.eye(3)
        hx, _, hz = R @ np.array(holes[i].at)
        return s.attach(stem, to=base.stud.near((x + hx, 0, z + hz)), by=("hole", i), orient=spin(UP, yaw) if yaw else ID, color=color)
    return s.attach(stem, to=base.stud.near((x, 0, z)), by=("tube", 0), orient=spin(UP, yaw) if yaw else ID, color=color)

def lamp(s, base, x, z):
    b = seat(s, base, "3062b", x, z, "black")
    for k in range(5):
        b = s.attach("3062b", to=b.open[0], by=("tube", 0), color="black")
    top = s.attach("6141", to=b.open[0], by=("tube", 0), color="black")
    s.attach("4589", to=top.stud[0], by=("tube", 0), color="trans yellow")

def bench(s, base, x, z):
    """Bench along z: two legs, seat plate and tile."""
    legs = [seat(s, base, "3005", x, z + dz, "dark bluish gray") for dz in (-40, 40)]
    p = s.attach("3666", to=legs[0].stud[0], by=("hole", 0), orient=spin(UP, 90), color="reddish brown")
    s.attach("6636", to=p.stud[5], by=("tube", 0) if False else ("hole", 5), orient=spin(UP, 90), color="reddish brown") if False else None
    return p

def flowerbed(s, base, x0, x1, z, rng):
    """1x... wide green bed along x at stud row z with flowers."""
    n = (x1 - x0) // 20
    x = x0
    beds = []
    while x < x1:
        w = min(8, (x1 - x) // 20)
        stem = {8: "3460", 6: "3666", 4: "3710", 3: "3623", 2: "3023b", 1: "3024"}[w]
        beds.append(seat(s, base, stem, x + 10 * w, z, "green"))
        x += 20 * w
    for bed in beds:
        for st in bed.stud:
            r = rng.uniform()
            if r < 0.45:
                s.attach("24866", to=st, by=("tube", 0), color=["red", "yellow", "white", "magenta", "orange"][rng.integers(5)])
            elif r < 0.75:
                s.attach("6141", to=st, by=("tube", 0), color="bright green")

def decorate(s, base):
    rng = np.random.default_rng(7)
    for x, z in ((-420, -420), (420, -420), (-420, 60), (420, 60)):
        seat(s, base, "3470", x, z, "green")
    for x, z in ((-420, 300), (420, 300)):
        seat(s, base, "2435", x, z, "dark green")
    for x, z in ((-420, -180), (420, -180)):
        seat(s, base, "6064b", x, z, "green")
    seat(s, base, "3596", -370, 330, "white")
    for x, z in ((-350, 290), (350, 290)):
        seat(s, base, "2439", x, z, "dark green")
    for x, z in ((-370, -370), (370, -370)):
        lamp(s, base, x, z)
    for x in (-420, 420):
        bench(s, base, x, -60)
    flowerbed(s, base, -300, -80, 330, rng)
    flowerbed(s, base, 80, 300, 330, rng)

# ---- from scene1 ------------------------------------------------------------
TILES = [(16, 8, "90498"), (8, 16, "90498"), (6, 6, "10202"), (4, 4, "1751"), (4, 2, "87079"), (2, 4, "87079"),
         (2, 2, "3068b"), (8, 1, "4162"), (1, 8, "4162"), (6, 1, "6636"), (1, 6, "6636"), (4, 1, "2431"), (1, 4, "2431"),
         (2, 1, "3069b"), (1, 2, "3069b"), (1, 1, "3070b")]

def tile_rect(a, x0, z0, w, h, ytop, color):
    """Guillotine-fill a w x h stud rectangle whose min corner is (x0, z0) with flat tiles, tops at ytop."""
    if w <= 0 or h <= 0:
        return
    for tw, th, stem in TILES:
        if tw <= w and th <= h:
            (bx0, _, bz0), (bx1, _, bz1) = measure(stem)
            along = "x" if tw >= th else "z"
            rect(a, stem, x0 + tw * 10, z0 + th * 10, ytop, color, along=along)
            tile_rect(a, x0 + tw * 20, z0, w - tw, th, ytop, color)
            tile_rect(a, x0, z0 + th * 20, w, h - th, ytop, color)
            return

def world_points(flat):
    out = []
    for p in flat:
        m = _mesh(p.stem)
        v = m[0][m[2].vertices]
        out.append(v @ np.reshape(p.rot, (3, 3)).T + np.array(p.pos))
    return out

# ---- from solve ------------------------------------------------------------
GROUND_TOP = -8.0

Zt = -40.0

Zc = Zt - 90.0

CAR_POSE = move(0, -8, Zc) @ spin(UP, -90)

def rot_x(deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])

def solve(tp, tpts, cpts, margin=0.25):
    link = [i for i, p in enumerate(tp) if p.stem in ("3873", "3249")]
    far = np.concatenate([tpts[i] for i in link if tp[i].pos[2] > 0])
    near = np.concatenate([tpts[i] for i in link if tp[i].pos[2] < 0])
    boxes = [(c.min(0), c.max(0)) for c in cpts]
    def place(deg):
        R = rot_x(deg)
        ty = GROUND_TOP - (far @ R.T)[:, 1].max()
        return R, ty
    def gap(deg):
        R, ty = place(deg)
        pts = near @ R.T + np.array([0, ty, Zt])
        g = np.inf
        for lo, hi in boxes:
            inside = (pts[:, 0] > lo[0]) & (pts[:, 0] < hi[0]) & (pts[:, 2] > lo[2]) & (pts[:, 2] < hi[2])
            if inside.any():
                g = min(g, (lo[1] - pts[inside, 1]).min())
        return g
    lo, hi = -25.0, 0.0      # gap(lo) > margin > gap(hi)
    for _ in range(50):
        mid = (lo + hi) / 2
        if gap(mid) > margin: lo = mid
        else: hi = mid
    deg = lo
    R, ty = place(deg)
    return deg, ty

# ---- from scene3 ------------------------------------------------------------
SPECTATORS = [
    dict(torso="973p99", tc="dark blue", legc="blue", short=True, hat="40233", hatc="reddish brown", head="3626bp01"),
    dict(torso="973pae", tc="medium blue", legc="dark bluish gray", head="3626bp02", hat="6093a", hatc="dark orange", item=("30089b", "black"), arm_swing=(230, 180)),
    dict(torso="973p9c", tc="sand green", legc="tan", head="3626bpa1", hat="4485b", hatc="dark blue"),
    dict(torso="973", tc="red", legc="blue", short=True, head="3626bp01", hat="3625", hatc="black"),
    dict(torso="973p28", tc="black", legc="blue", head="3626bpa3", hat="21788", hatc="black", item=("30162", "black"), arm_swing=(250, 250)),
    dict(torso="973pd31", tc="dark bluish gray", legc="black", head="3626bp08", hat="12890", hatc="dark brown"),
    dict(torso="973p94", tc="dark green", legc="dark tan", head="3626bp01", hat="62711", hatc="tan"),
    dict(torso="973", tc="yellow", legc="medium blue", short=True, head="3626bp01", hat="4485b", hatc="red"),
]

# ---- from scene5 ------------------------------------------------------------
SPOTS = [(-260, 250), (-190, 290), (-120, 250), (-40, 290), (40, 250), (120, 290), (190, 250), (260, 290)]


def build_tank():
    t, w = core()
    running_gear(t, w)
    upper(t)
    base = turret(t, top=False)
    tank_details2(t, base, swing=(250, 160))
    return t


def build():
    """The complete scene."""
    c = car()
    tank = build_tank()
    probe = Assembly("probe")
    probe.add(c, pose=CAR_POSE)
    deg, ty = solve(parts(tank), world_points(parts(tank)), world_points(parts(probe)))
    s = Assembly("tank crushes car in schoolyard")
    base = s.add("4186", color="light bluish gray")
    tile_rect(s, -300, -300, 30, 22, -8, "dark bluish gray")
    for x0, z0, w, h in ((-320, -320, 32, 1), (-320, 140, 32, 1), (-320, -300, 1, 22), (300, -300, 1, 22)):
        tile_rect(s, x0, z0, w, h, -8, "white")
    s.add(c, pose=CAR_POSE)
    s.add(tank, pose=move(0, ty, Zt) @ spin((1, 0, 0), deg))
    s.add(barrier(4, 200), pose=move(-300, 0, 180))
    for spec, (x, z) in zip(SPECTATORS, SPOTS):
        f, foot = fig(**spec)
        s.attach(f, to=base.stud.near((x - 10, -4, z - 10)), by=foot, orient=ID)
    man, _ = fig("973pdb", "reddish brown", "dark tan", head="3626bp7g", hat="3901", hatc="dark brown",
                 arm_swing=(180, 120), name="man in brown jacket")
    s.add(man, pose=move(-170, -8 - measure(man)[1][1], -250) @ spin(UP, 45))
    s.add(school())
    decorate(s, base)
    for (x, z), yaw in zip(((-90, -205), (75, -225), (-60, -262), (40, -275)), (10, 35, 60, 80)):
        s.add("98138", pose=move(x, -16, z) @ spin(UP, yaw), color="trans light blue")
    for x, z in ((-250, -280), (250, -280)):
        s.add("4589", pose=move(x, -32, z), color="orange")
    return s


if __name__ == "__main__":
    model = build()
    check(model)
    model.write("model.mpd")
