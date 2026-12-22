from brickagent import *

def horse(body='reddish brown', mane='black',shirt='dark tan',torso_stem='973pw7',hat='dark brown',first=True,armangle=270,coinyaw=90,handyaw=0,coinflip=None):
 m=Assembly('brick built trail horse')
 # Four hooves and slender, separated legs.
 hoofs=[];tops=[]
 for x in [-.5,.5]:
  for z in [-2.5,2.5]:
   h=m.add('3024',pose=at(x=x,z=z)@move(y=-8),color='black');hoofs.append(h)
   for j in range(2):h=m.attach('3005',to=h.stud[0],by=('hole',0),orient=ID,color=body)
   tops.append(h)
 deck=m.attach('3795',to=tops[0].stud[0],by=('hole',1),orient=spin(UP,90),color=body)
 bodybrick=m.add('3003',pose=move(y=-88)@spin(UP,90),color=body)
 # Rounded rump and rear-facing tail mount.
 rump=m.add('3003',pose=move(0,-88,40),color=body)
 tailbase=m.add('87087',pose=move(-10,-112,50)@spin(UP,180),color=body)
 m.attach('50950',to=tailbase.open[0],by=('hole',1),orient=spin((1,0,0),-90),color=mane)
 # Rising neck, head, soft muzzle and two ears.
 neck=m.add('3039',pose=move(0,-88,-30),color=body)
 upper=m.add('3003',pose=move(0,-112,-40),color=body)
 headdeck=m.add('3020',pose=move(0,-120,-60)@spin(UP,90),color=body)
 for x,angle in [(-10,-90),(10,90)]:
  eye=m.add('87087',pose=move(x,-144,-50)@spin(UP,angle),color=body)
  m.attach('98138',to=eye.open[0],by=('tube',0),color='black')
 m.add('3004',pose=move(0,-144,-30),color=body)
 m.add('3039',pose=move(0,-144,-70),color=body)
 crown=m.add('3022',pose=move(0,-152,-40),color=mane)
 for x in [-10,10]:m.add('54200',pose=move(x,-152,-30),color=body)
 m.add('3069b',pose=move(0,-160,-50),color=mane)
 # A real seated minifigure on a contrasting saddle blanket.
 saddle=m.add('3022',pose=move(0,-96,20),color='dark red')
 hip=m.attach('73200b-f2',to=saddle.stud[0],by=('hole',4),orient=ID,color='dark blue')
 torso=m.attach(torso_stem,to=hip.fixed[1],by=('fixed',0),color=shirt)
 for arm,i,a in [('3818',0,190),('3819',1,360-armangle if first else 170)]:
  ar=m.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=a,color=shirt)
  hand=m.attach('3820',to=ar.hinge[1],by=('hinge',0),yaw=handyaw if i==1 else 0,color='yellow')
  if i==1 and first:
   coin=m.attach('25893a',to=hand.clip[0],by=('bar',0),yaw=coinyaw,flip=coinflip,color='pearl gold')
   m.attach('98138p05',to=coin.open[0],by=('tube',0),color='pearl gold')
 head=m.attach('3626bpa3',to=torso.pin[0],by=('socket',0),color='yellow')
 m.attach('3629',to=head.open[0],by=('tube',0),color=hat)
 return m

def booth(clerkangle=90):
    m=Assembly('tiny timber toll office')
    m.add('3036',pose=move(y=-8),color='reddish brown')
    # Six-stud log cabin, with an open service window on the desert side.
    for level in range(7):
        y=-32-24*level
        tint='reddish brown' if level%3 else 'dark brown'
        for z in [2.5,-2.5]:
            if z<0 and level in [3,4,5]:
                for x in [-2.5,2.5]:m.add('3005',pose=at(x=x,z=z)@move(y=y),color=tint)
            elif z<0 and level==6:
                for x in [-2.5,2.5]:m.add('3005',pose=at(x=x,z=z)@move(y=y),color=tint)
                for x in [-1.5,-.5,.5,1.5]:
                    sign=m.add('87087',pose=at(x=x,z=z)@move(y=y),color='dark brown')
                    letter=['3070bptt','3070bpto','3070bptl','3070bptl'][int(x+1.5)]
                    m.attach(letter,to=sign.open[0],by=('hole',0),color='black')
            else:
                m.add('30137',pose=at(x=-1,z=z)@move(y=y),color=tint)
                m.add('30136',pose=at(x=2,z=z)@move(y=y),color=tint)
        for x in [-2.5,2.5]:
            m.add('30137',pose=at(x=x,z=0)@move(y=y)@spin(UP,90),color=tint)
    # Smooth timber service counter.
    m.add('2431p03',pose=at(z=-2.5)@move(y=-88),color='tan')
    # Timber roof with projecting eaves, two pitches, and a capped ridge.
    m.add('41539',pose=move(y=-184),color='dark brown')
    for x in [-3,-1,1,3]:
        m.add('3001',pose=at(x=x)@move(y=-208)@spin(UP,90),color='dark brown')
        for z in [-2.5,2.5]:
            m.add('3039',pose=at(x=x,z=z)@move(y=-208)@spin(UP,0 if z<0 else 180),color='dark brown')
        for z in [-.5,.5]:
            m.add('3039',pose=at(x=x,z=z)@move(y=-232)@spin(UP,0 if z<0 else 180),color='dark brown')
    for z in [-2.5,2.5]:m.add('4162',pose=at(z=z)@move(y=-216),color='reddish brown')
    m.add('3034',pose=move(y=-240),color='dark brown')
    for z in [-.5,.5]:m.add('4162',pose=at(z=z)@move(y=-248),color='reddish brown')
    # Clerk visible behind the little service window.
    legs=m.add('73200b-f1',pose=move(0,-48,-8.75),color='black')
    torso=m.attach('973pwa',to=legs.fixed[1],by=('fixed',0),color='white')
    for arm,i,a in [('3818',0,200),('3819',1,clerkangle)]:
        ar=m.attach(arm,to=torso.hinge[i],by=('hinge',0),yaw=a,color='white')
        m.attach('3820',to=ar.hinge[1],by=('hinge',0),color='yellow')
    head=m.attach('3626bpa5',to=torso.pin[0],by=('socket',0),color='yellow')
    m.attach('3878',to=head.open[0],by=('tube',0),color='black')
    return m


def barrier():
    m=Assembly('red and white toll barrier')
    post=None
    for level in range(4):
        post=m.add('3004',pose=at(x=-.5,z=0)@move(y=-24*(level+1)),color='dark brown')
    hinge=m.attach('3937',to=post.stud[0],by=('hole',0),orient=ID,color='black')
    upper=m.attach('3938',to=hinge.hinge[0],by=('hinge',0),orient=ID,color='black')
    beam=m.attach('60479',to=upper.open[1],by=('hole',11),orient=spin(UP,90),color='white')
    for i in range(6):
        z=-.5-2*i
        stripe=m.add('3004',pose=at(z=z)@move(y=-152)@spin(UP,90),color='red' if i%2==0 else 'white')
        m.attach('3069b',to=stripe.stud[0],by=('hole',0),orient=spin(UP,90),color='red' if i%2==0 else 'white')
    latch=m.attach('3005',to=beam.hole[0],by=('stud',0),orient=ID,color='dark brown')
    for level in range(4):
        latch=m.attach('3005',to=latch.hole[0],by=('stud',0),orient=ID,color='dark brown')
    return m


def cactus():
    m=Assembly('lonely saguaro')
    for level in range(4):m.add('92947',pose=move(y=-24*(level+1)),color='green')
    bridge=m.add('3009',pose=at(z=-.5)@move(y=-120),color='green')
    m.add('3004',pose=at(z=.5)@move(y=-120),color='green')
    for level in [6,7]:m.add('92947',pose=move(y=-24*level),color='green')
    m.add('30602',pose=move(y=-168),color='green')
    for x,n in [(-2.5,2),(2.5,1)]:
        for j in range(n):m.add('3062b',pose=at(x=x,z=-.5)@move(y=-144-24*j),color='green')
        m.add('4589',pose=at(x=x,z=-.5)@move(y=-144-24*(n-1)-24),color='green')
    return m


def skull():
    m=Assembly('sun bleached longhorn skull')
    m.add('3020',pose=move(y=-8)@spin(UP,90),color='white')
    m.add('3004',pose=move(0,-32,-10),color='white')
    for x,i,a in [(-10,1,90),(10,4,-90)]:
        base=m.add('87087',pose=move(x,-32,10)@spin(UP,-a),color='white')
        m.attach('53451',to=base.open[0],by=('post',0),orient=spin(UP,a),color='white')
    m.add('3039',pose=move(0,-32,-30),color='white')
    for x in [-10,10]:m.add('98138',pose=move(x,-40,-10),color='black')
    m.add('3069b',pose=move(0,-40,10),color='white')
    m.add('3069b',pose=move(0,-40,-30),color='white')
    return m


def build():
    import math
    scene=Assembly('The Desert Toll — a line in the middle of nowhere')
    # Low, wide landscape. Two plate layers and the sand mosaic make a sturdy display.
    for x in range(-32,33,8):
        for z in range(-16,17,8):
            scene.add('41539',pose=at(x=x,z=z)@move(y=16),color='dark tan')
            scene.add('41539',pose=at(x=x,z=z)@move(y=8),color='tan')
    # Patches of exposed studs beneath the cabin, horses, and desert details.
    pads=set()
    def pad_at(x,z):
        pads.add((2*math.floor(x/2)+1,2*math.floor(z/2)+1))
    for x in [-8,4,16,28]:
        for dx in [-2.5,2.5]:
            for dz in [-.5,.5]:pad_at(x+dx,-7+dz)
    for x in range(-22,-13):
        for z in range(-4,4):pad_at(x+.5,z+.5)
    for x,z in [(-14.5,-3.5),(-15.5,-3.5),(-14.5,-14.5)]:pad_at(x,z)
    for x in [21.5,22.5]:
        for z in [11.5,12.5]:pad_at(x,z)
    for x in [27.5,28.5]:
        for z in [14.5,15.5,16.5,17.5]:pad_at(x,z)
    # Long tiles bridge every underlying panel seam, making the landscape one rigid body.
    covered=set()
    spans=[]
    for seam in range(-28,29,8):
        for row in range(-16,17,8):
            for dz in [1,-1,3,-3]:
                z=row+dz
                pair={(seam-1,z),(seam+1,z)}
                if not pair & (pads|covered):
                    spans.append((seam,z,False))
                    covered |= pair
                    break
    for seam in [-12,-4,4,12]:
        for column in range(-32,33,8):
            for dx in [1,-1,3,-3]:
                x=column+dx
                pair={(x,seam-1),(x,seam+1)}
                if not pair & (pads|covered):
                    spans.append((x,seam,True))
                    covered |= pair
                    break
    for x,z,vertical in spans:
        scene.add('87079',pose=at(x=x,z=z)@spin(UP,90 if vertical else 0),color='tan')
    # Quiet wind marks in the sand leave the wide flat emptiness readable.
    wind={( -31,-11),(-29,-13),(-27,-13),(-25,-15),
          (-9,13),(-7,15),(-5,15),(-3,17),
          (7,-15),(9,-17),(11,-17),
          (15,7),(17,7),(19,9),(21,9),
          (29,15),(31,15),(33,17)}
    for x in range(-35,36,2):
        for z in range(-19,20,2):
            if (x,z) in covered:continue
            if (x,z) in wind and (x,z) not in pads:
                for dz,c in [(-.5,'tan'),(.5,'dark tan')]:
                    scene.add('3069b',pose=at(x=x,z=z+dz),color=c)
            else:
                scene.add('3022' if (x,z) in pads else '3068b',pose=at(x=x,z=z),color='tan')
    scene.add(booth(),pose=at(x=-18,z=0))
    scene.add(barrier(),pose=at(x=-14.5,z=-3.5))
    variants=[('reddish brown','black','dark tan','973pw7','dark brown'),
              ('tan','dark brown','dark red','973pw8','black'),
              ('dark brown','black','sand blue','973pa7','tan'),
              ('light bluish gray','dark bluish gray','dark green','973pwa','reddish brown')]
    for i,(body,mane,shirt,torso,hat) in enumerate(variants):
        scene.add(horse(body,mane,shirt,torso,hat,first=i==0),pose=at(x=-8+12*i,z=-7)@spin(UP,-90))
    scene.add(cactus(),pose=at(x=22,z=12))
    scene.add(skull(),pose=at(x=28,z=16))
    return scene


if __name__ == '__main__':
    from pathlib import Path
    destination=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(destination/'model.mpd')
    view(model,destination/'preview.png',az=-25,el=35,width=1800,height=1000)
    view(model,destination/'back.png',az=155,el=35,width=1800,height=1000)
