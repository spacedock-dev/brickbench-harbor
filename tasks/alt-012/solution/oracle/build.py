"""Tidefinder: a retro camper and a quiet fireside surf campsite."""

from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view


def camper():
    a = Assembly('Tidefinder camper')
    def p(stem, col, x, y, z, turn=0):
        return a.add(stem, color=col, pose=move(x,y,z) @ spin(UP,turn))
    p('3029','dark bluish gray',0,-46,0,90)
    for z in (-70,70):
        axle = p('2926','black',0,-38,z)
        for i in range(2):
            rim = a.attach('6014b', to=axle.hinge[i], by=('hinge',0), color='yellow')
            a.attach('87697', to=rim.fixed[0], by=('fixed',0), color='black')
    # Low azure coachwork, continuous belt, and a white glazed cabin.
    for z in (-100,100):
        p('3001','medium azure',0,-70,z)
    for x in (-30,30):
        for z in (-40,40): p('3010','medium azure',x,-70,z,90)
        p('3460','medium azure',x,-78,0,90)
    p('3020','medium azure',0,-78,-100)
    p('3710','blue',0,-78,90)
    brackets=[]
    for x in (-20,20):
        bracket = p('44728','white',x,-78,110,180)
        brackets.append(bracket)
        a.attach('6141',to=bracket.open[0],by=('tube',0),color='trans orange')
    a.attach('2431',to=brackets[0].open[2],by=('hole',1),
             color='light bluish gray',orient=spin((1,0,0),-90))
    p('60598','white',0,-150,-100)
    for x in (-20,20):
        p('3004','white',x,-102,110)
        p('3065','trans clear',x,-126,110)
        p('3039','trans clear',x,-150,90,180)
    for x in (-30,30):
        p('60593','tan',x,-150,-60,90)
        p('2877','white',x,-102,-20,90)
        p('60592','white',x,-150,-20,90)
        p('90195','light bluish gray',x,-150,20,90)
        knob=p('47905','black',x,-102,10,90 if x==30 else -90)
        a.attach('6141',to=knob.open[0],by=('tube',0),color='dark bluish gray')
        p('3005','white',x,-102,30)
        p('87544','trans clear',x,-150,60,90)
    # Roof and rounded end caps.
    for x in (-20,20): p('3034','light bluish gray',x,-158,-40,90)
    p('3031','blue',0,-158,80)
    for x in (-20,20):
        p('6215','white',x,-182,-100,90)
        p('6215','white',x,-182,100,-90)
    p('2431','light bluish gray',-30,-166,0,90)
    for z in (-30,30): p('3005','white',10,-182,z)
    board=Assembly('Sunbreak surfboard')
    board.add('3666',color='medium azure',pose=spin(UP,90))
    for z in (-30,-10,10):
        board.add('3069b',color='white',pose=move(0,-8,z))
    for z in (-50,30,50):
        board.add('54200',color='medium azure',pose=move(0,0,z) @ spin(UP,180 if z<0 else 0))
    a.add(board,pose=move(10,-190,0))
    return a


def seated_camper():
    a=Assembly('Camper on fallen log')
    def p(stem,col,x,y,z,turn=0):
        return a.add(stem,color=col,pose=move(x,y,z) @ spin(UP,turn))
    for z in (-10,10):
        for x in (-40,0,40): p('30136','dark orange',x,-24,z)
    # Boots, bent knees, and a seated hip row supported by the log.
    for x in (-10,10):
        p('3004','black',x,-24,-40,90)
        p('3004','dark blue',x,-48,-20,90)
    p('3004','dark blue',0,-48,10)
    p('3003','bright pink',0,-72,0)
    for x in (-30,30):
        p('3005','medium nougat',x,-48,-10)
        p('3005','bright pink',x,-72,-10)
    p('3022','tan',0,-80,0)
    for x in (-10,10):
        face=p('4070','green',x,-104,-10)
        a.attach('98138p07',to=face.open[0],by=('tube',0),color='white')
        p('3005','medium nougat',x,-104,10)
    p('3068b','dark tan',0,-112,0)
    return a


def campfire():
    a=Assembly('Campfire and stone hearth')
    def p(stem,col,x,y,z,turn=0):
        return a.add(stem,color=col,pose=move(x,y,z) @ spin(UP,turn))
    p('3031','bright green',0,-8,0)
    for x in (-30,30):
        for z in (-30,30): p('3005','light bluish gray',x,-32,z)
    for z in (-30,30): p('30136','dark orange',0,-32,z)
    p('3003','dark red',0,-32,0)
    glow=p('3941','trans orange',0,-56,0)
    for i in (0,1,2):
        flame=a.attach('59900',to=glow.stud[i],by=('tube',0),color='trans orange',orient=ID)
        if i==1:
            tip=a.attach('6141',to=flame.open[0],by=('tube',0),color='trans orange')
            a.attach('54200',to=tip.stud[0],by=('hole',0),color='trans red',orient=spin(UP,90))
        elif i==2:
            a.attach('54200',to=flame.open[0],by=('hole',0),color='trans red',orient=spin(UP,180))
    a.attach('54200',to=glow.stud[3],by=('hole',0),color='trans red',orient=ID)
    return a


def build():
    scene=Assembly('Tidefinder - fireside surf camp')
    base=scene.add('91405',color='bright green')
    # Four smooth parking pads let all tyres meet the same level.
    for x in (-100,-20):
        for z in (-80,80):
            scene.add('87079',color='light bluish gray',pose=move(x,-8,z))
    scene.add(camper(),pose=move(-70,0,0))
    scene.add(seated_camper(),pose=move(40,0,-20) @ spin(UP,90))
    scene.add(campfire(),pose=move(100,0,100))
    for x,z in ((90,-110),(130,-50),(-110,130)):
        leaves=scene.attach('4727',to=base.stud.near((x,0,z)),by=('tube',0),color='bright green',orient=ID)
        scene.attach('33291',to=leaves.open[0],by=('tube',0),color='bright light orange')
    # A short sandy trail leads around the passenger side.
    for x,z in ((40,-100),(80,-80),(120,0)):
        scene.add('3068b',color='dark tan',pose=move(x,-8,z))
    return scene


if __name__ == '__main__':
    model=build()
    check(model)
    destination = Path(__file__).resolve().parent
    model.write(destination / 'model.mpd')
    view(model, destination / 'preview.png', az=35, el=28)
