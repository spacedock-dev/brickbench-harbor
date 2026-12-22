"""Big Smile Doughnuts — a roadside kiosk and its brick-built rooftop mascot."""
from brickagent import Assembly, ID, UP, move, spin, check, view, parts
import math
from pathlib import Path

BRICKS={(1,1):'3005',(2,1):'3004',(3,1):'3622',(4,1):'3010',(6,1):'3009',(8,1):'3008',(12,1):'6112',(16,1):'2465',(2,2):'3003',(3,2):'3002',(4,2):'3001',(6,2):'2456',(8,2):'3007'}
PLATES={(1,1):'3024',(2,1):'3023',(3,1):'3623',(4,1):'3710',(6,1):'3666',(8,1):'3460',(2,2):'3022',(3,2):'3021',(4,2):'3020',(6,2):'3795',(8,2):'3034',(16,2):'4282',(4,4):'3031',(6,4):'3032',(8,4):'3035',(8,6):'3036',(16,8):'92438',(16,16):'91405'}
TILES={(1,1):'3070b',(2,1):'3069b',(3,1):'63864',(4,1):'2431',(6,1):'6636',(8,1):'4162',(2,2):'3068b',(3,2):'26603',(4,2):'87079',(6,2):'69729',(4,4):'1751'}

def rect(a,w,d,x,z,bottom,kind='brick',color='white'):
    """Place a regular rectangle by its first stud and underside plate level."""
    table={'brick':BRICKS,'plate':PLATES,'tile':TILES}[kind]
    height=3 if kind=='brick' else 1
    if (w,d) in table:
        stem=table[w,d]; rot=ID
    else:
        stem=table[d,w]; rot=spin(UP,90)
    return a.add(stem,pose=move(20*(x+(w-1)/2),-8*(bottom+height),20*(z+(d-1)/2))@rot,color=color)

def fill(a,w,d,x,z,bottom,kind,color):
    table={'brick':BRICKS,'plate':PLATES,'tile':TILES}[kind]
    choices=set(table)|{(v,u) for u,v in table}
    cells={(i,j) for i in range(x,x+w) for j in range(z,z+d)}
    return cover(a,cells,bottom,kind,color,choices)

def cover(a,cells,bottom,kind,color,choices=None,reverse=False):
    table={'brick':BRICKS,'plate':PLATES,'tile':TILES}[kind]
    choices=choices or set(table)|{(v,u) for u,v in table}
    remaining=set(cells); result=[]
    while remaining:
        x,z=min(remaining,key=lambda p:(p[0],p[1]) if reverse else (p[1],p[0]))
        fits=[(w,d) for w,d in choices if {(x+i,z+j) for i in range(w) for j in range(d)}<=remaining]
        w,d=max(fits,key=lambda t:(t[0]*t[1],t[1] if reverse else t[0]))
        result.append(rect(a,w,d,x,z,bottom,kind,color))
        remaining-={(x+i,z+j) for i in range(w) for j in range(d)}
    return result

def doughnut():
    ring=Assembly('strawberry_doughnut')
    cells={(x,z) for x in range(14) for z in range(14) if 3.1<=math.hypot(x-6.5,z-6.5)<=7.05}
    cover(ring,cells,0,'brick','medium nougat')
    # A deliberate bridge locks the little inner-corner cell into the ring.
    bridge={(3,4),(4,4)}
    rect(ring,2,1,3,4,3,'plate','tan')
    cover(ring,cells-bridge,3,'plate','tan',reverse=True)
    icing={(x,z) for x,z in cells if 3.5<=math.hypot(x-6.5,z-6.5)<=6.5}
    # Small exposed studs receive candy sprinkles; smooth icing tiles surround them.
    sprinkles={(4,1):'white',(8,1):'bright light blue',(11,3):'yellow',(12,6):'white',(11,10):'bright light blue',(8,12):'yellow',(4,12):'white',(1,9):'yellow',(1,5):'bright light blue',(4,3):'yellow',(9,4):'white',(9,9):'yellow',(4,10):'bright light blue'}
    for pos in sprinkles:
        icing.discard(pos)
    cover(ring,icing,4,'tile','bright pink')
    for (x,z),c in sprinkles.items():
        if (x,z) not in cells: continue
        dot=rect(ring,1,1,x,z,4,'plate','bright pink')
        ring.attach('98138',to=dot.stud[0],by=('tube',0),color=c)
    return ring

def build():
    m=Assembly('Big_Smile_Doughnuts')
    rect(m,16,16,0,0,0,'plate','dark bluish gray')
    # Cream kiosk: two broad open serving bays under a continuous striped canopy.
    for b in (1,4):
        rect(m,16,1,0,4,b,color='tan')
        fill(m,10,1,0,11,b,'brick','tan')
        rect(m,1,1,10,11,b,color='white')
        rect(m,2,1,11,11,b,color='dark turquoise')
        rect(m,1,1,13,11,b,color='white')
        rect(m,2,1,14,11,b,color='tan')
        rect(m,1,6,0,5,b,color='tan'); rect(m,1,6,15,5,b,color='tan')
    for x in (0,7,15):
        for b in (7,10,13):
            if x==7 and b==10:
                badge=m.add('87087',pose=move(140,-13*8,80),color='dark turquoise')
                m.attach('3068bp8a',to=badge.open[0],by=('hole',0),orient=spin((1,0,0),90),color='white')
            else: rect(m,1,1,x,4,b,color='dark turquoise')
    for b in (7,10,13):
        fill(m,10,1,0,11,b,'brick','tan')
        rect(m,1,1,10,11,b,color='white')
        if b==7:
            knob=m.add('87087',pose=move(220,-10*8,220)@spin(UP,180),color='dark turquoise')
            m.attach('98138',to=knob.open[0],by=('tube',0),color='pearl gold')
            rect(m,1,1,12,11,b,color='dark turquoise')
        else: rect(m,2,1,11,11,b,color='trans light blue' if b>=10 else 'dark turquoise')
        rect(m,1,1,13,11,b,color='white')
        rect(m,2,1,14,11,b,color='tan')
        rect(m,1,6,0,5,b,color='tan'); rect(m,1,6,15,5,b,color='tan')
    # Counter shelves project into the street; little doughnuts and a cash register.
    for x,w in ((1,6),(8,6)):
        rect(m,w,2,x,3,7,'plate','white')
        rect(m,w,1,x,3,8,'tile','dark turquoise')
    for x in (2,4,9,11):
        tray=rect(m,1,1,x,4,8,'plate','white')
        m.attach('98138p2w',to=tray.stud[0],by=('tube',0),color='tan')
    register=rect(m,2,1,12,4,8,'plate','black')
    m.attach('3039',to=register.stud[0],by=('hole',1),orient=ID,color='black')
    # Roof, with a broad shallow white-and-pink awning and pink fascia.
    rect(m,16,2,0,4,16,'plate','bright pink')
    rect(m,16,2,0,6,16,'plate','bright pink')
    rect(m,16,2,0,8,16,'plate','bright pink')
    rect(m,16,2,0,10,16,'plate','bright pink')
    rect(m,16,8,0,4,17,'plate','white')
    for x in range(16):
        rect(m,1,2,x,2,17,'plate','bright pink' if x%2==0 else 'white')
    # Tie the awning to the roof with alternating long tiles.
    for x in range(16): rect(m,1,3,x,2,18,'tile','bright pink' if x%2==0 else 'white')
    fill(m,16,1,0,11,18,'tile','white')
    # Roof platform spreads the statue load over the walls.
    rect(m,8,4,4,7,18,'plate','dark turquoise')
    # Dark shoes, blue separated legs, white shirt and vivid blue overalls.
    for x in (4,8):
        rect(m,2,3,x,7,19,color='reddish brown')
        for b in (22,25,28): rect(m,2,2,x,8,b,color='blue')
    rect(m,6,1,4,8,31,color='blue')
    rect(m,6,2,4,9,31,color='blue')
    # Front bib and shoulder straps are flush within the shirt.
    for b in (34,37):
        rect(m,6,1,4,9,b,color='white')
        for x in range(4,10): rect(m,1,1,x,10,b,color='blue' if x in (5,8) else 'white')
        rect(m,1,1,4,8,b,color='white'); rect(m,4,1,5,8,b,color='blue'); rect(m,1,1,9,8,b,color='white')
    rect(m,6,1,4,9,40,color='white')
    for x in range(4,10): rect(m,1,1,x,10,40,color='blue' if x in (5,8) else 'white')
    for x,c in ((4,'white'),(5,'blue'),(6,'white'),(7,'white'),(8,'blue'),(9,'white')):
        p=rect(m,1,1,x,8,40,color=c) if c=='white' else m.add('87087',pose=move(x*20,-43*8,8*20),color=c)
        if c=='blue': m.attach('98138',to=p.open[0],by=('tube',0),color='yellow')
    # Bridging plates tie both sleeves into the shoulders.
    rect(m,2,2,2,8,40,color='white'); rect(m,2,2,10,8,40,color='white')
    rect(m,4,2,2,8,43,'plate','white'); rect(m,6,2,6,8,43,'plate','white')
    # Left hand points down; right arm reaches straight above the head.
    for b in (34,37): rect(m,2,2,2,8,b,color='yellow')
    for b in (44,47,50,53,56,59,62,65): rect(m,2,2,10,8,b,color='yellow')
    m.add('11211',pose=move(210,-71*8,160),color='yellow')
    rect(m,2,1,10,9,68,color='yellow')
    # Neck and a large cheerful head.
    rect(m,2,2,6,9,44,'plate','yellow')
    rect(m,6,4,4,7,45,'plate','yellow')
    for b in (46,49,52,55):
        if b == 52:
            rect(m,6,1,4,8,b,color='yellow'); rect(m,6,1,4,10,b,color='yellow')
            fill(m,5,1,5,9,b,'brick','yellow')
            ear=m.add('87087',pose=move(80,-55*8,180)@spin(UP,-90),color='yellow')
            ear_plate=m.attach('6141',to=ear.open[0],by=('tube',0),color='yellow')
            m.attach('98138',to=ear_plate.stud[0],by=('tube',0),color='yellow')
        else:
            fill(m,6,3,4,8,b,'brick','reddish brown' if b==55 else 'yellow')
        if b==49:
            for x in (4,8): rect(m,2,1,x,7,b,color='yellow')
            smile=m.add('11211',pose=move(130,-52*8,140),color='yellow')
            m.attach('3069bp69',to=smile.open[0],by=('hole',0),orient=spin((1,0,0),90),color='yellow')
        elif b==52:
            for x in (4,6,7,9): rect(m,1,1,x,7,b,color='yellow')
            for x in (5,8):
                eye=m.add('87087',pose=move(x*20,-55*8,140),color='yellow')
                disc=m.attach('6141',to=eye.open[0],by=('tube',0),color='white')
                m.attach('98138',to=disc.stud[0],by=('tube',0),color='black')
        else: rect(m,6,1,4,7,b,color='yellow')
    # An asymmetric brown quiff uses broad curved locks.
    rect(m,6,4,4,7,58,'plate','reddish brown')
    rect(m,6,2,4,9,59,color='reddish brown')
    for x in (4,6,8):
        m.add('30602',pose=move((x+.5)*20,-59*8,7.5*20),color='reddish brown')
    # Tall sweep of hair on the left, leaving a low crown on the right.
    rect(m,4,2,4,9,62,'plate','reddish brown')
    for x in (4,6):
        m.add('30602',pose=move((x+.5)*20,-63*8,9.5*20)@spin(UP,180),color='reddish brown')
    # Dock the huge vertical doughnut to the front of the raised palm.
    ring=doughnut()
    # Local underside at x=9,z=0 is centered on the palm's left side stud.
    # Rotate local +Z upward; the ring's studs face the street (-Z).
    m.add(ring,pose=move(20,-71*8+10,150)@spin((1,0,0),90))
    # Paving strips and two planted verge corners keep the little shop grounded.
    for x in (0,4,8,12): rect(m,4,2,x,0,1,'tile','light bluish gray')
    for x in (0,14):
        planter=rect(m,2,2,x,13,1,color='dark turquoise')
        m.attach('3741a',to=planter.stud[0],by=('tube',0),color='green')
    return m

if __name__=='__main__':
    model=build()
    check(model)
    assert len(parts(model)) <= 400
    out = Path(__file__).resolve().parent
    model.write(out / 'model.mpd')
    view(model,out / 'preview.png',az=25,el=15,width=1400,height=1400)
    view(model,out / 'back.png',az=210,el=18,width=1400,height=1400)
