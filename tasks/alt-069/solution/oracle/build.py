"""Apple Harvest: a small orchard scene, using only the supplied stock."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

def build():
    scene=Assembly('Apple Harvest')
    def put(p,x,y,z,c,rot=ID,assembly=None):
        return (assembly or scene).add(p,pose=move(x,y,z)@rot,color=c)
    ground=put('91405',0,0,0,'bright green')
    # Bark relief, a solid lower trunk, and spreading structural boughs.
    for y in [-24,-48,-72,-96]: put('3002',-60,y,-50,'reddish brown',spin(UP,90))
    for z in [-70,-30]:
        for y in [-120,-144,-168,-192]: put('30136',-60,y,z,'dark orange')
    put('3660b',-60,-216,-70,'reddish brown')
    put('3795',-60,-224,-80,'reddish brown')
    put('3010',-20,-216,-30,'reddish brown')
    put('3795',0,-224,-20,'reddish brown')
    # Separated, tapering foliage masses preserve the branching silhouette.
    for x in [-100,-20]: put('3660b',x,-248,-90,'lime')
    for x in [-40,40]: put('3660b',x,-248,-10,'lime',spin(UP,180))
    for x in [-100,-20]: put('3001',x,-272,-100,'dark green')
    for x in [-60,20]: put('3001',x,-272,0,'green')
    for x in [-100,-20]: put('3001',x,-296,-80,'green')
    for x in [-60,20]: put('3001',x,-296,-20,'lime')
    for x,z,r in [(-130,-80,90),(10,-80,-90),(-90,0,90),(50,0,-90)]:
        put('3039',x,-320,z,'green',spin(UP,r))
    put('3001',-60,-320,-40,'lime')
    for x in [-80,-40]: put('3039',x,-344,-30,'lime')
    # Red fruit is distributed through the leaves, with recognizable stems.
    for x,z in [(-110,-110),(-50,-110),(30,10)]:
        holder=put('4070',x,-296,z,'green',spin(UP,180) if z==10 else ID)
        scene.attach('54200' if z==10 else '6141',to=holder.open[0],by=('hole',0) if z==10 else ('tube',0),color='red')
    fruit=put('30165',-80,-320,-80,'red')
    scene.attach('33291',to=fruit.open[1],by=('tube',0),color='bright green')
    for x in [-80,-20]: put('85984',x,-272,-110,'green')
    for x in [-60,0]: put('85984',x,-272,10,'green')
    # Ladder leans in toward the trunk. Locking hinges make both angles real joins.
    put('3004',50,-24,-40,'black',spin(UP,90))
    pivot=put('60471',50,-32,-40,'black',spin(UP,90))
    ladder=Assembly('Leaning ladder')
    foot=put('92582',0,0,0,'black',spin(UP,90),ladder)
    rung=ladder.attach('3010',to=foot.stud.near((-10,0,10)),by=('hole',1),orient=ID,color='light bluish gray')
    rungs=[]
    for level in range(3):
        rails=[]
        for j in [0,3]:
            rails.append(ladder.attach('3245c' if level<2 else '3004',to=rung.stud[j],by=('hole',0),orient=spin(UP,90),color='light bluish gray'))
        if level<2:
            rung=ladder.attach('3010',to=rails[0].stud[0],by=('hole',0),orient=ID,color='light bluish gray')
            rungs.append(rung)
    shelf_support=put('3022',0,rungs[0].pose.t[1]-8,rungs[0].pose.t[2]-10,'tan',assembly=ladder)
    shelf_hinge=ladder.attach('92582',to=shelf_support.stud.near((-10,shelf_support.pose.t[1],shelf_support.pose.t[2]-10)),by=('hole',0),orient=spin(UP,-90),color='black')
    # Worker stands vertically on a level shelf attached to a rung.
    picker=Assembly('Apple picker')
    shelf=put('60471',0,0,0,'black',assembly=picker)
    put('3004',0,-24,0,'tan',assembly=picker)
    platform=put('3020',0,-32,-30,'tan',spin(UP,90),picker)
    py=platform.pose.t[1]
    pz=platform.pose.t[2]-20
    for x in [-10,10]:
        put('3004',x,py-24,pz,'black',spin(UP,90),picker)
        put('3004',x,py-48,pz,'dark blue',spin(UP,90),picker)
    put('3001',0,py-72,pz,'red',assembly=picker)
    put('3003',0,py-96,pz,'yellow',assembly=picker)
    # Dark glasses give the face a clean graphic expression.
    for x in [-10,10]:
        eye_mount=put('47905',x,py-120,pz-10,'black',ID,picker)
        picker.attach('98138p07',to=eye_mount.open[0],by=('tube',0),color='white')
    put('3003',0,py-144,pz,'yellow',assembly=picker)
    put('3020',0,py-152,pz,'tan',assembly=picker)
    put('3023b',0,py-160,pz+10,'tan',assembly=picker)
    for x in [-30,30]:
        put('3004',x,py-96,pz,'red',spin(UP,90),picker)
        if x<0:
            put('3005',x,py-120,pz-10,'yellow',assembly=picker)
        else:
            sleeve=put('47905',x,py-120,pz-10,'red',assembly=picker)
            hand=picker.attach('3005',to=sleeve.open[1],by=('hole',0),orient=spin((1,0,0),-90),color='yellow')
            picker.attach('6141',to=hand.stud[0],by=('tube',0),color='red')
    ladder.attach(picker,to=shelf_hinge.hinge[0],by=shelf.hinge[0],orient=spin((1,0,0),25))
    scene.attach(ladder,to=pivot.hinge[0],by=foot.hinge[0],orient=spin(UP,90)@spin((1,0,0),-25))
    # An open six-by-four wooden crate sits in the tree's shade.
    put('3032',-80,-8,-120,'yellow')
    for z in [-150,-90]: put('15207',-80,-32,z,'reddish brown')
    for x in [-130,-30]:
        put('3004',x,-32,-120,'medium nougat',spin(UP,90))
        for z in [-150,-90]: put('3005',x,-32,z,'medium nougat')
    apple=put('30165',-100,-32,-120,'red')
    scene.attach('33291',to=apple.open[0],by=('tube',0),color='bright green')
    put('3003',-60,-32,-120,'red')
    put('85984',-60,-32,-110,'red')
    put('85984',-60,-32,-130,'red',spin(UP,180))
    # One fallen apple has a rounded contour and a tiny leaf.
    for x in [110,130]: fallen=put('6091',x,-32,10,'red')
    stem=scene.attach('6141',to=fallen.stud[0],by=('tube',0),color='reddish brown')
    scene.attach('33291',to=stem.stud[0],by=('tube',0),color='bright green')
    # Roots, stepping stones, low greenery, and small orchard blossoms.
    for x,z,r in [(-90,-50,-90),(-30,-50,90)]: put('3040b',x,-24,z,'reddish brown',spin(UP,r))
    for x,z in [(40,100),(60,60),(40,20)]: put('3068b',x,-8,z,'dark tan')
    for x,z in [(-150,10),(10,150)]:
        leaf=put('4727',x,-24,z,'bright green')
        scene.attach('6141',to=leaf.open[0],by=('tube',0),color='reddish brown')
    for x,z in [(130,-110),(-130,110)]:
        flower=put('98262',x,-24,z,'yellow')
        scene.attach('33291',to=flower.stud[0],by=('tube',0),color='dark pink')
    return scene

if __name__=='__main__':
    model=build()
    check(model)
    folder=Path(__file__).resolve().parent
    model.write(folder / 'model.mpd')
    view(model,folder / 'preview.png',az=30,el=22)
