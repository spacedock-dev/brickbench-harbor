from pathlib import Path

from brickagent import Assembly, Pose, ID, UP, move, spin, check, view, connectors

X = (1, 0, 0)

def build():
    """Return the complete chest mimic and its separate, grounded sword."""
    model = Assembly('The Hungry Hoard')
    chest = Assembly('wooden chest')
    # A bonded, six-by-four floor.
    floor = []
    for z in (-20,20):
        floor.append(chest.add('3795', pose=move(0,0,z), color='reddish brown'))
    supports = list(floor)
    def seat(stem, x, y, z, color, rotation=ID):
        # Select the stud directly below one source underside connector.
        local = connectors(stem,'hole')[0].at
        origin = move(x,y,z) @ rotation
        target_point = origin(local)
        candidates = [(sum((a-b)**2 for a,b in zip(s.at,target_point)),s)
                      for p in supports for s in p.stud]
        d,target = min(candidates,key=lambda a:a[0])
        if d > 1e-8:
            raise ValueError((stem,target_point,d))
        p=chest.attach(stem,to=target,by=('hole',0),orient=rotation,color=color)
        supports.append(p)
        return p
    # Black skirting under a two-course wooden wall.
    for z in (-30,30):
        seat('3002',-30,-24,-20 if z<0 else 20,'black')
        seat('3002',30,-24,-20 if z<0 else 20,'black')
    # Above the lower course, the wall is hollow rather than a solid box.
    for z in (-30,30):
        for x in (-40,0,40):
            seat('30136',x,-48,z,'dark orange')
    for x in (-50,50):
        seat('3004',x,-48,0,'medium nougat',spin(UP,90))
    for z in (-30,30):
        seat('3010',-20,-72,z,'reddish brown')
        seat('3004',40,-72,z,'medium nougat')
    for x in (-50,50):
        seat('3004',x,-72,0,'medium nougat',spin(UP,90))
    # Hinges sit on the rear rail.
    hinges=[]
    for x in (-40,40):
        hinges.append(seat('60471',x,-80,-30,'black'))
    # An inward-facing lid with a four-fang rim.
    lid=Assembly('open fanged lid')
    fingers=[lid.add('92582',pose=move(x,0,0)@spin(UP,90),color='black') for x in (-40,40)]
    lid_support=list(fingers)
    def lid_seat(stem,x,y,z,color,rotation=ID,by=('hole',0)):
        local=connectors(stem,by[0])[by[1]].at
        point=(move(x,y,z)@rotation)(local)
        ds=[(sum((a-b)**2 for a,b in zip(c.at,point)),c) for p in lid_support for c in p.stud]
        d,target=min(ds,key=lambda a:a[0])
        if d>1e-8: raise ValueError((stem,point,d))
        p=lid.attach(stem,to=target,by=by,orient=rotation,color=color)
        lid_support.append(p)
        return p
    lid_seat('3020',-20,-8,-20,'tan',by=('hole',1))
    lid_seat('3022',40,-8,-20,'tan',by=('hole',1))
    lid_support.append(lid.add('3020',pose=move(-20,-8,-60),color='tan'))
    lid_support.append(lid.add('3022',pose=move(40,-8,-60),color='tan'))
    # Brown timbers on the outer face bond the plate seam.
    roof=[]
    for x in (-40,0,40):
        rot=spin(UP,90)
        point=(move(x,0,-50)@rot)(connectors('3002','stud')[0].at)
        target=min((c for p in lid_support for c in p.hole),key=lambda c:sum((a-b)**2 for a,b in zip(c.at,point)))
        roof.append(lid.attach('3002',to=target,by=('stud',0),orient=rot,color='reddish brown'))
    for timber in (roof[0],roof[2]):
        lid.attach('30136',to=timber.hole[0],by=('stud',0),orient=spin(UP,90),color='black')
    lid_seat('3009',0,-32,-70,'dark orange')
    lid_seat('3710',-20,-40,-70,'tan')
    lid_seat('3023b',40,-40,-70,'tan')
    for x in (-40,40):
        bracket=lid_seat('44728',x,-48,-70,'white',spin(UP,180),by=('hole',1))
        for i in (0,1):
            lid.attach('60481a',to=bracket.open[i],by=('hole',0),orient=spin(X,-90)@spin(UP,180),color='white')
    chest.attach(lid,to=hinges[0].hinge[0],by=fingers[0].hinge[0],orient=spin(X,-100))
    # Curved red pieces form a tongue that drapes below the front rail.
    holders=[seat('47905',x,-96,30,'red') for x in (-10,10)]
    lip=chest.attach('3004',to=holders[0].open[1],by=('hole',0),orient=spin(X,-90),color='red')
    for stud in lip.stud:
        tip=chest.attach('6091',to=stud,by=('hole',0),orient=spin(X,-90)@spin(UP,180),color='red')
        chest.attach('54200',to=tip.stud[0],by=('hole',0),orient=spin(X,-90)@spin(UP,180),color='red')
    chest.attach('30165',to=holders[1].stud[0],by=('hole',3),orient=ID,color='red')
    model.add(chest)
    sword=Assembly('fallen sword')
    grip=sword.add('3062b',color='reddish brown')
    guard=sword.attach('3622',to=grip.open[0],by=('hole',1),orient=ID,color='tan')
    carrier=sword.attach('47905',to=guard.stud[1],by=('hole',0),orient=ID,color='black')
    sword.attach('2431',to=carrier.open[1],by=('hole',0),orient=spin(X,-90)@spin(UP,90),color='light bluish gray')
    for i in (0,2):
        sword.attach('6141',to=guard.stud[i],by=('tube',0),orient=ID,color='dark bluish gray')
    sword.attach('6141',to=grip.tube[0],by=('stud',0),orient=ID,color='reddish brown')
    # A settled pose supports the sword along its guard and blade.
    resting = Pose(rot=(
        0.9064226818123596, -0.42039285750618666, -0.04083830620720276,
        -0.013571858481655805, 0.06764896785407822, -0.9976168712515002,
        0.4221536764656257, 0.9048168115735148, 0.055613046495358684,
    ), t=(114.31255427883781,-3.801879756191662,140.4472766674404))
    model.add(sword,pose=resting)
    return model

if __name__ == '__main__':
    model=build()
    check(model)
    model.write(Path(__file__).with_name('model.mpd'))
    view(model,Path(__file__).with_name('preview.png'),az=205,el=23)
