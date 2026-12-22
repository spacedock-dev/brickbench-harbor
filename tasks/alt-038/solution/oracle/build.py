from pathlib import Path

from brickagent import Assembly, ID, UP, at, spin, check, connectors, view


def build():
    """Build a 12-by-10-stud graveyard vignette using the supplied stock."""
    scene = Assembly('The Midnight Visitor')
    grass = scene.add('3028', pose=at(z=-2), color='bright green')
    path = scene.add('3029', pose=at(z=3), color='dark bluish gray')

    def ground(stem, x, z, color, orient=ID, by=('hole', 0)):
        # Select an exact grid contact from the intended pose.
        c = connectors(stem, by[0])[by[1]]
        p = (at(x=x, z=z) @ orient)(c.at)
        floor = grass if p[2] < 20 else path
        target = floor.stud.near(p)
        return scene.attach(stem, to=target, by=by, orient=orient, color=color)

    # The coffin's two floor boards also connect the grass to the paving.
    left = ground('3020', -4, 0, 'tan', spin(UP,90))
    right = ground('3020', -2, 0, 'tan', spin(UP,90))
    endleft = ground('3022', -4, 3, 'tan')
    endright = ground('3022', -2, 3, 'tan')
    for board, x in [(left,-4.5),(right,-1.5)]:
        scene.attach('3010', to=board.stud.near((x*20,-8,-10)), by=('hole',0), orient=spin(UP,90), color='reddish brown')
    for z in [-1.5,3.5]:
        scene.attach('15207', to=(left if z < 0 else endleft).stud.near((-90,-8,z*20)), by=('hole',0), orient=ID, color='reddish brown')

    # A clear column makes the white apparition appear to float out of the box.
    support = scene.attach('3941', to=left.stud.near((-70,-8,10)), by=('hole',0), orient=ID, color='trans clear')
    support = scene.attach('3941', to=support.stud[0], by=('hole',0), orient=ID, color='trans clear')
    skirts=[]
    for i, angle in [(1,-90),(2,90)]:
        skirts.append(scene.attach('3660b', to=support.stud[i], by=('hole',0), orient=spin(UP,angle), color='white'))
    shoulders=[]
    for skirt,angle in zip(skirts,[-90,90]):
        for j in [0,1]:
            shoulders.append(scene.attach('60481a', to=skirt.open[j], by=('hole',0), orient=spin(UP,angle), color='white'))
    leftarm = scene.attach('6215', to=shoulders[0].stud[0], by=('hole',0), orient=spin(UP,180), color='white')
    rightarm = scene.attach('6215', to=shoulders[3].stud[0], by=('hole',1), orient=ID, color='white')
    front = scene.attach('44728', to=leftarm.stud[0], by=('hole',1), orient=spin(UP,180), color='white')
    back = scene.attach('44728', to=leftarm.stud[1], by=('hole',0), orient=ID, color='white')
    for i in [0,1]:
        scene.attach('98138p07', to=front.open[i], by=('tube',0), orient=spin((1,0,0),-90), color='white')
    scene.attach('3069b', to=front.open[2], by=('hole',2), orient=spin((1,0,0),-90), color='white')
    scene.attach('3069b', to=back.open[2], by=('hole',0), orient=spin((1,0,0),90), color='white')
    scene.attach('3069b', to=back.open[0], by=('hole',0), orient=spin((1,0,0),90), color='white')
    scene.attach('30367c', to=front.stud[1], by=('hole',1), orient=ID, color='white')

    # Tall stone marker and smooth front plaque.
    foot=ground('3001',2,-4,'light bluish gray')
    lower=scene.attach('3010',to=foot.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    mid=scene.attach('3010',to=lower.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    midbase=mid
    mid=scene.attach('3245c',to=midbase.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    midright=scene.attach('3245c',to=midbase.stud[2],by=('hole',0),orient=ID,color='light bluish gray')
    top=scene.attach('3010',to=mid.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    # Side studs hold two curved bricks vertically to make the rounded crown.
    mount=scene.attach('99206',to=top.stud[2],by=('hole',0),orient=spin(UP,180),color='light bluish gray')
    crownright=scene.attach('85080',to=mount.open[0],by=('hole',0),orient=spin((1,0,0),-90),color='light bluish gray')
    scene.attach('85080',to=mount.open[1],by=('hole',1),orient=spin((1,0,0),-90) @ spin(UP,-90),color='light bluish gray')

    scene.attach('14769',to=crownright.stud[0],by=('hole',2),orient=spin((1,0,0),-90),color='dark bluish gray')

    # Brown lid, six studs long and four wide, tilted back toward the marker.
    lidfoot=ground('3002',1.5,2,'reddish brown')
    hbase=scene.attach('60471',to=lidfoot.stud.near((10,-24,30)),by=('hole',0),orient=ID,color='black')
    tilt=spin((1,0,0),-67.5)
    hinge=scene.attach('92582',to=hbase.hinge[0],by=('hinge',0),orient=tilt @ spin(UP,90),color='black')
    lid_orient=tilt @ spin(UP,-90)
    boardleft=scene.attach('3795',to=hinge.stud[1],by=('hole',1),orient=lid_orient,color='reddish brown')
    boardright=scene.attach('3795',to=hinge.stud[0],by=('hole',0),orient=lid_orient,color='reddish brown')
    # Cross battens bind the pair of boards into a single removable lid.
    for i in [3,9]:
        scene.attach('3010',to=boardleft.stud[i],by=('hole',0),orient=tilt,color='reddish brown')

    # Bare tree: two tapered forks grow outward from the textured trunk.
    root=ground('3002',5,-2,'reddish brown',spin(UP,90))
    trunk=root
    for _ in range(3):
        trunk=scene.attach('30136',to=trunk.stud.near((90,-1000,-50)),by=('hole',0),orient=ID,color='dark orange')
    forks=[]
    for index,angle in [(0,0),(1,90)]:
        receiver = trunk.stud[0] if index == 0 else backfork.stud[1]
        fork=scene.attach('3660b',to=receiver,by=('hole',0),orient=spin(UP,angle),color='reddish brown')
        if index == 0:
            backfork = fork
            fork=scene.attach('3660b',to=fork.open[0],by=('hole',0),orient=spin(UP,angle),color='reddish brown')
        forks.append(fork)
    for fork in forks:
        tip=scene.attach('3062b',to=fork.open[0],by=('tube',0),color='dark orange')
        scene.attach('3062b',to=tip.open[0],by=('tube',0),color='dark orange')
    shoot=scene.attach('30136',to=forks[1].stud[1],by=('hole',0),orient=spin(UP,90),color='dark orange')
    shoot=scene.attach('30136',to=shoot.stud[0],by=('hole',0),orient=spin(UP,90),color='dark orange')
    scene.attach('3040b',to=shoot.stud[0],by=('hole',0),orient=ID,color='reddish brown')


    # Irregular moss and scattered slabs soften the base.
    for x,z in [(-5,-3.5),(-3,-4.5),(5,-4.5),(-1,-4.5)]:
        ground('3004',x,z,'dark green')
    for x,z in [(-3,-3),(5,0),(4,4)]:
        ground('3068b',x,z,'dark tan')
    ground('87079',1,4,'light bluish gray')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=155, el=25)
