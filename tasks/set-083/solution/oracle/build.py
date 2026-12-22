"""The Drowned Emerald -- a ghost galleon on a sand and reef display.
All units for the grid helper are studs in X/Z and LDU in Y.
"""
from brickagent import Assembly, Pose, ID, UP, move, spin, connectors, compatible, check, view
import random
from pathlib import Path


class Grid:
    """Seat grid parts through a real underside connector, preserving authored joins."""
    def __init__(self, name):
        self.model = Assembly(name)
        self.studs = {}

    @staticmethod
    def key(p):
        return tuple(round(v, 6) for v in p)

    def remember(self, p):
        for typ in ('stud', 'open'):
            for c in p.connectors(typ):
                self.studs[self.key(c.at)] = c
        return p

    def put(self, stem, x, y, z, col, rot=ID, free=False):
        pose = move(20*x, y, 20*z) @ rot
        for typ in ('hole', 'tube'):
            for i, c in enumerate(connectors(stem, typ)):
                target = self.studs.get(self.key(pose(c.at)))
                if target is not None and compatible(target,c):
                    p = self.model.attach(stem, to=target, by=(typ,i), orient=rot, color=col)
                    if max(abs(a-b) for a,b in zip(p.pose.t,pose.t)) > 1e-5:
                        raise ValueError('Unexpected seating for '+stem)
                    return self.remember(p)
        if not free:
            raise ValueError(f'No underside support for {stem} at {(x,y,z)}')
        return self.remember(self.model.add(stem,pose=pose,color=col))

    def rect(self, x0,x1,z0,z1,y,col,brick=False):
        # Partition rectangles into normal plates/bricks, all on the shared half-stud grid.
        for z in range(z0,z1,2):
            depth=min(2,z1-z)
            x=x0
            while x<x1:
                n=min(4,x1-x)
                if depth==2:
                    stem=({1:'3023',2:'3022',3:'3021',4:'3020'} if not brick else
                          {1:'3004',2:'3003',3:'3002',4:'3001'})[n]
                    rot=spin(UP,90) if n==1 else ID
                else:
                    stem=({1:'3024',2:'3023',3:'3623',4:'3710'} if not brick else
                          {1:'3005',2:'3004',3:'3622',4:'3010'})[n]
                    rot=ID
                self.put(stem,x+n/2,y,z+depth/2,col,rot)
                x+=n


def ragged_sail(name, width, heights, skull=False):
    g=Grid(name)
    half=width//2
    cells={(x,z) for x in range(-half,half) for z in range(heights[x+half])}
    # Open tears through the cloth.
    holes={(-5,4),(-4,4),(-4,5),(3,6),(4,6),(4,7),(-2,9)} if width>=16 else {(-3,4),(-2,4),(3,7)}
    cells-=holes
    mounting=None
    # One row per horizontal strip. Stagger the seams for a laminated, connected sail.
    for z in range(max(heights)):
        remaining={x for x,r in cells if r==z}
        while remaining:
            x=min(remaining)
            n=1
            while n<4 and x+n in remaining:
                n+=1
            if (z%2==1 and n==4): n=3
            p=g.put({1:'3024',2:'3023',3:'3623',4:'3710'}[n],x+n/2,0,z+.5,'sand green',free=True)
            if z==0 and x<=0<x+n:
                mounting=p.hole.near((10,8,10))
            remaining-=set(range(x,x+n))
    # Staggered vertical plates bind the horizontal strips into one rigid cloth panel.
    for x in range(-half,half):
        zs={z for xx,z in cells if xx==x}
        while zs:
            end=max(zs)+1
            n=1
            while n<4 and end-n-1 in zs: n+=1
            z=end-n
            g.put({1:'3024',2:'3023',3:'3623',4:'3710'}[n],x+.5,-8,z+n/2,'light green',spin(UP,90) if n>1 else ID)
            zs-=set(range(z,z+n))
    # Front cloth uses smooth tiles over the structural laminate.
    skull_cells=set()
    if skull:
        for z,row in enumerate(['.WWW.','WWWWW','WBWBW','WWWWW','.WWW.','W.W.W']):
            for i,c in enumerate(row):
                if c!='.': skull_cells.add((i-2,z+3,c))
    skull_map={(x,z):('black' if c=='B' else 'glow in dark white') for x,z,c in skull_cells}
    for x in range(-half,half):
        zs={z for xx,z in cells if xx==x and z>0}
        while zs:
            z=min(zs)
            col=skull_map.get((x,z),'light green' if (x+z)%7 else 'sand green')
            n=2 if z+1 in zs and skull_map.get((x,z+1),'light green' if (x+z+1)%7 else 'sand green')==col else 1
            g.put('3069b' if n==2 else '3070b',x+.5,-16,z+n/2,col,spin(UP,90) if n==2 else ID)
            zs-=set(range(z,z+n))
    # Dark spars: narrow strips along the top edge, and lime end caps.
    for x in range(-half,half,4):
        g.put('3710',x+2,-16,.5,'dark green')
    for x in (-half+.5,half-.5):
        p=g.put('6141',x,-24,.5,'lime')
    return g.model,mounting


def captain():
    fig=Assembly('Captain Verdigris')
    hips=fig.add('3815b',color='trans green')
    left=fig.attach('3816',to=hips.hinge[0],by=('hinge',0),yaw=-20,color='trans green')
    fig.attach('3817',to=hips.hinge[1],by=('hinge',0),yaw=20,color='trans green')
    torso=fig.attach('973p36',to=hips.fixed[1],by=('fixed',0),color='sand green')
    # The neck ring is trapped between the torso and head, in its native orientation.
    fig.add('93223',pose=torso.pose,color='bright green')
    for stem,shoulder,angle in [('3818',0,255),('3819',1,255)]:
        arm=fig.attach(stem,to=torso.hinge[shoulder],by=('hinge',0),yaw=angle,color='sand green')
        fig.attach('3820',to=arm.hinge[1],by=('hinge',0),color='trans green')
    head=fig.attach('3626bpa8',to=torso.pin[0],by=('socket',0),color='light green')
    fig.attach('2528a',to=head.open[0],by=('hole',0),color='dark green')
    return fig,left.hole[2]


def build():
    g=Grid('The Drowned Emerald')
    rng=random.Random(41)
    # Black edged display foundation: 48 x 24 studs.
    for x in range(-24,24,8):
        for z in range(-12,12,6):
            g.put('3036',x+4,0,z+3,'black',free=True)
    # Staggered upper plating bridges both directions of the foundation seams.
    for z in range(-12,12,2):
        edges=[-24,-22]+list(range(-18,23,4))+[24] if z%4==0 else list(range(-24,25,4))
        for a,b in zip(edges,edges[1:]):
            n=b-a
            col='dark turquoise' if z in (-12,10) or a==-24 or b==24 else rng.choice(['tan','tan','dark tan','tan'])
            g.put('3020' if n==4 else '3022',(a+b)/2,-8,z+1,col)
    for z in (-6,0,6):
        g.put('3020',-20,-16,z,'tan',spin(UP,90))
    # Keel footprint; the bow tapers to a sharp, stepped prow.
    sections=[(-16,12,4),(12,14,3),(14,16,2),(16,18,1)]
    for a,b,w in sections:
        g.rect(a,b,-w,w,-16,'dark green')
    # Two flared courses. Inverted slopes make a proper boat cross section.
    for level in range(2):
        bottom=-16-level*32
        for a,b,w0 in sections:
            w=w0+level
            # Central ribs and ballast fill, with sloped outer sides.
            g.rect(a,b,-w+1,w-1,bottom-24,'dark green',brick=True)
            for x in range(a,b,2):
                for side in (-1,1):
                    g.put('3660b',x+1,bottom-24,side*(w-.5),
                          'dark green' if level==0 else 'green',ID if side<0 else spin(UP,180))
        for a,b,w in sections:
            g.rect(a,b,-w-level-1,w+level+1,bottom-32,'dark green')
    # One course of hull planking with side-mounted luminous portholes.
    portholes=[]
    for a,b,w0 in sections:
        w=w0+2
        g.rect(a,b,-w+1,w-1,-104,'dark green',brick=True)
        for side in (-1,1):
            for x in range(a,b,2):
                if a==-16 and x in (-8,-2,4,10):
                    p=g.put('11211',x+1,-104,side*(w-.5),'dark green',ID if side<0 else spin(UP,180))
                    portholes.append(p)
                else:
                    g.put('30136',x+1,-104,side*(w-.5),'green' if x%6 else 'sand green')
        g.rect(a,b,-w,w,-112,'dark green')
    for p in portholes:
        for c in p.open[:1]:
            rim=g.model.attach('4032a',to=c,by=('hole',0),color='black')
            g.model.attach('14769',to=rim.stud[0],by=('hole',0),color='trans bright green')
    # Long, staggered weathered timber planks; exposed gaps reveal the green deck below.
    deck_cells=set()
    for x in range(-16,18):
        w=next(w+2 for a,b,w in sections if a<=x<b)
        for z in range(-w+1,w-1):
            if (x,z) in [(-4,0),(8,0)]: continue
            if x>=16 and z in (-1,0): continue
            if x in (2,3) and z in (-5,-4): continue
            if x in (-16,-11): continue
            if x==-6 and z in (-5,4): continue
            if x in (11,12) and z in (-5,-4,-3,-2,1,2,3,4): continue
            if x in (-1,0) and z in (2,3): continue
            if x in (4,5) and z in (2,3): continue
            if (x+3*z)%23==0: continue
            deck_cells.add((x,z))
    for z in range(-5,5):
        xs={x for x,zz in deck_cells if zz==z}
        while xs:
            x=min(xs); n=1
            while n<4 and x+n in xs: n+=1
            col='sand green' if z%3==0 else 'olive green'
            g.put({1:'3070b',2:'3069b',3:'63864',4:'2431'}[n],x+n/2,-120,z+.5,col)
            xs-=set(range(x,x+n))
    # Relic cannons and two sea-green cargo barrels.
    for side in (-1,1):
        for level in (-120,-128):
            g.put('3020',12,level,side*3,'dark green',spin(UP,90))
        g.put('2527c01',12,-136,side*3,'dark bluish gray',ID if side<0 else spin(UP,180))
    for bx in (0,5):
        g.put('2489',bx,-152,3,'sand green')

    # Rail posts are evenly spaced, with broken openings and long flat cap rails.
    for side in (-1,1):
        for x in range(-10,12,2):
            g.put('3062b',x+.5,-136,side*5.5,'dark green')
        for x in range(-10,10,4):
            g.put('2431',x+2,-144,side*5.5,'sand green')
        g.put('3069b',11,-144,side*5.5,'dark green')
        # Tapered foredeck bulwark.
        for a,b,w in sections[1:]:
            if a==12: continue  # Open gunports beside the foredeck cannons.
            for x in range(a,b):
                g.put('3005',x+.5,-136,side*(w+1.5),'dark green')
            g.put('3069b',(a+b)/2,-144,side*(w+1.5),'sand green')
    # Prow post and bowsprit stacked on the foredeck.
    g.rect(16,18,-1,1,-136,'dark green',brick=True)
    g.put('3034',19,-144,0,'dark green')
    g.put('2431',21,-152,-.5,'sand green')
    # Anchor bracket, chain suspending the anchor clear of the seabed.
    g.put('3023',22,-152,.5,'dark green')
    hook=g.put('87087',22.5,-176,.5,'dark green',spin(UP,180))
    chain_rot=spin((0,0,1),-70) @ Pose((1,0,0,0,0,1,0,-1,0))
    chain=g.model.attach('92338-f1',to=hook.open[0],by=('tube',0),orient=chain_rot,color='black')
    pin=g.model.attach('30374',to=chain.clip[1],by=('bar',0),orient=spin((1,0,0),90),slide=-32,color='black')
    anchor_rot=Pose((1,0,0,0,0,-1,0,1,0))
    g.model.attach('95354',to=pin.bar[0],by=('clip',2),orient=anchor_rot,slide=32,color='dark bluish gray')
    # Raised stern cabin, framed glowing windows and a tiled poop deck.
    for side in (-1,1):
        for x in (-15.5,-12.5,-11.5,-10.5):
            for y in (-136,-160):
                g.put('3005',x,y,side*5.5,'dark green')
        for x in (-14,):
            g.put('60592',x,-160,side*5.5,'trans green')
    for y in (-136,-160):
        g.rect(-16,-15,-5,5,y,'dark green',brick=True)
        g.rect(-11,-10,-5,5,y,'dark green',brick=True)
    g.rect(-16,-10,-6,6,-168,'dark green')
    for x in range(-16,-10):
        for z in range(-5,5):
            if not (x in (-14,-13) and z==0):
                g.put('3070b',x+.5,-176,z+.5,'olive green')
    for side in (-1,1):
        for x in (-15.5,-12.5,-10.5):
            g.put('3062b',x,-192,side*5.5,'dark green')
        g.put('63864',-13.5,-200,side*5.5,'sand green')
        g.put('3069b',-11,-200,side*5.5,'sand green')
    # Helm at the cabin roof, real wheel seated on a Technic support.
    for height in (-192,-216):
        g.put('3004',-13,height,.5,'dark green')
    stand=g.put('3700',-13,-240,.5,'dark green')
    g.model.attach('52395',to=stand.socket[0],by=('pin',0),orient=spin((1,0,0),90),color='reddish brown')
    for side in (-1,1):
        # Replace a small portion of the stern cap with a studded lantern perch.
        perch=g.put('3024',-15.5,-200,side*5.5,'dark green')
        arm=g.model.attach('3023',to=perch.stud[0],by=('hole',0),orient=spin(UP,-90 if side<0 else 90),color='dark green')
        outer=max(arm.stud,key=lambda c: side*c.at[2])
        holder=g.model.attach('6019',to=outer,by=('hole',0),orient=ID if side<0 else spin(UP,180),color='black')
        g.model.attach('65581',to=holder.clip[0],by=('bar',0),orient=ID,color='trans bright green')
    # Two slender masts with SNOT attachment bricks for the cloth.
    sail_rot=Pose((0,-1,0,0,0,1,-1,0,0))
    for mx,n,heights,skull in [(-3.5,16,[11,12,10,12,9,11,13,10,12,13,10,12,8,11,12,10],True),
                               (8.5,12,[9,10,8,10,7,9,11,8,10,9,7,10],False)]:
        mast_top=-472 if skull else -400
        g.put('3062b',mx,-136,.5,'dark green')
        y=-136
        mount=None
        while y>mast_top:
            y-=24
            stem='87087' if y==mast_top+24 else '3062b'
            p=g.put(stem,mx,y,.5,'dark green',spin(UP,90) if stem=='87087' else ID)
            if stem=='87087': mount=p
        sail,by=ragged_sail('Torn main sail' if skull else 'Torn fore sail',n,heights,skull)
        g.model.attach(sail,to=mount.open[0],by=by,orient=sail_rot)
        cone=g.put('4589',mx,y-24,.5,'lime')
        pole=g.model.attach('3957a',to=cone.open[0],by=('tube',0),color='dark green')
        g.model.attach('2335p05',to=pole.bar[0],by=('clip',0),orient=ID,slide=8,color='black')
    # Ratlines: dark shrouds rise behind the main sail from both sides of the ship.
    for side in (-1,1):
        # A plate seated on the rail post supports an outward clip.
        g.put('3005',-5.5,-136,side*4.5,'dark green')
        post=g.put('3005',-5.5,-160,side*4.5,'dark green')
        clip=g.model.attach('6019',to=post.stud[0],by=('hole',0),orient=ID if side<0 else spin(UP,180),color='black')
        angle=-110 if side<0 else -70
        g.model.attach('6057',to=clip.clip[0],by=('bar',26),orient=spin((1,0,0),angle),color='black')
    # Ghost captain: a forward hip hinge pose puts his face and beard beyond the rail.
    fig,foot=captain()
    g.model.attach(fig,to=g.studs[g.key((50,-112,-90))],by=foot,orient=spin((1,0,0),20))
    # Seabed: small reef outcrops, sea grass, shells and marine life.
    rocks=[(-17,-8,3),(-18,7,2),(-6,-9,2),(5,9,2),(18,-8,3),(20,7,2)]
    for rx,rz,height in rocks:
        g.rect(rx,rx+4,rz,rz+2,-16,'dark tan')
        for dx in (0,2):
            rock=g.put('3039',rx+dx+1,-40,rz+1.5,'dark bluish gray' if dx==0 else 'dark tan')
            for i in (0,1):
                g.model.attach('6141',to=rock.stud[i],by=('tube',0),color='olive green')
    for x,z in [(-21.5,-9.5),(-19.5,9.5),(-8.5,-8.5),(1.5,10.5),(12.5,8.5),(19.5,-10.5),(-20.5,3.5)]:
        g.put('15279',x,-8,z,'dark green',spin(UP,90 if x>0 else 0))
        g.put('15279',x+2,-8,z,'olive green')
    for x,z,col in [(-17.5,-9.5,'dark orange'),(10.5,-9.5,'coral'),(18.5,9.5,'dark orange')]:
        g.put('33122',x,-24,z,col)
    g.put('33121',-11.5, -24,9.5,'dark red')
    # Scattered rounded pebbles and shell-like studs, kept outside the hull footprint.
    for i in range(62):
        x=rng.randrange(-22,22)+.5
        z=rng.choice([-10.5,-6.5,6.5,10.5])
        if any(abs(x-a)<3 and abs(z-b)<1.5 for a,b in [(-21.5,-9.5),(-19.5,9.5),(-8.5,-8.5),(1.5,10.5),(12.5,8.5),(19.5,-10.5),(-20.5,3.5)]): continue
        key=g.key((20*x,-8,20*z))
        if key not in g.studs: continue
        if abs(x+20)<1.5 and any(abs(z-a)<2.5 for a in (-6,0,6)): continue
        # Remembering the new stud prevents duplicate placement at the old height.
        if any(abs(x-rx-2)<3 and abs(z-rz-1)<2 for rx,rz,h in rocks): continue
        if any(abs(x-a)<2 and abs(z-b)<2 for a,b in [(-17.5,-9.5),(10.5,-9.5),(18.5,9.5),(-11.5,9.5)]): continue
        g.put('6141',x,-16,z,rng.choice(['dark tan','tan','olive green','trans light blue']))
        del g.studs[key]
    return g.model


if __name__ == '__main__':
    model=build()
    check(model)
    output_dir=Path(__file__).resolve().parent
    model.write(output_dir/'model.mpd')
    view(model,output_dir/'preview.png',az=35,el=22,width=1600,height=1100)
