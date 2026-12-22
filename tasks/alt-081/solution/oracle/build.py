"""Red Bandana Landing: a brick-built pirate, rowboat and tropical shore."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

class Builder:
    """Seat grid-aligned pieces with authored BrickNet stud connections."""
    def __init__(self, name):
        self.a = Assembly(name)
        self.studs = {}
    def put(self, stem, color, x=0, y=0, z=0, rot=ID):
        pose = move(x,y,z) @ rot
        trial = Assembly('trial').add(stem, color=color, pose=pose)
        placed = None
        for kind in ('hole','tube'):
            for i, h in enumerate(trial.connectors(kind)):
                key = tuple(round(v,6) for v in h.at)
                t = self.studs.get(key)
                if t is not None and all(abs(a-b)<1e-6 for a,b in zip(h.axis,t.axis)):
                    placed = self.a.attach(stem, color=color, to=t, by=(kind,i), orient=rot)
                    break
            if placed: break
        if placed is None:
            placed = self.a.add(stem, color=color, pose=pose)
        for kind in ('stud','open'):
            for c in placed.connectors(kind):
                if abs(c.axis[1]-1)<1e-6:
                    self.studs[tuple(round(v,6) for v in c.at)] = c
        return placed


def pirate():
    b=Builder('Captain Red Bandana - seated')
    # Forward-projecting boots and trousers make the sitting pose unmistakable.
    for x in (-10,10):
        b.put('3004','dark blue',x,-24,0,spin(UP,90))
        b.put('3004','black',x,-24,-40,spin(UP,90))
        b.put('3710','blue',x,-32,-20,spin(UP,90))
    b.put('3001','red',0,-56,0)
    for z in (-10,10): b.put('3004','white',0,-80,z)
    for x in (-30,30):
        b.put('3005','white',x,-80,10)
        if x<0: b.put('3005','yellow',x,-80,-10)
        else: b.put('61252','light bluish gray',x,-64,-10)
    # A warm tan face has one expressive eye and a dark round pirate patch.
    for x in (-20,20): b.put('3004','tan',x,-104,10)
    jaw=b.put('30414','tan',0,-104,-10)
    b.a.attach('60471',color='black',to=jaw.open[1],by=('hole',0),orient=spin((1,0,0),90))
    face=b.put('30414','tan',0,-128,-10)
    for x in (-20,20): b.put('3004','black',x,-128,10)
    b.a.attach('98138p07',color='white',to=face.open[1],by=('tube',0))
    b.a.attach('6141',color='dark bluish gray',to=face.open[2],by=('tube',0))
    # Curved cloth at the temples and a tied knot with two tails at the rear.
    for x in (-30,30): b.put('6091','red',x,-160,10)
    ties=[]
    for x in (-10,10): ties.append(b.put('47905','red',x,-152,10))
    b.a.attach('3004',color='red',to=ties[0].open[0],by=('hole',0),orient=spin((1,0,0),90))
    for tie in ties:
        b.a.attach('54200',color='red',to=tie.open[1],by=('hole',0),orient=spin((1,0,0),-90))
    # A low fold spans the two studs on the crown.
    b.put('85984','red',0,-152,10)
    return b.a


def build():
    b=Builder('Red Bandana Landing')
    b.put('91405','bright green')
    # The sea and the sand share a strong, connected sixteen-stud foundation.
    ocean=['blue']*6+['medium azure']*4+['dark azure']*4
    k=0
    for row in range(7):
        z=-140+40*row
        for x in (-120,-40):
            b.put('3001',ocean[k],x,-24,z); k+=1
        if row<4:
            b.put('3003','blue',20,-24,z)
        else:
            for dz in (-10,10): b.put('3004','dark azure',20,-24,z+dz)
    for z in (130,150):
        for x in (-140,-100,-60,-20,20): b.put('3004','dark blue',x,-24,z)
    # Warm sand with a stepped, light-tan surface along the water's edge.
    land=['dark tan']*2+['tan']*2+['yellow']*4
    for row in range(8):
        z=-140+40*row
        b.put('3001',land[row],120,-24,z)
    for x in (50,70):
        for z in (-120,-40,40,120):
            b.put('3010','bright light yellow',x,-24,z,spin(UP,90))
    b.put('3032','yellow',100,-32,-120)
    # Dunes and patches surround, rather than cover, the landing hull.
    for x,z in ((100,-120),(100,120)):
        b.put('3020','tan',x,-40 if z<0 else -32,z)
    for x,z in ((40,-70),(40,110)):
        b.put('3023b','tan',x,-32,z)
    for x,z in ((120,-60),(120,60)):
        b.put('3068b','dark tan',x,-32,z)
    for x,z in ((150,-50),(150,50)):
        b.put('3622','tan',150,-48,z,spin(UP,90))
    for yy,zz in ((-40,-90),(-32,70),(-32,90)):
        b.put('3069b','white',40,yy,zz)
    # Boat floor, outward-rising stem and stern, and eight textured timber rails.
    for z in (-20,20): b.put('3795','reddish brown',-20,-32,z)
    for z in (-20,20):
        b.put('3660b','reddish brown',50,-48,z,spin(UP,90))
        b.put('3660b','reddish brown',-90,-48,z,spin(UP,-90))
    for z in (-50,50):
        for x in (-80,-40,0,40): b.put('30136','dark orange',x,-48,z)
    # Thin curved transom/bow panels, with the bow visibly over the beach.
    b.put('15207','reddish brown',50,-72,0,spin(UP,90))
    for z in (-10,10): b.put('3040b','reddish brown',70,-72,z,spin(UP,90))
    b.put('15207','reddish brown',-110,-72,0,spin(UP,90))
    # Cross-bench beneath the seated captain.
    b.put('3010','reddish brown',-30,-56,0,spin(UP,90))
    # Two symmetrical wooden oars. Their broad blades project beyond the rails.
    for sign in (-1,1):
        r=spin(UP,90*sign)
        b.put('3710','tan',-30,-56,80*sign,r)
        b.put('3022','tan',-20,-64,120*sign)
        b.put('3068b','dark tan',-20,-72,120*sign)
    # Seat the figure on the bench, facing the bow.
    b.a.add(pirate(), pose=move(-40,-56,0) @ spin(UP,90))
    # A ringed trunk, coconuts and four broad pointed fronds beside the bow.
    x,z=110,110
    for i,c in enumerate(['dark orange']*4+['reddish brown']*2):
        b.put('3062b',c,x,-56-24*i,z)
    b.put('3005','medium nougat',x,-200,z)
    b.put('3003','green',x,-224,z)
    # Thin cantilevered leaves keep the crown airy; the wide leaves have tapered tips.
    for dx,dz in ((30,20),(-30,-20)):
        b.put('3021','green',x+dx,-232,z+dz)
    for dz in (10,30):
        b.put('85984','green',x+40,-232,z+dz)
        b.put('85984','green',x-40,-232,z-dz,spin(UP,180))
    b.put('2431','green',x-10,-232,z+40,spin(UP,90))
    b.put('2431','green',x+10,-232,z-40,spin(UP,90))
    for dx,dz in ((10,10),(10,30),(-10,-10)):
        coconut=b.put('6141','reddish brown',x+dx,-240,z+dz)
    # A new central leaf rises between the four spreading fronds.
    b.a.attach('4727',color='bright green',to=coconut.stud[0],by=('tube',0))
    # Low tropical plants soften the sand around the landing.
    for px,py,pz in ((70,-56,130),(150,-48,110)):
        plant=b.put('4727','bright green',px,py,pz)
        b.a.attach('33291',color='bright light orange',to=plant.open[0],by=('tube',0))
    return b.a

if __name__ == '__main__':
    output_dir=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output_dir / 'model.mpd')
    view(model,output_dir / 'preview.png',az=35,el=28,width=1400,height=1100)
