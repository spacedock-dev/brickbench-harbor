"""Skull Rock Watch: a brick-built pirate keeping watch over the breakers."""
from brickagent import Assembly, ID, UP, move, spin, check, view


def build():
    m = Assembly('Skull Rock Watch')
    # A connected grass-and-stone island, with three ocean plates at its shore.
    ground = m.add('3028', pose=move(0, 0, -20), color='bright green')
    sea = [m.add('3031', pose=move(x, 0, 80), color='blue') for x in (-80,0,80)]
    rock = m.attach('3029', to=ground.stud.near((-110,0,-50)), by=('hole',0), orient=ID, color='dark bluish gray')
    # Shore plates bridge the land and ocean into a single foundation.
    shore=[]
    for x in (-80,0,80):
        p=m.attach('3020', to=ground.stud.near((x-30,0,30)), by=('hole',0), orient=ID, color='medium azure')
        shore.append(p)
    # Four broad rock shoes spread the tower's load over the island.
    feet=[]
    for x,z in [(-40,-40),(40,-40),(-40,0),(40,0)]:
        b=m.attach('3003', to=rock.stud.near((x-10,-8,z-10)), by=('hole',0), orient=ID, color='dark tan')
        feet.append(b)
    middle=m.attach('3001',to=rock.stud.near((10,-8,-50)),by=('hole',0),orient=spin(UP,90),color='dark bluish gray')
    pebble=m.attach('3004',to=middle.stud[3],by=('hole',0),orient=ID,color='dark bluish gray')
    m.attach('14769',to=pebble.stud[0],by=('hole',0),orient=ID,color='dark bluish gray')
    # Weathered timber piles: all four remain visibly separate below the deck.
    tops=[]
    for foot,zfront in zip(feet,[False,False,True,True]):
        c=foot.stud[1 if zfront else 0]
        for stem,col in [('30136','dark orange'),('3004','medium nougat'),('3004','tan'),('3004','medium nougat'),('30136','dark orange')]:
            b=m.attach(stem,to=c,by=('hole',0),orient=ID,color=col)
            c=b.stud[0]
        tops.append(b)
    # Two grey tie beams and six-stud-wide wooden floor.
    beams=[]
    for p in (tops[0],tops[2]):
        b=m.attach('3034',to=p.stud[0],by=('hole',2),orient=ID,color='light bluish gray')
        beams.append(b)
    deck=[]
    for bi,beam in enumerate(beams):
        p=m.attach('3795',to=beam.stud[2],by=('hole',bi),orient=ID,color='reddish brown')
        deck.append(p)
    # These planks complete the cantilever at the front of the platform.
    d0=m.attach('3020',to=beams[1].stud[3],by=('hole',0),orient=ID,color='tan')
    # Offset by one stud in depth; exact grid placement joins the underside beam.
    # Additional 2x2 closes the right-hand end of the plank strip.
    d1=m.add('3022',pose=move(40,deck[0].stud[0].at[1],40),color='tan')
    # Railings in reddish brown, with open access at the ladder.
    railings=[]
    for p,x in [(deck[0],-50),(deck[0],50)]:
        railings.append(m.attach('15207',to=p.stud.near((x, -999,-50)),by=('hole',0),orient=spin(UP,90),color='reddish brown'))
    # Decorative rock faces and beach ledges.
    for x,z in [(-90,-30),(70,-30),(-90,10),(70,10)]:
        b=m.attach('3676',to=rock.stud.near((x,-8,z)),by=('hole',0),orient=ID,color='dark bluish gray')
        cap=m.attach('3004' if z == -30 else '85080',to=b.open[0],by=('hole',0),orient=ID,color='light bluish gray')
        if z == -30:
            m.attach('4727',to=cap.stud[0 if x < 0 else 1],by=('tube',0),color='bright green')
    # A few exposed ledges, vegetation and foam make the coast legible.
    for x in (-90,90):
        p=m.attach('3622',to=ground.stud.near((x-20,0,-70)),by=('hole',0),orient=ID,color='tan')
    for x in (-90,10,90):
        s=sea[(x+90)//80 if x!=10 else 1]
        m.attach('3069b',to=s.stud.near((x,0,110)),by=('hole',0),orient=ID,color='white')
    # Pirate, intentionally built as a small expressive brick character.
    fig=Assembly('Captain Flint - brick-built lookout')
    boot=fig.add('3004',pose=move(-10,0,0)@spin(UP,90),color='black')
    boot2=fig.add('3004',pose=move(10,0,0)@spin(UP,90),color='black')
    legs=[]
    for bootp in (boot,boot2):
        legs.append(fig.attach('3004',to=bootp.stud[0],by=('hole',0),orient=spin(UP,90),color='dark blue'))
    hips=fig.attach('3003',to=legs[0].stud[0],by=('hole',0),orient=ID,color='dark red')
    coat=fig.attach('3001',to=hips.stud[0],by=('hole',2),orient=ID,color='red')
    head=fig.attach('30414',to=coat.stud[0],by=('hole',0),orient=ID,color='tan')
    fig.attach('98138p07',to=head.open[2],by=('tube',0),color='white')
    fig.attach('3040b',to=head.open[1],by=('hole',0),color='black')
    brim=fig.attach('2456',to=head.stud[0],by=('hole',2),orient=ID,color='black')
    crown=fig.attach('3002',to=brim.stud[2],by=('hole',0),orient=ID,color='black')
    # A raised hand supports the long bronze telescope at eye level.
    hand=fig.attach('3005',to=head.open[3],by=('hole',0),color='yellow')
    tube=hand.stud[0]
    for stem,col in [('3062b','reddish brown'),('3062b','reddish brown'),('3062b','dark orange'),('6141','dark bluish gray')]:
        scope=fig.attach(stem,to=tube,by=('tube',0),color=col)
        tube=(scope.open[0] if stem=='3062b' else scope.stud[0])
    # Place his boots on the deck, facing the ocean in +Z after a half turn.
    pirate=m.attach(fig,to=deck[1].stud.near((10,-999,10)),by=boot.hole[0],orient=spin(UP,180))
    # Mast at the back corner; the black streamer rises above the pirate's hat.
    pole=m.attach('3062b',to=d1.stud.near((50,-999,50)),by=('tube',0),orient=ID,color='dark orange')
    for _ in range(2):
        pole=m.attach('3062b',to=pole.open[0],by=('tube',0),orient=ID,color='dark orange')
    mast=m.attach('3957b',to=pole.open[0],by=('tube',0),orient=ID,color='light bluish gray')
    clasp=m.attach('61252',to=mast.bar[0],by=('clip',0),orient=spin((0,0,1),90),color='light bluish gray')
    carrier=m.attach('47905',to=clasp.stud[0],by=('hole',0),orient=spin((0,0,1),90)@spin(UP,-90),color='black')
    flag_left=m.attach('3002',to=carrier.open[0],by=('hole',0),orient=ID,color='black')
    bridge=m.attach('2456',to=flag_left.stud[0],by=('hole',0),orient=ID,color='black')
    flag_right=m.add('3002',pose=move(flag_left.stud[0].at[0]+80,flag_left.stud[0].at[1],flag_left.stud[0].at[2]+10),color='black')
    flag_tops=[]
    for idx in (0,6):
        flag_tops.append(m.attach('3002',to=bridge.stud[idx],by=('hole',0),orient=ID,color='black'))
    # White skull against the black flag: eye sockets over a little studded jaw.
    skull=m.attach('44728',to=flag_tops[0].stud[5],by=('hole',0),orient=spin(UP,180),color='white')
    for i in (0,1):
        m.attach('98138p07',to=skull.open[i],by=('tube',0),color='white')
    # Ladder: two thin side rails, four brown rungs, and timber rail covers.
    ladder=Assembly('four-rung timber ladder')
    rails=[]
    for x in (-30,30):
        rails.append(ladder.add('3460',pose=move(x,0,0)@spin(UP,90),color='medium azure'))
    for i in (0,2,4,6):
        r=ladder.attach('3010',to=rails[0].stud[i],by=('hole',0),orient=ID,color='reddish brown')
    for i in (1,3,5,7):
        for rail in rails:
            ladder.attach('3005',to=rail.stud[i],by=('hole',0),orient=ID,color='medium nougat')
    # A side-stud keeper connects the ladder to the platform, with its rungs outwards.
    keeper=m.attach('47905',to=d0.stud.near((-30,-999,50)),by=('hole',0),orient=ID,color='black')
    m.attach(ladder,to=keeper.open[1],by=rails[0].hole[0],orient=spin((1,0,0),-90),color='reddish brown')
    return m

if __name__ == '__main__':
    model=build()
    check(model)
    model.write('/work/model.mpd')
    view(model,'/work/preview.png',az=210,el=23)
