from brickagent import Assembly, ID, UP, move, spin, check, view, Pose

SILVER = 'light bluish gray'
DARK = 'dark bluish gray'


def weight(stem='6014b', tyre='87697'):
    a = Assembly('weight_' + stem)
    rim = a.add(stem, color='yellow' if stem == '6014b' else 'black')
    a.attach(tyre, to=rim.fixed[0], by=('fixed', 0), color='black')
    return a, rim


def build():
    m = Assembly('Ironworks weight bench')
    # Rack feet, two slender upright posts, and a crosswise lifting bar.
    tops = []
    for x in (-60, 60):
        foot = m.add('11212', pose=move(x-10, 0, -40), color=DARK)
        low = m.attach('3245c', to=foot.stud[4], by=('hole', 0), orient=ID, color=SILVER)
        high = m.attach('3245c', to=low.stud[0], by=('hole', 0), orient=ID, color=SILVER)
        cap = m.attach('3004', to=high.stud[0], by=('hole', 0), orient=ID, color=DARK)
        tops.append(cap)
    bridge = m.attach('3034', to=tops[0].stud[0], by=('hole', 0), orient=ID, color=SILVER)
    for i, angle in ((0, -90), (14, 90)):
        collar = m.attach('2458', to=bridge.stud[i], by=('hole', 0 if i==0 else 1), orient=spin(UP, angle), color=DARK)
        w, rim = weight('55981', '58090')
        m.attach(w, to=collar.pin[0], by=rim.socket[0], orient=spin(UP, angle), slide=10, color='black')
        m.attach('3069b', to=collar.stud[0], by=('hole',0), orient=spin(UP, angle), color='white')
    riser = m.attach('6141', to=bridge.stud[5], by=('tube',0), orient=ID, color=DARK)
    grip = m.attach('61252', to=riser.stud[0], by=('hole',0), orient=ID, color=SILVER)
    m.attach('3957b', to=grip.clip[0], by=('bar',0), orient=spin((0,0,1),90), slide=-31.5, color=SILVER)

    # Two trestles carry a continuous bench with a dark-red cushion seam.
    for z in (0, 120):
        f = m.add('3002', pose=move(0, -16, z) @ spin(UP,90), color='black')
        leg = m.attach('3004', to=f.stud[2], by=('hole', 0), orient=ID, color=SILVER)
    deck = m.add('3034', pose=move(0, -48, 70) @ spin(UP,90), color=SILVER)
    edge = m.add('2456', pose=move(0, -72, 70) @ spin(UP,90), color='dark red')
    for z in (40, 100):
        m.add('3002', pose=move(0, -96, z) @ spin(UP,90), color='black')
    for z, angle in ((0,0),(140,180)):
        m.add('3004', pose=move(0,-72,z), color='black')
        for x in (-10,10):
            m.add('3040b', pose=move(x,-96,z) @ spin(UP,angle), color='black')
    # Dumbbell: a compact bar with two smaller black discs and yellow hubs.
    d = Assembly('Dumbbell')
    handle = d.add('2926', color='black')
    for i in (0, 1):
        w, rim = weight()
        d.attach(w, to=handle.hinge[i], by=rim.hinge[0])
    d2 = Assembly('Dumbbell resting')
    d2.add(d, pose=spin((1,0,0),180))
    d = d2
    m.add(d, pose=Pose(
        (0.9396928115321297,-0.08876015167766417,-0.3303014614393943,
         -6.822032303051809e-06,0.9657334816807989,-0.25953582086899396,
         0.34201961918624113,0.24388619853292384,0.9074922050667201),
        (116.7979897575954,-12.048926422791634,185.05964510201076)))
    # The spare discs lean against the foot and upright on its two outer faces.
    # These resting poses account for the round rims and tread profile.
    spare_poses = [
        (Pose((0.9817881780189069,-0.1476471966059448,-0.11955031926649286,
               0.134072471939437,0.9843217375489479,-0.11460928957405392,
               0.1345977182955336,0.09649363876974414,0.9861908699164734),
              (-108.29714256679162,-21.52123275500291,-57.83978165516855)),
         spin(UP,90) @ spin((1,0,0),45)),
        (Pose((0.9968029742388315,0.05652117333362713,-0.05647289184741283,
               -0.05915369226100775,0.9971845581428476,-0.04608467959467365,
               0.053709135540515804,0.0492779257522454,0.997339969515434),
              (-46.43847922275246,-22.07748198523185,0.509322955893569)),
         spin((1,0,0),45)),
    ]
    for placement, tilt in spare_poses:
        w, rim = weight()
        m.add(w, pose=placement @ tilt)
    return m

if __name__ == '__main__':
    model = build()
    check(model)
    model.write('/work/model.mpd')
    view(model, '/work/preview.png', az=215, el=25)
