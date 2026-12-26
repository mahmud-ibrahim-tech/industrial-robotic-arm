# Industrial Robotic Arm Simulator

Interaktive 3D-Simulation eines Industrieroboters
mit drei Drehgelenken und automatisierter
Pick-and-Place-Ablaufsteuerung.

## Projektziel

Simulation der Roboterbewegung durch mathematische
Vorwärtskinematik, Gelenksteuerung und
automatisierte Bewegungsabläufe.

## Funktionen

- Interaktive 3D-Roboterdarstellung
- Steuerung von drei Drehgelenken
- Handbetrieb und Automatikbetrieb
- Berechnung der TCP-Koordinaten
- Vorwärtskinematik
- Lineare Gelenkinterpolation
- Simulierte Pick-and-Place-Operationen
- Greifersteuerung
- Validierung der Gelenkwinkel
- Start- und Stopp-Funktion
- Zähler abgeschlossener Arbeitszyklen
- Ereignisprotokoll mit deutscher Zeitzone
- 12 automatisierte Unit-Tests

## Technologien

- Python
- NumPy
- Plotly 3D
- Streamlit
- Pandas
- Objektorientierte Programmierung (OOP)
- Trigonometrie
- Vorwärtskinematik
- Ablaufsteuerung
- Unit Testing
- Git und GitHub

## Projektstruktur

| Datei | Beschreibung |
|---|---|
| main.py | Kinematik und Gelenksteuerung |
| automation.py | Automatisierte Bewegungsabläufe |
| app.py | Interaktive 3D-Bedienoberfläche |
| test_main.py | Mathematische und funktionale Tests |
| requirements.txt | Python-Abhängigkeiten |

## Installation

```bash
pip install -r requirements.txt
```

## Anwendung starten

```bash
streamlit run app.py
```

## Tests ausführen

```bash
python -m unittest -v
```

## Testergebnisse

12 von 12 Unit-Tests erfolgreich bestanden.

## Lernziele

- Grundlagen der Industrierobotik
- Mathematische Modellierung
- Automatisierungstechnik
- Mechanische Bewegungsabläufe
- Softwarearchitektur
- Visualisierung und Testing

## Hinweis

Dieses Projekt dient dem selbstständigen Lernen
im Bereich Mechatronik, Robotik und Automatisierung.

Alle Bewegungen und Arbeitsprozesse werden simuliert.

Das Modell enthält keine vollständige
Kollisionsprüfung oder physikalische Dynamik
und ist nicht für die reale Robotersteuerung geeignet.

## Autor

Mahmud Ibrahim

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-robotic-arm.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)

Die interaktive 3D-Ansicht benötigt einen WebGL-fähigen Browser. Gelenksteuerung, Koordinaten und Automatiklogik sind auch ohne die 3D-Darstellung prüfbar.
