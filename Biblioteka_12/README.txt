BIBLIOTEKA 12  •  W MOIM MIEŚCIE
Ekstremalny poziom trudności

PODGLĄD
Po rozpakowaniu ZIP otwórz index.html. Wpisz nazwę, kategorię albo funkcję. Kliknij miniaturę, aby skopiować kod generujący pojedynczy kadr. Przejdź do kolejnej karty strzałkami. Klawisz Esc zamyka podgląd. Pole wyszukiwania działa też bez polskich znaków.

GLB
Folder modele zawiera 7 statycznych obiektów. Stefan ma dwie wersje, bojową i z obrożą. Pozostałe pliki to Kacper, Mistrz, Cyklop, Glutek i Królik. Pliki można zaimportować do Blendera lub otworzyć w programie obsługującym GLB 2.0. Zawierają geometrię i kolory materiałów. Każdy model jest w jednej pozie bez szkieletu i bez klipów ruchu. Krawędzie prostopadłościanów są w eksporcie ostre. Ustawienia kamery, oświetlenie i korekcję kolorów stosuje silnik serii przy generowaniu obrazów.

URUCHAMIANIE KODU
Linux lub WSL, Python 3.10+, g++ obsługujący C++17. Polecenia uruchamiaj w tym katalogu. Do przeglądania gotowych obrazków i GLB w paczce ZIP nie potrzebujesz kompilatora.

python3 -m pip install numpy pillow
sh build.sh
python3 katalog.py lista
python3 katalog.py stefan --plik portret.png
python3 katalog.py podnoszenie --u 0.83 --czas 1.2 --szerokosc 720 --plik dach.png

W kopii pobranej z repozytorium po kompilacji odtwórz także miniatury i GLB. Poniższe dwa polecenia zastępują wygenerowane pliki o tych samych nazwach w folderach podglad i modele.

python3 katalog.py wszystko
python3 eksport.py

KATALOG
W module katalog.py funkcja kadr(klucz, u=None, t=.65, width=216, lip=0.) ustawia scenę i kamerę. Wartość u od 0 do 1 określa fazę ruchu lub ustawienie pozy. Parametr t podaje czas w sekundach, lip steruje otwarciem ust w ujęciach mówionych. Wybierz szerokość będącą wielokrotnością 9. Funkcja kadr uwzględnia przygaszenie kolorów o 25%. Własne sceny tworzone przez st.show() zachowują bazowe kolory.

PRZYKŁAD ANIMACJI
Zapisz poniższy kod jako klip.py obok katalog.py i wykonaj python3 klip.py.

from pathlib import Path
from katalog import kadr
Path('klatki').mkdir(exist_ok=True)
for i in range(60):
    kadr('lapy', u=i/59, t=i/30, width=720).save(f'klatki/{i:04d}.png')

Do złożenia niemego filmu możesz użyć polecenia
ffmpeg -framerate 30 -i klatki/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 lapy.mp4

NOWE UJĘCIE
Współrzędne modeli są lokalne. Oś Y wskazuje górę, dodatnie Z przód, kąty podawaj w stopniach. Każdy kadr zacznij od clear(). Podaj położenie, obrót poszczególnych modeli i ustaw kamerę dopiero po utworzeniu sceny.

from stage import Stage, clear
from stefan import stefan, _waste
from bohater import champ
clear()
st = Stage(0.9,720)
_waste(st)
stefan(st, pos=(0,0,-5), rot=4, pose='pet', u=.7)
champ(st, pos=(.55,0,1.8), rot=-12, m='shock', head=(-22,-11,0))
st.camera((0,3.8,0),14, yaw=-11, pitch=4, dof=4)
st.show().save('spotkanie.png')

ELEMENTY ŹRÓDŁOWE
stage.py, actors_r6.py, dragon.py — postacie, gesty, emocje, kamera i smok na bluzie. Kacper używa st.cast('boy'), wersja w piżamie st.cast('pj'). Bartek to st.cast('bully'), a Oliwia st.cast('mom').
bohater.py — champ(st, pos=(0,0,0), rot=0, s=1, m='shock') tworzy mistrza w szafirowej zbroi z koroną.
stefan.py — stefan(st, pos=(0,0,0), rot=0, s=1, pose='idle', u=.5). Pozy bojowe to idle, roar, hit, ouch i down. Po oswojeniu można użyć pet, fetch, sit, paw, roof oraz up. Model zwraca cztery punkty dłoni. _claw, _collar, _chest, _waste, _shock i _chips generują pazury, obrożę, skrzynię, pustkowie, falę uderzeniową oraz odłamki.
atak.py — cyklop(st, roar=.5) tworzy jednooką bestię. piesc, disk, rubble, pie, carton, folie, market, street i build_tower tworzą dłoń, portal, gruz, pizzę, karton, torbę, sklep, ulicę i wieżowiec.
miasto.py — slime i bunny to zwierzaki. _armor dodaje zbroje przyjaciół. _roof tworzy taras, _official animuje urzędniczkę, _frontdesk daje stanowisko komputerowe, _reception tworzy wnętrze, _building fasadę, _clinic_roof oddzielny dach, a _lift łączy dach z ruchem łap Stefana.
common.py, rules.py, town_r6.py i sets3.py — broń, tarcza, samochód, zegar, regały, rośliny i inne dekoracje.
model.py, render3.py, film.cpp i build.sh — opis geometrii oraz silnik renderujący obraz.

Gotowe animacje są dostępne przez civil(st,k,u), attack(st,k,u) i demon(st,k,u). Pełne listy ich kluczy to CIVIL w miasto.py, ATAK w atak.py i DEMON w stefan.py. Katalog przedstawia wybór ujęć i wariantów. Dodatkowe animacje są w kodzie.
