"""Crab Carnival — a tropical LEGO shoreline diorama.

All coordinates are native LDraw units. The two interlocking foundation
courses bind the entire landscape; the creatures and trees are stud mounted.
"""
from brickagent import Assembly, ID, UP, move, spin, measure, check, view, parts
import math
from pathlib import Path

X = (1, 0, 0)
Y = (0, 1, 0)


def pincer(shell_color='orange'):
    unit = Assembly('Rounded split pincer ' + shell_color)
    clip = unit.add('61252', pose=spin(UP,180), color='dark orange')
    palm = unit.attach('3623',to=clip.stud[0],by=('hole',1),orient=ID,color='dark orange')
    unit.attach('98138', to=palm.stud[1], by=('tube', 0), color=shell_color)
    for index in (0, 2):
        jaw = unit.attach('3023', to=palm.stud[index], by=('hole', 1),
                          orient=spin(UP, 90), color=shell_color)
        unit.attach('24201',to=jaw.hole[0],by=('open',0),orient=ID,color=shell_color)
        unit.attach('11477', to=jaw.stud[0], by=('hole', 1),
                    orient=ID, color=shell_color)
    return unit, clip.clip[0]


def crab(raised=False, shell_color='orange', name='Dancing crab'):
    unit = Assembly(name)
    # Two small round plates make an unobtrusive, rotatable ground mounting.
    foot = unit.add('6141', pose=move(-10, 16, -10), color='reddish brown')
    pedestal = unit.attach('6141', to=foot.stud[0], by=('tube', 0), color='dark orange')
    ring = unit.attach('30033', to=pedestal.stud[0], by=('hole', 0), color='dark orange')
    # Six radial legs. Their hooked ends reach the same plane as the ground mount.
    low, high = 0.0, 4.0
    for _ in range(35):
        pitch = (low + high) / 2
        probe = Assembly('leg height probe')
        tube = probe.add('11090', pose=move(-30, 2, 0) @ spin(UP, -90)
                         @ spin(X, -90 + pitch) @ spin(Y, 90))
        probe.attach('87747', to=tube.clip[1], by=('bar', 0),
                     orient=spin(UP, 90) @ spin(X, -90 - pitch))
        if measure(probe)[1][1] > 24:
            high = pitch
        else:
            low = pitch
    pitch = (low + high) / 2
    for index, angle in ((0,-90), (1,-45), (2,-135), (5,45), (6,135), (7,90)):
        tube = unit.attach('11090', to=ring.bar[index], by=('clip', 0),
                           orient=spin(UP, angle) @ spin(X, -90 + pitch) @ spin(Y, 90),
                           color='dark orange')
        unit.attach('87747', to=tube.clip[1], by=('bar', 0),
                    orient=spin(UP, angle + 180) @ spin(X, -90 - pitch),
                    color='reddish brown')
    base = unit.attach('4032a', to=ring.stud[0], by=('hole',0), color='dark orange')
    body = unit.attach('3031', to=base.stud[0], by=('hole',5), color='dark orange')
    center = unit.attach('4032a', to=body.stud[5], by=('hole',0), color=shell_color)
    jumper = unit.attach('87580', to=center.stud[0], by=('hole',0), color=shell_color)
    shell = unit.attach('3960', to=jumper.open[0], by=('tube',0), color=shell_color)
    unit.attach('98138', to=shell.stud[0], by=('tube',0), color='dark orange')
    # Smooth exposed corners of the carapace platform.
    for index, angle in ((0,0),(3,90),(12,270),(15,180)):
        unit.attach('25269', to=body.stud[index], by=('hole',0),
                    orient=spin(UP,angle), color=shell_color)
    for index in (4,8):
        stalk_base = unit.attach('3023', to=body.stud[index], by=('hole',1),
                                orient=spin(UP,90), color='dark orange')
        stalk = unit.attach('6141', to=stalk_base.stud[0], by=('tube',0), color='dark orange')
        eye = unit.attach('87087', to=stalk.stud[0], by=('hole',0), orient=ID, color='dark orange')
        unit.attach('98138p07', to=eye.open[0], by=('tube',0), color='white')
        unit.attach('98138', to=eye.stud[0], by=('tube',0), color=shell_color)
    for side, index in ((-1,1),(1,13)):
        mount = unit.attach('22890', to=body.stud[index], by=('hole',0),
                            orient=spin(UP,180) if side == -1 else ID, color='dark orange')
        lift = -20 if raised else 0
        orientation = spin(X,lift) @ spin(UP,150 if side == 1 else 30)
        arm = unit.attach('14418', to=mount.ball[0], by=('ball',0),
                          orient=orientation, color='dark orange')
        handle=unit.attach('60478',to=arm.open[0],by=('hole',1),
                           orient=orientation @ spin(UP,180),color='dark orange')
        claw, connector = pincer(shell_color)
        unit.attach(claw,to=handle.bar[0],by=connector,
                    orient=orientation @ spin(UP,-90) @ spin(X,-90 if raised else 0))
    return unit, foot.tube[0]


def palm(height=9, variation=0):
    unit = Assembly('Palm tree %d' % variation)
    base = unit.add('3941', color='reddish brown')
    trunk = base
    for index in range(height):
        trunk = unit.attach('4032a',to=trunk.stud[0],by=('hole',0),orient=ID,color='dark brown')
        trunk = unit.attach('3941',to=trunk.stud[0],by=('hole',0),orient=ID,color='reddish brown')
    crown = trunk
    # The four bases form a pinwheel, with an open center and no leaf overlaps.
    for index, angle in ((3,0),(1,90),(0,180),(2,270)):
        leaf = unit.attach('2518', to=crown.stud[index], by=('tube',0),
                           orient=spin(UP,angle), color='green' if index%2 else 'dark green')
    # A second, smaller crown stands above the first on a coconut-colored stem.
    stem = unit.attach('3062b', to=leaf.open[0], by=('tube',0), color='reddish brown')
    upper = unit.attach('3941', to=stem.open[0], by=('tube',0), color='reddish brown')
    for index, angle in ((3,0),(1,90),(0,180),(2,270)):
        unit.attach('6148', to=upper.stud[index], by=('tube',0),
                    orient=spin(UP,angle), color='green' if index%2==0 else 'bright green')
    return unit, base.hole[0]


def build():
    scene = Assembly('CRAB CARNIVAL - Tropical island beach')
    # 48 x 40 studs. All terrain studs have odd-multiple-of-ten coordinates.
    foundations = []
    for ix in range(6):
        for iz in range(5):
            foundations.append(scene.add('41539', pose=move(-400+160*ix,0,-320+160*iz),
                                          color='dark bluish gray'))
    def support_at(x,z):
        for part in foundations:
            conn=part.stud.near((x,0,z))
            if abs(conn.at[0]-x)<1e-7 and abs(conn.at[2]-z)<1e-7:
                return conn
        raise ValueError((x,z))
    # Offset seams join neighboring base plates in both directions.
    courses = {}
    widths = [2]+[4]*11+[2]
    depths = [2]+[4]*9+[2]
    start_x=-480
    for width in widths:
        start_z=-400
        for depth in depths:
            cx=start_x+width*10; cz=start_z+depth*10
            if width==4 and depth==4: stem='3031'; orient=ID
            elif width==4: stem='3020'; orient=ID
            elif depth==4: stem='3020'; orient=spin(UP,90)
            else: stem='3022'; orient=ID
            # Matching by the nearest world stud also handles the rotated border plates.
            part=scene.attach(stem,to=support_at(cx-width*10+10,cz-depth*10+10),
                              by=('hole',0 if orient==ID else 1),orient=orient,
                              color='dark turquoise')
            for connector in part.stud:
                courses[(round(connector.at[0]),round(connector.at[2]))]=connector
            start_z+=depth*20
        start_x+=width*20

    def shore(x):
        return -125 + 36*math.sin(x/125) + 0.00022*x*x - 35*math.exp(-((x-260)/90)**2)
    def rock_cell(x,z):
        return ((x+315)/155)**2+((z+75)/125)**2 < 1.0
    cells={}
    # Large crabs' positions are cells on the landscape's 2 x 2 stud grid.
    large_specs=[(-300,-60,False,'dark orange',-8),
                 (-20,-20,True,'orange',4),
                 (300,-20,False,'orange',8),
                 (-140,220,True,'dark orange',12),
                 (180,220,True,'orange',-15)]
    large_cells={(x,z) for x,z,*_ in large_specs}
    tree_specs=[(-380,300,8,0),(-20,340,11,1),(380,300,9,2)]
    tree_cells={(x,z) for x,z,*_ in tree_specs}
    bush_cells={(-260,340),(-140,340),(100,340),(220,340),(-420,220),(420,220)}
    tiny_specs=[(-420,-100,30),(-180,-100,-25),(-380,20,80),(-300,-180,-30),
                (-60,100,15),(100,100,-50),(380,100,40),(-300,180,-30),
                (60,220,30),(340,180,-10),(180,100,15)]
    tiny_cells={(x,z) for x,z,_ in tiny_specs}
    plant_cells=[(-340,380),(-220,380),(-100,380),(60,380),(140,380),
                 (260,380),(340,380),(-460,300),(460,300)]
    outcrop_cells={(-340,-140),(-220,-220),(-260,20),(-180,-220),(-460,-180),(-140,-180)}
    foam_cells=set()
    for ix in range(24):
        x=-460+40*ix
        sea_rows=[-380+40*iz for iz in range(20)
                  if -380+40*iz < shore(x) and not rock_cell(x,-380+40*iz)]
        if not sea_rows: continue
        edge=max(sea_rows)
        for offshore in (0,120):
            z=edge-offshore
            if offshore and ix%7 in (3,4): continue
            if (x,z) not in tiny_cells and (x,z) not in outcrop_cells and z in sea_rows: foam_cells.add((x,z))
    # The tops are tiled; concealed studded pads replace a tile at the mounts.
    for ix in range(24):
        for iz in range(20):
            x=-460+40*ix; z=-380+40*iz
            underlying=courses[(x-10,z-10)]
            rocky=rock_cell(x,z)
            land=z >= shore(x) or rocky
            region='rock' if rocky else ('sand' if land else 'sea')
            if land:
                plate=scene.attach('3022',to=underlying,by=('hole',0),
                                   orient=ID,color='dark bluish gray' if rocky else 'tan')
                if rocky:
                    # A two-plate high flat shelf gives all six legs firm rock below.
                    plate=scene.attach('3022',to=plate.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
                    plate=scene.attach('3022',to=plate.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
                base_conn=plate.stud[0]
            else:
                base_conn=underlying
            if region=='sand': tint='dark tan' if 0 <= z-shore(x)<28 and x>-160 else 'tan'
            elif region=='rock': tint='black' if z<-140 or (x,z)==(-220,-60) else 'dark bluish gray'
            else:
                distance=shore(x)-z
                tint='medium azure' if distance<85 else ('dark turquoise' if distance<180 else 'dark azure')
            if (x,z) in large_cells or (x,z) in tree_cells:
                cap=scene.attach('3022',to=base_conn,by=('hole',0),orient=ID,color=tint)
                mount=cap.stud[0]
            elif (x,z) in tiny_cells or (x,z) in bush_cells:
                cap=scene.attach('6141',to=base_conn,by=('tube',0),color=tint)
                mount=cap.stud[0]
                # The other three cells of this tile remain smooth.
                for dx,dz in ((20,0),(0,20),(20,20)):
                    conn=courses[(x-10+dx,z-10+dz)] if not land else plate.stud.near((x-10+dx,base_conn.at[1],z-10+dz))
                    scene.attach('3070b',to=conn,by=('hole',0),orient=ID,color=tint)
            elif (x,z) in plant_cells or (x,z) in foam_cells or (x,z) in outcrop_cells:
                cap=scene.attach('3022',to=base_conn,by=('hole',0),orient=ID,color=tint)
                mount=None
            else:
                cap=scene.attach('3068b',to=base_conn,by=('hole',0),orient=ID,color=tint)
                mount=None
            cells[(x,z)]=(region,base_conn,cap,mount)

    # Faceted basalt masses break up the rock shelf and protrude into the surf.
    for index,(x,z) in enumerate(sorted(outcrop_cells)):
        pad=cells[(x,z)][2]
        rock=scene.attach('3039',to=pad.stud[0],by=('hole',0),orient=ID,
                          color='dark bluish gray' if index%2 else 'black')
        scene.attach('54200',to=rock.stud[0],by=('hole',0),orient=spin(UP,90),
                     color='light bluish gray' if index==3 else 'dark bluish gray')
        scene.attach('3070b',to=rock.stud[1],by=('hole',0),color='dark bluish gray')

    # Creatures. Ball-jointed claws provide both low spread and overhead poses.
    for number,(x,z,raised,tint,angle) in enumerate(large_specs,1):
        unit,connector=crab(raised,tint,'Dancer %d - %s'%(number,'claws raised' if raised else 'claws spread'))
        scene.attach(unit,to=cells[(x,z)][3],by=connector,orient=spin(UP,angle))
    for number,(x,z,angle) in enumerate(tiny_specs):
        scene.attach('33121',to=cells[(x,z)][3],by=('tube',0),yaw=angle,
                     color='dark orange' if number%3 else 'reddish brown')
    for x,z,height,var in tree_specs:
        tree,connector=palm(height,var)
        scene.attach(tree,to=cells[(x,z)][3],by=connector,orient=ID)
    for x,z in bush_cells:
        scene.attach('6064b',to=cells[(x,z)][3],by=('tube',0),color='dark green' if x%80 else 'green')

    # Low, layered vegetation at the foot of the palms. Individual terrain tiles
    # are replaced below with plant-bearing studs where necessary.
    # Plant-bearing pads were reserved during terrain construction.
    for idx,(x,z) in enumerate(plant_cells):
        pad=cells[(x,z)][2]
        for index,angle in ((0,270),(3,90)):
            foliage=scene.attach('32607',to=pad.stud[index],by=('tube',0),
                                 orient=spin(UP,angle),color='green' if idx%2 else 'dark green')
            if index==0:
                scene.attach('24866',to=foliage.open[0],by=('tube',0),
                             color='yellow' if idx%2 else 'dark pink')
        scene.attach('15279',to=pad.stud[1],by=('tube',0),color='bright green')

    # Froth: two curving white bands, with the offshore band breaking into curls.
    # These replace smooth water tiles and remain fully attached to the sea floor.
    for ix in range(24):
        x=-460+40*ix
        candidates=[(z,data) for (cx,z),data in cells.items() if cx==x and data[0]=='sea']
        if not candidates: continue
        edge=max(z for z,data in candidates)
        for offshore in (0,120):
            z=edge-offshore
            if (x,z) not in cells or cells[(x,z)][0]!='sea': continue
            if offshore and ix%7 in (3,4): continue
            region,conn,cap,mount=cells[(x,z)]
            if (x,z) not in foam_cells: continue
            water=cap
            # A two-stud strip, softened with rounded white end caps.
            for index in (() if ix%8==1 else ((0,) if ix%4==1 else (0,2))):
                scene.attach('98138',to=water.stud[index],by=('tube',0),color='white')
            for index in (1,3):
                scene.attach('98138',to=water.stud[index],by=('tube',0),color='trans light blue')
            cells[(x,z)]=(region,conn,water,water.stud[0])
            if ix%4==1:
                # Curl crests rise one plate above the thin foam trail.
                if ix%8==1:
                    lift=scene.attach('6141',to=water.stud[0],by=('tube',0),color='white')
                    scene.attach('6141',to=water.stud[2],by=('tube',0),color='white')
                    scene.attach('15068',to=lift.stud[0],by=('hole',2),color='white')
                else:
                    lift=scene.attach('6141',to=water.stud[2],by=('tube',0),color='white')
                    scene.attach('11477',to=lift.stud[0],by=('hole',1),color='white')
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=22,el=38,width=1800,height=1250)
    print('Exported model.mpd with',len(parts(model)),'pieces')
