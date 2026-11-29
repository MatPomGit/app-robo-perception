# Robo Perception

Aplikacja badawcza do analizy zarejestrowanych ramek RGB, głębi oraz LWIR. Pierwsza wersja 0.1.0 realizuje lokalny odczyt danych JSON, ocenę jakości i opcjonalne parowanie na wspólnym zegarze za pośrednictwem lib-prct.

```bash
git clone https://github.com/MatPomGit/lib-prct.git
git -C lib-prct checkout 0b5bfc6f7ef4146cead2b149612d67eca6e4b1f0
python -m pip install -e lib-prct
python src/perception_cli.py examples/frames.synthetic.json --left rgb --right depth --tolerance-ns 5
```

Wymaga Python 3.11+. Wynik JSON trafia na stdout, bez zapisu surowych danych i bez komunikacji z robotem. GUI, akwizycja ROS 2 i kalibracja pozostają planowane. Nie potwierdzono pracy na sprzęcie ani gotowości do wydania. Licencje wymagają zatwierdzenia.
