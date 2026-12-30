"""Nocny opiekun i szczeniak. Dodatnia oś Y biegnie w górę."""
from math import cos, pi, sin

from .actors_r6 import _curve, _strand
from .model import ball, box, cone, cyl, group, point, rod


def dog(t, pos=(0, 0, 0), rot=0, s=1, walk=0, sit=0):
    """Faza kroku walk od −1 do 1 i siad sit od 0 do 1. Zwraca punkt nad głową."""
    run = abs(walk)
    lift = .028 * run
    fur='#fffefa'
    with group(pos,(0, rot, 0) if isinstance(rot, (int, float)) else rot,s):
        with group((0,.225-.015*sit+lift,0),(-28*sit,0,0)):
            box((0,0,0),(.297,.266,.431),fur,.115)
            with group((0,.038,-.163),(0,53*sin(t*12),0)):
                _strand([(0,0,0,.048),(0,.03,-.103,.049),(0,.121,-.153,.047),(0,.166,-.134,.028),(0,.184,-.117,.012)],fur)
        for d in (-1,1):
            for e in (-1,1):
                p=e*d
                if e<0 and sit>0:
                    ball((d*.098,.115,-.136),(.15*sit,.197*sit,.219*sit),fur)
                with group((.091*d,.18+lift-(.059*sit if e<0 else 0),.134*e),((39*walk*p)*(1-sit)-(63*sit if e<0 else 0),0,0)):
                    box((0,-.049,0),(.109,.192,.113),fur,.04)
                    ball((0,-.133,.033),(.121,.097,.159),fur)
        cyl((0,.303+lift,.163),.139,.059,'#e82d3b')
        cyl((0,.276+lift,.303),.044,.021,'#ffbf19',(90,0,0))
        ball((0,.277+lift,.317),(.046,.044,.014),'#ffff90!')
        with group((0,.455+lift,.167),(-9*sit-5*sin(t*4),5*sin(2*t),8*sin(3*t))):
            box((0,0,0),(.362,.31,.294),fur,.114)
            for d in (-1,1):
                ball((.18*d,.027,0),(.118,.237,.178),'#efd5c0',(7,0,(18+24*run+4*sin(6*t))*d))
                ball((.079*d,.008,.148),(.048,.062,.024),'#201327!')
                ball((.079*d-.006,.019,.16),.014,'#ffffff!')
                ball((.029*d,-.052,.155),(.11,.088,.092),fur)
            ball((0,-.031,.201),(.064,.046,.027),'#201327!')
            ball((-.009,-.023,.216),(.019,.009,.005),'#d0eeff!')
            ball((0,-.096-.005*sin(14*t),.181),(.054,.074,.024),'#ff7180')
            box((.001,-.097,.193),(.004,.039,.004),'#db3449')
            _strand([(-.046,.129,.054,.032),(.023,.16,.066,.029),(.043,.194,.067,.017),(.016,.211,.072,.002)],fur)
        return point((0,.685+lift,.17))


fur = '#151429'
mane = '#23233f'
inky = '#090819'
glint = '#393954'
claw = '#e7e2db'


def _head(t, sad, blink):
    box((0,-.013,-.009),(1.114,.811,.765),fur,.248)
    box((0,-.149,.124),(1.134,.474,.497),mane,.178)
    for s in (-1,1):
        for j in (0,1,2):
            x=.494*s;y=.094-.136*j
            _strand([(x,y,.1,.132),(.60*s,y-.044,.13,.087),((.706+.04*j)*s,y-.009-.052*j,.116,.002)],mane if j!=1 else fur)
        a=sin(4.5*t+s*1.1)*3
        with group((s*.44,.214,.015),(0,0,s*((-17 if sad else 0)+a))):
            _strand([(0,0,0,.149),(.175*s,.055,0,.118),(.27*s,.14,-.024,.071),(.34*s,.238,-.015,.002)],mane)
            _strand([(.082*s,.002,.112,.053),(.157*s,.038,.113,.054),(.236*s,.077,.091,.004)],'#70445f')
        ball((.239*s,.02,.36),(.404,.406,.116),inky)
        ball((s*.35,-.170,.366),(.195,.058,.032),'#373350',(0,0,s*13))
        for j in range(3):ball((s*(.299+.049*j),-.146-.028*(j%2),.387),(.022,.02,.015),'#626089')
    for j in (-1,0,1):
        _strand([(.103*j,.316,.21,.091),(.090*j-.044,.386,.2,.043),(.088*j-.108,.443,.17,.002)],mane if j else glint)
    eyes=[]
    for s in (-1,1):
        a=.24*s
        openness = .985 - .95 * blink
        tilt = -17 if sad else 16
        with group((a,.024,.401),(0,0,tilt*s),(1,openness,1)):
            ball((0,0,.003),(.323,.299,.070),'#980721!')
            ball((0,0,.016),(.296,.272,.076),'#ff152c!')
            ball((0,-.028,.027),(.251,.203,.063),'#ff4933!')
            look = .006 * sin(4*t)
            yy = -.014 if sad else .016
            ball((look,yy,.058),(.157 if sad else .079,.236,.026),'#230716!')
            ball((look-.041,.049,.074),(.066,.065,.016),'#fff9e0!')
            ball((look+.041,-.044,.074),(.022,.022,.008),'#ffd9a1!')
            eyes.append(point((0,0,.069)))
        with group((a,.181+.007*sin(6*t+s),.422),(0,0,tilt*s)):
            _curve(0,0,0,.382,-.03,.044,fur,5)
            _curve(0,.026,.008,.342,-.031,.02,glint,5)
    ball((0,-.213,.366),(.456,.202,.093),mane)
    ball((0,-.137,.431),(.137,.082,.062),inky)
    ball((-.016,-.127,.458),(.059,.017,.007),'#827e98')
    _curve(0,-.232,.414,.287,-.045 if sad else .015,.017,inky,8)
    for s in (-1,1):
        cone((s*.125,-.278 if sad else -.25,.418),.003,.028,.072,claw)
    return eyes


def _hand(side,t,reach):
    box((0,0,0),(.467,.303,.43),mane,.118)
    for j in (-1,0,1):
        flex=.035*sin(5*t+j+side)*reach
        with group((.139*j,-.036+flex,.137+.028*(1-abs(j))),(-6+flex*165,5*j,0)):
            ball((0,.01,0),(.161,.221,.24),fur)
            cone((0,-.037,.145),.054,.003,.174,claw,(111,0,0))


def nightkeeper(t, pos=(0, 0, 0), rot=0, s=1, mode="stand", phase=0, blink=None):
    """Opiekun stoi (stand) lub leży (under). Pełny krok odpowiada fazie 0–1.

    Parametr blink równy 1 zamyka powieki. Domyślne mruganie jest automatyczne.
    Zwraca słownik z pozycjami oczu w układzie świata.
    """
    if mode not in ("under", "stand"):
        raise ValueError("Ustaw mode na 'under' lub 'stand'")
    if blink is None:
        blink = max(0, 1 - abs((t + 2.08) % 3.23 - 1.6) * 11)
    with group(pos,(0,rot,0) if isinstance(rot,(int,float)) else rot,s):
        if mode=='under':
            b=sin(t*3.84)*.014
            ball((0,.433+b,-.79),(1.519,.839,1.752),fur)
            for d in (-1,1):
                box((.715*d,.305,-.415),(.484,.49,1.19),fur,.184,(-9,-5*d,0))
                with group((d*.744,.169,.187+.055*sin(t*3.9+d)),(0,3*d,0)):
                    _hand(d,t,1.)
            with group((0,.591+b,.014*sin(t*1.73)),(-1.4+sin(t*3),3.7*sin(t*1.5),1.2*sin(3*t))):
                eyes=_head(t, False, blink)
        else:
            eyes=_standing(t, phase, blink)
    return {"eyes": tuple(eyes)}


def _standing(t, phase, blink):
    w = 2*pi*phase
    b=abs(cos(w))*.037
    for d in (-1,1):
        with group((d*.295,.849+b,0),(d*17*sin(w),0,d*2)):
            box((0,-.339,0),(.476,.701,.492),fur,.098)
            box((0,-.687,.084),(.478,.311,.668),mane,.081)
            for x in (-1,0,1):cone((x*.136,-.736,.412),.059,.004,.191,claw,(102,0,0))
    with group((0,1.332+b,0),rot=(5,0,2*sin(w))):
        box((0,0,0),(1.24,1.294,.835),fur,.265)
        ball((0,-.002,.354),(1.06,1.236,.211),mane)
        for d in (-1,1):
            with group((d*.688,.289,.0),(5,0,-12*d)):
                box((0,0,0),(.418,.585,.691),mane,.158)
                for i in range(3):cone((d*(.171-.043*i),-.047-.093*i,.202),.116,.013,.415,fur,(9,0,d*(144+i*6)))
            z=.6+.066*sin(t*4)
            x=d*.372;y=-.32+.065*cos(t*5)
            rod((.684*d,.31,.025),(.719*d,y,.174),.223,fur)
            rod((.719*d,y,.174),(x,y,z),.199,fur)
            with group((d*.496,y,z-.087),(-90,-30*d,0)):
                cyl((0,0,0),.231,.173,'#727794')
                for i in (-1,1):cyl((0,.078*i,0),.239,.039,'#353857')
            with group((x,y,z+.08),(35,0,-17*d),1.02):_hand(d,t,0)
        for i in range(-4,5):
            with group((i*.089,y-.184*(1-(i/4)**2),z+.04),(0,0,i*5)):
                if i%2:box((0,0,0),(.141,.042,.054),'#b2b4c3',.014)
                else:
                    for side in (-1,1):
                        box((0,side*.039,0),(.13,.027,.039),'#b2b4c3',.012)
                        box((.061*side,0,0),(.024,.087,.038),'#868ba6',.011)
        for i in range(-4,5):
            ang=i*.288
            ball((sin(ang)*.667,.378+.197*abs(ang),.405*cos(ang)+.075),(.246,.293,.229),mane)
    az = 8*sin(w)
    tilt = 6*cos(w)
    with group((0,2.29+b,.204),(tilt,az,4.0*sin(t*3)),1.44):
        return _head(t, True, blink)
