"""Beaver's bend: a stud-connected woodland stream vignette."""
from pathlib import Path

from brickagent import Assembly, ID, UP, spin, connectors, check, view


def put(model, stem, color, support, x, z, turn=0, by=('hole', 0)):
    """Seat an upright piece at an exact X/Z origin, using a support's stud."""
    orient = spin(UP, turn)
    source = connectors(stem, by[0])[by[1]]
    offset = orient(source.at)
    aim = (x + offset[0], 0, z + offset[2])
    target = min(support.stud, key=lambda c: (c.at[0]-aim[0])**2 + (c.at[2]-aim[2])**2)
    assert abs(target.at[0]-aim[0]) < 1e-7 and abs(target.at[2]-aim[2]) < 1e-7, (stem, aim, target.at)
    return model.attach(stem, color=color, to=target, by=by, orient=orient)


def beaver():
    b = Assembly('Bramble the beaver')
    body = b.add('3002', color='reddish brown')
    # Broad muzzle and forehead, with the four side studs facing downstream.
    lower = put(b, '30414', 'tan', body, 10, 10, 180, by=('hole',1))
    upper = put(b, '30414', 'tan', lower, 10, 10, 180)
    back = put(b, '3010', 'reddish brown', body, 10, -10)
    back2 = put(b, '3010', 'reddish brown', back, 10, -10)
    cap = put(b, '3010', 'reddish brown', upper, 10, 10)
    for x in (-20, 40):
        put(b, '3040b', 'reddish brown', back2, x, -10, by=('hole',1))
        put(b, '6141', 'reddish brown', cap, x, 10, by=('tube',0))
    put(b, '3004', 'medium nougat', back2, 10, -10)
    front = spin((1,0,0), -90)
    # Eye print, muzzle, a gently sloped black nose and broad white incisors.
    for i in (0,3):
        b.attach('98138p07', color='white', to=upper.open[i], by=('tube',0), orient=front)
    muzzle = b.attach('3023b', color='tan', to=upper.open[1], by=('hole',1), orient=front)
    b.attach('85984', color='black', to=muzzle.stud[0], by=('hole',0), orient=front)
    b.attach('3069b', color='white', to=lower.open[1], by=('hole',2), orient=front)
    for i in (0,3):
        b.attach('3062b', color='reddish brown', to=lower.open[i], by=('tube',0), orient=front)
    return b, body.hole[0]


def stump():
    s = Assembly('Gnawed stump')
    trunk = s.add('3003', color='medium nougat')
    trunk2 = put(s, '3003', 'medium nougat', trunk, 0, 0)
    for x in (-10,10):
        holder = put(s, '47905', 'black', trunk2, x, 10)
        # Vertical wedges expose a pale, sharp gnawed top.
        s.attach('3040b', color='tan', to=holder.open[1], by=('hole',1 if x<0 else 0), orient=spin((1,0,0),-90))
    holders = [c for c in s.children if c.what=='47905']
    put(s,'3023b','tan',holders[0],0,10)
    s.attach('3004',color='medium nougat',to=holders[0].open[0],by=('hole',0),orient=spin((1,0,0),90))
    return s, trunk.hole[0]


def build():
    m = Assembly('Beaver\'s bend')
    base = m.add('91405', color='bright green')
    # Pond: eight studs wide upstream; a two-stud channel below the dam.
    water = []
    for x,z in [(-40,-120),(40,-120),(-40,-40)]:
        water.append(put(m, '3031', 'blue', base, x,z))
    water.append(put(m,'3020','medium azure',base,40,-60))
    water.append(put(m,'3020','medium azure',base,40,-20))
    put(m,'3020','medium azure',base,0,80,90)
    for z in (130,150):
        put(m,'3023b','dark azure',base,0,z)
    # Raised grassy banks, with deliberately low, stepped shores downstream.
    banks=[]
    for x in (-120,120):
        for z in (-140,-100,-60,-20):
            banks.append(put(m,'3001', 'dark green' if z in (-140,-60) else 'green',base,x,z))
    right=put(m,'2456','bright green',base,100,60,90)
    put(m,'2456','bright green',base,140,60,90)
    for z in (20,60):
        put(m,'3001','dark tan',base,-120,z)
    left=put(m,'3021','green',base,-110,100)
    put(m,'3004','dark green',base,-150,100,90)
    put(m,'3001','dark tan',base,120,140)
    put(m,'3001','dark tan',base,-120,140)
    # Inner shores make the narrow outflow's shape clear.
    for x in (-50,50):
        for z in (60,100,140):
            put(m,'3004','dark green',base,x,z,90)
    for x in (-50,50):
        shore=next(c for c in m.children if c.what=='3004' and c.pose.t[0]==x and c.pose.t[2]==60)
        put(m,'3040b','green',shore,x,70,by=('hole',1))
    # Staggered logs span the pond's whole width.
    footing=put(m,'3795','reddish brown',base,-20,20)
    footing_end=put(m,'3022','tan',base,60,20)
    left_bank=next(c for c in m.children if c.what=='3001' and c.pose.t[0]==-120 and c.pose.t[2]==20)
    mount_pad=put(m,'3023b','tan',left_bank,-100,10)
    mount=put(m,'47905','black',mount_pad,-90,10,90)
    log=m.attach('30136',color='dark orange',to=mount.open[0],by=('hole',0),orient=spin((0,0,1),90))
    for i in range(5):
        log=m.attach('30136',color='dark orange',to=log.stud[0],by=('hole',0),orient=spin((0,0,1),90))
    log=m.attach('30136',color='dark orange',to=log.stud[0],by=('hole',1),orient=spin((0,0,1),90))
    beam=put(m,'3009','dark orange',footing,0,30)
    put(m,'30136','dark orange',beam,20,30)
    put(m,'3010','reddish brown',beam,-40,30,by=('hole',1))
    # Flat paddle tail, connected to the bank behind the seated animal.
    for z in (20,60):
        put(m,'92582','black',right,120,z)
    animal, foot = beaver()
    seat=put(m,'3022','tan',right,100,100)
    m.attach(animal,to=seat.stud.near((90,-32,90)),by=foot,orient=ID)
    for x in (90,130):
        front_bank = next(c for c in m.children if c.what=='3001' and c.pose.t[0]==120 and c.pose.t[2]==140)
        put(m,'6091','tan',front_bank,x,130,180,by=('hole',1))
    for x,z in [(90,-90),(150,-90)]:
        bark=put(m,'3062b','dark orange',banks[5],x,z,by=('tube',0))
        bark=m.attach('3062b',color='dark orange',to=bark.open[0],by=('tube',0),orient=ID)
        m.attach('3005',color='medium nougat',to=bark.open[0],by=('hole',0),orient=ID)
    tree, root = stump()
    m.attach(tree,to=banks[5].stud.near((110,-24,-110)),by=root,orient=ID)
    for support,x,z in [(banks[0],-120,-130),(banks[4],120,-150)]:
        put(m,'85984','green',support,x,z)
    # A low scatter of foliage, rocks and flowers frames the water.
    for support,x,z in [(banks[0],-130,-150),(banks[3],-150,-30),(left,-110,110)]:
        if support is left:
            support=put(m,'3005','lime',left,x,z)
        leaf=put(m,'4727','bright green',support,x,z,by=('tube',0))
        if z!=-30:
            m.attach('33291',color='bright light orange',to=leaf.open[0],by=('tube',0),orient=ID)
    for support,x,z in [(next(c for c in m.children if c.what=='3001' and c.pose.t[0]==-120 and c.pose.t[2]==60),-120,60),(banks[7],120,-20)]:
        rock=put(m,'3003','dark tan',support,x,z)
        put(m,'3068b','dark tan',rock,x,z)
    for x,z in [(-60,-110),(40,-130)]:
        support=min(water,key=lambda w: (w.pose.t[0]-x)**2+(w.pose.t[2]-z)**2)
        # Short pale ripples break up the studded lake surface.
        put(m,'3069b','white',support,x,z)

    scene=Assembly('Beaver pond')
    scene.add(m,pose=spin(UP,180))
    return scene


if __name__ == '__main__':
    model = build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=35)
