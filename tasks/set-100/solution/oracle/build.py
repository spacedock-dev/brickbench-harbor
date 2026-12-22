"""The Legend of Sleepy Hollow — a brick-built autumn chase diorama."""
from brickagent import Assembly, ID, UP, at, move, spin, check, view, parts
import random

# Dimensions are in studs horizontally and plates vertically. Forward is +X.
def box(a, stem, w, d, x, z, h, c, turn=0):
    return a.add(stem, color=c, pose=at(x=x+w/2, y=-h, z=z+d/2) @ spin(UP,turn))

def brick(a,w,d,x,z,h,c):
    ids={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
    return box(a,ids[w,d],w,d,x,z,h,c) if (w,d) in ids else box(a,ids[d,w],w,d,x,z,h,c,90)

def plate(a,w,d,x,z,h,c):
    ids={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(3,3):'11212',(4,4):'3031',(8,4):'3035',(6,6):'3958',(8,8):'41539'}
    return box(a,ids[w,d],w,d,x,z,h,c) if (w,d) in ids else box(a,ids[d,w],w,d,x,z,h,c,90)

def tile(a,w,d,x,z,h,c):
    ids={(1,1):'3070b',(2,1):'3069b',(4,1):'2431',(6,1):'6636',(8,1):'4162',(2,2):'3068b',(4,2):'87079'}
    return box(a,ids[w,d],w,d,x,z,h,c) if (w,d) in ids else box(a,ids[d,w],w,d,x,z,h,c,90)

def slope(a,x,z,h,c,direction=0,w=2):
    offsets={0:(0,.5),90:(-.5,0),180:(0,-.5),270:(.5,0)}
    ox,oz=offsets[direction]
    return a.add('3039' if w==2 else '3040b',color=c,pose=at(x=x+w/2+ox,y=-h,z=z+1+oz) @ spin(UP,direction))

def side(a,x,z,h,c,face=0):
    return box(a,'87087',1,1,x,z,h,c,face)

def horse(powerful=True):
    a=Assembly('The midnight charger' if powerful else 'Gunpowder the brown horse')
    c='black' if powerful else 'reddish brown'
    L=9 if powerful else 7; D=4 if powerful else 2
    legtop=15 if powerful else 12; bodytop=24 if powerful else 18
    # Hooves and slim cannon bones; broad thighs give the charger its mass.
    for x in (1,L-2):
      for z in (0,D-1):
        brick(a,1,1,x,z,3,'dark bluish gray' if powerful else 'dark brown')
        for h in range(6,legtop+1,3): brick(a,1,1,x,z,h,c)
    for h in range(legtop+3,bodytop,3):
      if h==bodytop-3:
        for xx in range(L):
          for dz in range(D):
            sculpt=(xx in ((1,L-3) if powerful else (L-3,))) and dz in (0,D-1)
            if sculpt:
              m=side(a,xx,dz,h,c,0 if dz==0 else 180)
              a.attach('15068',to=m.open[0],by=('hole',2),color=c,
                       orient=spin((1,0,0),90 if dz==0 else -90))
            else: brick(a,1,1,xx,dz,h,c)
      else:
        for xx in range(0,L-1,2): brick(a,2,D,xx,0,h,c)
        for dz in range(D): brick(a,1,1,L-1,dz,h,c)
    for dz in range(0,D,2):
      plate(a,L-1,2,0,dz,bodytop-2,c); plate(a,1,2,L-1,dz,bodytop-2,c)
      plate(a,L-3,2,0,dz,bodytop-1,c); plate(a,3,2,L-3,dz,bodytop-1,c)
      plate(a,L-1,2,1,dz,bodytop,c); plate(a,1,2,0,dz,bodytop,c)
    # A plated back and saddle; the flanks will carry rounded sculpting.

    # Neck steps forward toward the muzzle; black crest is a contrasting mane.
    nz=1 if powerful else 0
    necktop=bodytop+12
    for h in range(bodytop+3,necktop,3):
      brick(a,2,2,L-3,nz,h,c)
    brick(a,1,2,L-3,nz,necktop,c)
    for h in range(bodytop+3,necktop+1,3):
      brick(a,1,1,L-3,nz-1,h,'black')
    # Head block with two eye mounts, a broad nose and distinct ears.
    for z,face in ((nz,0),(nz+1,180)):
      mount=side(a,L-2,z,necktop,c,face)
      eye=a.attach('98138p07',to=mount.open[0],by=('tube',0),color='white')
      # Printed round eyes give the sculpted horses a clear expression.
    for z in range(nz,nz+2): brick(a,1,1,L-1,z,necktop,c)
    plate(a,4,2,L-2,nz,necktop+1,'dark brown' if powerful else 'black')
    plate(a,4,1,L-3,nz-1,necktop+1,'black')
    plate(a,1,3,L-2,nz-1,necktop+2,'black')
    for z in (nz,nz+1):
      ear=brick(a,1,1,L-1,z,necktop+4,c)
      a.attach('54200',to=ear.stud[0],by=('hole',0),color=c)
    # Muzzle extends ahead; bridle band crosses it.
    brick(a,1,2,L,nz,necktop,c)
    for dz in range(nz,nz+2):
      m=side(a,L+1,dz,necktop,c,90)
      a.attach('98138',to=m.open[0],by=('tube',0),color='black')
    tile(a,2,2,L,nz,necktop+2,c)
    # Tail cascades down behind the haunch, connected by its top shelf.
    plate(a,2,1,-1,nz,bodytop+1,'black')
    for h in range(bodytop,8,-3): brick(a,1,1,-1,nz,h,'black')
    # Saddle and rider seated above the back.
    saddle_x=3 if powerful else 2
    plate(a,2,2,saddle_x,nz,bodytop+1,'dark brown' if powerful else 'dark tan')
    plate(a,2,2,saddle_x,nz,bodytop+2,'black' if powerful else 'dark blue')
    return a, (saddle_x,nz,bodytop+2), (L,D,bodytop,necktop)

def rider(a,seat,powerful):
    x,z,h=seat
    c='black' if powerful else 'dark blue'
    # Riding breeches along both flanks, attached beneath the saddle edges.
    for zz in ((-1,4) if powerful else (-1,2)):
      plate(a,2,1,x,zz,h,c)
      for hh in (h-1,h-4): brick(a,1,1,x,zz,hh,c)
      plate(a,2,1,x,zz,h-7,'black')
    if powerful: plate(a,6,6,x-4,-1,h+1,c)
    else: plate(a,2,4,x,-1,h+1,c)
    h+=1
    # Hips and tunic. Schoolmaster is deliberately only one stud deep.
    depth=2 if powerful else 1
    zz=z if powerful else z+1
    for hh in range(h+3,h+13,3): brick(a,2,depth,x,zz,hh,c)
    top=h+12
    if powerful:
      # A hollow, contrasting collar frames the headless rider's empty neck.
      plate(a,2,2,x,z,top+1,'dark bluish gray')
      collar=box(a,'15535',2,2,x,z,top+2,'light bluish gray')
      # Long flowing black cloak: stepped and tapered, physically joined to the torso.
      for row,(hh,xx,length) in enumerate(((h+3,x-4,4),(h+6,x-3,3),(h+9,x-2,2),(h+12,x-1,1))):
        if row:
          for dz in (z-1,z+1): slope(a,xx-1,dz,hh,'black',270)
        for dz in (-1,0,1,2):
          for i in range(1 if row else 0,length): brick(a,1,1,xx+i,z+dz,hh,'black')
      # Shoulder pads and crooked arm wrapped over the lantern.
      brick(a,2,1,x,z+2,top,'black')
      plate(a,2,2,x,z+2,top-3,'black')
      tile(a,1,1,x+1,z+3,top-2,'light bluish gray')
      # Jack-o'-lantern built with luminous eye and tooth apertures.
      pumpkin(a,x,z+3,top-11)
    else:
      # Shirt collar and skinny long neck, with the schoolmaster's frightened face.
      plate(a,2,6,x,zz-3,top+1,'white')
      brick(a,1,1,x+1,zz,top+4,'light nougat')
      # Two by two head, long nose projecting in the direction of flight.
      brick(a,1,2,x,z,top+7,'light nougat')
      nose=side(a,x+1,z,top+7,'light nougat',90)
      brick(a,1,1,x+1,z+1,top+7,'light nougat')
      n=a.attach('3024',to=nose.open[0],by=('hole',0),color='light nougat')
      a.attach('3070b',to=n.stud[0],by=('hole',0),color='light nougat')
      brick(a,1,2,x,z,top+10,'light nougat')
      # Eyes on the front (+X), mounted with SNOT bricks.
      for dz in (0,1):
        m=side(a,x+1,z+dz,top+10,'light nougat',90)
        a.attach('98138p07',to=m.open[0],by=('tube',0),color='white')
      plate(a,2,2,x,z,top+11,'dark brown')
      tile(a,2,2,x,z,top+12,'dark brown')
      # Elbows forward and white cuffs: a panicked reach toward the bridge.
      for dz in (-3,1):
        plate(a,3,1,x,zz+dz,top+2,c)
        brick(a,1,1,x+2,zz+dz,top+1,c)
        plate(a,3,1,x+2,zz+dz,top-2,'white')
        tile(a,1,1,x+4,zz+dz,top-1,'light nougat')

def pumpkin(a,x,z,h):
    # 3x3 lantern. Trans-yellow openings are integral to its front wall.
    plate(a,3,3,x,z,h,'orange')
    for hh in (h+3,h+6):
      brick(a,3,1,x,z,hh,'orange')
      brick(a,1,1,x,z+1,hh,'orange')
      brick(a,1,1,x+2,z+1,hh,'orange')
    # Face on the near side: two shining eyes, one glowing mouth.
    for i in range(3):
      brick(a,1,1,x+i,z+2,h+3,'trans yellow' if i==1 else 'orange')
      brick(a,1,1,x+i,z+2,h+6,'trans yellow' if i!=1 else 'orange')
    plate(a,3,3,x,z,h+7,'orange')
    tile(a,1,1,x,z+2,h+8,'orange'); tile(a,1,1,x+2,z+2,h+8,'orange')
    stem=box(a,'3062b',1,1,x+1,z+1,h+10,'dark green')


def build():
    a=Assembly('SLEEPY HOLLOW — The chase at the covered bridge')
    rng=random.Random(1820)
    occupied.clear()
    # Display plinth, cross-bonded in two courses of plates.
    for x in range(-28,28,8):
      for z in range(-16,16,4): plate(a,8,4,x,z,0,'black')
    for x,w in [(-28,2)]+[(xx,4) for xx in range(-26,26,4)]+[(26,2)]:
      for z in range(-16,16,8): plate(a,w,8,x,z,1,'black')
    # Bonding plates beneath the plinth tie together every transverse seam.
    for x in range(-28,28,4):
      for z in (-10,-2,6): plate(a,4,4,x,z,-1,'black')
    # Earth banks. The stream channel is eight studs across.
    for x in range(-28,28,2):
      if 8<=x<16: continue
      for z in range(-16,16,2):
        for h in (4,7): brick(a,2,2,x,z,h,'dark tan' if h==4 else 'olive green')
        path=-4<=z<4
        plate(a,2,2,x,z,8,rng.choice(['dark tan','tan','dark tan']) if path else rng.choice(['olive green','dark green','olive green']))
    # Smooth flowing water and glints; stepped stone shoreline.
    for x in range(8,16,2):
      for z in range(-16,16,2):
        tile(a,2,2,x,z,2,rng.choice(['dark blue','dark azure','trans light blue','dark blue']))
    for bank in (6,16):
      for z in range(-16,16,2):
        if -6<=z<6: continue
        if bank==6 and z==-12: continue
        slope(a,bank,z,11,rng.choice(['dark bluish gray','light bluish gray']),90 if bank==6 else 270)
    # Leaf litter, grass and rocks on the clear margins of the path.
    for i in range(90):
      x=rng.randrange(-27,27); z=rng.choice(list(range(-15,-6))+list(range(7,15)))
      if 6<=x<=18: continue
      if (x,z) in occupied: continue
      if any(tx-2<=x<=tx+4 and tz-2<=z<=tz+3 for tx,tz in ((4,-12),(22,-11),(20,11))): continue
      occupied.add((x,z))
      tile(a,1,1,x,z,9,rng.choice(['dark orange','orange','yellow','reddish brown']))
    # Bridge spans the channel, with masonry abutments at each end.
    bridge(a)
    # Horses follow the road; charger is substantially bigger than Gunpowder.
    black,seat,_=horse(True); rider(black,seat,True)
    a.add(black,pose=at(x=-20,y=-8,z=-2))
    brown,seat,_=horse(False); rider(brown,seat,False)
    a.add(brown,pose=at(x=-4,y=-8,z=-1))
    # Leaning autumn trees flank the water without hiding the riders.
    tree(a,4,-12,8,1,False)
    tree(a,22,-11,8,-1,True)
    tree(a,20,11,8,-1,False)
    return a

occupied=set()

def bridge(a):
    # Road width ten studs, twelve-stud span.
    # Two long supporting girders bonded across the abutments.
    for z in (-5,4):
      plate(a,8,1,6,z,9,'dark brown'); plate(a,4,1,14,z,9,'dark brown')
    # Floorboards run across the span, supported by the girders.
    for x in range(6,18):
      box(a,'4477',1,10,x,-5,10,'reddish brown',90)
    # Posts and timber side walls with open upper windows.
    for x in (6,11,17):
      for z in (-5,4):
        for h in list(range(13,23,3))+list(range(26,60,3)):
          if h==35 and x in (6,17):
            m=side(a,x,z,h,'dark brown',0 if z==-5 else 180)
            pitch=-35 if x==6 else 35
            a.attach('6636',to=m.open[0],by=('hole',0 if x==6 else 5),color='dark tan',
                     orient=spin((1,0,0),90 if z==-5 else -90) @ spin((0,1,0),pitch if z==-5 else -pitch))
          else: brick(a,1,1,x,z,h,'dark brown')
    for z in (-5,4):
      for h in (13,16,19,22):
        for xx,ww in ((7,4),(12,4),(16,1)):
          for ox in range(0,ww,2):
            if ww==1: brick(a,1,1,xx,z,h,'reddish brown')
            else: box(a,'30136',2,1,xx+ox,z,h,'reddish brown' if h%2 else 'dark brown')
      # Horizontal rails over the open windows and the eaves.
      for h in (22,59):
        if h==22:
          r=plate(a,8,1,5,z,h+1,'dark brown')
          plate(a,4,1,13,z,h+1,'dark brown'); plate(a,1,1,17,z,h+1,'dark brown')
          lamp=a.attach('3062b',to=r.stud[0],by=('tube',0),color='trans yellow')
          cap=a.attach('6141',to=lamp.open[0],by=('tube',0),color='black')
          a.attach('98138',to=cap.stud[0],by=('tube',0),color='black')
        else:
          plate(a,8,1,6,z,h+1,'dark brown'); plate(a,4,1,14,z,h+1,'dark brown')
    # Roof underlay extends one stud beyond the structure on all sides.
    for x in range(5,19,2):
      box(a,'3832',2,10,x,-5,61,'dark brown',90)
    # Gabled roof, coursed dark shingles; each strip is physically supported.
    for x in range(5,19,2):
      for k in range(4):
        # Supports rise toward the ridge; flat back of each slope supports next row.
        for j in range(k):
          brick(a,2,1,x,-4+k,64+3*j,'dark bluish gray')
          brick(a,2,1,x,3-k,64+3*j,'dark bluish gray')
        slope(a,x,-5+k,64+3*k,'black' if (x+3*k)%8==3 else 'dark bluish gray')
        # Opposite roof pitch.
        a.add('3039',color='black' if (x+3*k)%8==3 else 'dark bluish gray',pose=at(x=x+1,y=-(64+3*k),z=3.5-k) @ spin(UP,180))
      tile(a,2,2,x,-1,74,'black')

def tree(a,x,z,h,lean,tall):
    top=h
    for rx,rz,angle in ((x-2,z,270),(x+2,z,90),(x,z-2,0),(x,z+2,180)):
      slope(a,rx,rz,h+3,'reddish brown',angle)
    # Twelve courses with bonded one-stud offsets: leaning rather than straight trees.
    for level in range(13 if tall else 12):
      dx=lean*(level//4)
      if level and level%4==0:
        plate(a,3,2,x+min(dx,dx-lean),z,top+1,'reddish brown'); top+=1
      brick(a,2,2,x+dx,z,top+3,'reddish brown'); top+=3
    dx=lean*(3 if tall else 2)
    beam=plate(a,8,2,x+dx-3,z,top+1,'reddish brown'); top+=1
    # Two outer crowns are separated in plan; the central crown is higher.
    for bx,angle,col in ((x+dx-3,0,'orange'),(x+dx+3,180,'orange')):
      twig=brick(a,1,1,bx,z,top+3,'reddish brown')
      leaf=a.attach('2417',to=twig.stud[0],by=('tube',3),color=col,orient=spin(UP,angle))
      small=a.attach('2423',to=leaf.open[2],by=('tube',1),color='yellow',orient=spin(UP,angle+90))
      shoot=a.attach('3062b',to=leaf.open[3],by=('tube',0),color='reddish brown')
      upper=a.attach('2417',to=shoot.open[0],by=('tube',3),color='orange',orient=spin(UP,angle+15))
      a.attach('2423',to=leaf.open[6],by=('tube',1),color='dark orange',orient=spin(UP,angle))
    for hh in (top+3,top+6,top+9):
      crown=brick(a,1,1,x+dx,z,hh,'reddish brown')
    leaf=a.attach('2417',to=crown.stud[0],by=('tube',3),color='orange',orient=spin(UP,90))
    a.attach('2423',to=leaf.open[0],by=('tube',1),color='dark orange',orient=spin(UP,0))
    a.attach('2423',to=leaf.open[11],by=('tube',1),color='yellow',orient=spin(UP,180))

if __name__=='__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=165,el=30)
