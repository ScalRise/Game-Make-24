# Make 24 (Python)

Eine konsolenbasierte Umsetzung des mathematischen Zahlenrätsels **Make 24** in Python. 
Ziel ist es, vier zufällig generierte Zahlen mithilfe der Grundrechenarten so schnell wie möglich zu **24** zu kombinieren.

## Features

- **Garantiert lösbare Aufgaben:** Ein integrierter Solver prüft vor jeder Runde, ob aus den vier gezogenen Zahlen tatsächlich `24` gebildet werden kann.
- **Solo- & Multiplayer-Modus:** Spiele alleine gegen deine eigene Bestzeit oder tritt lokal nacheinander gegen beliebig viele Mitspielende an.
- **Zeitmessung & Bestenliste:** Stoppt die benötigte Zeit pro Runde und speichert alle bisherigen Zeiten und Highscores für die Ergebnisübersicht im Hauptmenü.
- **Aufgeben-Funktion:** Mit der Eingabe `aufgeben` wird die laufende Runde beendet und eine gültige Beispiellösung angezeigt.
- **Eingabevalidierung:** Prüft automatisch, ob exakt die vier vorgegebenen Zahlen jeweils einmal verwendet wurden.

## Voraussetzungen & Installation

Es werden **keine externen Pakete** benötigt – das Programm nutzt ausschließlich Module der Python-Standardbibliothek (`os`, `random`, `time`, `re`).

- **Python 3.x**
- *(Optional)* **Visual Studio 2022** (Version 17.14+) mit Python-Workload

1. Repository klonen:
   ```bash
   git clone https://github.com
   cd Game-Make-24
   ```

2. Spiel starten:
   - **Im Terminal:**
     ```bash
     cd "Make 24"
     python Make_24.py
     ```
   - **In Visual Studio:** `Make 24.sln` öffnen und mit `F5` ausführen.

## Spielregeln & Steuerung

1. Pro Runde werden **vier Zahlen von 1 bis 9** vorgegeben.
2. Kombiniere alle vier Zahlen mit `+`, `-`, `*`, `/` und Klammern `(...)` so, dass das Ergebnis **24** ergibt.
3. Jede der vier Zahlen muss **genau einmal** vorkommen; die Reihenfolge ist beliebig.
4. **Hauptmenü-Befehle:**
   - `weiter` / `w` – Neues Spiel starten (Spieleranzahl wählen)
   - `ergebnisse` / `e` – Bisherige Zeiten aus Solo- und Multiplayer-Runden anzeigen
   - `beenden` / `b` – Programm verlassen

## Projektstruktur

```text
├── Make 24.sln              # Visual Studio Projektmappe
├── .gitignore               # Git-Ignore-Regeln
├── .gitattributes           # Git-Konfiguration für Zeilenenden
└── Make 24/
    ├── Make 24.pyproj       # Visual Studio Python-Projektdatei
    └── Make_24.py           # Hauptprogramm (Spiellogik, Solver & Menü)
```

