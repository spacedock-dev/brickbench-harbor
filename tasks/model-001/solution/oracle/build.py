"""The Black Knight's Crossing — a 12 x 12 stud vignette."""
from pathlib import Path
from brickagent import Assembly, Pose, ID, UP, move, spin, connectors, measure, check, view


def build():
    scene = Assembly('The Black Knights Crossing')
    studs = {}
    contacts = []

    def register(part):
        for kind in ('stud', 'open'):
            for c in getattr(part, kind):
                studs[tuple(round(v, 6) for v in c.at)] = c
        return part

    def laid(stem, x, y, z, color, orient=ID):
        """Seat on an existing stud; also verify any second support."""
        pose = move(x, y, z) @ orient
        hits = []
        for c in connectors(stem, 'hole') + connectors(stem, 'tube'):
            key = tuple(round(v, 6) for v in pose(c.at))
            if key in studs and all(abs(a-b) < 1e-8 for a,b in zip(pose.dir(c.axis), studs[key].axis)):
                hits.append((c, studs[key]))
        if not hits:
            raise ValueError(f'No support for {stem} at {(x,y,z)}')
        source, target = hits[0]
        p = scene.attach(stem, to=target, by=source, orient=orient, color=color)
        for c, target in hits[1:]:
            contacts.append((getattr(p,c.type)[int(c.address.split('[')[1][:-1])], target))
        return register(p)

    # Two interlocked foundation plates; the upper ground joins their seam.
    for z in (-60, 60):
        register(scene.add('3028', pose=move(0,0,z), color='black'))
    # A clean black display rim.
    for z in (-110,110):
        for x in (-60,60):
            laid('6636',x,-8,z,'black')
    for x in (-110,110):
        for z in (-60,60):
            laid('2431',x,-8,z,'black',spin(UP,90))
        laid('3069b',x,-8,0,'black',spin(UP,90))

    # Low green banks and a warm, open clearing in front of the bridge.
    laid('3030',0,-8,-60,'dark tan')  # ten by four
    laid('3832',0,-8,0,'olive green') # ten by two, crosses foundation seam
    laid('4477',0,-8,90,'olive green')
    for x in (-90,90):
        laid('3023',x,-8,60,'olive green',spin(UP,90))

    # Glossy tiled stream: irregular banks, small pale glints, no loose water parts.
    for x in range(-60,61,40):
        laid('3068b',x,-8,60,'dark azure' if x in (-20,60) else 'medium azure')
    for x in (-90,90):
        laid('3070b',x,-8,30,'medium azure')
    for x in range(-60,61,40):
        laid('3069b',x,-8,30,'medium azure')

    # Dirt tiles keep every detached black limb legible against a pale surface.
    # Several studs are deliberately left for the torso and horizontal legs.
    def dirt(stem,x,z,col='tan',orient=ID):
        p=laid(stem,x,-16,z,col,orient)
        return p
    dirt('87079',-40,-80)
    dirt('87079',40,-80)
    dirt('3068b',-80,-40,'dark tan')
    dirt('3068b',80,-40,'dark tan')
    dirt('3069b',-40,-30)
    dirt('3069b',40,-30)
    dirt('3070b',90,-90,'dark tan')
    dirt('3070b',90,-70,'dark tan')
    # Small olive tufts interrupt the rectangular bank without obscuring the scene.
    for x,z in [(-90,-90),(-90,-10),(90,-10),(-70,10),(70,10)]:
        laid('3024',x,-16,z,'olive green')

    # The tiny wooden bridge: two piers, long joists, six transverse planks.
    for z in (-10,90):
        laid('3010',0,-32,z,'dark brown')
    for x in (-20,20):
        laid('3795',x,-40,40,'reddish brown',spin(UP,90))
    for z in (10,30,50,70):
        laid('2431p03',0,-48,z,'reddish brown')
    for z in (-10,90):
        laid('3069b',0,-48,z,'dark tan')
        for x in (-30,30):
            laid('3062b',x,-64,z,'dark brown')
    for x in (-30,30):
        laid('3666',x,-72,40,'dark brown',spin(UP,90))
        laid('6636',x,-80,40,'reddish brown',spin(UP,90))

    # Torso alone, upright. The armour collar lifts the head by six LDU.
    for x in (-10,10):
        laid('3024',x,-16,-50,'tan')
    torso = laid('973',0,-48,-50,'black')
    scene.attach('2587',to=torso.fixed[2],by=('fixed',0),color='black')
    head = scene.attach('3626b',to=torso.pin[0],by=('socket',0),slide=6,color='black')
    scene.attach('4503',to=head.open[0],by=('tube',0),color='black')

    # The two separate legs lie on their backs, positively seated via rear holes.
    # A rear hole naturally accepts an upward stud when the leg is horizontal.
    for stem,x,z,yaw in [('3816c',-40,-90,-22),('3817c',30,-90,90)]:
        # Expose a single tan stud through the clearing for each horizontal leg.
        # The support rests on the dirt tile and is hidden beneath the leg.
        support=scene.add('3024',pose=move(x,-24,z),color='tan')
        orient=spin(UP,yaw) @ spin((1,0,0),-90)
        scene.attach(stem,to=support.stud[0],by=('hole',0 if stem=='3817c' else 1),orient=orient,color='black')

    # Arms with their black gauntlets attached, but completely separate from torso.
    def arm_on_ground(stem, pose):
        unit=Assembly('Detached right arm' if stem=='3818' else 'Detached left arm')
        a=unit.add(stem,color='black')
        unit.attach('3820',to=a.hinge[1],by=('hinge',0),color='black')
        scene.add(unit,pose=pose)
    # Resting orientations account for the curved arm and C-shaped gauntlet.
    arm_on_ground('3818', Pose(
        (0.21782775603039287,-0.8868043241908988,0.40758944944525627,
         0.9746642484968301,0.21939206268737307,-0.04355141251313166,
         -0.050800309102138945,0.40674957089848685,0.9121261509073315),
        (-50.616649072020216,-23.83834275835532,-33.57187225786408)))
    arm_on_ground('3819', Pose(
        (0.27696159012238075,-0.5009305333482731,0.8199761449922175,
         -0.5148900166454916,0.6431309644755329,0.5668075804817513,
         -0.8112832725723417,-0.5791814597275942,-0.07980155607584333),
        (57.69924870425408,-23.50928980202611,-37.68767197675996)))

    # Sword laid flat, broad blade visible, diagonally to the right of the knight.
    orient=spin(UP,-70) @ spin((0,0,1),90)
    trial=Assembly('measure sword');trial.add('3847',pose=orient)
    scene.add('3847',pose=move(80,-16-measure(trial)[1][1],-48) @ orient,color='flat silver')

    # Restrained vegetation and river stones frame the vignette.
    for x,z in [(-90,70),(90,70),(-70,90),(70,90),(-90,-10),(90,10)]:
        target=studs[(float(x),-16.0,float(z))] if (float(x),-16.0,float(z)) in studs else studs[(float(x),-8.0,float(z))]
        scene.attach('32607' if z<=10 else '15279',to=target,by=('tube',0),color='dark green',yaw=(180 if x<0 else -90) if z<=10 else (20 if x<0 else -30))
    for x,z in [(-90,-90)]:
        target=studs[(float(x),-16.0,float(z))]
        scene.attach('54200',to=target,by=('hole',0),color='dark bluish gray',orient=spin(UP,90 if x<0 else -90))
    # Return the design; save the loop-closing contacts for the executable validator.
    scene.required_contacts=contacts
    return scene


if __name__ == '__main__':
    model = build()
    check(model, contacts=model.required_contacts)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=25,el=40)
