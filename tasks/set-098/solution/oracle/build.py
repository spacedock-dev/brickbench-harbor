"""The Serpent Vault: an 885-piece Egyptian chamber display set."""
from pathlib import Path
from brickagent import Assembly, ID, UP, move, spin, check, view, measure
import random

GOLD='pearl gold'

def rect(a, stem, x, z, bottom, color, angle=0, h=None):
    if h is None: h=measure(stem)[1][1]
    return a.add(stem, pose=move(x*20,bottom-h,z*20) @ spin(UP,angle), color=color)

def figure(label, woman=False, gold=False, cling_angle=215):
    a=Assembly(label)
    c=GOLD if gold else ('white' if woman else 'dark brown')
    hips=a.add('36036' if woman else '3815b',color=c)
    legs=[]
    if not woman:
        for s,i in [('3816c',0),('3817c',1)]:
            legs.append(a.attach(s,to=hips.hinge[i],by=('hinge',0),color=c))
    torso=a.attach('973' if gold or woman else '973pa7',to=hips.fixed[1],by=('fixed',0),color=GOLD if gold else ('white' if woman else 'reddish brown'))
    hands=[]
    for s,i,yaw in [('3818',0,235 if not woman else cling_angle),('3819',1,180 if gold else (285 if not woman else 210))]:
        arm=a.attach(s,to=torso.hinge[i],by=('hinge',0),yaw=yaw,color=GOLD if gold else ('white' if woman else 'reddish brown'))
        hands.append(a.attach('3820',to=arm.hinge[1],by=('hinge',0),color=GOLD if gold else 'yellow'))
    head=a.attach('3626b' if gold else ('3626bpq3' if woman else '3626cpq0'),to=torso.pin[0],by=('socket',0),slide=3 if gold else 0,color=GOLD if gold else 'yellow')
    if gold:
        a.attach('93250',to=torso.fixed[2],by=('fixed',1),color=GOLD)
    else:
        a.attach('12890' if woman else '61506',to=head.open[0],by=('tube' if woman else 'hole',0),color='dark brown' if woman else 'reddish brown')
    if not woman and not gold:
        torch=a.attach('64644',to=hands[0].clip[0],by=('bar',0),color='dark brown',flip=False)
        a.attach('37775',to=torch.clip[0],by=('bar',0),color='trans orange',orient=torch.pose)
    return a, (hips.hole[0] if woman else legs[0].hole[2]), hands

def guardian():
    a=Assembly('Colossal jackal guardian')
    # Each local stud sits on the half-stud grid; plinth is eight by six.
    for z in [-2,0,2]: rect(a,'3007',0,z,0,'dark tan')
    for z in [-2,0,2]: rect(a,'3034',0,z,-24,GOLD)
    # Long feet, tall separate legs.
    for x in [-2,2]:
        rect(a,'3003',x,-1,-32,'black')
        rect(a,'3003',x,1,-32,'black')
        for j in range(4): rect(a,'3003',x,1,-56-24*j,'black')
    # Skirt, belt and tapering abdomen.
    for z in [0,2]: rect(a,'3001',0,z,-152,'black')
    for z in [0,2]: rect(a,'3020',0,z,-176,GOLD)
    for j in range(2):
        rect(a,'3001',0,2,-184-24*j,'black')
        if j==0: rect(a,'3001',0,0,-184,'black')
        else:
            rect(a,'3004',0,.5,-208,'black')
            for x in [-1.5,-.5,.5,1.5]:
                mount=rect(a,'87087',x,-.5,-208,'black')
                a.attach('98138',to=mount.open[0],by=('tube',0),color=GOLD)
    # Broad shoulders with downward arms.
    for z in [0,2]: rect(a,'3007',0,z,-232,'black')
    for x in [-3,3]:
        for j in range(3): rect(a,'3003',x,0,-232+24*(j+1),'black')
        # wrist bands fitted onto the upper arm
        rect(a,'3022',x,0,-256,GOLD)
    for z in [0,2]: rect(a,'3020',0,z,-256,GOLD)
    for z in [0,2]: rect(a,'3001',0,z,-264,'black')
    # Neck and broad jackal skull.
    rect(a,'3003',0,1,-288,'black')
    for z in [0,2]: rect(a,'3020',0,z,-312,'black')
    rect(a,'3001',0,2,-320,'black')
    rect(a,'3004',0,.5,-320,'black')
    for x in [-1.5,-.5,.5,1.5]:
        if abs(x)>1:
            eye=rect(a,'87087',x,-.5,-320,'black')
            a.attach('98138',to=eye.open[0],by=('tube',0),color=GOLD)
        else: rect(a,'3005',x,-.5,-320,'black')
    # muzzle projects towards the front, with nose and cheek slopes
    rect(a,'3003',0,-2,-320,'black')
    rect(a,'3020',0,-1,-344,'black',90)
    rect(a,'3068b',0,-2,-352,'black')
    for x in [-1,1]:
        rect(a,'3039',x,.5,-352,'black')
    for x in [-1.5,1.5]:
        eye=rect(a,'87087',x,1.5,-344,'black',angle=90 if x<0 else -90)
        a.attach('6141',to=eye.open[0],by=('tube',0),color=GOLD)
        rect(a,'3005',x,2.5,-344,'black')
    rect(a,'3020',0,2,-368,'black')
    # High pointed ears; tall slopes are unmistakable in silhouette.
    for x in [-1.5,1.5]: rect(a,'4460b',x,2.5,-376,'black',angle=180)
    for x in [-1.5,1.5]: rect(a,'54200',x,2.5,-448,'black',180)
    return a

def build():
    """Return the complete, physically connected chamber assembly."""
    rng=random.Random(17)
    a=Assembly('The Serpent Vault')
    # Six base sections, bound together by the staggered paving layer.
    for x in [7.5,23.5,39.5]:
        for z in [7.5,23.5]: rect(a,'91405',x,z,8,'black')
    for z in [0.5,30.5]:
        for x in range(0,48,4): rect(a,'3001',x+1.5,z,32,'black')
    for x in [0.5,46.5]:
        for z in range(2,30,4): rect(a,'3001',x,z+1.5,32,'black',90)
    # 4x8 slabs shifted across every base seam.
    for z in [1.5,5.5,9.5,13.5,17.5,21.5,25.5,29.5]:
        for x in [3.5,11.5,19.5,27.5,35.5,43.5]:
            rect(a,'3035',x,z,0,rng.choice(['tan','tan','dark tan']))
    # Front display border, contrasting with the ancient chamber interior.
    for x in range(0,48,2):
        for z in [0]: rect(a,'3069b',x+.5,z,-8,'dark tan')
    for z in range(1,21,2):
        for x in [0,47]: rect(a,'3069b',x,z+.5,-8,'dark tan',90)
    # Rear masonry wall, bonded courses and lapis/gold frieze.
    for j in range(10):
        if j%2:
            for x in [.5,46.5]: rect(a,'3003',x,30.5,-8-24*j,'tan')
            centers=[x+3.5 for x in range(0,44,4)]
        else: centers=[x+1.5 for x in range(0,48,4)]
        for x in centers:
            rect(a,'3001',x,30.5,-8-24*j,rng.choice(['tan','tan','dark tan']))
    for x in range(0,48,4):
        rect(a,'3020',x+1.5,30.5,-248,GOLD)
        rect(a,'3001',x+1.5,30.5,-256,'dark blue')
        rect(a,'3020',x+1.5,30.5,-280,GOLD)
        rect(a,'3068b',x+.5,30.5,-288,'tan')
        rect(a,'3068b',x+2.5,30.5,-288,'tan')
    # Recessed hieroglyph tablets and projecting masonry pilasters.
    for x in [3.5,15.5,31.5,43.5]:
        for j in range(11): rect(a,'3003',x,28.5,-8-24*j,'tan')
        rect(a,'3022',x,28.5,-272,'tan')
        rect(a,'3022',x,28.5,-280,'tan')
        rect(a,'3020',x,28.5,-288,'dark tan')
        rect(a,'3068b',x-1,27.5,-296,GOLD)
        rect(a,'3068b',x+1,27.5,-296,GOLD)
        for k,s in enumerate(['87544dq0','87544dq1']):
            rect(a,'3004',x-1+2*k,27,-8,'tan')
            rect(a,'3004',x-1+2*k,27,-32,'tan')
            rect(a,s,x-1+2*k,27,-56,'tan',angle=180)
    # Cutaway side walls descend towards the viewing edge.
    for x in [0.5,46.5]:
        for z in [22.5,26.5]:
            for j in range(5 if z<25 else 8): rect(a,'3001',x,z,-8-24*j,'tan',90)
    # Two huge black guardians flank the sacred chest.
    statue=guardian()
    a.add(statue,pose=move(10.5*20,-8,21.5*20))
    a.add(statue,pose=move(36.5*20,-8,21.5*20))
    # Altar stair and gold chest: long low body with raised lid rim.
    for z in [14.5,16.5,18.5]:
        for x in [19.5,23.5,27.5]: rect(a,'3001',x,z,-8,'dark tan')
    for z in [15.5,17.5]:
        for x in [19.5,23.5,27.5]: rect(a,'3020',x,z,-32,'tan')
    for x in [19,28]:
        for z in [15,18]: rect(a,'3062b',x,z,-40,GOLD)
    rect(a,'3035',21.5,16.5,-64,GOLD)
    rect(a,'3031',27.5,16.5,-64,GOLD)
    for j in range(2):
        for x in [19.5,23.5,27.5]: rect(a,'3001',x,17.5,-72-24*j,GOLD)
        if j==0:
            for x in [19.5,23.5,27.5]: rect(a,'3001',x,15.5,-72,GOLD)
        else:
            for x in range(18,30,2): rect(a,'3004',x+.5,16,-96,GOLD)
            for x in range(18,30):
                mount=rect(a,'87087',x,15,-96,GOLD)
                if x in [19,28]:
                    spacer=a.attach('6141',to=mount.open[0],by=('tube',0),color=GOLD)
                    ring=a.attach('4081b',to=spacer.stud[0],by=('hole',0),color=GOLD)
                    if x==19:
                        a.attach('30219',to=ring.clip[0],by=('bar',0),orient=spin(UP,-90),color=GOLD)
                else:
                    a.attach('98138',to=mount.open[0],by=('tube',0),color=GOLD)
    rect(a,'3035',21.5,16.5,-120,GOLD)
    rect(a,'3031',27.5,16.5,-120,GOLD)
    # Golden lid tiles leave mount points for the facing winged effigies.
    for x in range(18,30):
        for z in range(15,19):
            if (x,z) not in [(19,16),(19,17),(28,16),(28,17)]:
                rect(a,'3070b',x,z,-128,GOLD)
    for x,ang in [(19,90),(28,-90)]:
        fig,foot,_=figure('Winged gold effigy',gold=True)
        # native foot connector offset x=-10,z=-1.25, total figure height60.
        top=rect(a,'3794b',x,16.5,-128,GOLD,90)
        a.attach(fig,to=top.open[0],by=foot,orient=spin(UP,ang))
    # Refuge block, on the front left, with worn contrasting courses.
    for j in range(9):
        for z in [6.5,8.5]:
            if j%2:
                for x in [4.5,10.5]: rect(a,'3003',x,z,-8-24*j,'light bluish gray')
                rect(a,'3001',7.5,z,-8-24*j,'dark tan')
            else:
                for x in [5.5,9.5]: rect(a,'3001',x,z,-8-24*j,rng.choice(['light bluish gray','dark tan']))
    for z in [6.5,8.5]:
        for x in [5.5,9.5]: rect(a,'3020',x,z,-224,'light bluish gray')
    man,foot,_=figure('Torch-bearing adventurer')
    support=rect(a,'3022',7.5,7.5,-232,'light bluish gray')
    a.attach(man,to=support.stud[0],by=foot,orient=ID)
    # Ladder rail clips are mounted on a small carved stone foot.
    for j in range(2): mount=rect(a,'3005',14,7,-8-24*j,'dark tan')
    clip=rect(a,'4085c',14,7,-56,'dark brown',90)
    ladder=a.attach('11299',to=clip.clip[0],by=('bar',1),orient=spin(UP,90)@spin((0,0,1),90),slide=112,color='reddish brown')
    woman,_,hands=figure('Woman clinging to the ladder',woman=True,cling_angle=225)
    a.attach(woman,to=ladder.bar[0],by=hands[0].clip[0],yaw=0,slide=35)
    # Cobra carpet. Keep the architecture footprints and staging block clear.
    for x in range(2,46,2):
        snake_yaw=180 if x%6==0 else 0
        for z in [3,8,13,18,23]:
            if (3<=x<=18 and z<=10) or (6<=x<=15 and 17<=z<=26) or (32<=x<=41 and 17<=z<=26) or (17<=x<=30 and 12<=z<=20): continue
            rect(a,'98136',x,z+(1 if snake_yaw else 0),-8,rng.choice(['black','dark green','olive green','reddish brown','dark tan']),angle=snake_yaw,h=0)
    for x in [4,6,8,10,12,14]:
        rect(a,'98136',x,4,-8,rng.choice(['black','dark green','olive green','reddish brown']),180,h=0)
    rect(a,'98136',12,9,-8,'black',180,h=0)
    # Scattered floor masonry between the winding snakes.
    for x in range(3,46,4):
        for z in [1.5,6.5,11.5]:
            if 3<=x<=16 and 4<=z<=10: continue
            rect(a,'3069b',x,z,-8,rng.choice(['tan','dark tan']),90)
    return a

if __name__=='__main__':
    model=build()
    check(model)
    output = Path(__file__).resolve().parent
    model.write(output / 'model.mpd')
    view(model, output / 'preview.png', az=25, el=25, width=1800, height=1300)
