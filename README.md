# Robo Perception

Aplikacja do lokalnej analizy nagrań ramek RGB, głębi i LWIR. Raportuje jakość próbek, a w CLI umożliwia parowanie czasowe na wspólnym zegarze.

## Szybki start

Python 3.11+ i Git. W izolowanym środowisku:

```bash
python run.py --demo --summary
```

Okno aplikacji (opcjonalna systemowa obsługa Tk):

```bash
python run.py --gui
```

Wybierz Open recording lub Demo, a następnie opcjonalnie Save report. CLI: `python run.py dane.json --summary`; bez `--summary` otrzymasz JSON. Parowanie: `--left rgb --right depth --tolerance-ns 5`. Opcje: `--help`, `--version`.

Raport nie zawiera surowych próbek, ale identyfikatory i czasy mogą być wrażliwe. Nie zapisuje danych automatycznie, nie komunikuje się z robotem. ROS 2, podgląd obrazów i kalibracja urządzeń pozostają planowane. Brak walidacji na fizycznych sensorach.

[Plan rozwoju](docs/roadmap.md)

Kod własny: [Apache-2.0](LICENSE). Zewnętrzne zależności i dane zachowują własne warunki. Brak zatwierdzonego wydania.

`python run.py` otwiera okno; pierwsze uruchomienie tworzy `.venv` i instaluje przypięte zależności. Tkinter, Python i Git muszą być dostępne w systemie.


Linux: uruchom `run.sh` dwuklikiem (jeśli menedżer plików wykonuje skrypty) albo `./run.sh` w terminalu. Skrypt ma prawo wykonywania w Git i deleguje do `run.py`; argumenty CLI są przekazywane bez zmian. Jeśli menedżer otwiera tekst, wybierz Uruchom lub uruchom w terminalu.
