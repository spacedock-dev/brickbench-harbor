"""A smiling stick person meeting a miniature electric train."""
from pathlib import Path

from brickagent import Assembly, ID, UP, at, move, spin, check, view

WHITE = 'white'
GRAY = 'light bluish gray'
DARK = 'dark bluish gray'
BLACK = 'black'
FACE = spin((1, 0, 0), 90)
TURN = spin(UP, 90)
FRONT = spin(UP, -90)


def build():
    """Return the complete 120-piece display, with both subjects fixed to its base."""
    m = Assembly('The little railway')
    # Two staggered layers make the entire narrow plinth one connected build.
    m.add('3036', pose=at(x=-4), color=BLACK)
    m.add('3036', pose=at(x=4), color=BLACK)
    deck = []
    for x in (-120, -40, 40, 120):
        p = m.add('3032', pose=move(x,-8,0)@TURN, color=DARK)
        deck.append(p)
    def top(x,z):
        return min((c for p in deck for c in p.stud), key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)

    # Sleepers and two uninterrupted steel rails. The front length is left open.
    ties = []
    for x in range(-70,151,20):
        ties.append(m.attach('3710', to=top(x,-10), by=('hole',0), orient=TURN, color=BLACK))
    def tie_stud(x,z):
        return min((c for p in ties for c in p.stud), key=lambda c:(c.at[0]-x)**2+(c.at[2]-z)**2)
    for z in (-10,50):
        m.attach('6636', to=tie_stud(-70,z), by=('hole',0), orient=ID, color=GRAY)
        m.attach('6636', to=tie_stud(50,z), by=('hole',0), orient=ID, color=GRAY)

    # Two concealed studded pedestals fix the train permanently to the track.
    holders=[]
    for x in (-10,90):
        p=m.attach('3022', to=tie_stud(x,10), by=('hole',0), orient=ID, color=BLACK)
        p=m.attach('3022', to=p.stud[0], by=('hole',0), orient=ID, color=BLACK)
        h=m.attach('4600', to=p.stud[0], by=('hole',0), orient=TURN, color=BLACK)
        holders.append(h)
        for i in (0,1):
            m.attach('4624', to=h.hinge[i], by=('hinge',0), color=BLACK)
    chassis=m.attach('3034', to=holders[0].stud.near((-10,-40,10)), by=('hole',2), orient=ID, color=DARK)
    def chassis_stud(x,z): return chassis.stud.near((x,-48,z))
    front=m.attach('11211',to=chassis_stud(-30,30),by=('hole',0),orient=FRONT,color=GRAY)
    m.attach('3001',to=chassis_stud(-10,10),by=('hole',0),orient=ID,color=GRAY)
    m.attach('3003',to=chassis_stud(70,10),by=('hole',0),orient=ID,color=GRAY)
    m.attach('3004',to=chassis_stud(110,10),by=('hole',0),orient=TURN,color=GRAY)
    for c in front.open:
        m.attach('6141',to=c,by=('tube',0),color='trans clear')
    # Dark glazing with crisp gray pillars.
    # Coordinates here are exactly the seated stud grid on the lower body.
    cab=m.add('11211',pose=move(-30,-96,20)@FRONT,color=GRAY)
    for x,stem,col in [(0,'3003',BLACK),(30,'3004',GRAY),(60,'3003',BLACK),(90,'3004',GRAY),(110,'3004',GRAY)]:
        m.add(stem,pose=move(x,-96,20)@(TURN if stem=='3004' else ID),color=col)
    m.attach('3069b',to=cab.open[0],by=('hole',0),orient=FRONT@FACE,color=BLACK)
    roof=m.attach('3034',to=cab.stud.near((-30,-96,10)),by=('hole',0),orient=ID,color=GRAY)
    for x in (-20,20,60,100):
        if x==60:
            for z in (10,30):
                m.attach('2412b',to=roof.stud.near((50,-104,z)),by=('hole',0),orient=ID,color=DARK)
        else:
            m.attach('3068b',to=roof.stud.near((x-10,-104,10)),by=('hole',0),orient=ID,color=GRAY)

    # Slender bars make the figure a true stick silhouette.
    leg_tops=[]
    for x in (-130,-90):
        foot=m.attach('3023',to=top(x,-30),by=('hole',0),orient=TURN,color=WHITE)
        m.attach('98138',to=foot.stud[1],by=('tube',0),color=WHITE)
        shoe=m.attach('85861',to=foot.stud[0],by=('tube',0),color=WHITE)
        leg=m.attach('87994',to=shoe.open[0],by=('post',1),orient=ID,color=WHITE)
        leg_tops.append(m.attach('11090',to=leg.bar[0],by=('clip',1),orient=TURN,slide=25,color=WHITE))
    hip_bar=m.attach('87994',to=leg_tops[0].clip[0],by=('bar',0),orient=spin((0,0,1),90),slide=20,color=WHITE)
    hub=m.attach('11090',to=hip_bar.bar[0],by=('clip',0),orient=TURN@spin((0,0,1),180),color=WHITE)
    body=m.attach('87994',to=hub.clip[1],by=('bar',0),orient=ID,slide=-26,color=WHITE)
    shoulders=m.attach('4733',to=body.bar[0],by=('clip',0),orient=ID,slide=26,color=WHITE)
    for side,conn in [(-1,1),(1,4)]:
        socket=m.attach('15712',to=shoulders.open[conn],by=('hole',0),orient=spin((0,0,1),side*90),color=WHITE)
        arm=m.attach('23443',to=socket.clip[0],by=('bar',0),orient=spin((0,0,1),side*150),color=WHITE)
        m.attach('87994',to=arm.clip[0],by=('bar',0),orient=spin((0,0,1),-side*30),slide=26,color=WHITE)
    spacer=m.attach('6141',to=shoulders.open[2],by=('tube',0),color=WHITE)
    head=m.attach('60474',to=spacer.stud[0],by=('tube',3),orient=FACE,color=WHITE)
    # Two printed tiles form the eyes and smile within a circular white head.
    m.attach('3069bpx8',to=head.stud[4],by=('hole',0),orient=FACE,color=WHITE)
    m.attach('3069bp69',to=head.stud[3],by=('hole',0),orient=FACE,color=WHITE)

    # Smooth paving keeps attention on the white silhouette and little train.
    # Only cover unused base studs; the remaining sleepers stay clearly visible.
    for x in range(-150,151,20):
        for z in (-50,-30):
            if x in (-130,-90) and z==-30: continue
            m.attach('3070b',to=top(x,z),by=('hole',0),color=DARK)
    for x in (-150,-130,-110,-90):
        for z in (-10,10,30,50):
            if x in (-130,-90) and z==-10: continue
            m.attach('3070b',to=top(x,z),by=('hole',0),color=DARK)
    return m


if __name__ == '__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=-25, el=20)
    view(model, output / 'back.png', az=155, el=20)
