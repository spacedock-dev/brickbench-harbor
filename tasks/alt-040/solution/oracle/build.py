"""The Mosswood Witch: a brick-built witch tending a bubbling brew."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    scene = Assembly('The Mosswood Witch')
    placed = []

    def put(stem, col, x, y, z, rot=ID):
        """Seat an explicitly gridded part using an existing connector."""
        pose = move(x, y, z) @ rot
        for kind in (('hole',) if connectors(stem, 'hole') else ('tube',)):
            for source in connectors(stem, kind):
                point = pose(source.at)
                axis = pose.dir(source.axis)
                for parent in reversed(placed):
                    for typ in ('stud', 'open'):
                        for target in getattr(parent, typ):
                            if max(abs(a-b) for a,b in zip(point,target.at)) < 1e-6 and max(abs(a-b) for a,b in zip(axis,target.axis)) < 1e-6:
                                result = scene.attach(stem, to=target, by=(kind,source.index), orient=rot, color=col)
                                placed.append(result)
                                return result
        result = scene.add(stem, color=col, pose=pose)
        placed.append(result)
        return result

    base = put('91405', 'bright green', 0, 0, 0)
    hearth = put('3029', 'dark bluish gray', 40, -8, -40)

    # A flared purple robe, a narrower torso, and a sweeping front panel.
    for z in (20,60): put('3001','dark purple',-80,-24,z)
    for x in (-100,-60):
        put('3003','dark purple',x,-48,20)
        put('3941','dark purple',x,-48,60)
    put('3001','dark purple',-80,-72,20)
    for x in (-100,-60): put('3003','dark purple',x,-72,60)
    for x in (-110,-90,-70,-50): put('60481a','dark purple',x,-120,10)
    for y in (-96,-120): put('3002','black',-90,y,60)

    # Green head with printed eyes and a long, sloping witch's nose.
    put('3003','green',-80,-144,20)
    for y in (-168,-192): put('3001','green',-80,y,20)
    face=[]
    for x in (-110,-90,-50): face.append(put('4070','green',x,-216,10))
    put('3005','lime',-70,-216,10)
    for x in (-100,-60): put('3004','bright green',x,-216,30)
    for f in (face[0],face[2]):
        scene.attach('98138p07',to=f.open[0],by=('tube',0),color='white')
    for f in (face[1],):
        nose=scene.attach('33291',to=f.open[0],by=('tube',0),yaw=45,color='bright green')
        scene.attach('3040b',to=nose.open[0],by=('hole',1),orient=spin((1,0,0),90),color='green')

    # Broad hat brim, round crown, and a tapered black peak.
    for z in (0,40): put('2456','black',-80,-240,z)
    put('87081','black',-80,-264,20)
    for x in (-90,-70):
        put('3040b','black',x,-288,10)
        put('3040b','black',x,-288,30,spin(UP,180))
    put('85984','black',-90,-288,20,spin(UP,-90))
    put('85984','black',-70,-288,20,spin(UP,90))
    # Long black hair falls behind the green face.
    for y in (-144,-168,-192,-216): put('3002','black',-90,y,60)

    # A relaxed left sleeve and hand on a concealed shoulder bracket.
    shoulder=put('44728','white',-110,-128,20,spin(UP,-90))
    for z in (10,30): put('85984','dark purple',-120,-128,z)
    outward=spin((0,0,1),-90) @ spin(UP,90)
    scene.attach('85984',to=shoulder.open.near((-124,-118,10)),by=('hole',0),orient=outward,color='dark purple')
    scene.attach('3004',to=shoulder.open.near((-124,-98,10)),by=('hole',0),orient=outward,color='bright green')

    # Raised sleeve and a green hand gripping the stirrer.
    put('3001','dark purple',-20,-144,20)
    forearm=put('3002','black',30,-168,20)
    hand=put('3004','bright green',40,-192,10)
    thumb=put('4070','green',50,-216,10,spin(UP,90))
    grip=scene.attach('61252',to=thumb.open[0],by=('hole',0),orient=spin((0,0,1),90),color='light bluish gray')
    scene.attach('3957b',to=grip.clip[0],by=('bar',0),orient=ID,slide=-32.5,color='light bluish gray')

    # Orange fire surrounds the four load-bearing embers.
    for x in (60,100):
        for z in (-70,-10):
            put('3004','orange',x,-32,z)
            put('3039','bright light orange',50 if x==60 else 110,-56,-60 if z==-70 else -20,spin(UP,-90 if x==60 else 90))
    put('3941','trans orange',80,-32,-40)
    put('3941','trans orange',80,-24,-100)
    put('6141','trans orange',130,-8,-90)
    for x,z,y in ((130,-90,-32),(70,-90,-48),(90,-90,-48)):
        flame=put('59900','trans orange',x,y,z)
        scene.attach('54200',to=flame.open[0],by=('hole',0),yaw=0 if x==70 else 180,color='trans red')
    # Rounded, outward-flaring kettle bottom.
    for x,z,a in ((50,-70,-90),(110,-70,0),(50,-10,180),(110,-10,90)):
        put('3676','dark bluish gray',x,-80,z,spin(UP,a))
    # Grey lower wall and black lip: a six-stud octagonal vessel.
    for x,z,a in ((50,-70,-90),(110,-70,0),(50,-10,180),(110,-10,90)):
        put('85080','light bluish gray',x,-104,z,spin(UP,a))
    for z in (-90,10): put('3004','light bluish gray',80,-104,z)
    for x in (30,130): put('3004','light bluish gray',x,-104,-40,spin(UP,90))
    for z in (-90,10):
        for x in (60,100): put('30136','black',x,-128,z)
    for x in (30,130):
        for z in (-60,-20): put('3004','black',x,-128,z,spin(UP,90))
    for x in (30,130):
        put('60592','black',x,-176,-40,spin(UP,90))
    put('3003','orange',80,-56,-40)
    for y in (-80,-104): put('3003','lime',80,y,-40)
    put('3031','bright green',80,-112,-40)
    for x in (60,100):
        for z in (-60,-20):
            if (x,z)!=(100,-60): put('3068b','lime',x,-120,z)
    for x,z in ((90,-70),(110,-50)):
        bubble=put('6141','dark purple',x,-120,z)
        scene.attach('33291',to=bubble.stud[0],by=('tube',0),yaw=45,color='bright green')

    # A small woodland setting: stepping stones, foliage and two mushrooms.
    for x,z in ((-100,-80),(-80,-120),(-40,-120),(0,-120)):
        put('3068b','dark tan',x,-8,z)
    for x,z in ((130,90),(90,130),(-130,-130)):
        plant=put('4727','bright green',x,-24,z)
    for x,z in ((-130,110),(-70,110)):
        stalk=put('3062b','reddish brown',x,-24,z)
        scene.attach('30367c',to=stalk.open[0],by=('tube',0),color='white')
    return scene

if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=10, el=25)
