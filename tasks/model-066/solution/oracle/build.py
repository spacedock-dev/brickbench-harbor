"""The Money Tree: a LEGO garden vignette, authored with BrickAgent."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view


def money_bag():
    bag = Assembly('yellow money bag')
    bottom = bag.add('24947', color='yellow')
    shoulder = bag.attach('30367c', to=bottom.open[0], by=('hole', 0), orient=ID, color='yellow')
    tie = bag.attach('4081b', to=shoulder.open[0], by=('hole', 0), orient=ID, color='dark tan')
    mouth = bag.attach('85861', to=tie.stud[0], by=('tube', 0), orient=ID, color='yellow')
    for side in (0,1):
        bag.attach('98138p05', to=tie.open[side], by=('tube', 0), color='pearl gold')
    hanger = bag.attach('48729b', to=mouth.clip[0], by=('bar', 0), orient=ID, slide=9, color='reddish brown')
    return bag, hanger.clip[0]


def build():
    m = Assembly('The Money Tree')
    bases = [m.add('3033', pose=move(0,0,z), color='dark brown') for z in (-60,60)]
    def base_stud(x,z):
        b = bases[0 if z < 0 else 1]
        return b.stud.near((x,0,z))
    # A raised earth platform; its front cavity has a real recessed floor.
    hole = {(i,j) for i in range(6,9) for j in range(7,10)}
    cells = {(i,j) for i in range(10) for j in range(12)} - hole
    specs = [(4,2,'3001','3020'),(3,2,'3002','3021'),(2,2,'3003','3022'),
             (4,1,'3010','3710'),(3,1,'3622','3623'),(2,1,'3004','3023'),(1,1,'3005','3024')]
    ground={}
    pending=set(cells)
    while pending:
        i,j = min(pending, key=lambda c:(c[1],c[0]))
        for w,d,brickid,plateid in specs:
            occupied={(i+a,j+b) for a in range(w) for b in range(d)}
            if occupied <= pending:
                x,z=-90+20*i,-110+20*j
                block=m.attach(brickid,to=base_stud(x,z),by=('hole',0),orient=ID,color='dark brown')
                grass=m.attach(plateid,to=block.stud[0],by=('hole',0),orient=ID,color='olive green')
                for c in occupied:
                    xx,zz=-90+20*c[0],-110+20*c[1]
                    ground[c]=grass.stud.near((xx,-32,zz))
                pending-=occupied
                break
    def g(x,z):
        return ground[((x+90)//20,(z+110)//20)]
    # Tiles define the exposed soil at the bottom of the freshly dug pit.
    for i,j in sorted(hole):
        m.attach('3070b',to=base_stud(-90+20*i,-110+20*j),by=('hole',0),orient=ID,color='black' if (i+j)%3 else 'dark brown')
    # Smooth grass patches leave studs around the edge as a playful LEGO texture.
    reserved={(-70,-50),(-90,-50),(-70,-30),(-90,-30),(-10,-50),(10,-50),(-10,-30),(10,-30),
              (-50,-90),(-30,-90),(-50,-70),(-30,-70),(-50,-10),(-30,-10),(-50,10),(-30,10),
              (-50,-50),(-30,-50),(-50,-30),(-30,-30), (90,30),(90,50),(90,70),
              (30,90),(50,90),(70,90),(10,30),(10,50),(10,70), (30,10),(50,10),(70,10),(-10,10),(10,10),(-10,30),(10,30),(-70,90),(-90,-90),(70,-90),(70,-10),(-90,-10),(-90,10)}
    for i,j in sorted(cells):
        x,z=-90+20*i,-110+20*j
        if (x,z) not in reserved and (i+2*j)%3 != 0:
            m.attach('3070b',to=g(x,z),by=('hole',0),orient=ID,color='olive green' if (i+j)%5 else 'sand green')
    bridge=m.attach('3023',to=g(-90,-10),by=('hole',0),orient=spin(UP,90),color='olive green')
    m.attach('3069b',to=bridge.stud[0],by=('hole',0),orient=spin(UP,90),color='olive green')
    m.required_contacts = [(bridge.hole[1],g(-90,10))]
    # Buttress roots, then the compact round trunk.
    for x,z,angle in [(-70,-50,90),(-10,-30,-90),(-30,-70,180),(-50,-10,0)]:
        m.attach('15068',to=g(x,z),by=('hole',2),orient=spin(UP,angle),color='reddish brown')
    trunk=m.attach('3941',to=g(-50,-50),by=('hole',0),orient=ID,color='reddish brown')
    for _ in range(3):
        trunk=m.attach('3941',to=trunk.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    # Three independent branches, each ending in a little horizontal twig.
    branch_specs=[(1,90,0),(2,-90,1),(3,0,1)]
    leafs=[]
    bag,hook=money_bag()
    for number,(root,angle,handlehole) in enumerate(branch_specs):
        branch=m.attach('88292',to=trunk.stud[root],by=('hole',0),orient=spin(UP,angle),color='reddish brown')
        tip=branch.stud[1]
        if number == 1:
            extension=m.attach('3023',to=tip,by=('hole',0),orient=ID,color='reddish brown')
            turn=m.attach('3623',to=extension.stud[1],by=('hole',0),orient=spin(UP,90),color='reddish brown')
            tip=turn.stud[2]
        twig=m.attach('2540',to=tip,by=('hole',handlehole),orient=spin(UP,180),color='reddish brown')
        m.attach(bag,to=twig.bar[1],by=hook,orient=spin(UP,90))
        anchor=twig.stud[handlehole] if number != 1 else extension.stud[0]
        spacer=m.attach('6141',to=anchor,by=('tube',0),orient=ID,color='green')
        for _ in range(number*2):
            spacer=m.attach('6141',to=spacer.stud[0],by=('tube',0),orient=ID,color='green')
        leaf=m.attach('2417',to=spacer.stud[0],by=('tube',3),orient=spin(UP,angle if number != 2 else 180),color='green')
        leafs.append(leaf)
    # Central crown and staggered green leaf layers create a rounded silhouette.
    stalk=m.attach('6141',to=leafs[1].open[6],by=('tube',0),orient=ID,color='green')
    for _ in range(2):
        stalk=m.attach('6141',to=stalk.stud[0],by=('tube',0),orient=ID,color='green')
    center=m.attach('2417',to=stalk.stud[0],by=('tube',3),orient=spin(UP,45),color='green')
    stalk=m.attach('6141',to=center.open[7],by=('tube',0),orient=ID,color='green')
    stalk=m.attach('6141',to=stalk.stud[0],by=('tube',0),orient=ID,color='green')
    crown=m.attach('2417',to=stalk.stud[0],by=('tube',3),orient=spin(UP,135),color='green')
    foliage=leafs+[center,crown]
    leaf_patterns = [
        [(0, 0), (1, 180), (3, 0), (4, 180), (6, 90), (8, 180), (10, 0), (11, 135), (13, 135)],
        [(0, 45), (2, 0), (3, 0), (7, 0), (8, 0), (10, 0), (11, 0)],
        [(0, 0), (2, 0), (3, 0), (5, 270), (6, 90), (7, 0), (8, 0), (10, 180), (11, 180)],
        [(0, 0), (1, 135), (3, 0), (8, 0), (9, 135), (10, 0)],
        [(0, 0), (2, 0), (3, 0), (5, 135), (6, 45), (7, 45), (8, 135), (9, 225), (10, 90)],
    ]
    for layer, pattern in enumerate(leaf_patterns):
        for index, angle in pattern:
            m.attach('32607',to=foliage[layer].open[index],by=('tube',0),orient=spin(UP,angle),
                     color='dark green' if layer < 2 and index % 3 == 0 else 'green')
    # Loose earth around the rim and a small shovel clipped discreetly to the soil.
    for x,z,angle in [(30,90,0),(70,90,90),(90,70,-90),(90,30,180),(30,10,180),(10,50,90)]:
        m.attach('54200',to=g(x,z),by=('hole',0),orient=spin(UP,angle),color='reddish brown')
    for x,z in [(50,90),(90,50),(50,10),(10,30)]:
        m.attach('6141',to=g(x,z),by=('tube',0),orient=ID,color='dark tan')
    pad=m.attach('6141',to=g(70,-10),by=('tube',0),orient=ID,color='dark tan')
    pad=m.attach('6141',to=pad.stud[0],by=('tube',0),orient=ID,color='dark tan')
    holder=m.attach('61252',to=pad.stud[0],by=('hole',0),orient=spin(UP,150),color='dark tan')
    m.attach('3837',to=holder.clip[0],by=('bar',0),orient=spin(UP,150) @ spin((0,0,1),90),slide=10,color='dark bluish gray')
    # A few low grass tufts keep the foreground spare and the cavity legible.
    for x,z in [(-70,90),(-90,-90),(70,-90)]:
        foot=m.attach('6141',to=g(x,z),by=('tube',0),orient=ID,color='dark green')
        m.attach('3741a',to=foot.stud[0],by=('tube',0),orient=ID,color='dark green')
    return m


if __name__ == '__main__':
    model=build()
    check(model,contacts=model.required_contacts)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=210,el=30)
