# Postacie i rekwizyty 3D

Biblioteka zawiera 14 postaci i 14 rekwizytów. Modele powstają proceduralnie. Python buduje geometrię z brył, ustawia stawy, gesty i mimikę, a renderer C++17 oblicza obraz na procesorze. Rozmiary, kolory oraz ruch można zmieniać bezpośrednio w kodzie.

Repozytorium zawiera kod źródłowy bez gotowych filmów, głosów i scenariuszy. Pakiet nie oferuje eksportu siatek do FBX, GLB ani Roblox Studio.

![Katalog 14 postaci i 14 rekwizytów](docs/katalog.jpg)

## Pierwsze uruchomienie

Potrzebujesz Pythona 3.10 lub nowszego, kompilatora g++ albo clang++ z obsługą C++17 i dwóch bibliotek wymienionych w pliku requirements.txt. W katalogu zawierającym ten plik README wykonaj kolejno poniższe polecenia.

```sh
python -m pip install -r requirements.txt
python build.py
python katalog.py
```

Jeśli Twój system używa polecenia `python3`, zastąp nim `python`. Na Windows możesz użyć `py` i kompilatora g++ z MinGW-w64 dostępnego w PATH. Zmienna środowiskowa CXX pozwala wskazać plik wykonywalny kompilatora.

Program zapisuje planszę z nazwami wszystkich modeli w `podglad/katalog.png`. Skompilowany plik renderera powstaje w katalogu `modele`. Po zmianie kodu C++ lub przeniesieniu źródeł na inny komputer uruchom ponownie `python build.py`.

## Podgląd ruchu

Poniższe polecenie tworzy 48 kolejnych klatek, czyli dwie sekundy ruchu przy 24 klatkach na sekundę. Wynik trafi do `podglad/kuba/00000.png` i kolejnych plików. Przy ponownym generowaniu tej samej postaci skrypt zastąpi pliki o tych samych nazwach. Użyj `--out`, aby zachować osobne wersje.

```sh
python katalog.py --model kuba --frames 48 --fps 24 --size 512
python katalog.py --model wolf --out podglad/wariant2
python -m unittest -v
```

## Dostępne modele

| Grupa | Identyfikatory |
| --- | --- |
| Chłopiec w żółtej bluzie, Kuba i nauczyciel | `boy`, `kuba`, `teacher` |
| Chłopiec w piżamie, mama, tata, babcia, dentysta i niemowlę | `pj`, `mom`, `dad`, `grandma`, `dentist`, `baby` |
| Wilk, żołnierz w czarnej zbroi, złoty strażnik, rogaty olbrzym i mały stwór | `wolf`, `guard`, `guardian`, `monster`, `slime` |
| Tarcza, miecz, drewniany miecz, bransoletka, klucz i moneta | `shield`, `sword`, `wood`, `bracelet`, `key`, `coins` |
| Krótkofalówka, stoper, paczka, plecak, gotówka, kapeć, wiertło i kamera | `radio`, `watch`, `parcel`, `bag`, `cash`, `slipper`, `drill`, `webcam` |

## Własna klatka

Uruchom przykład w katalogu zawierającym pakiet `modele`. Oś Y jest skierowana w górę, a postacie domyślnie patrzą w stronę dodatniej osi Z. Kąty są podawane w stopniach. Kolejność dłoni odpowiada lewej i prawej stronie kadru przy widoku z przodu.

```python
import modele as m

m.clear()
m.actor("kuba", t=0.4, mood="smile", arms=(18, 19), wave=(37, 7),
        left=(m.props.shield, (7, -16, 0), 0.79))
m.render(cam=(0, 1.65, 4.7), target=(0, 1.22, 0), w=720).save("kuba.png")
```

Każdą klatkę rozpocznij od `m.clear()`. Dodaj dowolną liczbę modeli przed wywołaniem `m.render()`. Domyślny obraz jest pionowy w proporcjach 9 na 16. Podaj oba wymiary `w` i `h`, jeśli potrzebujesz innego formatu.

- `m.actor(nazwa, t, ...)` przyjmuje czas w sekundach. Dla kolejnych klatek przyjmij `t = numer_klatki / fps`.
- Postacie z `m.PEOPLE` obsługują obrót głowy `head`, rozstaw rąk `arms`, wysunięcie rąk `wave`, krok `stride`, mrugnięcie `blink` i otwarcie ust `talk`. Przykładowe miny to `smile`, `neutral`, `sad`, `angry`, `shock`, `laugh` i `scared`. Funkcja zwraca położenia dłoni w przestrzeni świata.
- Do dłoni przypisz funkcję rekwizytu, np. `right=m.props.sword`, lub trójkę złożoną z funkcji, obrotu oraz skali. Parametry postaci i przykładowe ruchy znajdziesz w `modele/__init__.py`.
- Wilk obsługuje skok `leap`, odsłanianie kłów `snarl` i odrzut `shock`. Olbrzym obsługuje między innymi `knee`, `reach`, `soft` oraz `roar`. Wartości tych parametrów zmieniaj płynnie w przedziale od 0 do 1. Dostępne są też współrzędne oczu i nadgarstka olbrzyma.
- Złoty strażnik jest figurą na postumencie z obracającą się aureolą. Każdy model ma własny zakres ruchu.

Geometria bieżącej klatki jest wspólna dla jednego procesu. Przy równoległym renderowaniu używaj osobnych procesów. Testy obejmują budowę wszystkich modeli, zmianę pozy, punkty montażu i pionowy format obrazu.
