"""Violet Victor: a brick-built laboratory bear with two organ windows."""
from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view

PURPLE='dark purple'
FRONT=spin((1,0,0),90)

def put(a,s,x,y,z,c=PURPLE,r=ID):
    return a.add(s,pose=move(x,y,z)@r,color=c)

def rounded_ring(a,y,wide=12,deep=8,radius=4,c=PURPLE,stem='2577'):
    # All four corners are rotated copies of the same native quarter circle.
    ix=wide*10-radius*20; iz=deep*10-radius*20
    for x,z,ang in [(ix,-iz,0),(-ix,-iz,270),(-ix,iz,180),(ix,iz,90)]:
        put(a,stem,x,y,z,c,spin(UP,ang))

def head_ring(a,y):
    for x,z,ang in [(90,-50,0),(-90,-50,270),(-90,50,180),(90,50,90)]:
        put(a,'3063b',x,y,z,PURPLE,spin(UP,ang))
    put(a,'3007',0,y,60)
    put(a,'3008',0,y,-50)
    holders=[put(a,'87087',x,y,-70) for x in [-70,-50,-30,-10,10,30,50,70]] if y in [-440,-488] else []
    if not holders: put(a,'3008',0,y,-70)
    for x in [-100,100]: put(a,'3001',x,y,0,PURPLE,spin(UP,90))
    return holders

def build():
    a=Assembly('Violet Victor - the laboratory bear')
    # Wide, planted feet and stout legs. Soles share a ground plane.
    for x in [-60,60]:
        for y in [-8,-16,-24]: put(a,'3032',x,y,-20,r=spin(UP,90))
        for z in [-20,20]: put(a,'3001',x,-48,z)
        for dx in [-30,-10,10,30]:
            p=put(a,'3023',x+dx,-32,-60, r=spin(UP,90))
            a.attach('11477',to=p.stud[0],by=('hole',1),orient=ID,color=PURPLE)
        # Round columns form chunky haunches.
        for y in [-72,-96,-120]: put(a,'6222',x,y,0)
    # Crosswise foundation ties both legs into one body.
    put(a,'3036',0,-128,0)
    for x in [-100,100]: put(a,'3020',x,-128,0, r=spin(UP,90))
    rounded_ring(a,-152)
    rounded_ring(a,-296,stem='30562')
    rounded_ring(a,-320)
    belly_mounts=[]
    for y in range(-152,-321,-24):
        put(a,'3001',0,y,60)
        if y == -248:
            put(a,'3010',0,y,-50)
            belly_mounts.extend(put(a,'87087',x,y,-70) for x in [-30,-10,10,30])
        else: put(a,'3001',0,y,-60)
    # An internal column ties the neck and shoulders to the foundation.
    for y in [-152,-176,-200,-224,-248,-272,-296,-320]:
        for z in [-20,20]: put(a,'3001',0,y,z)
    # Arms are heavy rounded columns, with contrasting cuffs and mitts.
    for x in [-160,160]:
        for y in [-176,-200]: put(a,'6222',x,y,0)
        put(a,'60474',x,-208,0,'white')
        put(a,'6222',x,-232,0,'white')
        for y in [-256,-280,-304]: put(a,'6222',x,y,0)
        put(a,'60474',x,-312,0)
        put(a,'60474',x,-320,0)
        put(a,'3032',140 if x>0 else -140,-328,0) # cross-braced shoulder plate
        # Smooth domed caps hide the studs over the shoulders.
        for z,ang in [(-20,180),(20,0)]:
            put(a,'88930',x,-328,z,PURPLE,spin(UP,ang))
    # Neck and white collar; the collar visibly wraps around the bear.
    for z in [-10,10,30]: put(a,'3008',0,-344,z,'white')
    for z in [-20,20]: put(a,'3001',0,-368,z)
    # Rounded head, broader than its neck.
    headholders={y:head_ring(a,y) for y in [-392,-416,-440,-464,-488]}
    for y in [-392,-416,-440,-464,-488]:
        for z in [-20,20]: put(a,'3001',0,y,z)
    # Top plates bind the shell and form the dome's mechanical mounting deck.
    for x in [-60,60]: put(a,'3032',x,-496,0)
    for z in [-60,60]:
        for x in [-60,60]: put(a,'3795',x,-496,z)
    # Four visible fastener heads secure the mounting deck.
    for x in [-90,90]:
        for z in [-50,50]:
            put(a,'98138',x,-504,z,'dark bluish gray')
    # Brain dome: four plated mounting bosses give the impression of bolts.
    boss=[]
    for x,z in [(-60,0),(0,-60),(0,60),(60,0)]:
        boss.append(put(a,'87580',x,-504,z,'light bluish gray'))
    a.attach('57587',to=boss[0].open[0],by=('hole',6),orient=ID,color='trans light green')
    # A two-lobed convoluted brain, mounted independently inside the dome.
    brain=put(a,'3022',0,-504,0,'bright pink')
    for x in [-10,10]:
        b=a.attach('3023',to=brain.stud.near((x,-504,-10)),by=('hole',0),orient=spin(UP,90),color='bright pink')
        for j in [0,1]:
            n=a.attach('6141',to=b.stud[j],by=('tube',0),color='light pink')
            a.attach('49307',to=n.stud[0],by=('hole',0),color='bright pink')
    # Ears rise above the skull on either side of the dome.
    for x in [-110,110]:
        put(a,'3005',x,-520,10)
        put(a,'3024',x,-528,10)
        e=put(a,'87087',x,-552,10)
        disc=a.attach('3960',to=e.open[0],by=('tube',0),orient=FRONT,color=PURPLE)
        a.attach('14769',to=disc.stud[0],by=('tube',0),color='medium lavender')
    # Face mounts build out from the front wall, with no floating decoration.
    face=headholders[-440]
    # Muzzle panel sits ahead of the shell, its broad pale surface frames the grin.
    muzzle=Assembly('Muzzle and enormous nose')
    base=put(muzzle,'3035',0,0,0,'tan')
    for x in [-60,60]:
        for z in [-20,20]: put(muzzle,'15068',x,0,z,'tan',spin(UP,180 if z<0 else 0))
    for x in [-30,-10,10,30]:
        put(muzzle,'3023',x,-8,-20,'black',spin(UP,90))
        put(muzzle,'24246',x,-16,-30,'white')
        put(muzzle,'24246',x,-16,-10,'white')
    # Nose: broad, rounded black stud-built oval above the teeth.
    for x in [-20,20]: put(muzzle,'3022',x,-8,20,'black')
    put(muzzle,'3001',0,-32,20,'black')
    put(muzzle,'88930',0,-32,20,'black')
    a.attach(muzzle,to=face[2].open[0],by=base.hole[10],orient=FRONT)
    # Raised round eyes and a smooth forehead.
    for x in [-60,60]:
        eyeholder=headholders[-488][0 if x<0 else 7]
        pad=a.attach('3024',to=eyeholder.open[0],by=('hole',0),orient=FRONT,color=PURPLE)
        eye=a.attach('4740',to=pad.stud[0],by=('tube',0),orient=FRONT,color='white')
        a.attach('98138',to=eye.open[0],by=('tube',0),color='black')
    for holder in headholders[-488][1:-1]:
        a.attach('3070b',to=holder.open[0],by=('hole',0),orient=FRONT,color=PURPLE)
    # White collar tips and a sculpted black bow tie.
    collar=Assembly('White collar and black bow tie')
    cb=put(collar,'3020',0,0,0,'white')
    collar.attach('11477',to=cb.stud[0],by=('hole',1),orient=spin(UP,90),color='white')
    collar.attach('11477',to=cb.stud[6],by=('hole',1),orient=spin(UP,270),color='white')
    put(collar,'3022',0,-8,0,'black')
    riser=put(collar,'3022',0,-16,0,'black')
    collar.attach('15068',to=riser.stud[0],by=('hole',2),orient=spin(UP,90),color='black')
    collar.attach('15068',to=riser.stud[3],by=('hole',2),orient=spin(UP,270),color='black')
    # Front row of neck is the mount; the rest of the neck continues behind it.
    ch=put(a,'87087',-10,-344,-30,'white')
    put(a,'3005',-30,-344,-30,'white')
    put(a,'3004',20,-344,-30,'white')
    a.attach(collar,to=ch.open[0],by=cb.hole[2],orient=FRONT)
    # A hollow green dome encloses an independently mounted pink stomach.
    chamber=Assembly('Belly organ chamber')
    back=put(chamber,'11213',0,0,0,'light bluish gray')
    for x in [-30,30]:
        for z in [-30,30]:
            chamber.attach('98138',to=back.stud.near((x,0,z)),by=('tube',0),color='dark bluish gray')
    for x in [-40,40]: put(chamber,'87580',x,-8,0,'dark bluish gray')
    put(chamber,'4412',0,-8,0,'trans light green')
    put(chamber,'4032a',0,-8,0,'bright pink')
    put(chamber,'30367a',0,-32,0,'bright pink')
    stem=put(chamber,'3024',-10,-8,30,'bright pink')
    tip=chamber.attach('6141',to=stem.stud[0],by=('tube',0),color='bright pink')
    chamber.attach('98138',to=tip.stud[0],by=('tube',0),color='light pink')
    a.attach(chamber,to=belly_mounts[0].open[0],by=back.hole[4],orient=FRONT)
    return a

if __name__ == '__main__':
    output=Path(__file__).resolve().parent
    model=build()
    check(model)
    model.write(output/'model.mpd')
    view(model,output/'preview.png',az=20,el=15)
