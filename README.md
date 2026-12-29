<p align="center"><img src="https://raw.githubusercontent.com/mahmud-ibrahim-tech/mahmud-ibrahim-tech/main/docs/logo.webp" alt="Mahmud Ibrahim" width="72"></p>

# Industrial Robotic Arm Simulator

**Wie verändern sich Position und Bewegung eines Roboters, wenn sich seine Gelenkwinkel ändern?**

Eine interaktive Lernsimulation für Kinematik, Gelenksteuerung und einen vereinfachten Pick-and-Place-Ablauf.

[**Interaktive Demo öffnen**](https://mahmud-robotic-arm.streamlit.app/) · [Tests & GitHub Actions](https://github.com/mahmud-ibrahim-tech/industrial-robotic-arm/actions) · [Technikportfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/)

## Einblick in die Live-Demo

![Screenshot der tatsächlichen Lernsimulation](docs/preview.webp)

*Aufnahme der laufenden Lernanwendung im Dezember 2026, vor Aktualisierung des Logos. Alle Werte sind simuliert.*

[![Automatisierte Tests](https://github.com/mahmud-ibrahim-tech/industrial-robotic-arm/actions/workflows/portfolio-tests.yml/badge.svg)](https://github.com/mahmud-ibrahim-tech/industrial-robotic-arm/actions/workflows/portfolio-tests.yml)

## So funktioniert das Modell

```mermaid
flowchart LR
  A["Hand- oder Automatikbetrieb"] --> B["Gelenksteuerung"]
  B --> C["Vorwärtskinematik"]
  C --> D["TCP-Koordinaten"]
  D --> E["2D / 3D Visualisierung"]
  B --> F["Greifer und Zyklusstatus"]
```

*Vereinfachtes Funktionsmodell, keine industrielle Schaltungs- oder Sicherheitsdokumentation.*

## Selbst ausprobieren

Einen Gelenkwinkel verändern und die TCP-Position beobachten. Danach den automatischen Pick-and-Place-Modus starten und den Ablauf mit der manuellen Bewegung vergleichen.

**Fragen zum Weiterlernen:** Warum ändern sich mehrere Koordinaten, wenn ein Gelenk gedreht wird? Welche reale Mechanik fehlt im vereinfachten Modell?

---

## Technische Dokumentation

Interaktive 2D- und 3D-Simulation eines Industrieroboters
mit drei Drehgelenken und automatisierter
Pick-and-Place-Ablaufsteuerung.

## Projektziel

Simulation der Roboterbewegung durch mathematische
Vorwärtskinematik, Gelenksteuerung und
automatisierte Bewegungsabläufe.

## Funktionen

- Interaktive 3D-Roboterdarstellung (WebGL)
- Isometrische 3D-Projektion, 2D-Seitenansicht und Draufsicht ohne WebGL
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
- 22 automatisierte Unit-Tests

## Technologien

- Python
- NumPy
- Plotly 2D / 3D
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
| app.py | Interaktive 2D-/3D-Bedienoberfläche |
| visualization.py | 2D-Projektion und SVG-basierte Plotly-Darstellung |
| test_visualization.py | Tests für Projektion, Greifer und Werkstück |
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

22 automatisierte Tests für Kinematik, Ablaufsteuerung und Darstellung. Die Ergebnisse sind unter [GitHub Actions](https://github.com/mahmud-ibrahim-tech/industrial-robotic-arm/actions) einsehbar.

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

## Mahmud Ibrahim — Engineering Portfolio

[Interactive Mahmud Ibrahim portfolio](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/) · [LinkedIn](https://www.linkedin.com/in/mahmud-ibrahim-tech/)

Explore all five independent learning simulations and interactive challenges in one place.

## Portfolio

[Weitere Lernprojekte / More learning projects](https://github.com/mahmud-ibrahim-tech)

## Online-Demo

[Streamlit-Anwendung öffnen](https://mahmud-robotic-arm.streamlit.app) (Kostenloser Dienst; die Anwendung kann bei Inaktivität pausieren.)

**Version 1.2:** Die WebGL-freie isometrische Projektion ist die Standardansicht. Sie zeigt die dreidimensionale Geometrie in einer festen Perspektive per SVG-Plotly, mit Zoom, Hover und Gelenksteuerung. Seiten- und Draufsicht bleiben verfügbar. Die interaktive 3D-Kamera ist optional und benötigt WebGL. Alle vier Ansichten verwenden dieselbe Kinematik und Automatiklogik.


## Herkunft, Rechte und Datenschutz

[Quellen- und Rechtehinweise](SOURCE_PROVENANCE.md) · [Drittanbieter-Lizenzen](THIRD_PARTY_NOTICES.md) · [Nutzungs- und Datenschutzhinweise](https://mahmud-ibrahim-tech.github.io/mahmud-ibrahim-tech/privacy.html). Lernprojekt mit KI-Unterstützung; keine industrielle Zertifizierung oder geschäftliche Zugehörigkeit.
