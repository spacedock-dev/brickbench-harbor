"""Meadow Hollow — a turf-roofed hill home, built from connected LEGO parts."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, connectors, check, view


def build():
    m = Assembly('Meadow Hollow')
    studs = {}
    def register(p):
        for typ in ('stud','open'):
            for c in getattr(p,typ):
                if tuple(round(v,5) for v in c.axis)==(0.,1.,0.):
                    studs[tuple(round(v,5) for v in c.at)] = c
        return p
    def put(stem, x, y, z, col, rot=ID, ground=False):
        pose = move(x,y,z) @ rot
        if ground:
            return register(m.add(stem,pose=pose,color=col))
        for typ in ('hole','tube'):
            for c in connectors(stem,typ):
                v = pose(c.at)
                key = tuple(round(t,5) for t in v)
                axis = rot.dir(c.axis)
                if tuple(round(t,5) for t in axis)==(0.,1.,0.) and key in studs:
                    return register(m.attach(stem,to=studs[key],by=(typ,c.index),orient=rot,color=col))
        raise ValueError(f'No supporting stud for {stem} at {(x,y,z)}')
    # Six foundation panels, tied together by crosswise turf plates.
    for x in (-160,160):
        for z in (-160,0,160):
            put('92438',x,0,z,'dark brown',ground=True)
    for x in (-280,-200,-120,-40,40,120,200,280):
        for z in (-120,120):
            put('3029',x,-8,z,'dark green',spin(UP,90))
    # Main hill core. Large bricks keep the hidden structure economical.
    for level in range(1,7):
        y=-8-24*level
        for x in (-80,80):
            for z in (-20,20,60,100):
                put('3007',x,y,z,'dark green')
    # Green shoulders, with slopes stepping down to meadow level.
    for side in (-1,1):
        for band, height in ((180,5),(220,3),(260,1)):
            x=side*band
            for level in range(1,height-(1 if height>1 else 0)):
                for z in (-20,60):
                    put('3001',x,-8-24*level,z,'dark green',spin(UP,90))
            # High edge faces the home, low edge faces the meadow.
            for z in ((-40,0,40,80) if height>1 else (-20,60)):
                put('3678b' if height>1 else '3037',side*(band-10),-8-24*height,z,'green',spin(UP,90*side))
        # Low outer lip, four shallow slopes.
        for z in (-20,60):
            put('3037',side*290,-32,z,'dark green',spin(UP,90*side))
    # Rear terraces. Their slopes carry the turf down behind the roof.
    for z,height in ((140,5),(180,3),(220,1)):
        for level in range(1,height-(1 if height>1 else 0)):
            for x in (-80,80):
                put('3007',x,-8-24*level,z,'dark green')
        for x in ((-140,-100,-60,-20,20,60,100,140) if height>1 else (-120,-40,40,120)):
            put('3678b' if height>1 else '3037',x,-8-24*height,z-10,'green',spin(UP,180))
    # Sloped rear corners complete the rounded footprint of the hill.
    for side in (-1,1):
        for band_index in range(3):
            for depth_index in range(3):
                band=180+40*band_index
                depth=120+40*depth_index
                height=5-2*max(band_index,depth_index)
                for level in range(1,max(1,height-1)):
                    put('3003',side*band,-8-24*level,depth,'dark green')
                if band_index==depth_index:
                    stem='78886' if height>1 else '3045'
                    x,z=side*(band-10),depth-10
                    rotation=spin(UP,90 if side>0 else 180)
                elif band_index>depth_index:
                    stem='3678b' if height>1 else '3039'
                    x,z=side*(band-10),depth
                    rotation=spin(UP,90*side)
                else:
                    stem='3678b' if height>1 else '3039'
                    x,z=side*band,depth-10
                    rotation=spin(UP,180)
                put(stem,x,-8-24*height,z,'green',rotation)
    # Warm masonry facade, six courses, with a SNOT window mounting brick.
    window_holders=[]
    for level in range(1,7):
        y=-8-24*level
        for side in (-1,1):
            for xc in (100,140):
                if level==3 and xc==100:
                    for xx in (90,110):
                        p=put('87087' if xx==110 else '3005',side*xx,y,-50,'tan')
                        if xx==110: window_holders.append(p)
                else:
                    put('98283',side*xc,y,-50,'tan' if (level+xc//20)%3 else 'dark tan')
    put('30528',0,-152,-50,'reddish brown')
    # Hidden central support, stepped threshold, and the round front door.
    put('3024',-10,-24,-50,'dark green')
    put('3005',-10,-48,-50,'dark green')
    put('3024',-10,-56,-50,'dark green')
    holder=put('87087',-10,-80,-50,'dark green')
    front=spin((1,0,0),90)
    adapter=m.attach('3022',to=holder.open[0],by=('hole',0),orient=front,color='dark green')
    door=m.attach('44375b',to=adapter.stud[0],by=('hole',0),orient=front,color='green')
    boss=m.attach('18674',to=door.stud[0],by=('hole',0),orient=front,color='green')
    knob=m.attach('98138',to=boss.open[0],by=('tube',0),orient=front,color='pearl gold')
    for holder in window_holders:
        # The right support uses the opposite underside corner to center the window.
        idx=2 if holder.open[0].at[0]<0 else 0
        a=m.attach('18674',to=holder.open[0],by=('hole',idx),orient=front,color='reddish brown')
        frame=m.attach('7610',to=a.open[0],by=('hole',0),orient=front,color='reddish brown')
        spacer=m.attach('6141',to=frame.open[0],by=('tube',0),orient=front,color='trans light blue')
        m.attach('14769ps6',to=spacer.stud[0],by=('tube',0),orient=front,color='tan')
    # A plate roof ties the facade and core together.
    for x in (-120,-40,40,120):
        put('3035',x,-160,40,'green',spin(UP,90))
    for x in (-120,-40,40,120):
        put('3020',x,-160,-60,'green')
    # Turf rolls over the eaves, and a slightly raised meadow crowns the roof.
    for x in (-120,-40,40,120):
        put('3037',x,-184,-30,'green')
    for x in (-120,-40,40,120):
        put('3032',x,-168,60,'green',spin(UP,90))
    # Masonry chimney rising straight through the grass.
    for level in range(1,4):
        y=-168-24*level
        for z in (30,50):
            put('98283',80,y,z,'dark tan' if level%2 else 'medium nougat')
    put('3031',80,-248,40,'dark bluish gray')
    put('3068b',80,-256,40,'black')
    for x,z,rot in ((80,10,ID),(80,70,ID),(50,40,spin(UP,90)),(110,40,spin(UP,90))):
        put('2431' if rot==ID else '3069b',x,-256,z,'light bluish gray',rot)
    # Threshold and meandering pale stone path.
    put('3037',0,-32,-90,'dark tan')
    for x,z in ((0,-140),(20,-180),(40,-220)):
        put('3068b',x,-16,z,'tan')
    for x,z in ((-30,-130),(50,-150),(-10,-190),(70,-210)):
        put('98138',x,-16,z,'dark tan')
    # Flower beds border both sides of the path. Each bloom has a green stalk.
    for i,(x,z) in enumerate(((-70,-110),(-70,-150),(-50,-190),(-30,-230),(70,-110),(90,-150),(110,-190),(110,-230))):
        stem=put('4727',x,-32,z,'green')
        blossom=m.attach('98262',to=stem.open[0],by=('tube',0),orient=ID,color=('white','bright pink','yellow','lavender')[i%4])
        m.attach('98138',to=blossom.stud[0],by=('tube',0),orient=ID,color='yellow' if i%4!=2 else 'orange')
    for x,z in ((-130,-130),(150,-170),(-190,-90),(210,-90)):
        put('15279',x,-8,z,'green')
    # A few low flowers scattered on the roof.
    for x,z,col in ((-90,30,'white'),(-50,70,'yellow'),(10,90,'bright pink'),(130,90,'white')):
        f=put('24866',x,-176,z,col)
        # The uncovered hollow stud leaves these tiny wildflowers delicate.
    # Low foliage breaks up the turf and gives the meadow an organic edge.
    for x,z,rot in ((-130,90,ID),(-10,50,spin(UP,90)),(130,10,ID)):
        put('32607',x,-176,z,'olive green',rot)
    left_meadow=put('2417',-230,-16,-170,'green')
    right_meadow=put('2423',230,-16,-190,'green',spin(UP,180))
    for patch,idx,col in ((left_meadow,0,'white'),(left_meadow,4,'yellow'),(right_meadow,4,'lavender')):
        m.attach('24866',to=patch.open[idx],by=('tube',0),orient=ID,color=col)
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=30,el=28)
    view(model,output / 'back.png',az=210,el=28)
