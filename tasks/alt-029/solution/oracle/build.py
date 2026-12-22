from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

Y90 = spin(UP, 90)

def build():
    m = Assembly('River Crossing — Copper Valley Express')
    m.add('91405',color='bright green')
    def put(stem,col,x,y,z,rot=ID):
        return m.add(stem,color=col,pose=move(x,y,z)@rot)
    # Continuous waterway, bordered by low sandstone banks.
    for z in (-120,-40,40): put('3031','blue',0,-8,z)
    for x in (-20,20): put('3020','medium azure',x,-8,120,Y90)
    for x in (-80,80):
        for z in (-120,120): put('3001','dark tan',x,-24,z,Y90)
    # Abutments: tall, bonded masonry at both ends of the one opening.
    for x in (-60,60):
        for z in (-40,40): put('3001','light bluish gray',x,-24,z,Y90)
        for z in (-70,-30,10,70): put('3245c','light bluish gray',x,-72,z)
    # The arch is on the visible face; its opening continues through the bridge.
    put('15254','light bluish gray',0,-120,-70)
    # Remaining depth is spanned by the strong deck, on the same two abutments.
    for x in (-100,100):
        for z in (-50,10): put('3002','reddish brown',x,-96,z,Y90)
        for z in (-40,40): put('3003','medium nougat',x,-120,z)
    for x in (-60,60):
        for z in (70,-30,10): put('3004','light bluish gray',x,-96,z)
        put('3004','light bluish gray',x,-120,-30)
    for x in (-80,80):
        for z in (70,10): put('3010','light bluish gray',x,-120,z)
    for x in (-70,70):
        for y in (-96,-120): put('3005','light bluish gray',x,y,-70)
    put('3029','dark bluish gray',0,-128,0)
    put('3034','light bluish gray',0,-128,60)
    put('3034','light bluish gray',0,-128,-60)
    # Smooth rail strips with a hidden studded mounting core.
    for z in (-60,60):
        for x in (-40,40): put('87079','light bluish gray',x,-136,z)
    for z in (-10,10):
        put('3004','black',0,-152,z)
        put('3023b','tan',0,-160,z)
    # Train chassis, kept fixed to the deck by its central mounting core.
    # The locomotive has its own local frame and is centered over the arch.
    train=Assembly('Copper Valley Express locomotive')
    def tp(stem,col,x,y,z,rot=ID):
        return train.add(stem,color=col,pose=move(x,y,z)@rot)
    # Six-wheel 2-2-2 running gear.
    for x in (-90,-30,30,90): tp('3002','black',x,-8,0)
    for x in (-80,80):
        tp('3022','tan',x,16,0)
        tp('3020','tan',x,24,0)
        axle=tp('2926','black',x+(-10 if x<0 else 10),32,0,Y90)
        for i in range(2):
            wheel=train.attach('6014b',to=axle.hinge[i],by=('hinge',0),color='yellow')
            train.attach('87697',to=wheel.fixed[0],by=('fixed',0),color='black')
    for z,rot in ((-10,ID),(10,spin(UP,180))):
        mount=tp('2458','dark bluish gray',0,16,z,rot)
        wheel=train.attach('55981',to=mount.pin[0],by=('socket',0),slide=12,color='black')
        train.attach('58090',to=wheel.fixed[0],by=('fixed',0),color='black')
    # Red running boards unify the silhouette.
    tp('3020','medium azure',-40,-16,0)
    tp('3020','medium azure',60,-16,0)
    tp('3032','yellow',-40,-24,0)
    for z in (-30,30): tp('3009','red',0,-48,z)
    # Rear cab: burgundy sill, black window frames, broad black roof.
    for z in (-30,30): tp('3004','dark red',-80,-48,z)
    for z in (-30,30): tp('60592','black',-80,-96,z)
    tp('3003','dark red',-80,-48,0)
    for z in (-20,20): tp('3002','black',-90,-120,z)
    # SNOT-mounted cylindrical boiler; dark purple is the enamel finish.
    tp('30136','black',-40,-48,-10)
    holder=tp('47905','black',-30,-72,-10,spin(UP,90))
    orient=spin((0,0,1),90)
    cylinder=train.attach('3941',to=holder.open[0],by=('hole',0),orient=orient,color='dark purple')
    for _ in range(3):
        cylinder=train.attach('3941',to=cylinder.stud[0],by=('hole',0),orient=orient,color='dark purple')
    train.attach('14769',to=cylinder.stud[0],by=('hole',0),orient=orient,color='dark bluish gray')
    # Copper chimney and steam dome on top of the running board/boiler support.
    for x in (10,50):
        tp('47905','black',x,-72,30,Y90)
        tp('3710','orange',x,-80,0,Y90)
        top=tp('3062b','dark orange',x,-104,-10)
        if x==50:
            top=train.attach('3062b',to=top.open[0],by=('tube',0),color='dark orange')
            lip=train.attach('6141',to=top.open[0],by=('tube',0),color='dark bluish gray')
            puff=train.attach('30367c',to=lip.stud[0],by=('tube',0),orient=ID,color='white')
            cloud=train.attach('6215',to=puff.open[0],by=('hole',0),orient=spin(UP,180),color='white')
            train.attach('30367c',to=cloud.stud[3],by=('hole',0),orient=ID,color='white')
    # A sloping pilot at the front of the engine.
    for z in (-10,10): tp('85984','black',100,-16,z)
    # Mount in the center of the span.
    m.add(train,pose=move(0,-200,0))
    # River foam, shallow banks and vegetation.
    for z in (-130,110): put('3069b','white',0,-16,z)
    for x,z in ((-130,-110),(130,110)):
        stalk=put('3062b','reddish brown',x,-24,z)
        m.attach('4727',to=stalk.open[0],by=('tube',0),color='bright green')
    # Sloping sandstone edges face the water on the near bank.
    for x,rot in ((-90,Y90),(90,spin(UP,-90))):
        for z in (-130,-110): put('3040b','tan',x,-48,z,rot)
    # Low green outcrops and small riverside flowers.
    for x in (-120,120):
        for z in (-50,30): put('3039','green',x,-24,z,ID if x<0 else spin(UP,180))
    for x,z in ((-130,130),(130,-130),(-130,90)):
        leaf=put('33291','bright green',x,-8,z)
        m.attach('6141',to=leaf.open[0],by=('tube',0),color='trans orange')
    return m

if __name__ == '__main__':
    output = Path(__file__).resolve().parent
    model = build()
    check(model)
    model.write(output / 'model.mpd')
    view(model, str(output / 'preview.png'), az=25, el=18)
