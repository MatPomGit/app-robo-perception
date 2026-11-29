# Robo Perception

Aplikacja badawcza do analizy zarejestrowanych ramek RGB, głębi oraz LWIR. Aplikacja realizuje lokalny odczyt danych JSON, ocenę jakości i opcjonalne parowanie na wspólnym zegarze za pośrednictwem lib-prct.

```bash
git clone https://github.com/MatPomGit/lib-prct.git
git -C lib-prct checkout 42b246aeb5d7f95662e377b7071eaa811b6b1d26
python -m pip install -e lib-prct
python src/perception_cli.py examples/frames.synthetic.json --left rgb --right depth --tolerance-ns 5
```

Najprostszy test po instalacji biblioteki:

```bash
python src/perception_cli.py --demo --summary
```

Własny plik: `python src/perception_cli.py dane.json --summary`. Bez `--summary` wynik ma format JSON. `--help` pokazuje opcje, a `--version` bieżącą wersję. Wymaga Python 3.11+. Wynik JSON trafia na stdout, bez zapisu surowych danych i bez komunikacji z robotem. GUI, akwizycja ROS 2 i kalibracja pozostają planowane. Nie potwierdzono pracy na sprzęcie ani gotowości do wydania. Kod własny: Apache-2.0. Wydanie oraz prawa do zależności i danych wymagają osobnego sprawdzenia.
