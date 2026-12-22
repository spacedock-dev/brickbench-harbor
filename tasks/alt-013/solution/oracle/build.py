"""A compact quarry dump truck with a locked, raised bed and discharged rocks."""

from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, connectors, check, view, measure

YELLOW='yellow'
LIGHT='bright light yellow'
GRAY='light bluish gray'
DARK='dark bluish gray'
TURN=spin(UP,90)
FRONT=spin(UP,-90)


def seat(a, stem, color, base, x, z, orient=ID, hole=0):
    """Seat a part at a chosen horizontal origin on an existing stud layer."""
    c=connectors(stem,'hole')[hole]
    dx,dy,dz=orient(c.at)
    point=(x+dx, base.stud[0].at[1], z+dz)
    candidates=[c for b in a.children if isinstance(b.what,str) for kind in ('stud','open') for c in b.connectors(kind)]
    target=min(candidates,key=lambda c: sum((u-v)**2 for u,v in zip(c.at,point)))
    assert sum((u-v)**2 for u,v in zip(target.at,point))<1e-8, (stem,point,target.at)
    return a.attach(stem,to=target,by=('hole',hole),orient=orient,color=color)


def dump_bed():
    bed=Assembly('raised_dump_body')
    floor=bed.add('3032',color=YELLOW)
    hinges=[]
    for z in (-20,20):
        h=bed.attach('60471',to=floor.hole.near((50,8,z-10)),by=('stud',0),orient=TURN,color='black')
        hinges.append(h.hinge[0])
    # Low U-shaped walls expose the load; the discharge end stays open.
    seat(bed,'3010',LIGHT,floor,-50,0,TURN)
    for z in (-30,30):
        seat(bed,'3010',LIGHT,floor,0,z)
        seat(bed,'3005',YELLOW,floor,50,z)
    # Angular stone loads collect against the low, open end of the tipped bed.
    rock=seat(bed,'3003','dark tan',floor,40,0)
    seat(bed,'3040b','tan',rock,30,10)
    seat(bed,'3040b','tan',rock,50,-10,spin(UP,180))
    r=seat(bed,'3676',DARK,floor,-10,10)
    seat(bed,'3040b','black',r,-10,10,hole=1)
    seat(bed,'3040b','black',r,10,-10,spin(UP,180),hole=1)
    return bed, hinges


def build():
    """Return the complete model, using only the supplied stock."""
    truck=Assembly('Quarry_Tipper')
    chassis=truck.add('3029',color=DARK)
    # Four wheels, with the axle plates seated underneath the chassis.
    for x in (-80,80):
        mount=truck.attach('2926',to=chassis.hole.near((x,8,-30)),by=('open',0),orient=TURN,color='black')
        for i in range(2):
            rim=truck.attach('6014b',to=mount.hinge[i],by=('hinge',0),color=YELLOW)
            truck.attach('87697',to=rim.fixed[0],by=('fixed',0),color='black')
    # White headlamp blocks flank a textured front grille.
    for z in (-30,30):
        seat(truck,'3005','white',chassis,-110,z)
    seat(truck,'2877','white',chassis,-110,0,FRONT)
    bottom=seat(truck,'3001',YELLOW,chassis,-80,0,TURN)
    seat(truck,'3010',LIGHT,chassis,-50,0,TURN)
    nose=seat(truck,'3037',YELLOW,bottom,-90,0,FRONT)
    cab=seat(truck,'3001',YELLOW,bottom,-60,0,TURN)
    # Two transparent front slopes and clear side windows.
    winds=[]
    for z in (-20,20):
        winds.append(seat(truck,'3039','trans clear',nose,-90,z,FRONT,hole=1))
    windows=[seat(truck,'3065','trans clear',cab,-60,z) for z in (-30,30)]
    seat(truck,'3004',LIGHT,cab,-50,0,TURN)
    roof_front=seat(truck,'3037',YELLOW,winds[0],-90,0,FRONT,hole=1)
    roof_rear=seat(truck,'3001',YELLOW,windows[0],-60,0,TURN)
    seat(truck,'87079',GRAY,roof_rear,-60,0,TURN)
    truck.attach('59900',to=roof_front.stud[1],by=('tube',0),color='trans orange')
    # Locking rear hinges hold the bed at 45 degrees.
    pivots=[seat(truck,'92582','black',chassis,80,z) for z in (-20,20)]
    bed, joints=dump_bed()
    truck.attach(bed,to=pivots[0].hinge[0],by=joints[0],orient=spin((0,0,1),45))
    # A smooth engine and lift housing visible below the tipped body.
    housing=seat(truck,'3001',DARK,chassis,20,0)
    for z in (-10,10):
        seat(truck,'2431',GRAY,housing,20,z)
    # Rear lights on the chassis, under the open bed.
    for z in (-30,30):
        b=seat(truck,'47905','black',chassis,110,z,TURN)
        truck.attach('6141',to=b.open[0],by=('tube',0),color='red')
    # A textured, stud-connected rock mound and scattered stones behind the truck.
    ground=measure(truck)[1][1]
    pile=Assembly('unloaded_rock_pile')
    base=pile.add('3020',color='tan')
    seat(pile,'50950','tan',base,-30,-10,TURN,hole=1)
    seat(pile,'50950','tan',base,-30,10,TURN,hole=1)
    r2=seat(pile,'3676',DARK,base,10,10)
    seat(pile,'3040b','black',r2,10,10,hole=1)
    seat(pile,'3040b','black',r2,30,-10,spin(UP,180),hole=1)
    truck.add(pile,pose=move(195,ground-measure(pile)[1][1],5) @ spin(UP,-12))
    for x,z,rot in [(155,-53,25),(253,46,-30)]:
        stone=Assembly('angular_boulder_%s'%x)
        b=stone.add('3676',color=DARK)
        if x==155:
            seat(stone,'3040b','tan',b,0,0,hole=1)
            seat(stone,'3040b','tan',b,20,-20,spin(UP,180),hole=1)
        else:
            stone.attach('3068b',to=b.stud[0],by=('hole',1),orient=ID,color='dark tan')
        turned=Assembly('stone_ground_frame_%s'%x)
        turned.add(stone,pose=spin(UP,rot) @ (ID if x==155 else spin((1,0,0),180)))
        truck.add(turned,pose=move(x,ground-measure(turned)[1][1],z))
    return truck


if __name__=='__main__':
    model=build()
    check(model)
    destination=Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model,destination / 'preview.png',az=35,el=25)
