# Architektura Robo Perception

CLI odczytuje ograniczony rozmiar danych lokalnych, buduje ramki lib-prct i deleguje statystyki oraz parowanie do biblioteki. Wyniki eksportuje do JSON na stdout. Opcjonalne okno Tk deleguje analizę do CLI i biblioteki; warstwa transportowa ROS 2 przez lib-ros jest planowana; nie istnieje sterowanie ruchem. Bez sieci w runtime.
