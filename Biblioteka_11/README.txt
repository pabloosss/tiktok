W MOIM MIEŚCIE  •  BIBLIOTEKA 11
49 gotowych ustawień, w tym modele, rekwizyty, warianty i całe ujęcia.

PRZEGLĄDANIE
Rozpakuj całość i otwórz index.html w przeglądarce. Katalog działa offline. Kliknij obraz, żeby zobaczyć jego oryginalną miniaturę. Pod każdą kartą jest gotowy import do Pythona. Folder podglad zawiera pliki JPG 216 × 384 px.

MODELE
Modele i animacje tworzy silnik serii napisany w Pythonie i C++. Można zmieniać ruch, kamerę, kolory oraz łączyć postacie z innymi wnętrzami. Format źródłowy to kod proceduralny. Biblioteka nie wymaga nagrań, muzyki, poprzedniego filmu ani usług sieciowych.

URUCHOMIENIE
Linux lub WSL, Python 3.10+, g++ z C++17, pakiety NumPy i Pillow. W katalogu Biblioteka_11 wykonaj
python3 -m pip install numpy pillow
sh build.sh
python3 katalog.py lista
python3 katalog.py winda
python3 katalog.py winda --u 0.4 --plik uchylona.png
python3 katalog.py diabel --czas 1.5 --plik straznik.png
python3 katalog.py potwor --szerokosc 1080 --plik portret.png

Kompilacja tworzy lokalnie film.so. Polecenie z nazwą sceny zapisuje pojedynczy kadr PNG, domyślnie 720 × 1280. Ustawienie --u steruje fazą od 0 do 1. Parametr --czas ustawia czas w sekundach, odpowiada m.in. za ruch oczu i włosów. Polecenie „python3 katalog.py wszystko” ponownie tworzy wszystkie podglądy JPG w rozmiarze 216 × 384.

WŁASNE UJĘCIE
Przykład gotowego kadru do uruchomienia w skrypcie obok katalog.py

from katalog import kadr
kadr('winda', u=1, t=1.2, width=720).save('kabina.png')

Własne połączenie. Diabeł wychodzi z windy, a kamera powoli podjeżdża bliżej.

from katalog import Stage, clear, lift, goblin
from pathlib import Path
Path('klatki').mkdir(exist_ok=True)
for i in range(60):
    clear()
    u = i / 59
    st = Stage(i / 30, 720, 0)
    lift(st, opening=min(1, u * 2), pressed=True)
    goblin(st, pos=(0, 0.04, -1.26 + 2.1 * max(0, u - 0.5)), yaw=6, a=0.25)
    st.camera((0, 1.75, 0), 6.7 - 2 * u, yaw=6, pitch=3)
    st.show().save(f'klatki/{i:04d}.png')

Do złożenia niemego filmu z klatek możesz użyć
ffmpeg -framerate 30 -i klatki/%04d.png -c:v libx264 -pix_fmt yuv420p -crf 16 winda.mp4

WAŻNE NAZWY
Każdy import pod miniaturą to funkcja ustawiająca całą scenę wraz z kamerą. Aby wstawić sam model, wczytaj odpowiednią funkcję poniżej z modułu katalog. Położenie podaj jako pos=(x, y, z). Oś Y biegnie w górę, dodatnie Z wskazuje przód. Kąty są w stopniach. Nową klatkę zawsze zaczynaj od clear().

• lift(st, opening=1, pressed=False) — winda. 0 oznacza zamknięte drzwi, 1 pełne otwarcie. Środek podłogi w kabinie to (0, 0.04, -1.2).
• building(st), hallway(True), home(st), room(st), frontdoor(a=0) — korytarz, wejście do mieszkania, salon, przedpokój i jego drzwi.
• beast(st, pos=(0,0,0), rot=0, s=1, m='angry', pose='read', u=0.5, voice=st.lip) — leśny potwór. Pozostałe pozy to idle, point, explain, arms i protest. Funkcja zwraca punkty dłoni.
• hen(st), mayor(st, props=False), grandpa(st), grand(st), brother(st), angel(st) — kurczak, burmistrz, dziadek, dziadek z aureolą, Tomek i anioł.
• st.cast('dad'), st.cast('boy'), st.cast('mom'), st.cast('grandma') — Andrzej, Kuba, mama i pani Zosia. Typowe skale taty i Kuby to 1.07 i 0.88.
• goblin(st, yaw=10, a=0.3, speech=st.lip) — diabeł z „Piekła”. Funkcje hell(st), heaven(st) i framegate(st.t, p=0.6, gold=False) tworzą jego otoczenie, niebo i bramę.
• stereo(st.t), mitten(st.t), phone(True), check(), _paper(st.t), _key((0,1,0),0.4), signet(st.t), slipper() — głośnik, łapa, telefon, naklejka, krzyżówka, złoty klucz, sygnet, kapeć.
• _forest(st, cabin=False), _cabin(), _sedan(st, 0, 0, 0.5, False) — las, chatka i samochód bez kierowcy.

Dla zachowania oryginalnych wersji modeli trzymaj tę bibliotekę w osobnym folderze. Pliki winda.py, start.py, sting.py, lesny.py, paradise.py i underworld.py zawierają też gotowe sekwencje ruchu. Funkcja kadr() przygasza kolory o 25%. Samo st.show() daje obraz bez tej korekty.
