"""Biblioteka 12. Modele, rekwizyty, dekoracje i animowane ujęcia 3D."""
from stage import Stage,clear,items,box,group,ball
from bohater import champ
from miasto import civil,_roof,_armor,_official,_reception,_frontdesk,_building,_clinic_roof,bunny,slime
from stefan import stefan,demon,_claw,_collar,_chest,_waste,_chips,_shock
from atak import cyklop,attack,pie,carton,folie,disk,street,rubble,build_tower,piesc,car
from common import sword,wood,shield
from dragon import dragon
from PIL import ImageEnhance
from pathlib import Path
import argparse

BASE=Path(__file__).parent.resolve()
K={}
def zapis(klucz,nazwa,typ,modul,model,funkcja,u=.5,glb=''):
    K[klucz]=(nazwa,typ,modul,model,funkcja,u,glb)

def studio(st,p,odl,yaw=13,pitch=6):
    st.night=.19
    box((0,5,-12),(140,103,.06),'#495b6e!')
    box((0,-.061,0),(140,.121,140),'#243246')
    st.camera(p,odl,yaw,pitch,dof=5,focus=odl*.936)

def czlowiek(st,u,rola):
    studio(st,(0,1.29,0),3.49,14-27*u)
    st.cast(rola,arms=(9,16),wave=(9,17+12*u),m='smile',head=(1,-5,4),voice=st.lip)

def model(st,u,key):
    if key=='mistrz':
        studio(st,(0,1.332,0),3.77,14)
        champ(st,m='angry',arms=(12,13),voice=st.lip)
    elif key in ('rycerz','wojowniczka'):
        studio(st,(0,1.344,0),5.097,9)
        _armor(st,'bully' if key=='rycerz' else 'mom',0,0,2,1.013,u)
    elif key in ('glutek','krolik'):
        studio(st,(0,.38 if key=='glutek' else .566,.07),1.676 if key=='glutek' else 1.77,17,12)
        (slime if key=='glutek' else bunny)(st.t,jump=.153*u)
    elif key=='cyklop':
        studio(st,(0,3.98,.11),17.84,4)
        cyklop(st,roar=u)
    elif key=='piesc':
        studio(st,(0,1.98,.39),5.21,17)
        with group((0,2.1,0)):piesc(st.t,1,u)
    elif key=='szpony':
        studio(st,(0,1.51,-.17),4.97,-7,1)
        with group((0,2.05,0),(-8,0,8)):_claw(st.t)
    elif key=='obroza':
        studio(st,(0,1.5,0),5.872,9,24)
        with group((0,1.26,0)):_collar()
    elif key=='smok':
        studio(st,(0,.959,.24),1.204,1,1)
        box((0,1.021,.001),(.73,.85,.474),'#ffb309',.046)
        dragon()
    elif key in ['drewniany','miecz','tarcza']:
        studio(st,(0,.703,.051),2.156 if key!='tarcza' else 2.55,13)
        with group((0,.241 if key!='tarcza' else .702,0),(0,0,10-17*u)):
            {'drewniany':wood,'miecz':sword,'tarcza':shield}[key]()
    elif key=='skrzynia':
        studio(st,(0,.978,0),4.827,19,17)
        _chest(u)
    elif key in ('pizza','karton','zakupy'):
        studio(st,(0,.36,.0),2.89,20,37 if key!='zakupy' else 15)
        with group((0,.211 if key!='zakupy' else .69,0)):
            if key=='zakupy':folie(st.t,u)
            else:(pie if key=='pizza' else carton)()
    elif key=='auto':
        studio(st,(0,1.,.51),7.097,29,18)
        car(st,0,0,'#963e42',u*360)
    elif key=='wieza':
        studio(st,(0,11.44,0),32.18,26,8)
        build_tower(2)
    elif key=='taras':
        _roof(st);st.camera((0,.5,0),9.2,12,15)
    elif key in ('ulica','gruz'):
        street(st,key=='gruz');st.camera((0,2.44,-4),17,6,6)
    elif key=='portal':
        street(st);disk(st.t,(0,7,-4),.813);st.camera((0,6,-4),24,2,4)
    elif key=='pustkowie':
        _waste(st);st.camera((0,5.331,-6),14.18,2,-9)
    elif key=='urzad':
        _building()
        with group((0,9.37,0)):_clinic_roof(st.t,0)
        st.camera((0,5.307,.11),28.36,20,10)
    elif key=='recepcja':
        items.extend(_reception(False));st.camera((0,1.41,-.71),4.25,4,9)
    elif key=='poczekalnia':
        items.extend(_reception(True));st.camera((0,1.41,2.81),5.12,162,9)
    elif key=='stanowisko':
        items.extend(_reception(False));st.camera((.179,1.421,-.02),2.363,-12,16)
    elif key=='dach':
        studio(st,(0,1.,.11),24.98,14,24)
        with group((0,.314,0)):_clinic_roof(st.t,u)
    elif key=='odlamki':
        studio(st,(0,1.587,.11),8.65,14,16);rubble(u)
    elif key=='fala':
        _waste(st);_shock((0,0,0),u);_chips((0,0,0),u,spark=1);st.camera((0,.629,0),10.53,7,24)
    else:raise KeyError(key)

A='Ludzie';B='Stworzenia';C='Rekwizyty';D='Lokacje';E='W ruchu'
for key,name,role,glb in [('kacper','Kacper • smok','boy','Kacper'),('pizama','Kacper • piżama','pj',''),('bartek','Bartek','bully',''),('oliwia','Oliwia','mom','')]:
    zapis(key,name,A,'stage','cast',lambda st,u,r=role:czlowiek(st,u,r),.5,glb)
for key,name,pose,u,glb in [('stefan','Stefan • Pożeracz','idle',.5,'Stefan_Pozeracz'),('towarzysz','Stefan • towarzysz','pet',.5,'Stefan_Towarzysz'),('ryk','Stefan • ryk','roar',.51,''),('zamach','Stefan • atak','hit',.61,'')]:
    def pozuj(st,u,p=pose):
        _waste(st);stefan(st,pose=p,u=u)
        st.camera((0,4.14 if p=='pet' else 5.61,1),20.50 if p in ('idle','pet') else 16.1,-4,1,dof=3)
    zapis(key,name,B,'stefan','stefan',pozuj,u,glb)
def wpis(key,name,typ,mod,fn,u=.5,glb=''):
    zapis(key,name,typ,mod,fn,lambda st,u:model(st,u,key),u,glb)

wpis('mistrz','Mistrz świata',A,'bohater','champ',.5,'Mistrz')
wpis('rycerz','Bartek • zbroja',A,'miasto','_armor')
wpis('wojowniczka','Oliwia • zbroja',A,'miasto','_armor')
wpis('cyklop','Cyklop',B,'atak','cyklop',.32,'Cyklop')
wpis('glutek','Glutek',B,'miasto','slime',.27,'Glutek')
wpis('krolik','Królik',B,'miasto','bunny',.02,'Krolik')

for key,tytul,mod,f in [
    ('piesc','Pięść Cyklopa','atak','piesc'),('szpony','Szpony Stefana','stefan','_claw'),
    ('obroza','Obroża z medalionem','stefan','_collar'),('skrzynia','Skrzynia ze skarbem','stefan','_chest'),
    ('smok','Haft smoka','dragon','dragon'),('drewniany','Miecz treningowy','common','wood'),
    ('miecz','Miecz rycerza','common','sword'),('tarcza','Tarcza','common','shield'),
    ('pizza','Pizza','atak','pie'),('karton','Pudełko z pizzą','atak','carton'),
    ('zakupy','Torba z zakupami','atak','folie'),('auto','Samochód','rules','car'),
    ('dach','Odrywany dach','miasto','_clinic_roof')]:
    wpis(key,tytul,C,mod,f,.23 if key=='zakupy' else .5)
for key,tytul,mod,f in [
    ('taras','Dach akademii','miasto','_roof'),('pustkowie','Pustkowie','stefan','_waste'),
    ('wieza','Wieżowiec','atak','build_tower'),('ulica','Śródmieście','atak','street'),
    ('gruz','Zniszczona ulica','atak','street'),('portal','Czerwony portal','atak','disk'),
    ('urzad','Urząd • fasada','miasto','_building'),('recepcja','Urząd • recepcja','miasto','_reception'),
    ('stanowisko','Komputer i klawiatura','miasto','_frontdesk'),('poczekalnia','Poczekalnia','miasto','_reception')]:
    wpis(key,tytul,D,mod,f)
wpis('odlamki','Wybuch gruzu',E,'atak','rubble',.39)
wpis('fala','Fala uderzeniowa',E,'stefan','_shock',.44)
for key,tytul,typ,fn,shot,u in [
    ('urzedniczka','Urzędniczka',A,civil,'race',.32),('teleport','Teleportacja',E,civil,'teleport',.59),
    ('sklep','Sklep z pizzą',D,attack,'pizza',.06),('alarm','Syrena alarmowa',E,attack,'alarm',.48),
    ('straz','Oddział straży',E,attack,'army',.42),('cios','Uderzenie',E,attack,'hit',.33),
    ('pekniecie','Pękający kontynent',E,demon,'crack',.77),('iskry','Deszcz iskier',E,demon,'lv2',.61),
    ('aport','Stefan z drzewem',E,demon,'tree',.32),('lapy','Cztery łapy',E,demon,'four',.86),
    ('podnoszenie','Unoszenie dachu',E,civil,'roof',.831)]:
    zapis(key,tytul,typ,fn.__module__,fn.__name__,lambda st,u,f=fn,s=shot:f(st,s,u),u)

def kadr(klucz,u=None,t=.65,width=216,lip=0.):
    clear()
    st=Stage(t,width,lip)
    _,_,_,_,fn,default,_=K[klucz]
    fn(st,default if u is None else u)
    return ImageEnhance.Color(st.show()).enhance(.75)
def podglady():
    (BASE/'podglad').mkdir(exist_ok=True)
    for k in K:kadr(k).save(BASE/'podglad'/(k+'.jpg'),quality=94)
if __name__=='__main__':
    p=argparse.ArgumentParser(description='Biblioteka 12 • W moim mieście')
    p.add_argument('model',choices=[*K,'wszystko','lista'],nargs='?',default='lista')
    p.add_argument('--u',type=float);p.add_argument('--czas',type=float,default=.65);p.add_argument('--szerokosc',type=int,default=720)
    p.add_argument('--plik',type=Path)
    a=p.parse_args()
    if a.model=='lista':
        for k,(n,d,*_) in K.items(): print(f'{d} / {n} → {k}')
    elif a.model=='wszystko':podglady()
    else:
        if a.szerokosc<90 or a.szerokosc>2160 or a.szerokosc%9:p.error('Szerokość od 90 do 2160 powinna być wielokrotnością 9.')
        if a.u is not None and not 0<=a.u<=1:p.error('Użyj wartości --u z zakresu 0–1.')
        dst=a.plik or Path(a.model+'.png')
        kadr(a.model,a.u,a.czas,a.szerokosc).save(dst)
        print(dst.resolve())
