"""Stwór z sufitu. Zaczep na (0, 0, 0), sufit Y=0, pysk skierowany w dół."""
from math import sin, cos

from .model import ball, box, cone, group, point
from .actors_r6 import _strand


def _sat(x):
    return min(1., max(0., x))


def _smooth(x):
    p = _sat(x)
    return p*p*(3-2*p)


def _tone(rgb, light):
    return '#'+''.join(f'{round(a*light+b*(1-light)):02x}' for a,b in zip(rgb,(4,4,14)))


def _leg(t, side, index, opening, attack, z, ink, sheen, ivory):
    # Cztery pary nóg. Bark podąża za głową, kolano zostaje przy suficie.
    i=index
    d=side
    q=sin(t*3.54+i*2.7+d*.91)
    e=_smooth(1.46*opening-.17*(3-i))
    base=(.29*d, (.25,.16,-.05,-.21)[i], z*.64-.12)
    high=(1.34,.87,-.57,-1.23)[i]
    sx=(.37,.73,.81,.45)[i]
    knee=(d*(sx+.04*q),high*.93+.074*q,.04+.02*e+.012*q)
    reach=(.22,.43,.45,.18)[i]
    segment=(high*.89,high*.68,high*.8,high*.92)[i]
    hook=sin(t*4.68+d*1.1+i*.7)
    knuckle=(d*(sx*.96+.14*(1-e)+.059*hook),segment+.07*hook,
             -.22+e*(.84+.07*q)+attack*(1.37+.1*hook))
    px=reach+.059*q
    py=high*(.82-.25*attack)+.037*hook
    wrist=(d*(px+.091),py,-.30+e*(1.073+.25*cos(i*2.1+t*2))+attack*1.71)
    tip=(d*px*.78,py-.138*(1 if i<2 else -1),wrist[2]+.156+attack*.18)
    _strand([(*base,.104),(*knee,.068),(*knuckle,.043),(*wrist,.034),(*tip,.001)],ink)
    ball(knuckle,(.122,.156,.129),sheen,(9,0,d*21))
    # Kolce na udzie i szpony w kształcie sierpa.
    for j in (0,1):
        a=.59+.21*j
        x,y,h=[base[n]*(1-a)+knee[n]*a for n in range(3)]
        _strand([(x,y,h,.048),(x+.078*d,y+.103*(1 if i<2 else -1),h+.148,.002)],sheen)
    _strand([(*wrist,.032),(*tip,.002)],ivory)
    _strand([(*wrist,.023),(wrist[0]+.049*d,py-.049,wrist[2]+.079,.014),
             (tip[0]+.079*d,tip[1],tip[2]-.037,.001)],sheen)


def _face(t, e, jaw, attack, ink, shell, sheen, ivory):
    box((0,.027,-.357),(.989,.807,.669),ink,.24)
    ball((0,-.077,-.232),(.845,.658,.401),shell)
    ball((0,.27,-.28),(.767,.474,.374),shell)
    for d in (-1,1):
        for j in range(3):
            _strand([(.36*d,.20-j*.169,-.239,.112),
                     ((.515+.03*j)*d,.17-j*.166,-.199,.045),
                     ((.59+.01*j)*d,.25-.22*j,-.145,.002)],sheen if j==1 else shell)
        _strand([(.193*d,.30,-.31,.119),(.396*d,.413,-.247,.097),
                 (.489*d,.522,-.289,.062),(.455*d,.683,-.33,.002)],shell)
        _strand([(.233*d,.336,-.211,.064),(.399*d,.435,-.187,.04),
                 (.434*d,.507,-.214,.003)],sheen)
    eyes=[]
    for d in (-1,1):
        # Źrenice poruszają się na boki. Podczas skoku gwałtownie się zwężają.
        height=.079+.019*sin(2*t+d*.47)
        x=.211*d
        ball((x,height,-.059),(.441,.356,.14),ink,(0,0,d*18))
        with group((x,height,0),rot=(0,0,20*d)):
            wide=.49+.46*e+.05*attack
            with group(scale=(1,wide,1)):
                ball((0,0,.001),(.371,.236,.071),'#ac3803!')
                ball((0,.001,.008),(.329,.199,.071),'#ff8700!')
                ball((-.015*d,-.006,.017),(.274,.166,.071),'#ffdc19!')
                ball((-.015*d,-.012,.025),(.182,.157,.071),'#fff977!')
                dx=-.016*d+.012*sin(t*3)
                ball((dx,.00,.059),(.052-.024*attack,.204,.031),'#11051d!',(0,0,-13*d))
                ball((dx-.028,.034,.077),(.035,.035,.01),'#ffffff!')
                eyes.append(point((0,0,.074)))
            if e>.021:
                _strand([(-d*.184,.048*wide,.039,.037),(-d*.086,.083*wide,.039,.061),
                         (.117*d,.109*wide,.018,.048),(.25*d,.124*wide,-.02,.002)],ink)
                _strand([(-d*.128,.118*wide,.047,.024),(.039*d,.154*wide,.037,.023),
                         (.216*d,.144*wide,.004,.002)],sheen)
    # Otwierająca się żuchwa, dwa osobne rzędy zębów, dwa ruchome kły.
    mouth=.094+.096*jaw+.092*attack
    for j in range(-5,6):
        x=j*.062
        h=abs(j/5)
        y=-.152+.073*h*h
        z=-.001-.024*h-.09*(1-_smooth(e*5))
        fall=mouth*(1-.64*h*h)
        box((x,y-.5*fall,z),(.076,fall+.041,.055), '#04010e!',.018)
        tooth=.071+.018*cos(7*j)+.065*(abs(j)==4)
        cone((x,y-.5*tooth,z+.041),.002,.030,tooth,ivory,(0,0,-j*1.64))
        tongue=.042+.022*sin(4+j*2)
        if abs(j)<4: cone((x+.017,y-fall+.5*tongue,z+.037),.029,.001,tongue,ivory,(0,0,j*1.66))
        ball((x,y-fall-.044,z-.041),(.121,.099,.111),shell)
    for d in (-1,1):
        if e < .021: continue
        a=d*(.369+.046*jaw)
        _strand([(.378*d,-.15,-.201,.077),(a,-.263,-.069,.061),
                 (.343*d,-.358-.034*jaw,-.026,.041),(.273*d,-.293,.041,.002)],sheen)
        _strand([(.343*d,-.358-.034*jaw,-.026,.036),(.273*d,-.293,.041,.002)],ivory)
    return tuple(eyes)


def ceiling(t, emerge=1, jaw=0, attack=0):
    """Wyłanianie się z sufitu, rozwarcie żuchwy i atak w zakresie od 0 do 1.

    Zwraca środki oczu w układzie świata. Dla kamery patrzącej w górę
    wierzch głowy odpowiada osi +Z, pysk jest zwrócony do -Y.
    """
    e=_smooth(emerge)
    a=_sat(attack)**1.39
    jaw=_sat(jaw)
    z=-.011+.688*e+1.204*a+.022*e*sin(t*4.1)
    lit=_smooth((e-.01)/.38)
    ink=_tone((11,10,26),lit)
    shell=_tone((28,20,47),lit)
    sheen=_tone((54,46,77),lit)
    ivory=_tone((255,230,186),_smooth((e-.15)/.41))
    # W tej ramie dodatnia oś Z prowadzi od sufitu do obserwatora.
    with group(rot=(90,0,0)):
        if e>.002:
            ball((0,.287,z*.25-.213),(.897,1.235,.629),ink)
            ball((0,.36,z*.52-.271),(.694,.836,.687),shell)
            for d in (-1,1):
                for i in range(4):
                    _leg(t,d,i,e,a,z,ink,sheen,ivory)
        with group((.034*e*sin(1.84*t),.013*e*sin(t*2.41),z),
                   (e*2.31*sin(t*4),e*3.84*cos(t*2.73),e*6.4*sin(t*1.91)+a*4.2)):
            return {"eyes": _face(t,e,jaw,a,ink,shell,sheen,ivory)}
