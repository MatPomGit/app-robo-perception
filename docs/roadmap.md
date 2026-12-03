# Plan rozwoju Robo Perception

Wersja planu: 1.0.0, 3 grudnia 2026 r.

## Stan i granice

Wersja źródłowa 0.3.0, bez zatwierdzonego wydania. Aplikacja analizuje lokalne nagrania RGB, głębi i LWIR w CLI oraz opcjonalnym GUI Tk. Raportuje braki i jakość próbek. Parowanie wymaga wspólnej podstawy czasu; nie jest synchronizacją zegarów ani kalibracją sensorów.

Analizę i parowanie zapewnia [lib-vis](https://github.com/MatPomGit/lib-vis) w wersji rozwojowej przypiętej do `30e2273f36b7e0f0be439af742d45fc54a7bc4a4`. Pin jest zapisany w [konfiguracji](../config/perception-dependencies.json) i [requirements.txt](../requirements.txt). Adapter lib-ros pozostaje planowany. Aplikacja nie wysyła poleceń, nie komunikuje się z robotem i nie przesyła nagrań przez sieć podczas analizy.

[ARC-Robo](https://github.com/MatPomGit/arc-robo/blob/main/.gitmodules) ma własny pin tego APP. [ROS Sim](https://github.com/MatPomGit/app-ros-sim) dostarcza syntetyczne RGB-D, lecz nie jest obecnie wejściem tej aplikacji. [ROS Monitor](https://github.com/MatPomGit/app-ros-monitor) odpowiada za telemetrię i sesje rosbag2, nie za analizę ramek. Nie zamieniaj wyników syntetycznych na dowód z fizycznych czujników.

## Priorytety i kryteria odbioru

| Priorytet | Zadanie | Kryterium odbioru |
| --- | --- | --- |
| P0 | Domknąć lokalny odbiór 0.3.0. | Na przypiętym SHA uruchomić instalację, CLI i ręczne otwarcie syntetycznego nagrania w GUI. Porównać raporty APP dla tego samego wejścia, sprawdzić błędne dane i przerwanie zapisu. Zanotować wersję Tk i środowisko. |
| P0 | Przygotować powtarzalną analizę offline dla ARC-Robo. | Użyć małej jawnie syntetycznej próbki RGB, głębi i LWIR. Zachować piny APP/LIB, podstawę czasu, jednostki, tolerancję parowania oraz liczniki braków i odrzuceń. Sprawdzić brak surowych ramek w raporcie oraz wrażliwe metadane. |
| P1 | Uzgodnić minimalny import syntetycznego RGB-D. | Tylko jeśli odbiorca potwierdzi potrzebę: jeden import offline z ROS Sim i test zgodności formatu, jednostek oraz podstawy czasu. Nie deklarować transportu native ani obsługi LWIR na tej podstawie. |
| P1 | Przygotować odrębny odbiór fizyczny. | Dla każdej badanej konfiguracji udokumentować układ odniesienia, odległość roboczą, kalibrację, zegary i warunki odniesienia. Dane przechowywać poza publicznym repo; status obecnie `NOT_RUN`. |
| P2 | Rozważyć podgląd obrazów lub adapter ROS 2. | Wprowadzić tylko na podstawie wymagania odbiorcy i osobnego testu zgodności. Stabilizacja interfejsu i wydanie wymagają oddzielnych dowodów, audytu licencji i zgody. |

Zobacz [architekturę](../ARCHITECTURE.md), [testy](testing.md) i [wydania](releases.md).
