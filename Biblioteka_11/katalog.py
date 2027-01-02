"""Gotowe kadry, modele i rekwizyty do kolejnych odcinków."""
from pathlib import Path
import argparse,html
from stage import Stage,clear,group,items,box,sin,cos,ease,slipper
from winda import lift, building, mayor, mitten, stereo, finale
from lesny import beast, hen, _forest, _cabin, _paper, _bill, woodland
from start import home,hallway,flat,check,car,opening11,estate,fir,block
from sting import frontdoor,room,sting
from opening import phone
from bank import grandpa,police,cashier,thief,bank
from earth import brother,_sedan
from underworld import goblin,hell,framegate,_key
from paradise import angel,heaven,grand,signet,paradise
from sets3 import _clock
from PIL import ImageEnhance
from math import pi
BASE=Path(__file__).resolve().parent
K={}
def wpis(nazwa,dzial,u=.5):
 def add(fn):
  K[fn.__name__]=[fn,nazwa,dzial,u];return fn
 return add
def studio(st,h=1.2):
 box((0,h-2,-4),(40,22,.046),'#344c59!')
 box((0,-.116,0),(34,.229,43),'#263a43')
 st.night=.16
def aktor(st,k,s,u,m='smile'):
 studio(st); st.cast(k,s=s,m=m,head=(0,-6,3),arms=(7,15),wave=(9,23+14*u),voice=st.lip)
 st.camera((0,1.26*s,0),3.54*s,12-15*u,4)
A='Postacie';B='Blok i winda';C='Miasto i las';D='Rekwizyty';E='Piekło i niebo'
@wpis('Kuba',A)
def kuba(st,u=.5):aktor(st,'boy',.88,u)
@wpis('Andrzej',A)
def tata(st,u=.5):aktor(st,'dad',1.07,u,'angry')
@wpis('Mama',A)
def mama(st,u=.5):aktor(st,'mom',1,u)
@wpis('Pani Zosia',A)
def zosia(st,u=.5):aktor(st,'grandma',.95,u,'sad')
@wpis('Sąsiedzi',A)
def sasiedzi(st,u=.5):
 building(st,1)
 for i,k in enumerate(['grandma','mom','bully','dad','boy']):
  st.cast(k,(((i%3)-1)*1.48 if i<3 else (i-3.5)*1.59,0,-1.778 if i<3 else .198),-4,1 if i!=4 else .88,'shock',arms=(6,7),wave=(14,48*u))
 st.camera((0,1.42,0),6.641,3,14)
@wpis('Burmistrz',A)
def burmistrz(st,u=.5):
 studio(st);mayor(st,m='smug',voice=st.lip,props=False);st.camera((0,1.37,.1),3.79,11,3)
@wpis('Burmistrz z łapą',A)
def przebrany(st,u=.5):finale(st,'live',u)
@wpis('Leśny potwór',A)
def potwor(st,u=.5):
 _forest(st,False);beast(st,rot=6,m='angry',voice=st.lip,head=(8,0,0),u=u);st.camera((0,2.214,.38),6.131,-2,-3)
@wpis('Potwór z gazetą',A,.62)
def czytelnik(st,u=.62):
 _forest(st);beast(st,pose='read',head=(7,0,0),u=u);st.camera((0,2.376,.451),6.189,12,4)
@wpis('Kurczak',A,.08)
def kurczak(st,u=.08):
 studio(st);hen(st,rot=-12,u=u);st.camera((0,.43,.048),1.498,15,13,0,5)
@wpis('Dwa kurczaki',A)
def stadko(st,u=.5):woodland(st,'hens',u)
@wpis('Winda otwarta',B,1)
def winda(st,u=1):
 lift(st,u,True);st.camera((.175,2.216,.1),8.163,4,-2)
@wpis('Winda zamknięta',B,0)
def zamknieta(st,u=0):winda(st,u)
@wpis('Przyciski windy',B,.76)
def przycisk(st,u=.76):
 lift(st,0,u>.5);st.camera((1.976,1.524,.417),1.366,-24,7,0,5,focus=1.36)
@wpis('Kabina z pasażerem',B,.72)
def pasazer(st,u=.72):finale(st,'slide',u)
@wpis('Korytarz',B)
def korytarz(st,u=.5):
 building(st,1);st.camera((0,1.911,-1.731),8.429,.6,3)
@wpis('Drzwi z naklejką',B)
def drzwi(st,u=.5):
 hallway(True,0,u);st.camera((0,1.545,.108),5.41,-5,4)
@wpis('Mieszkanie nr 8',B)
def osemka(st,u=.5):
 hallway(False);st.camera((0,1.545,.108),5.41,6,3)
@wpis('Przedpokój',B,.31)
def przedpokoj(st,u=.31):
 room(st);frontdoor(u,1);st.camera((-.479,1.58,.351),5.981,3,5)
@wpis('Salon rodziny',B)
def salon(st,u=.5):
 home(st);st.camera((0,1.62,-.896),6.89,6,8)
@wpis('Zosia w wannie',B)
def wanna(st,u=.5):opening11(st,'bath',u)
@wpis('Osiedle nocą',C)
def osiedle(st,u=.5):
 st.night=.74;items.extend(estate(True));st.camera((0,4.318,-5),13,9,10)
@wpis('Blok mieszkalny',C)
def blok(st,u=.5):
 studio(st);block(1);st.camera((0,7.764,0),19.33,9,-6)
@wpis('Las',C)
def las(st,u=.5):
 _forest(st,False);st.camera((-.271,3.588,-3),9.38,7,-4)
@wpis('Leśniczówka',C)
def chata(st,u=.5):
 _forest(st);st.camera((.46,2.879,-3.167),13.432,-11,-4)
@wpis('Samochód',C)
def auto(st,u=.5):
 studio(st);_sedan(st,0,0,u,False);st.camera((0,.962,.36),7.963,24,16)
@wpis('Wyjazd do lasu',C)
def podroz(st,u=.5):car(st,u,'taxidrive')
@wpis('Fotel kierowcy',C)
def kierowca(st,u=.5):car(st,u,'wheel')
@wpis('Telefon',D)
def telefon(st,u=.5):
 studio(st); 
 with group((0,.499,0),(0,14-24*u,0)):phone(True)
 st.camera((0,.499,0),1.027,12,6)
@wpis('Kamera na szafce',D,.71)
def transmisja(st,u=.71):sting(st,'setup',u)
@wpis('Głośnik',D)
def glosnik(st,u=.5):studio(st);stereo(st.t);st.camera((0,.161,0),1.618,15,10)
@wpis('Pluszowa łapa',D)
def lapa(st,u=.5):studio(st);mitten(st.t);st.camera((0,.227,.072),1.61,-12,6)
@wpis('Zielona naklejka',D,.48)
def naklejka(st,u=.48):
 hallway(True,0,u);st.camera((.485,1.89,.129),1.372,5,2)
@wpis('Nakaz zapłaty',D)
def rachunek(st,u=.5):
 studio(st);_bill((.05,.444,0));st.camera((0,.507,.11),1.495,2,7)
@wpis('Krzyżówka',D)
def gazeta(st,u=.5):
 studio(st)
 with group((0,1.13,0)):_paper(st.t)
 st.camera((0,1.1,0),3.788,-3,6)
@wpis('Kluczyki',D,.78)
def kluczyki(st,u=.78):opening11(st,'coat',u)
@wpis('Zegar',D,.04)
def zegar(st,u=.04):sting(st,'wait',u)
@wpis('Diabeł',E)
def diabel(st,u=.5):
 hell(st);framegate(st.t,0,False);goblin(st,a=.41,wave=(15,35*u),speech=st.lip);st.camera((.068,1.4,.15),4.552,9,4)
@wpis('Anioł',E)
def aniol(st,u=.5):
 heaven(st);angel(st,voice=st.lip,wave=(55,11));st.camera((0,1.36,0),5.14,8,7)
@wpis('Dziadek',E)
def dziadek(st,u=.5):
 studio(st);grandpa(st,voice=st.lip,wave=(15,47*u));st.camera((0,1.232,0),3.746,9,5)
@wpis('Dziadek z aureolą',E)
def aureola(st,u=.5):
 heaven(st);grand(st,voice=st.lip);st.camera((0,1.34,.08),3.926,-9,4)
@wpis('Tomek',E)
def tomek(st,u=.5):
 studio(st);brother(st,voice=st.lip,wave=(16,18*u));st.camera((0,1.292,.12),3.672,10,5)
@wpis('Most nad lawą',E)
def pieklo(st,u=.5):
 hell(st);st.camera((0,.444,-2.588),11.97,16,34)
@wpis('Brama piekła',E,.12)
def brama(st,u=.12):
 hell(st);framegate(st.t,u,False);st.camera((0,2.632,-3.53),10.465,-6,5)
@wpis('Złoty portal',E,.64)
def portal(st,u=.64):
 hell(st);framegate(st.t,u,True);st.camera((0,2.632,-3.53),10.465,5,5)
@wpis('Niebo',E)
def niebo(st,u=.5):
 heaven(st);st.camera((0,2.495,-1.329),9.53,7,8)
@wpis('Złoty klucz',E)
def klucz(st,u=.5):
 studio(st);_key((0,.674,0),u);st.camera((0,.92,.116),1.929,2,6)
@wpis('Sygnet',E)
def sygnet(st,u=.5):
 studio(st)
 with group((0,.182,0)):signet(st.t)
 st.camera((0,.182,.026),.697,24,17,0,5)
@wpis('Różowy kapeć',E)
def kapec(st,u=.5):
 studio(st)
 with group((0,.343,0),(82,-8,17)):slipper()
 st.camera((0,.333,.077),1.094,7,7)
def kadr(klucz,u=None,t=.65,width=216,lip=0.):
 clear(); st=Stage(t,width,lip);fn,_,_,domyslny=K[klucz];fn(st,domyslny if u is None else u)
 return ImageEnhance.Color(st.show()).enhance(.75)
def podglad(name):
 im=kadr(name)
 im.save(BASE/'podglad'/(name+'.jpg'),quality=94)
if __name__=='__main__':
 p=argparse.ArgumentParser(description='Biblioteka ujęć W moim mieście')
 p.add_argument('model',choices=[*K,'wszystko','lista'],nargs='?',default='lista')
 p.add_argument('--u',type=float);p.add_argument('--czas',type=float,default=.65);p.add_argument('--szerokosc',type=int,default=720)
 p.add_argument('--plik',type=Path)
 a=p.parse_args()
 if a.model=='lista':
  for n,(_,tytul,dzial,_) in K.items(): print(dzial,' / ',tytul,' → ',n)
 elif a.model=='wszystko':
  from multiprocessing import Pool
  (BASE/'podglad').mkdir(exist_ok=True)
  with Pool(4) as pool:pool.map(podglad,list(K))
 else:
  if a.szerokosc<90 or a.szerokosc>2160 or a.szerokosc%9:p.error('Szerokość w zakresie 90–2160 musi być wielokrotnością 9.')
  if a.u is not None and not 0<=a.u<=1:p.error('Użyj wartości --u z zakresu 0–1.')
  dst=a.plik or Path(a.model+'.png')
  kadr(a.model,a.u,a.czas,a.szerokosc).save(dst)
  print(dst.resolve())
