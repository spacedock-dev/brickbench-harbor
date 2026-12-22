"""Cyclops in a bubble helmet. Native LEGO geometry; six axle-cored curling legs."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view

FACE = spin((1,0,0),90)
GREEN = 'lime'

def tentacle(angle, label):
    m = Assembly(label)
    root = m.add('3941', color=GREEN)
    a=m.attach('32062',to=root.cross[0],by=('axle',0),orient=spin(UP,angle)@spin((0,0,1),90),slide=-14,color='black')
    o=spin(UP,angle) @ spin((0,0,1),180)
    t=m.attach('65473',to=a.axle[0],by=('cross',1),orient=o,slide=-10,color=GREEN)
    for i in range(3):
        a=m.attach('32062',to=t.cross[0],by=('axle',0),align=((1,0,0),t.cross[0].axis),slide=10,color='black')
        o=o@spin((0,0,1),45)
        t=m.attach('65473',to=a.axle[0],by=('cross',1),orient=o,slide=-10,color=GREEN)
    a=m.attach('32062',to=t.cross[0],by=('axle',0),align=((1,0,0),t.cross[0].axis),slide=10,color='black')
    cap=m.attach('4032a',to=a.axle[0],by=('cross',0),orient=spin(UP,angle),slide=-6,color=GREEN)
    tip=m.attach('3942c',to=cap.stud[0],by=('hole',0),orient=spin(UP,angle),color=GREEN)
    m.attach('6908',to=tip.open[0],by=('hole',0),color=GREEN)
    return m

def build():
    m=Assembly('THE VORACIOUS VISITOR')
    # Two interlocked layers form a sixteen-stud octagonal pressure collar.
    # Symmetric rows, each two studs deep.
    sizes={-140:8,-100:12,-60:14,-20:16,20:16,60:14,100:12,140:8}
    plates={6:'3795',8:'3034'}
    # Use 2x8 and 2x6 modules for the wider strips.
    def strip(z,n,y,rot=ID):
        if n<=8: chunks=[n]
        elif n==12: chunks=[6,6]
        elif n==14: chunks=[6,8]
        else: chunks=[8,8]
        x=-n*10
        for c in chunks:
            x+=c*10
            m.add(plates[c],pose=rot@move(x,y,z),color='dark bluish gray')
            x+=c*10
    for z,n in sizes.items():strip(z,n,16)
    for z,n in sizes.items():strip(z,n,8,spin(UP,90))
    lower=tuple(m.children)[:14]
    upper=tuple(m.children)[14:28]
    covered={(round(c.at[0]),round(c.at[2])) for p in upper for c in p.hole}
    for p in lower:
        for c in p.stud:
            if (round(c.at[0]),round(c.at[2])) not in covered:
                m.attach('3070b',to=c,color='flat silver')
    # Smooth metallic perimeter; the inner studs carry the creature.
    # Tile the actual upper stud positions, leaving the four canopy mounting studs.
    mount_positions={(10,-130),(130,10),(-10,130),(-130,-10)}
    for p in upper:
        for c in p.stud:
            x,y,z=c.at
            if x*x+z*z>115**2 and (round(x),round(z)) not in mount_positions:
                m.attach('3070b',to=c,color='flat silver')
    # Underside spreading plate and six root sockets.
    m.add('41539',pose=move(0,24,0),color='green')
    for x,z,a in [(60,40,180),(-60,40,0),(60,-40,180),(-60,-40,0),(0,-60,90),(0,60,270)]:
        m.add(tentacle(a,f'curled_leg_{a}'),pose=move(x,32,z))
    # Raised clip pedestals inside the four notches in the transparent shell.
    for a in [0,90,180,270]:
        r=spin(UP,a)
        ped=m.add('3024',pose=r@move(10,0,-130),color='dark bluish gray')
        ped=m.attach('3024',to=ped.stud[0],color='dark bluish gray')
        clip=m.attach('61252',to=ped.stud[0],color='flat silver',orient=r)
        m.attach('87375',to=clip.clip[0],by=('bar',1),orient=r,slide=10,color='trans clear')
    # Brick-built green head, with a stepped rounded crown.
    m.add('3035',pose=move(0,0,0),color=GREEN)
    for y in [-24,-48,-72]:
        m.add('3010',pose=move(0,y,10),color=GREEN)
        for x in [-20,20]:
            back=m.add('11211',pose=move(x,y,30)@spin(UP,180),color=GREEN)
            if y in [-24,-72]:
                for stud in back.open:
                    m.attach('11477',to=stud,by=('hole',1),orient=spin((1,0,0),-90)@spin(UP,180),color=GREEN)
        for x,a in [(-50,180),(50,90)]:
            m.add('85080',pose=move(x,y,10)@spin(UP,a),color=GREEN)
        m.add('3008',pose=move(0,y,-10),color=GREEN)
        for x in [-50,-30,30,50]:m.add('3005',pose=move(x,y,-30),color=GREEN)
        if y==-48:
            for x in [-70,70]:m.add('3005',pose=move(x,y,-30),color=GREEN)
        if y==-72:m.add('3004',pose=move(0,y,-30),color=GREEN)
        if y==-48:
            for level in [-48,-40]:m.add('3023',pose=move(0,level,-30),color=GREEN)
    for x,a in [(-50,180),(50,90)]:
        m.add('85080',pose=move(x,-96,10)@spin(UP,a),color=GREEN)
    m.add('3001',pose=move(0,-96,20),color=GREEN)
    for x in [-40,0,40]:m.add('15068',pose=move(x,-96,20),color=GREEN)
    # Forward mounts carry a flat mouth wall and a separate centered eyeball.
    seat=m.add('3023',pose=move(0,-8,-30),color=GREEN)
    holder=m.attach('11211',to=seat.stud[0],by=('hole',0),color=GREEN)
    mouthplates=[m.attach('11212',to=holder.open[0],by=('hole',6),orient=FACE,color='black'),
                 m.attach('11212',to=holder.open[1],by=('hole',0),orient=FACE,color='black')]
    for mouth in mouthplates:
        for c in mouth.stud:
            x,y,z=c.at
            if -60<y<-30:
                m.attach('3070b',to=c,orient=FACE,color='black')
            elif y < -60 and abs(x)<45:
                continue
            elif y >= -30 and abs(x)>45:
                lip=m.attach('15712',to=c,orient=FACE,color=GREEN)
                m.attach('88695',to=lip.clip[0],by=('bar',0),orient=spin((0,0,1),180)@spin(UP,180),color='trans light blue')
            else:
                spacer=m.attach('6141',to=c,by=('tube',0),orient=FACE,color=GREEN)
                o=FACE@spin(UP,180) if y>=-30 else FACE
                tooth=m.attach('49668',to=spacer.stud[0],orient=o,color='white')
                m.attach('3070b',to=tooth.stud[0],orient=FACE,color=GREEN)
    # Soft cheek contours run down the outer corners of the mouth.
    for x in [-70,70]:
        for y in [-24,-72]:
            side=m.add('87087',pose=move(x,y,-30),color=GREEN)
            m.attach('11477',to=side.open[0],by=('hole',1),orient=FACE,color=GREEN)
    m.add('3024',pose=move(-10,-80,-30),color=GREEN)
    eyeholder=m.add('87087',pose=move(-10,-104,-30),color=GREEN)
    jump=m.attach('3794b',to=eyeholder.open[0],by=('hole',0),orient=FACE,color=GREEN)
    spacer=m.attach('6141',to=jump.open[0],by=('tube',0),orient=FACE,color='white')
    extra=m.attach('6141',to=spacer.stud[0],by=('tube',0),orient=FACE,color='white')
    eye=m.attach('43898',to=extra.stud[0],by=('tube',0),orient=FACE@spin(UP,180),color='white')
    iris=m.attach('4740',to=eye.open[0],by=('tube',0),orient=FACE,color='orange')
    m.attach('98138',to=iris.open[0],by=('tube',0),orient=FACE,color='black')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=15,el=18)
    view(model,output/'back.png',az=200,el=20)
