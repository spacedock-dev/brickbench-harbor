from pathlib import Path

from brickagent import Assembly, ID, UP, move, spin, check, view


def build():
    """Return the validated railway-worker vignette, in native LDraw units."""
    m = Assembly('The Spike Driver')
    def put(stem, c, x, y, z, rot=ID):
        return m.add(stem, color=c, pose=move(x,y,z) @ rot)
    base = put('91405','bright green',0,0,0)
    put('3029','dark bluish gray',0,-8,-100)
    for x in (-90,-30,30,90):
        put('3010','reddish brown',x,-32,-100,spin(UP,90))
    put('3034','light bluish gray',0,-40,-100)
    for x in (-60,-20,20,60):
        put('3004','dark bluish gray',x,-64,-110)
    for x in (-40,40):
        put('2431','light bluish gray',x,-72,-110)
    spike = put('47905','black',30,-56,-70)
    spike_cap=m.attach('61252',to=spike.stud[0],by=('hole',0),orient=ID,color='light bluish gray')
    m.attach('6141',to=spike_cap.stud[0],by=('tube',0),color='dark bluish gray')

    # One shin rests on the ground, while the other knee is raised.
    put('3002','black',-20,-24,110,spin(UP,90))
    put('3001','blue',-20,-24,40,spin(UP,90))
    put('3003','blue',-20,-48,40)
    put('3003','blue',-20,-72,60)
    put('3002','blue',-20,-96,50,spin(UP,90))
    put('3002','black',20,-24,10,spin(UP,90))
    put('3003','blue',20,-48,0)
    put('3003','blue',20,-72,0)
    put('3001','blue',20,-96,40,spin(UP,90))
    put('3001','blue',0,-120,60)
    put('3001','red',0,-144,40)
    put('3004','red',-20,-144,70)
    put('3004','red',20,-144,70)
    put('3004','red',0,-168,50)
    for x in (-20,20):
        put('3004','red',x,-168,70)
    shoulders=[]
    for x,ang in ((-30,90),(30,-90)):
        shoulders.append(put('47905','red',x,-168,30,spin(UP,ang)))
    put('3022','tan',0,-176,60)
    put('3020','tan',0,-184,40)
    put('3710','tan',0,-184,70)
    for x in (-20,20):
        put('3003','medium nougat',x,-208,60)
        put('3005','medium nougat',-30 if x<0 else 30,-232,70)
    put('3003','medium nougat',0,-232,60)
    put('3005','medium nougat',-30,-208,30)
    put('3005','medium nougat',30,-208,30)
    mouth=put('4070','green',-10,-208,30)
    m.attach('3069b',to=mouth.open[0],by=('hole',0),orient=spin((1,0,0),90),color='white')
    put('3004','medium nougat',0,-232,30)
    for x in (-30,30):
        e=put('47905','black',x,-232,30)
        m.attach('98138p07',to=e.open[0],by=('tube',0),orient=spin((1,0,0),90),color='white')
    put('3032','yellow',0,-240,40)
    for x in (-20,20):
        put('3003','yellow',x,-264,40)
    for z in (30,50):
        put('93273','yellow',0,-264,z,spin(UP,90))

    # Arms are attached to the side studs; locking hinges set the action pose.
    for side,shoulder in enumerate(shoulders):
        r=spin((0,0,1),-90 if side==0 else 90)
        sleeve=m.attach('3003',to=shoulder.open[1],by=('hole',0 if side==0 else 2),orient=r,color='red')
        elbow=m.attach('60471',to=sleeve.stud[0 if side==0 else 2],by=('hole',0),orient=r,color='black')
        fore=m.attach('92582',to=elbow.hinge[0],by=('hinge',0),yaw=225 if side==0 else 270,color='black')
        hand=m.attach('3005',to=fore.stud[0],by=('hole',0),orient=fore.pose,color='medium nougat')
        if side==1:
            glove_rot=spin((1,0,0),40) @ spin((0,0,1),-90)
            glove=m.attach('4081b',to=hand.stud[0],by=('hole',0),orient=glove_rot,color='blue')
            hammer_rot=spin((1,0,0),220)
            handle=m.attach('3957b',to=glove.clip[0],by=('bar',0),orient=hammer_rot,color='light bluish gray')
            core=m.attach('47905',to=handle.tube[0],by=('stud',0),orient=hammer_rot @ spin(UP,90),color='black')
            m.attach('6141',to=core.hole[0],by=('stud',0),orient=core.pose,color='dark bluish gray')
            for end in (0,1):
                m.attach('14769',to=core.open[end],by=('tube',0),color='dark bluish gray')
    # Grass and earth at the edge of the work site.
    for x,z in ((-110,110),(110,110),(130,50)):
        m.attach('4727',to=base.stud.near((x,0,z)),by=('tube',0),color='bright green')
    for x,z in ((-80,-20),(80,40),(-80,80),(80,100)):
        put('3068b','dark tan',x,-8,z)
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=30, el=22)
