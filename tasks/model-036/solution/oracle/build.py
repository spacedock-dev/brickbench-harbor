"""Pop-eyed green showman: a connected, brick-built display sculpture."""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts

FRONT = spin((1, 0, 0), 90)
TURN = spin(UP, 90)

def put(a, p, x=0, y=0, z=0, c='yellow', r=ID):
    return a.add(p, pose=move(x,y,z) @ r, color=c)

def mouth():
    a = Assembly('stretched_jaw')
    backing = put(a, '3033', c='green', r=TURN)
    put(a, '3035', y=-8, c='black', r=TURN)
    for x in (-50,50):
        put(a, '4162', x=x, y=-8, c='green', r=TURN)
    put(a,'6636',y=-8,z=90,c='green')
    for x in (-40,0,40):
        put(a,'15068',x=x,z=-80,c='green')
    # Three separate oversize teeth per row, with black gaps between them.
    for z in (-60,60):
        support_z = z - (10 if z > 0 else -10)
        put(a, '15573', y=-16, z=support_z, c='white')
        for x in (-30,30):
            put(a,'3024',x=x,y=-16,z=support_z,c='white')
        for x in (-30,0,30):
            put(a,'11477',x=x,y=-16,z=z,c='white',
                r=ID if z>0 else spin(UP,180))
    for x in (-30,30):
        put(a,'2431',x=x,y=-16,c='black',r=TURN)
    for z in (10,30):
        put(a,'3069b',y=-16,z=z,c='black')
    put(a,'15068',y=-8,z=-20,c='dark pink',r=spin(UP,180))
    return a, backing.hole.near((-30,8,90))

def character():
    a = Assembly('green_showman')
    # Two polished black shoes, long yellow trousers, and a bridged waist.
    for x in (-40,40):
        put(a, '3002', x=x, y=-24, z=-10, c='black', r=TURN)
        put(a, '3021', x=x, y=-32, z=-10, c='black', r=TURN)
        put(a,'3069b',x=x,y=-40,z=-30,c='black')
        for y in range(-56,-177,-24):
            put(a,'3003',x=x,y=y)
    put(a,'3795',y=-184)
    # The coat has a wide silhouette, with genuine side-facing detail mounts.
    suit_mounts = {}
    for y in range(-208,-353,-24):
        for x in (-40,40):
            put(a,'3001',x=x,y=y,z=20)
        if y in (-256,-304,-352):
            put(a,'3008',y=y,z=-10)
            row=[]
            for x in range(-70,71,20):
                row.append(put(a,'87087' if y == -256 or abs(x)==70 else '3005',x=x,y=y,z=-30))
            suit_mounts[y]=row
        else:
            for x in (-40,40):
                put(a,'3001',x=x,y=y,z=-20)
    for i in (0,7):
        a.attach('11477',to=suit_mounts[-352][i].open[0],by=('hole',1),
                 orient=FRONT,color='white')
        a.attach('3069b',to=suit_mounts[-304][i].open[0],by=('hole',1),
                 orient=FRONT @ TURN,color='white')
    # Jacket buttons and pocket welts remain visible below the dangling chin.
    for i in (3,4):
        a.attach('98138',to=suit_mounts[-256][i].open[0],by=('tube',0),
                 orient=FRONT,color='black')
    for i in (0,6):
        a.attach('3069b',to=suit_mounts[-256][i].open[0],by=('hole',0),
                 orient=FRONT,color='orange')
    # Arms hang at the sides, leaving the distorted expression unobstructed.
    for x in (-100,100):
        for y in (-256,-280,-304,-328,-352):
            put(a,'3003',x=x,y=y)
        put(a,'3022',x=x,y=-232,c='white')
        put(a,'3004',x=x,y=-224,z=10,c='green')
        for xx in (x-10,x+10):
            hand=put(a,'87087',x=xx,y=-224,z=-10,c='green')
            a.attach('11477',to=hand.open[0],by=('hole',1),orient=FRONT,color='green')
    # Shoulder plates lock the arms into the torso; curved yellow caps soften them.
    for x in (-60,60):
        put(a,'3795',x=x,y=-360)
    for x in (-100,100):
        put(a,'15068',x=x,y=-360)
    for z in (-30,30):
        put(a,'3010',y=-376,z=z) # 1x4 atop the coat, under the collar
    put(a,'3003',y=-384,c='white')
    for y in (-408,-432):
        put(a,'3003',y=y,c='green')
    for y in (-440,-448):
        put(a,'3022',y=y,c='green')
    # Normal-sized cranium: six studs wide, four deep, three bricks high.
    head_rows = {}
    for y in (-472,-496,-520):
        put(a,'2456',y=y,z=20,c='green')
        put(a,'3004',x=-40,y=y,z=-10,c='green')
        put(a,'3004',x=0,y=y,z=-10,c='green')
        put(a,'3004',x=40,y=y,z=-10,c='green')
        holders=[]
        for x in (-50,-30,-10,10,30,50):
            holders.append(put(a,'87087',x=x,y=y,z=-30,c='green'))
        head_rows[y]=holders
    jaw, mount = mouth()
    a.attach(jaw,to=head_rows[-472][1].open[0],by=mount,orient=FRONT)
    # Both eyes project almost six studs from their sockets on narrow green stalks.
    for i in (1,4):
        anchor=head_rows[-496][i]
        stalk=anchor
        target=anchor.open[0]
        for j in range(4):
            stalk=a.attach('3062b',to=target,by=('tube',0),orient=FRONT,color='green')
            target=stalk.open[0]
        sclera=a.attach('43898',to=target,by=('tube',0),orient=FRONT,color='white')
        iris=a.attach('4740',to=sclera.open[0],by=('tube',0),orient=FRONT,color='medium blue')
        a.attach('98138',to=iris.open[0],by=('tube',0),orient=FRONT,color='black')
    # Raised eyebrows and a protruding green nose retain a readable human face.
    for i in (0,4):
        a.attach('3069b',to=head_rows[-520][i].open[0],by=('hole',0),orient=FRONT,color='dark green')
    a.attach('15068',to=head_rows[-496][2].open[0],by=('hole',2),orient=FRONT,color='green')
    # A yellow fedora with a black ribbon completes the sharp yellow suit.
    put(a,'3032',y=-528,c='green')
    put(a,'3036',y=-536)
    for y in (-544,-552):
        put(a,'3032',y=y,c='black')
    for z in (-50,50):
        for x in (-40,40):
            put(a,'2431',x=x,y=-544,z=z)
    for x in (-70,70):
        put(a,'2431',x=x,y=-544,r=TURN)
    for z in (-20,20):
        put(a,'2456',y=-576,z=z)
    for x in (-40,0,40):
        put(a,'15068',x=x,y=-576,z=-20)
        put(a,'15068',x=x,y=-576,z=20,r=spin(UP,180))
    return a

def build():
    model=Assembly('S-S-SMOKIN! — green showman')
    base=put(model,'91405',c='black')
    put(model,'91405',y=-8,c='dark bluish gray')
    # A subdued, smoothly tiled plinth keeps the face and suit visually dominant.
    for x in range(-120,121,80):
        for z in range(-140,141,40):
            # Leave exact stud openings underneath both shoes.
            if x in (-40,40) and z in (-20,20):
                continue
            put(model,'87079',x=x,y=-16,z=z,c='dark bluish gray')
    for x in (-70,-10,10,70):
        put(model,'63864',x=x,y=-16,z=-10,c='dark bluish gray',r=TURN)
    for x in (-40,40):
        put(model,'2431',x=x,y=-16,z=30,c='dark bluish gray')
    model.add(character(),pose=move(0,-8,0))
    return model

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=40,el=18,width=1500,height=1500)
