# Postacie i rekwizyty 3D

Biblioteka zawiera 17 postaci, 19 rekwizytów i gotową sypialnię. Python buduje modele z brył, ustawia stawy, gesty i mimikę, a renderer C++17 oblicza obraz na procesorze. Rozmiary, kolory oraz ruch można zmieniać bezpośrednio w kodzie.

Repozytorium zawiera kod źródłowy bez gotowych filmów, głosów i scenariuszy. Pakiet nie oferuje eksportu siatek do FBX, GLB ani Roblox Studio.

![Katalog 17 postaci i 19 rekwizytów](docs/katalog.jpg)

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
| Nocny opiekun, szczeniak i stwór z sufitu | `nightkeeper`, `dog`, `ceiling` |
| Tarcza, miecz, drewniany miecz, bransoletka, klucz i moneta | `shield`, `sword`, `wood`, `bracelet`, `key`, `coins` |
| Krótkofalówka, stoper, paczka, plecak, gotówka, kapeć, wiertło i kamera | `radio`, `watch`, `parcel`, `bag`, `cash`, `slipper`, `drill`, `webcam` |
| Tort ze świeczkami, piłka, szafa, skrzydlate serce i łóżko | `cake`, `toyball`, `wardrobe`, `heart`, `bed` |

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

## Sypialnia z opiekunem i psem

```python
import modele as m

t = 0.4
m.clear()
m.props.room(t)
m.actor("nightkeeper", t, mode="under", pos=(0.12, 0, -0.32))
m.actor("dog", t, sit=1, pos=(1.04, 0.03, 0.87), rot=-21)
m.render(cam=(0.2, 2.4, 6.8), target=(0.2, 2.1, -1),
         w=760, h=466, night=0.4, dof=0).save("pokoj.png")
```

- Opiekun leży w trybie `mode="under"` i stoi w trybie `mode="stand"`. W pozycji stojącej zmieniaj `phase` od 0 do 1, aby wykonał pełny krok. Domyślnie mruga sam.
- Pies siada przy `sit=1`. Aby szedł, ustaw `sit=0` i zmieniaj `walk` od −1 do 1 i z powrotem.
- W `m.props.room(t)` możesz wyłączyć lampkę przez `light=False` lub pominąć łóżko, kołdrę i szafę przez `bed=False`, `blanket=False` i `wardrobe=False`.
- Przy osobnym ustawianiu rekwizytów `m.props.wardrobe(t, opening=1, eyes=1)` uchyla drzwi i odsłania oczy, a `m.props.cake(t, blow=1)` gasi świeczki. Animuj te parametry od 0 do 1.

## Widok spod sufitu

Stwór zwisa z punktu `(0, 0, 0)` w kierunku ujemnej osi Y. Kamera patrzy w górę. Niewielkie przesunięcie w osi Z ustala górę kadru.

```python
import modele as m

m.clear()
m.box((0, 0.094, 0), (7, 0.18, 7), "#28466a!")
m.actor("ceiling", t=0.4, emerge=1, jaw=0.74, attack=0)
m.render(cam=(0, -4.18, 0.001), target=(0, 0, 0),
         w=512, h=512, fov=46, night=0.2, roll=-16, dof=0).save("sufit.png")
```

Steruj wyłanianiem się stwora (`emerge`), otwarciem paszczy (`jaw`) i skokiem w stronę kamery (`attack`). Każdy parametr przyjmuje wartości od 0 do 1.

W gotowej sypialni umieść stwora nad dywanem, wywołując `m.actor("ceiling", t)` wewnątrz `with m.group((0, 5.8, 1.6)):`. Ustaw `cam=(0, 1.62, 1.601)` i `target=(0, 5.8, 1.6)`, aby łóżko nie zasłaniało widoku.

Geometria bieżącej klatki jest wspólna dla jednego procesu. Przy równoległym renderowaniu używaj osobnych procesów. Testy obejmują budowę wszystkich modeli, zmianę pozy, punkty montażu i pionowy format obrazu.
