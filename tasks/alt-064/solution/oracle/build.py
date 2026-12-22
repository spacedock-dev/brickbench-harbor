"""Lily Pond Footbridge: a compact, connected landscape vignette."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, connectors


def build():
    scene = Assembly('Pond landscape')
    base = scene.add('91405', color='bright green')

    def seat(stem, color, support, point, by=('hole', 0), angle=0):
        return scene.attach(stem, to=support.stud.near(point), by=by,
                            orient=spin(UP, angle), color=color)

    # The entire water surface is one plate above the base, with azure shallows.
    water_layout = [
        ('3031','blue',0,0,4,4,0), ('3031','blue',4,0,4,4,0),
        ('3020','medium azure',8,0,2,4,90),
        ('3031','blue',0,4,4,4,0), ('3020','medium azure',4,4,4,2,0),
        ('3020','medium azure',8,4,2,4,90),
        ('3020','medium azure',4,6,4,2,0),
        ('3460','medium azure',0,8,8,1,0), ('3023b','dark azure',8,8,2,1,0),
        ('3460','medium azure',0,9,8,1,0), ('3023b','dark azure',8,9,2,1,0),
        ('3666','medium azure',0,10,6,1,0), ('3023b','dark azure',6,10,2,1,0),
        ('3023b','dark azure',8,10,2,1,0),
        ('3666','medium azure',0,11,6,1,0), ('3710','blue',6,11,4,1,0)]
    water = []
    for stem, col, x, z, w, h, angle in water_layout:
        # Locate the transformed first underside hole in the desired rectangle.
        cx, cz = -100+(x+w/2)*20, -120+(z+h/2)*20
        r = spin(UP, angle)
        q = r(connectors(stem, 'hole')[0].at)
        water.append(seat(stem,col,base,(cx+q[0],0,cz+q[2]),angle=angle))

    def water_stud(x,z):
        candidates = [c for p in water for c in p.stud]
        return min(candidates,key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)

    def on_water(stem,col,x,z,by=('hole',0),angle=0):
        return scene.attach(stem,to=water_stud(x,z),by=by,
                            orient=spin(UP,angle),color=col)

    # Two substantial grass banks, with a darker strip along each shoreline.
    banks=[]
    for side in (-1,1):
        for j,z in enumerate((-120,-40,40,120)):
            col='dark green' if j%2==0 else 'green'
            # A quarter turn makes these four-stud-long sections run along Z.
            p=seat('3001',col,base,(side*140+10,0,z-30),angle=90)
            banks.append(p)
        for j,z in enumerate((-140,-100,-60,-20,20,60,100,140)):
            col='dark green' if j%2==0 else ('bright green' if j%4==1 else 'yellowish green')
            p=seat('3004',col,base,(side*110,0,z-10),angle=90)
            banks.append(p)

    # Grass at the ends of the pond ties the two banks into a tidy display base.
    for z in (-140,140):
        banks.append(seat('2456','bright green',base,(-90,0,z-10)))
        banks.append(seat('3001','lime',base,(30,0,z-10)))

    def bank_stud(x,z):
        return min((c for p in banks for c in p.stud),
                   key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)

    # A low, twelve-stud wooden span; a hidden splice ties its two halves together.
    left=scene.attach('3795',to=bank_stud(-110,-90),by=('hole',0),orient=ID,color='reddish brown')
    splice=scene.attach('3710',to=left.hole[8],by=('stud',0),orient=ID,color='tan')
    right=scene.attach('3795',to=splice.stud[2],by=('hole',0),orient=ID,color='reddish brown')
    # Continuous back parapet, with round capped posts and a clear front view.
    scene.attach('15207',to=left.stud[4],by=('hole',0),orient=ID,color='reddish brown')
    scene.attach('15207',to=right.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    for deck,idx in ((left,0),(right,10)):
        post=scene.attach('3062b',to=deck.stud[idx],by=('tube',0),orient=ID,color='reddish brown')
        scene.attach('6141',to=post.open[0],by=('tube',0),orient=ID,color='reddish brown')

    # Three pads: a broad one for the frog and two smaller leaf-shaped ones.
    frog_pad=on_water('3031','bright green',-60,30)
    bare_pad=on_water('3021','green',-60,-30)
    flower_pad=on_water('3021','green',40,30)
    # A smooth lime center distinguishes the empty pad.
    scene.attach('3068b',to=bare_pad.stud[0],by=('hole',0),orient=ID,color='lime')


    # Two smooth leaf rims leave a small notch in the flower pad.
    on_water('2431','green',30,10)
    on_water('2431','green',30,70)

    # The frog is built as its own reusable assembly, with a squat body,
    # splayed hind legs, front feet, and two vertical printed eye tiles.
    frog=Assembly('Pond frog')
    body=frog.add('3003',color='lime',pose=move(-30,0,60))
    for x in (-60,0):
        frog.add('3040b',color='green',pose=move(x,0,50))
        frog.add('85984',color='green',pose=move(x,24,80)@spin(UP,90))
    for x in (-40,-20):
        eyeholder=frog.add('4070',color='green',pose=move(x,0,90)@spin(UP,180))
        frog.attach('98138p07',to=eyeholder.open[0],by=('tube',0),color='white')
    for z in (50,70):
        frog.attach('85984',to=body.stud.near((-40,0,z)),by=('hole',0),orient=ID,color='green')
    scene.attach(frog,to=frog_pad.stud[5],by=body.hole[0],orient=ID)

    # A four-petal pink water lily: lavender petal bases, pink lobes, amber heart.
    blossom=Assembly('Pink water lily')
    petal_base=blossom.add('15397',color='medium lavender')
    for idx in (0,1,4):
        blossom.attach('33291',to=petal_base.stud[idx],by=('tube',0),orient=spin(UP,45),color='dark pink')
    blossom.attach('54200',to=petal_base.stud[3],by=('hole',0),orient=spin(UP,180),color='dark pink')
    blossom.attach('6141',to=petal_base.stud[2],by=('tube',0),orient=ID,color='trans orange')
    # The flower sits on the two exposed leaf studs, alongside the smooth surface.
    scene.attach(blossom,to=flower_pad.stud[4],by=petal_base.hole[2],orient=ID)

    # Stepping stones on the bridge approaches, reeds, and little rounded rocks.
    for side in (-1,1):
        scene.attach('2431',to=bank_stud(side*130,-110),by=('hole',0),orient=spin(UP,90),color='light bluish gray')
    for x,z in ((-130,90),(130,50),(-130,-150),(130,130)):
        scene.attach('85080',to=bank_stud(x,z),by=('hole',0),orient=ID,color='light bluish gray')
    for x,z in ((-110,30),(110,-10),(110,90)):
        plant=scene.attach('4727',to=bank_stud(x,z),by=('tube',0),orient=ID,color='bright green')
        scene.attach('33291',to=plant.open[0],by=('tube',0),orient=ID,color='bright green')
    display = Assembly('Lily Pond Footbridge')
    display.add(scene, pose=spin(UP,180))
    return display


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=40)
