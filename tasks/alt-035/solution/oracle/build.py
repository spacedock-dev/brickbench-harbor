"""The Harvest Moon pumpkin carriage, built with the supplied LEGO inventory."""
from pathlib import Path
from brickagent import Assembly, UP, move, spin, connectors, compatible, check, view


def build():
    m = Assembly('Harvest Moon pumpkin carriage')

    def put(stem, color, x, y, z, turn=0):
        """Seat a grid-positioned part through an exact available stud connection."""
        orient = spin(UP, turn)
        pose = move(x, y, z) @ orient
        for source in connectors(stem):
            if source.kind != 'hole':
                continue
            point = pose(source.at)
            for child in reversed(m.children):
                if isinstance(child.what, Assembly):
                    continue
                for target in (*child.stud, *child.open):
                    if compatible(target, source) and sum((a-b)**2 for a,b in zip(point, target.at)) < 1e-12:
                        if sum((a-b)**2 for a,b in zip(pose.dir(source.axis), target.axis)) < 1e-12:
                            return m.attach(stem, to=target, by=source, orient=orient, color=color)
        return m.add(stem, pose=pose, color=color)

    # Two real wheel-pin axles and four matched golden hubs.
    put('3029', 'dark bluish gray', 0, 0, 0)
    for x in (-90,90):
        axle = put('2926','black',x,8,0,90)
        for pin in axle.hinge:
            rim=m.attach('6014b',to=pin,by=('hinge',0),color='yellow')
            m.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    for x in (-50,50):
        put('3002','black',x,-24,0)
    for z in (-20,20):
        put('3034','light bluish gray',0,-32,z)
    put('3032','yellow',0,-40,0,90)
    for x in (-60,60):
        put('3795','reddish brown',x,-40,0,90)

    # Narrow foot of the pumpkin; grooves in the log bricks form the lower ribs.
    for x in (-50,50):
        for z in (-40,40):
            put('30136','dark orange',x,-64,z,90)
        put('3004','bright light yellow',x,-64,0,90)
    put('3010','orange',0,-64,50)

    # The belly expands a stud on each side.
    for x in (-60,60):
        for z in (-40,40):
            put('3003','orange',x,-88,z)
        put('3003','yellow',x,-88,0)
    put('3001','orange',0,-88,60)

    # Arched lattice windows frame the open side entrance.
    for x in (-60,60):
        window=put('30044','reddish brown',x,-152,-50)
        m.attach('30046',to=window.hinge[0],by=('hinge',0),color='black')
        put('3023b','tan',x,-160,-50)

    # Broad equator, with clipped corners and a bulging rear lobe.
    for y in (-112,-136):
        for x in (-80,80):
            put('3001','bright light orange',x,y,0,90)
            put('30136','dark orange',x,y,50)
        for x in (-50,50):
            put('3004','orange',x,y,60,90)
        for x in (-90,90):
            if y == -136:
                lamp=put('4070','green',x,y,-50)
                m.attach('6141',to=lamp.open[0],by=('tube',0),orient=spin((1,0,0),90),color='trans orange')
            else:
                put('3005','yellow',x,y,-50)
        put('3010','orange',0,y,70)

    for x in (-90,90):
        put('3710','orange',x,-144,-20,90)

    # Curved golden lobes close the pumpkin's shoulders and crown.
    for x,turn in ((-70,270),(70,90)):
        put('6081','yellow',x,-176,0,turn)
    for x in (-50,50):
        put('3040b','tan',x,-160,50,180)
    for x in (-70,70):
        put('3040b','medium nougat',x,-160,50,180)
    for x,turn in ((-50,270),(50,90)):
        put('3040b','tan',x,-184,50,turn)
    put('3037','yellow',0,-160,50,180)
    put('3009','dark orange',0,-184,-50)
    put('3010','orange',0,-184,50)
    put('6081','yellow',0,-216,-30)
    put('6081','yellow',0,-216,30,180)
    put('3001','yellow',0,-208,0)
    for x,turn in ((-50,270),(50,90)):
        for z in (-20,20):
            put('3039','bright light orange',x,-192,z,turn)
    put('3031','bright green',0,-216,0)

    # A compact, visibly curled stem: upright root, overhanging arch, downward tip.
    put('3003','green',0,-240,0)
    for z in (-10,10):
        put('4287c','green',-10,-264,z,90)
    for z in (-10,10):
        holder=put('4070','green',30,-288,z,90)
        spacer=m.attach('33291',to=holder.open[0],by=('tube',0),orient=spin((0,0,1),90) @ spin(UP,45),color='bright green')
        m.attach('3040b',to=spacer.open[0],by=('hole',1),orient=spin((0,0,1),90) @ spin(UP,90),color='green')
    put('3004','dark green',0,-288,-10)
    put('3004','dark green',0,-288,10)

    # A comfortable bench is visible through the doorway.
    for x in (-20,20):
        put('3002','reddish brown',x,-64,10,90)
    for x in (-20,20):
        put('3068b','dark tan',x,-72,0)
    put('15207','reddish brown',0,-88,30)

    # A raised threshold and three connected, stone-topped steps.
    for x in (-20,20):
        put('3023b','tan',x,-48,-30)
        put('3069b','white',x,-56,-30)
    put('3020','tan',0,-48,-60)
    put('87079','light bluish gray',0,-56,-60)
    put('3020','tan',0,-16,-80)
    put('2431','light bluish gray',0,-24,-90)
    for x in (-20,20):
        put('3022','tan',x,16,-100)
    put('2431','light bluish gray',0,8,-110)
    put('3010','light bluish gray',0,-40,-70)
    put('3010','light bluish gray',0,-8,-90)
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=23)
