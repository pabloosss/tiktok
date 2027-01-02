# Modele do serii „W moim mieście”

W tym katalogu są modele i animacje z odcinków „Podatek od potwora” i „Piekło”. Lista zawiera 49 ustawień, w tym warianty tych samych modeli. Funkcja `lift` z pliku `winda.py` pozwala otworzyć drzwi i zapalić przycisk. W pliku `underworld.py` jest diabeł z animowanym spojrzeniem i mową, dostępny pod nazwą `goblin`.

## Podgląd modeli

Na Linux lub WSL z Pythonem 3.10+ i g++ wykonaj w tym folderze

```sh
python3 -m pip install numpy pillow
sh build.sh
python3 katalog.py wszystko
```

Otwórz lokalny plik `index.html`. Miniatury zostaną wygenerowane w folderze `podglad`. W wersji ZIP są gotowe do użytku offline. Wyszukiwarka obsługuje polskie nazwy i nazwy funkcji. [Instrukcja, parametry i przykład łączenia modeli](README.txt).

Przy dodawaniu kolejnych elementów zachowaj istniejące nazwy i warianty. Do każdego modelu dopisz przykład ujęcia i zaktualizuj katalog. Nagrania i pliki produkcyjne pozostają poza repozytorium.
