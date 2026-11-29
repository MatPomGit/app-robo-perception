# Komponenty

`src/perception_cli.py`: walidacja ograniczeń wejścia, raportowanie i delegacja do lib-vis. `config/perception-dependencies.json`: przypięty commit biblioteki. `examples/frames.synthetic.json`: mała deterministyczna próbka syntetyczna. GUI dostępne opcjonalnie; ROS 2 planowany.

CLI ma tryb demonstracyjny i tekstowe podsumowanie; nadal udostępnia niezmieniony raport JSON. Wersja pochodzi z manifestu komponentu.

`src/perception_gui.py` jest opcjonalną cienką warstwą Tk: wybór lokalnego pliku, demo i jawny eksport. Korzysta z tej samej analizy i formatowania co CLI; nie wykonuje własnych algorytmów.
