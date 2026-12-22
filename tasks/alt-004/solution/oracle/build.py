"""The Lily Guard: a brick-built frog knight with a two-handed sword."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view


def build():
    m = Assembly('The Lily Guard')
    def put(part, color, x=0, y=0, z=0, turn=0):
        return m.add(part, color=color, pose=move(x,y,z) @ spin(UP,turn))
    base=put('3028','bright green')
    # Broad, splayed frog feet and short haunches.
    for x in (-40,40):
        put('3001','lime',x,-24,0,90)
        put('3039','green',x,-48,-10)
        put('3003','green',x,-48,20)
    # The internal plate spans the two legs.
    put('3031','bright green',0,-56,0)
    for x in (-20,20):
        put('3660b','white',x,-80,-10)
        put('3660b','white',x,-80,10,180)
    for z in (-20,20):
        put('3001','yellow',0,-104,z)
    # Four curved bricks give the tunic its rounded lower silhouette.
    for z in (-20,20):
        put('6215','white',20,-128,z)
        put('6215','white',-20,-128,z,180)
    for x in (-30,30):
        for z in (-10,10):
            put('60481a','white',x,-176,z,90 if x>0 else -90)
    for y in (-152,-176):
        put('3003','blue',0,y,0) # buried structural core
        for x in (-20,20):
            put('2877','white',x,y,-30)
    bracket=put('44728','white',-20,-184,-30)
    # The shoulder/neck plate also captures the cape's upper studs.
    put('3021','green',10,-184,20)
    # A dark-green, sloping mantle and a long brick-built cape.
    for x in (-30,-10,10,30):
        put('60481a','dark green',x,-176,30,180)
    for y in (-128,-104,-80,-56):
        put('3001','dark green',0,y,60)
    # Green collar, wide cheeks and projecting snout.
    for z in (-20,20):
        put('3001','green',0,-208,z)
    for z in (-20,20):
        put('2456','bright green',0,-232,z)
    for x in (-30,30):
        put('3039','green',x,-256,-20,90 if x>0 else -90)
        for z in (10,30):
            put('3040b','green',x,-256,z,90 if x>0 else -90)
    for x in (-10,10):
        put('3004','lime',x,-256,20,90)
    mouth=[]
    for x in (-10,10):
        mouth.append(put('47905','black',x,-256,-30))
    # Exposed upper eyes: domed whites and printed pupils face forward.
    face=spin((1,0,0),90)
    for x in (-30,30):
        put('33291','bright green',x,-264,-30)
        eyeholder=put('4070','green',x,-288,-30)
        spacer=m.attach('6141',to=eyeholder.open[0],by=('tube',0),orient=face,color='dark bluish gray')
        dome=m.attach('30367c',to=spacer.stud[0],by=('tube',0),orient=face,color='white')
        m.attach('98138p07',to=dome.open[0],by=('tube',0),orient=face,color='white')
        m.attach('85984',to=eyeholder.stud[0],by=('hole',0),orient=spin(UP,90),color='green')
    # A broad black smile just below the eyes.
    for i,h in enumerate(mouth):
        m.attach('85984',to=h.open[0],by=('hole',1 if i==0 else 0),orient=face,color='black')
    # The joined sword and gauntlets form a separate, slightly canted unit.
    # A round mounting plate provides clearance for this deliberate stud-axis turn.
    weapon=Assembly('Two-handed sword')
    gloves=[]
    for x in (-20,20):
        gloves.append(weapon.add('3003',pose=move(x,-164,-68) @ face,color='blue'))
    bladeorient=spin((0,0,1),90) @ spin((1,0,0),90)
    blade=weapon.attach('3034',to=gloves[0].stud.near((-10,-154,-68)),
                        by=('hole',0),orient=bladeorient,color='light bluish gray')
    for idx in (0,8):
        weapon.attach('87079',to=blade.stud[idx],by=('hole',0),
                      orient=bladeorient,color='light bluish gray')
    guard=weapon.attach('3010',to=gloves[0].stud.near((-10,-174,-68)),
                        by=('hole',1),orient=face,color='light bluish gray')
    for idx in (0,3):
        weapon.attach('3005',to=guard.stud[idx],by=('hole',0),orient=face,color='yellow')
    for i,g in enumerate(gloves):
        weapon.attach('3039',to=g.stud.near((-30 if i==0 else 30,-154,-68)),
                      by=('hole',0 if i==0 else 2),orient=face @ spin(UP,180),color='blue')
    spacer=m.attach('6141',to=bracket.open[0],by=('tube',0),
                    orient=face,color='reddish brown')
    m.attach(weapon,to=spacer.stud[0],by=gloves[0].hole[1],
             orient=spin((0,0,1),-15))
    # Small marsh flowers frame the display without obscuring the silhouette.
    for x,z in ((-90,-30),(90,10)):
        leaf=m.attach('4727',to=base.stud.near((x,0,z)),by=('tube',0),
                      orient=ID,color='bright green')
        m.attach('98262',to=leaf.open[0],by=('tube',0),orient=ID,color='yellow')
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    output=Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model,output / 'preview.png',az=25,el=18)
