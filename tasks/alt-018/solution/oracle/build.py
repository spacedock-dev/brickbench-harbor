"""Rescue One: a brick-built air ambulance and field rescue vignette."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

R90 = spin(UP, 90)
RM90 = spin(UP, -90)
SIDE = spin((1, 0, 0), 90)


def helicopter():
    heli = Assembly('Rescue One helicopter')
    # Long, narrow skids with four raised struts and transverse bearers.
    for z in (-50,50):
        for x in (-40,40):
            heli.add('3010', pose=move(x,0,z), color='light bluish gray')
            heli.add('3245c', pose=move(x,-48,z), color='light bluish gray')
        heli.add('3040b', pose=move(-70,-24,z) @ RM90, color='black')
        heli.add('3040b', pose=move(70,-24,z) @ R90, color='black')
    for x in (-50,50):
        heli.add('3009', pose=move(x,-72,0) @ R90, color='red')
    heli.add('3029', pose=move(0,-80,0), color='dark bluish gray')
    # Belly and rounded nose, four studs wide.
    for x in (-40,40):
        heli.add('3001', pose=move(x,-104,20), color='yellow')
    for x in (-60,60):
        heli.add('3003', pose=move(x,-104,-20), color='yellow')
    for x in (-20,20):
        heli.add('3004', pose=move(x,-104,-10), color='light bluish gray')
    heli.add('3037', pose=move(-90,-104,0) @ RM90, color='yellow')
    for z in (-20,20):
        heli.add('3660b', pose=move(90,-104,z) @ R90, color='white')
    # A two-piece sloped windscreen and clear cockpit side panels.
    for z in (-20,20):
        heli.add('3039', pose=move(-70,-128,z) @ RM90, color='trans clear')
        heli.add('3065', pose=move(-50,-128,z) @ R90, color='trans clear')
        heli.add('3003', pose=move(60,-128,z), color='yellow')
    # The cross is integrated into the cabin wall, keeping the cockpit unobstructed.
    for y in (-104,-152):
        heli.add('3004', pose=move(0,y,-30), color='red')
        for x in (-30,30):
            heli.add('3005', pose=move(x,y,-30), color='white')
    for x in (-20,20):
        heli.add('3004', pose=move(x,-128,-30), color='red')
        for z in (-10,10):
            heli.add('3004', pose=move(x,-128,z), color='light bluish gray')
        heli.add('2877', pose=move(x,-128,30), color='white')
    # Smooth yellow roof and rear fairing.
    heli.add('3037', pose=move(-50,-152,0) @ RM90, color='yellow')
    heli.add('3001', pose=move(0,-152,20), color='yellow')
    for x in (-20,20):
        heli.add('3004', pose=move(x,-152,-10), color='tan')
    # Rotor mast and a functional turntable under a four-bladed rotor.
    mast = heli.add('3003', pose=move(0,-176,0), color='dark red')
    bearing = heli.attach('3680', to=mast.stud[0], by=('hole',0), orient=ID, color='blue')
    hub = heli.attach('3679', to=bearing.hinge[0], by=('hinge',0), orient=ID, color='light bluish gray')
    crown = heli.attach('3031', to=hub.stud[0], by=('hole',5), orient=ID, color='blue')
    heli.attach('3034', to=crown.stud[1], by=('hole',14), orient=ID, color='light bluish gray')
    heli.attach('3034', to=crown.stud[13], by=('hole',0), orient=ID, color='light bluish gray')
    heli.attach('3460', to=crown.stud[7], by=('hole',0), orient=R90, color='medium azure')
    heli.attach('3460', to=crown.stud[8], by=('hole',7), orient=R90, color='medium azure')
    heli.attach('30367c', to=crown.stud[5], by=('hole',0), orient=ID, color='white')
    # Slender tail boom, white vertical fin and side-mounted tail rotor.
    heli.add('3666', pose=move(120,-136,10), color='medium azure')
    heli.add('3710', pose=move(220,-136,10), color='blue')
    heli.add('30165', pose=move(100,-160,0), color='red')
    for x in (140,180):
        heli.add('3004', pose=move(x,-160,10), color='red')
    end = heli.add('47905', pose=move(210,-160,10), color='red')
    heli.add('60481a', pose=move(230,-184,10) @ R90, color='white')
    tail_base = heli.attach('3680', to=end.open[0], by=('hole',0), orient=SIDE, color='blue')
    tail_hub = heli.attach('3679', to=tail_base.hinge[0], by=('hinge',0), orient=SIDE, color='light bluish gray')
    # Four short tail-rotor blades, arranged in a vertical cross.
    tail_blade = heli.attach('3710', to=tail_hub.stud[0], by=('hole',1), orient=SIDE, color='blue')
    heli.attach('3710', to=tail_blade.stud[1], by=('hole',1), orient=SIDE @ R90, color='blue')
    return heli


def person(label, *, patient=False):
    fig = Assembly(label)
    # Each figure has distinct boots, two legs, a torso, arms and a helmet/head.
    for x in (-10,10):
        fig.add('30136', pose=move(x,0,0) @ R90, color='black')
        for y in (-24,-48):
            fig.add('3004', pose=move(x,y,0) @ R90, color='dark blue')
    torso_color = 'medium azure' if patient else 'orange'
    fig.add('3003', pose=move(0,-72,0), color=torso_color)
    fig.add('3001', pose=move(0,-96,0), color=torso_color)
    for x in (-30,30):
        fig.add('3004', pose=move(x,-72,0) @ R90, color=torso_color)
        fig.add('3005', pose=move(x,-48,-10), color='medium nougat')
    for x in (-10,10):
        eye_holder = fig.add('4070', pose=move(x,-120,-10), color='green')
        fig.attach('98138p0c' if patient else '98138p07', to=eye_holder.open[0], by=('tube',0), orient=SIDE, color='white')
    fig.add('3004', pose=move(0,-120,10), color='medium nougat')
    if patient:
        fig.add('3068b', pose=move(0,-128,0), color='dark tan')
    else:
        fig.add('30367c', pose=move(0,-144,0), color='white')
    return fig


def stretcher():
    bed = Assembly('Field stretcher')
    for x in (-50,50):
        for z in (-30,30):
            bed.add('3005', pose=move(x,0,z), color='light bluish gray')
    # Outward wheel pins form the four carrying handles.
    bed.add('2926', pose=move(-70,-40,0) @ R90, color='black')
    bed.add('2926', pose=move(70,-40,0) @ RM90, color='black')
    for z in (-20,20):
        bed.add('3020', pose=move(0,-40,z), color='tan')
        bed.add('2456', pose=move(0,-24,z), color='black')
        for x in (-40,40):
            bed.add('3020', pose=move(x,-32,z), color='medium azure')
            bed.add('87079', pose=move(x,-48,z), color='light bluish gray')
    return bed


def build():
    scene = Assembly('Rescue One - emergency helicopter and stretcher team')
    scene.add(helicopter())
    scene.add(stretcher(), pose=move(0,0,-180))
    lying = R90 @ spin((1,0,0), -90)
    scene.add(person('Patient resting on stretcher', patient=True), pose=move(55,-68,-180) @ lying)
    scene.add(person('Rescue paramedic at patient head'), pose=move(-115,0,-180) @ R90)
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    out = Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model, out / 'preview.png', az=35, el=25)
