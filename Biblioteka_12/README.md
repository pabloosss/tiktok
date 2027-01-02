# Ekstremalny poziom trudności

Biblioteka 12 do serii „W moim mieście”. Zawiera modele postaci, stworzenia, budynki, efekty, rekwizyty i animowane ujęcia. Pełny katalog ma 50 podglądów oraz 7 modeli do eksportu w formacie GLB 2.0.

W paczce ZIP rozpakuj cały folder i otwórz plik `index.html`. Miniatury i modele są w paczce. Katalog działa offline. Przyciski GLB prowadzą do statycznych modeli. Animacje można zmieniać i renderować w Pythonie.

## Odtworzenie katalogu z kodu

Przejdź do folderu Biblioteka_12 w systemie Linux albo WSL. Potrzebujesz Pythona 3.10+ i g++ z C++17.

```sh
python3 -m pip install numpy pillow
sh build.sh
python3 katalog.py wszystko
python3 eksport.py
```

Otwórz lokalny plik `index.html`. Lista funkcji, parametry, szczegóły dotyczące eksportu i przykłady animacji znajdują się w [instrukcji](README.txt).
