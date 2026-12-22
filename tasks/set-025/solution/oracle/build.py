"""The Endless Island Express — a brick-built storybook display set."""
from brickagent import Assembly, ID, UP, at, move, spin, connectors, check, view, parts
import math
from pathlib import Path

class Builder:
    def __init__(self, title):
        self.m=Assembly(title)
        self.studs={}
        self.dy=0
    def register(self,p):
        for kind in ('stud','open'):
            for c in getattr(p,kind):
                if abs(c.axis[1]-1)<1e-8:
                    self.studs[tuple(round(v,6) for v in c.at)]=c
        return p
    def put(self,s,x,y,z,c,rot=ID):
        pose=move(x,y+self.dy,z) @ rot
        for kind in ('hole','tube'):
            for h in connectors(s,kind):
                point=pose(h.at)
                key=tuple(round(v,6) for v in point)
                if key in self.studs and abs(pose.dir(h.axis)[1]-1)<1e-8:
                    p=self.m.attach(s,to=self.studs[key],by=(kind,h.index),orient=rot,color=c)
                    return self.register(p)
        return self.register(self.m.add(s,pose=pose,color=c))
    def on(self,s,x,bottom,z,c,angle=0):
        hs=(*connectors(s,'hole'),*connectors(s,'tube'))
        h=max(hs,key=lambda h:h.at[1])
        return self.put(s,x,bottom-h.at[1],z,c,spin(UP,angle))
    def side(self,s,target,c,orient=None):
        kind='tube' if connectors(s,'tube') else 'hole'
        p=self.m.attach(s,to=target,by=(kind,0),color=c,**({'orient':orient} if orient else {}))
        return self.register(p)
    def unit(self,m,x,y,z,angle=0):
        return self.m.add(m,pose=move(x,y+self.dy,z) @ spin(UP,angle))


def ant(title='Crystal ant'):
    b=Builder(title)
    # Six angular legs, all joined by the thorax plate.
    for x in (-50,-10,30):
        for z in (-20,20):
            foot=b.on('3023',x,0,z,'trans light blue',90)
            b.on('3004',x,-8,z,'dark turquoise',90)
    b.on('3032',0,-32,0,'dark turquoise')
    # Segmented abdomen, waist, and large crystal head.
    b.on('3003',-40,-40,0,'trans light blue')
    b.on('4032a',0,-40,0,'trans light blue')
    head=b.on('3003',40,-40,0,'trans light blue')
    b.on('87580',-40,-64,0,'dark turquoise')
    b.on('30213',-40,-72,0,'trans light blue')
    b.on('87580',0,-48,0,'dark turquoise')
    b.on('11127',0,-56,0,'trans light blue')
    b.on('3020',40,-64,0,'dark turquoise',90)
    for z in (-10,10):
        holder=b.on('87087',50,-72,z,'dark turquoise',90)
        b.side('98138p07',holder.open[0],'white')
    # Tall paired crystal antennae.
    for z in (-10,10):
        p=b.on('85861',30,-72,z*3,'dark turquoise')
        b.m.attach('30385',to=p.open[0],by=('hole',0),color='trans light blue')
    return b.m


def boy():
    b=Builder('Boy with the white animal-eared hat')
    for x in (-30,30):
        b.on('3023',x,0,0,'black',90)
        b.on('3004',x,-8,0,'light nougat',90)
        b.on('3004',x,-32,0,'blue',90)
    b.on('3032',0,-56,0,'blue')
    for y in (-64,-88): b.on('3001',0,y,0,'medium azure')
    # Skin-coloured arms, the raised sword hand on the right.
    for x in (-50,50):
        b.on('3024',x,-64,-10,'light nougat')
        b.on('3005',x,-72,-10,'light nougat')
        b.on('3005',x,-96,-10,'medium azure')
    b.on('3020',0,-112,0,'white')
    for x in (-30,30): b.on('3004',x,-120,0,'white',90)
    # Face sits between the white cheek flaps.
    mouth=None
    for x in (-10,10):
        h=b.on('87087',x,-120,10,'light nougat',180)
        if x==-10: mouth=h
    b.side('3069b',mouth.open[0],'black',spin((1,0,0),-90))
    for x in (-10,10):
        h=b.on('87087',x,-144,10,'light nougat',180)
        b.side('98138p07',h.open[0],'white')
    b.on('3004',0,-120,-10,'white')
    for x in (-30,30): b.on('3004',x,-144,0,'white',90)
    b.on('3020',0,-168,0,'white')
    # The two round white ears make the hat's silhouette unmistakable.
    for x in (-30,30):
        b.on('3062b',x,-176,10,'white')
        b.on('98138',x,-200,10,'white')
    # A sword points outward toward the attacking ant.
    hand=b.on('4081b',50,-120,-10,'light nougat')
    sword=b.m.attach('43887',to=hand.clip[0],by=('bar',0),orient=spin((0,0,1),90),color='pearl gold')
    # Green backpack, visible from behind.
    back=b.on('87087',-10,-144,-10,'white')
    b.side('6141',back.open[0],'lime')
    return b.m


def dog():
    b=Builder('Yellow dog waiting at the exit')
    for x in (-30,30):
        for z in (-10,10): b.on('3005',x,0,z,'yellow')
    b.on('3032',0,-24,0,'yellow')
    b.on('3010',0,-32,10,'yellow')
    muzzle_holder=None
    for x in (-30,-10,10,30):
        h=b.on('87087',x,-32,-10,'yellow')
        if x==-10: muzzle_holder=h
    b.on('3020',0,-56,0,'yellow')
    for x in (-30,30):
        b.on('3005',x,-64,10,'yellow')
        b.on('54200',x,-88,10,'yellow')
    b.on('3004',0,-64,10,'yellow')
    for x in (-10,10):
        h=b.on('87087',x,-64,-10,'yellow')
        b.side('98138p07',h.open[0],'white')
    muzzle=b.side('3794b',muzzle_holder.open[0],'yellow')
    b.m.attach('98138',to=muzzle.open[0],by=('tube',0),color='black')
    b.on('3023',0,-88,-10,'yellow')
    # Raised tail behind the torso.
    b.on('3005',30,-32,30,'yellow')
    b.on('54200',30,-56,30,'yellow')
    return b.m


def monster():
    b=Builder('Shaggy weapons guardian')
    for x in (-20,20):
        b.on('3020',x,0,0,'dark brown',90)
        b.on('3003',x,-8,0,'reddish brown')
    b.on('3035',0,-32,0,'reddish brown')
    for y in (-40,-64,-88):
        b.on('3001',0,y,-20,'reddish brown')
        b.on('3010',0,y,10,'reddish brown')
        for x in (-30,-10,10,30):
            h=b.on('87087',x,y,30,'reddish brown',180)
            b.m.attach('54200',to=h.open[0],by=('hole',0),color='dark brown')
    for x in (-50,50):
        for y in (-40,-64,-88): b.on('3004',x,y,0,'dark brown',90)
    b.on('3035',0,-112,0,'reddish brown')
    b.on('3010',0,-120,-10,'dark brown')
    grin=None
    for x in (-30,-10,10,30):
        h=b.on('87087',x,-120,10,'dark brown',180)
        if x==-10: grin=h
    jaw=b.side('3023',grin.open[0],'black',spin((1,0,0),-90))
    for c in jaw.stud:
        b.m.attach('54200',to=c,by=('hole',0),color='white')
    for x in (-30,-10,10,30):
        h=b.on('87087',x,-144,10,'reddish brown',180)
        if abs(x)==10:
            b.side('98138p07',h.open[0],'white')
        else:
            b.m.attach('54200',to=h.open[0],by=('hole',0),color='dark brown')
    b.on('3020',0,-168,0,'reddish brown')
    for x in (-30,-10,10,30): b.on('54200',x,-176,10,'dark brown',180 if x<0 else 0)
    return b.m


def car(kind):
    b=Builder(kind+' open-sided carriage')
    b.on('3022',0,0,0,'black')
    b.on('3003',0,-8,0,'black')
    b.on('3022',0,-32,0,'black')
    for x in (-110,110):
        axle=b.put('2926',x,-40,0,'black',spin(UP,90))
        for i in range(2): b.m.attach('50254',to=axle.hinge[i],by=('hinge',0),color='black')
    b.dy=-16
    b.on('3022',0,-24,0,'black')
    b.on('3022',0,-32,0,'black')
    for x in (-110,110):
        b.on('3023',x,-24,0,'black',90)
        b.on('3023',x,-32,0,'black',90)
    floor=b.on('3027',0,-40,0,'dark purple')
    # Corner pillars leave both long sides open.
    for x in (-150,150):
        for z in (-50,50):
            b.on('3024',x,-48,z,'pearl gold')
            for y in range(-56,-201,-24): b.on('3005',x,y,z,'dark purple')
            b.on('3024',x,-224,z,'pearl gold')
    # Deliberately narrow roof: interiors stay visible from the viewing side.
    for z in (-40,40): b.on('4282',0,-232,z,'black')
    for x in (-120,-40,40,120):
        b.on('3032',x,-240,0,'dark purple',90)
        for xx in (x-20,x+20):
            for z in (-40,0,40): b.on('3068b',xx,-248,z,'dark purple' if z==0 else 'black')
    # Gold side sill and small red marker lamps.
    for z in (-50,50):
        for x in (-80,0,80): b.on('2431',x,-48,z,'pearl gold')
    for x in (-160,160):
        p=b.on('3023',x,-48,10,'black')
        b.on('6141',x+(-10 if x<0 else 10),-56,10,'trans red')
    # Interior deck tiles, retain sockets where the cargo stands.
    if kind=='Treasure':
        # A large stud-built hinged-looking chest, striped gold bands and latch.
        for z in (-20,20): b.on('3001',0,-48,z,'reddish brown')
        b.on('3010',0,-72,-10,'reddish brown')
        for x in (-30,-10,10,30):
            h=b.on('87087',x,-72,-30,'reddish brown')
            b.side('98138',h.open[0],'pearl gold' if abs(x)==30 else 'reddish brown')
        b.on('3001',0,-72,20,'reddish brown')
        b.on('3035',0,-96,0,'pearl gold')
        for x in (-50,-30,-10,10,30,50):
            for z in (-30,-10,10,30): b.on('6141',x,-104,z,'pearl gold')
        # A second real chest at one end and scattered mounted gemstones.
        chest=b.on('4738a',100,-48,0,'reddish brown',90)
        for x,z in [(-110,-10),(-90,10),(-110,30)]:
            p=b.on('85861',x,-48,z,'pearl gold')
            b.m.attach('30153',to=p.open[0],by=('post',0),color='trans green')
    elif kind=='Crystal ants':
        ants=ant('Giant crystal ant aboard the train')
        b.unit(ants,-80,-48,0)
        b.unit(ants,80,-48,0,180)
    else:
        b.unit(monster(),-60,-48,0,180)
        # Weapons lie at three levels, connected by clips in the heap.
        for x,z,stem,a,lift in [(70,-10,'3848',0,0),(90,30,'43887',30,40),(70,-30,'4497',0,48)]:
            for k in range(lift//8): b.on('3024',x,-48-k*8,z,'dark bluish gray')
            h=b.on('15712',x,-48-lift,z,'dark bluish gray',a+90)
            b.m.attach(stem,to=h.clip[0],by=('bar',0),orient=spin(UP,a) @ spin((0,0,1),-90 if stem=='43887' else 90),color='flat silver')
    return b.m


def locomotive():
    b=Builder('The strange little locomotive')
    b.on('3022',0,0,0,'black')
    b.on('3003',0,-8,0,'black')
    b.on('3022',0,-32,0,'black')
    for x in (-90,90):
        holder=b.put('2926',x,-40,0,'black',spin(UP,90))
        for i in (0,1): b.m.attach('50254',to=holder.hinge[i],by=('hinge',0),color='black')
    b.dy=-16
    b.on('3022',0,-24,0,'black')
    b.on('3022',0,-32,0,'black')
    for x in (-90,90):
        b.on('3023',x,-24,0,'black',90)
        b.on('3023',x,-32,0,'black',90)
    b.on('3456',0,-40,0,'black')
    for x in (-100,-60,-20,20):
        b.on('3003',x,-48,0,'dark purple')
        b.on('3941',x,-72,0,'black')
        b.on('3941',x,-96,0,'black')
    b.on('3941',-80,-120,0,'pearl gold')
    b.on('3942c',-80,-144,0,'black')
    b.on('4032a',-80,-192,0,'black')
    for x in (50,90):
        for z in (-50,50):
            for y in (-48,-72,-96,-120,-144,-168): b.on('3005',x,y,z,'dark purple')
    for z in (-20,20): b.on('3001',80,-48,z,'dark purple')
    b.on('3036',80,-192,0,'black')
    # A cyclopean lamp, gold teeth and a whimsical crown of crystals.
    front=b.on('87087',-130,-48,-10,'black',270)
    b.side('98138p07',front.open[0],'white')
    for z in (-50,50): b.on('11127',-110,-48,z,'trans orange')
    return b.m


def island():
    b=Builder('Rocky island and exit platform')
    for x in range(-280,281,80):
        for z in range(-280,281,80):
            if abs(x)==280 and abs(z)==280: continue
            b.put('3031',x,0,z,'dark azure')
    # Each cell is physically mounted to the sea plates. Irregular stepped slopes
    # soften the perimeter; the inner plateau remains playable.
    for x in range(-300,301,40):
        for z in range(-300,301,40):
            if abs(x)>240 and abs(z)>240: continue
            r=math.hypot(x,z)
            if r>295:
                b.on('3068b',x,0,z,'medium azure' if (x//40+z//40)%3 else 'dark azure')
                continue
            b.on('3003',x,0,z,'dark bluish gray')
            if r>250:
                angle=round(math.degrees(math.atan2(-x,-z))/90)*90
                # 3039's origin is shifted relative to its footprint.
                rot=spin(UP,angle); off=rot((0,0,10))
                b.put('3039',x+off[0],-48,z+off[2],'light bluish gray' if (x+z)%80 else 'dark bluish gray',rot)
            else:
                b.on('3003',x,-24,z,'light bluish gray' if (x//40+z//40)%4 else 'dark bluish gray')
                b.on('3022',x,-48,z,'dark tan' if abs(x)<140 and abs(z)<180 else 'sand green')
    # Rear rock spires, scattered moss and crystals.
    for x,z,h in [(-180,-140,3),(140,-180,4),(220,-100,2),(-220,20,2),(180,140,2)]:
        for k in range(h): b.on('3003',x,-56-k*24,z,'dark bluish gray' if k%2 else 'light bluish gray')
        rot=spin(UP,90 if x>0 else 270); off=rot((0,0,10))
        b.put('3039',x+off[0],-56-h*24-24,z+off[2],'light bluish gray',rot)
    for x,z in [(-180,100),(140,60),(140,-100),(-140,-180),(-100,220)]:
        b.on('11127',x+10,-56,z+10,'trans light blue')
    # Stone path and a timber portal: the yellow dog waits at this exit.
    for z in range(-140,181,40):
        for x in (-20,20): b.on('3068b',x,-56,z,'tan')
    for x in (-100,100):
        for y in (-56,-80,-104,-128,-152,-176): b.on('3003',x,y,-100,'reddish brown')
        b.on('3022',x,-200,-100,'pearl gold')
    b.on('4282',0,-208,-100,'reddish brown')
    for x in (-90,-70,-50,-30,-10,10,30,50,70,90):
        b.on('54200',x,-216,-110,'dark green')
    # Silver letter tiles mark the exit above the timber portal.
    for x,letter in zip((30,10,-10,-30),'exit'):
        p=b.on('87087',x,-216,-90,'dark green',180)
        b.side('3070bpt'+letter,p.open[0],'black')
    b.unit(dog(),80,-56,-20,180)
    b.unit(boy(),-100,-56,100,0)
    b.unit(ant('Ant challenging the boy'),80,-56,160,180)
    return b.m


def build():
    scene=Assembly('THE ENDLESS ISLAND EXPRESS')
    for i in range(8):
        scene.add('85976',pose=spin(UP,i*45) @ move(0,0,480),color='dark bluish gray')
    scene.add(island(),pose=spin(UP,180))
    # The middle tie of each curve has a regular stud grid, so these anchored
    # display bogies seat exactly on the track's four central studs.
    for kind,angle in [('Treasure',-45),('Crystal ants',0),('Guardian',45)]:
        scene.add(car(kind),pose=spin(UP,angle) @ move(0,0,480))
    scene.add(locomotive(),pose=spin(UP,90) @ move(0,0,480))
    return scene

if __name__=='__main__':
    model=build()
    print('Pieces:',len(parts(model)),flush=True)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    check(model)
    view(model,output / 'preview.png',az=20,el=30,width=1800,height=1200)
