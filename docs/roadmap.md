# Plan rozwoju Robo Perception

Wersja planu: 1.0.1, 3 grudnia 2026 r.

## Stan i granice

Wersja źródłowa 0.3.0, bez zatwierdzonego wydania. Aplikacja analizuje lokalne nagrania RGB, głębi i LWIR w CLI oraz opcjonalnym GUI Tk. Raportuje braki i jakość próbek. Parowanie wymaga wspólnej podstawy czasu; nie jest synchronizacją zegarów ani kalibracją sensorów.

Analizę i parowanie zapewnia [lib-vis](https://github.com/MatPomGit/lib-vis) w wersji rozwojowej przypiętej do `30e2273f36b7e0f0be439af742d45fc54a7bc4a4`. Pin jest zapisany w [konfiguracji](../config/perception-dependencies.json) i [requirements.txt](../requirements.txt). Adapter lib-ros pozostaje planowany. Aplikacja nie wysyła poleceń, nie komunikuje się z robotem i nie przesyła nagrań przez sieć podczas analizy.

[ARC-Robo](https://github.com/MatPomGit/arc-robo/blob/main/.gitmodules) ma własny pin tego APP. W [scenariuszu integracyjnym ARC-Robo](https://github.com/MatPomGit/arc-robo/blob/be0edc50002a6245af8c92f9e5d0aced970c1f5c/docs/integration.md) adapter ARC mapuje syntetyczne komunikaty [ROS Sim](https://github.com/MatPomGit/app-ros-sim) do analizy RGB-D. Test offline używa dwóch syntetycznych ramek (jedna para w tolerancji 25 ms, 50% poprawnych próbek głębi), bez DDS i Gazebo. Odbiór natywny na pinach ARC pozostaje otwarty; samodzielna aplikacja nie ma wejścia ROS 2. [ROS Monitor](https://github.com/MatPomGit/app-ros-monitor) odpowiada za telemetrię i sesje rosbag2, nie za analizę ramek. Nie zamieniaj wyników syntetycznych na dowód z fizycznych czujników.

[CI z testami CLI i współdzielonej analizy GUI](https://github.com/MatPomGit/app-robo-perception/actions/runs/47084542252) przeszło na `35bba05b8bb5a4177c47c4a2ab37b8cc15a7d024`. Testy nie potwierdzają ręcznej obsługi i renderowania okna Tk ani walidacji fizycznej.

## Priorytety i kryteria odbioru

| Priorytet | Zadanie | Kryterium odbioru |
| --- | --- | --- |
| P0 | Domknąć lokalny odbiór 0.3.0. | Na przypiętym SHA uruchomić instalację, CLI i ręczne otwarcie syntetycznego nagrania w GUI. Porównać raport jakości z CLI bez opcji parowania z raportem GUI dla tego samego wejścia. Parowanie sprawdzić osobno w CLI; w GUI sprawdzić błędne dane i anulowanie zapisu. Zanotować wersję Tk i środowisko. |
| P0 | Rozszerzyć powtarzalną analizę offline dla ARC-Robo. | Zachować istniejący test RGB-D i dodać osobną małą, jawnie syntetyczną próbkę LWIR. Nie sugerować, że ROS Sim generuje LWIR. Zachować piny APP/LIB, podstawę czasu, jednostki, tolerancję parowania oraz liczniki braków i odrzuceń. Sprawdzić brak surowych ramek w raporcie oraz wrażliwe metadane. |
| P1 | Odebrać istniejące mapowanie syntetycznego RGB-D w ARC. | W izolowanym Jazzy/Gazebo na pinach ARC potwierdzić format, jednostki, ramkę optyczną, podstawę czasu i parowanie po stronie analizy. Próg 250 ms jest techniczny, nie naukowy. Import samodzielnego pliku i transport ROS 2 w APP pozostają odrębnymi opcjami. |
| P1 | Przygotować odrębny odbiór fizyczny. | Dla każdej badanej konfiguracji udokumentować układ odniesienia, odległość roboczą, kalibrację, zegary i warunki odniesienia. Dane przechowywać poza publicznym repo; status obecnie `NOT_RUN`. |
| P2 | Rozważyć podgląd obrazów lub adapter ROS 2. | Wprowadzić tylko na podstawie wymagania odbiorcy i osobnego testu zgodności. Stabilizacja interfejsu i wydanie wymagają oddzielnych dowodów, audytu licencji i zgody. |

Zobacz [architekturę](../ARCHITECTURE.md), [testy](testing.md) i [wydania](releases.md).
