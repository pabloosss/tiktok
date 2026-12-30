"""Rogaty olbrzym. Parametry ruchu są niezależne od przebiegu filmu."""
from math import degrees, atan2, hypot, cos, sin, pi
from .model import box,ball,rod,cyl,cone,group,point
from .actors_r6 import _strand

sides=(-1,1)
midnight='#171729'
metal='#48506b'
iron='#252944'
silver='#a7bed3'
gold='#ffb657'
rose='#d7224f'
pale='#fff3c9'
stone='#535677'
shadow='#343855'
ruby='#ff1435!'

def clip(a):return min(1.,max(0.,a))

def ease(t,a=0,b=1):
    f=clip((t-a)/(b-a));return f*f*(3-2*f)

def swing(t,a,b):return sin(pi*clip((t-a)/(b-a)))

def _sigil(x,y,z,r,fire=ruby):
    with group((x,y,z),scale=r):
        for size,c,depth in ((1.38,midnight,0),(1.19,gold,.09),(.99,iron,.16),(.51,fire,.23)):
            box((0,0,depth),(size*.87,size*.87,.15),c,.04,(0,0,45))
        for s in sides:
            for j in range(3):
                box((s*(.87+.09*j),-.17+.196*j,.02),(1.15,.119,.105),gold,.03,(0,0,s*21))
        ball((-.058,.095,.33),(.081,.167,.04),'#fffce2!',(0,0,-38))

def _limb(a,b,w,d,color):
    x,y,z=(v-u for u,v in zip(a,b))
    h=hypot(x,y)
    mid=tuple((u+v)*.5 for u,v in zip(a,b))
    box(mid,(w,hypot(h,z)+.24,d),color,.113,(degrees(atan2(z,h)),0,degrees(atan2(-x,y))))

def _chain(t,x,y,z,s,floor):
    # Alternating links, free to sway under each manacle.
    with group((x,y,z),(8*cos(4*t),0,s*(6+9*sin(2.4*t+2*s)))):
        for j in range(7):
            drop=min(.245*j,max(.15,y-floor-.144))
            run=.245*j-drop
            with group((s*run*.73,-drop,run*.63),(0,(-19 if j%2 else 55)*s,j*2.2*s+72*s*ease(run,0,.21))):
                for k in sides:
                    rod((.109*k,-.079,0),(.109*k,.079,0),.038,'#92a2ba')
                    for l in sides:
                        rod((.109*k,.079*l,0),(0,.169*l,0),.038,'#8293ac')

def _face(t,soft,roar,tear=0):
    skin='#504267'
    box((0,.012,0),(1.74,1.41,1.277),skin,.297)
    box((0,.395,-.05),(1.899,.833,1.299),midnight,.294)
    box((0,.597,.239),(1.631,.435,.947),iron,.177)
    # Crest and carved crown
    for i in range(-2,3):
        cone((.213*i,.831-.074*abs(i),-.044),.192,.001,.63-.13*abs(i),metal,(0,0,-i*14))
        box((.219*i,.48+.024*abs(i),.635),(.331,.376,.204),iron,.024,(0,0,45))
    for j,(r,c) in enumerate(((.412,gold),(.327,iron),(.197,ruby))):
        box((0,.496,.762+.042*j),(r,r,.123),c,.031,(0,0,45))
    box((0,-.357-roar*.054,.644),(1.23,.281+.284*roar,.162),midnight,.113)
    box((0,-.569-.149*roar,.459),(1.211,.288,.565),skin,.129)
    ball((0,-.416-.116*roar,.733),(.53,.129*roar+.001,.05),'#b12855')
    for s in sides:
        # Ivory ram horns curve outward, then back toward the crown.
        with group(scale=(s,1,1)):
            _strand([(.61,.39,.01,.309),(1.045,.52,.075,.264),(1.277,.869,.134,.192),(1.321,1.228,.18,.12),(1.144,1.681,.262,.003)],'#eed3af')
            for j,(x,y,r,a) in enumerate(((.873,.45,.316,-65),(1.03,.546,.285,-51),(1.243,.803,.217,-25),(1.318,1.084,.158,-5))):
                cyl((x,y,.06+.029*j),r,.099 if j<2 else .055,gold if j<2 else '#ad755f',(8,0,a))
            cone((.86,.008,-.15),.246,.006,.743,iron,(0,0,-52))
            for j in range(3):
                cone((.739,-.18-.183*j,.219),.207,.002,.614,midnight,(-10,0,-113-12*j))
            with group((.373,.066,.661),(0,0,18-31*soft)):
                box((0,0,0),(.644,.302,.145),midnight,.139)
                blinkAmt=1-.93*swing(soft,.31,.59)
                with group((0,-.031,.076),scale=(1,blinkAmt,1)):
                    ball((0,0,0),(.451,.164+.058*soft,.078),'#ff1136!')
                    ball((-.064,-.012,.035),(.154,.138+.04*soft,.049),'#ffb648!')
                    ball((-.034,.019,.056),(.068,.065,.028),'#fffddb!')
                box((.04,.201,.022),(.801,.191,.216),iron,.061,(0,0,-2))
                box((.18,.244,.089),(.427,.047,.122),metal,.024)
            for j in range(2):
                box((.676-.033*j,-.187-.111*j,.605),(.342,.036,.087),'#d7394d!',.016,(0,0,36))
            cone((.456,-.325-.035*roar,.761),.003,.102,.214+.123*roar,pale,(3,0,-7))
            cone((.286,-.435-.103*roar,.749),.071,.003,.149,pale,(5,0,2))
            if soft>.55:
                h=ease(soft,.55,1)
                q=ease(tear,0.22,.91) if s<0 else 0
                ball((.374,-.094-.062*h,.746),(.056,.118*h+.009,.067),'#a6efff!')
                if q>0:
                    with group((.374+.146*q,-.156-.754*q*q,.761+.179*q)):
                        cone((0,.042,0),.044,.003,.121*q,'#8de1ff!')
                        ball((0,-.021,0),(.09,.12,.08),'#5ccfff!')
                        ball((-.019,.004,.032),.037,'#fffafa!')
    box((0,-.066,.706),(.182,.209,.154),midnight,.036,(0,0,45))
    ball((0,-.136,.776),(.29,.131,.093),iron)

def monster(t,step=0,soft=0,knee=0,reach=0,roar=0,lift=0,tear=0,accessory=None):
    with group((0,.061,0)):
        sway=.041*sin(t*3)+.105*step
        breath=.041*cos(t*3.86)+.06*abs(step)
        h=1.776-.975*knee+breath
        off=.244*knee
        for s in sides:
            f=step*s
            up=max(0,s*lift)
            foot=(s*.591,.295+.35*up,.522*f+(.715 if s>0 else -.834)*knee)
            mid=(s*.553,.947+.091*abs(step)+.269*up-(.415 if s<0 else -.036)*knee,.17+.18*f+(.712 if s>0 else .024)*knee)
            ball((s*.591,-.028,foot[2]),(1.194-.37*up,.036,1.399-.37*up),'#394059')
            _limb((s*.457,h+.16,0),mid,.774,.72,iron)
            _limb(mid,foot,.658,.681,metal)
            box(foot,(.82,.559,1.073),midnight,.114)
            box((foot[0],.112+.35*up,foot[2]),(.834,.174,1.1),metal,.031)
            for j in (-1,0,1):cone((foot[0]+j*.237,.186+.35*up,foot[2]+.534),.098,.004,.364,'#dbc9c4',(97,0,0))
            box((mid[0],mid[1],mid[2]+.287),(.567,.562,.26),metal,.063,(0,0,45))
            box((mid[0],mid[1],mid[2]+.416),(.231,.231,.061),gold,.021,(0,0,45))
        with group((sway,h,off)):
            box((0,.768,-.005),(1.684,1.918,1.017),'#422c53',.18)
            box((0,1.305,.047),(2.147,1.195,1.201),iron,.182)
            for i in range(3):
                box((0,.311+i*.234,.036),(1.671+.094*i,.279,1.046+.061*i),metal,.06)
            box((0,.036,.08),(1.768,.33,1.12),midnight,.064)
            _sigil(0,.026,.655,.298)
            for s in sides:
                box((.499*s,1.334,.568),(1.108,.575,.313),metal,.088,(0,0,22*s))
                box((.503*s,1.16,.715),(.831,.072,.062),gold,.018,(0,0,22*s))
                for i in (0,1):
                    box((.481*s,.88-.207*i,.667),(.613,.051,.041),rose,.011,(0,0,22*s))
            _sigil(0,1.261,.779,.481)
            with group((0,2.58-.335*knee, .212+.516*knee),(5+soft*7+6*knee-18*roar+2.25*sin(2*t),-4.9*step+10*soft,-2.5*step-7*soft)):
                _face(t,soft,roar,tear)
                eyes=[point((.373*s,.035,.761)) for s in sides]
            for s in sides:
                p=reach if s>0 else 0
                f=step*s
                with group((s*1.147,1.488-.115*knee,.011),(4*f,0,s*-11)):
                    box((0,0,0),(1.055,.851,1.232),metal,.191)
                    box((.083*s,-.183,0),(1.141,.196,1.245),iron,.077)
                    box((.083*s,-.209,0),(1.181,.055,1.259),gold,.026)
                    for j in range(2):
                        cone((s*(.19+j*.294),.516-.15*j,-.153+j*.116),.231,.002,.86,'#aaa9be',(2,0,-s*(26+29*j)))
                    for j in range(3):ball((s*(-.199+.247*j),.063,.6),.129,gold)
                a=(s*1.27,1.384-.115*knee,.022)
                b=(s*(1.52+.148*knee),.721-.124*knee,.194-.29*f+.329*knee)
                w=(s*(1.436-.418*p)+.067*f,.008+.112*cos(3*t+s)+.049*f+.029*knee+.253*p,.52-.405*f+.299*knee+1.312*p)
                _limb(a,b,.652,.691,'#4e406b')
                _limb(b,w,.679,.675,'#564771')
                tilt=31*p
                with group(w,(-tilt,0,11*p)):
                    cyl((0,.251,0),.526,.385,iron)
                    for y in (.101,.391):
                        cyl((0,y,0),.533,.061,silver)
                    for i in range(8):
                        with group(rot=(0,i*45,0)):ball((0,.234,.526),.106,gold)
                    box((0,-.232,.013),(.694,.739,.661),'#514266',.106)
                    if s>0:
                        if accessory is not None:
                            with group((0,-.066,0),scale=2.04):accessory()
                        mark=point((0,-.066,.391))
                    with group((0,-.457,.093),(-57*p,0,0)):
                        for j in (-1,0,1):
                            with group((j*(.213+.055*p),-.086-.055*(1-abs(j)),.087),(-38*p,0,j*(7+5*p))):
                                box((0,0,0),(.197,.378,.285),'#654e79',.061)
                                cone((0,-.195,.132),.006,.094,.355,'#d5c6cf',(-28+35*p,0,0))
                        box((-.359*s,.131,.157),(.278,.399,.306),'#655074',.071,(0,0,-28*s))
                _chain(t,w[0]+s*.49,w[1]+.26,w[2],s,-h)
    return {"eyes": eyes, "wrist": mark}
