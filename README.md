# Kinetiq – Physics Simulation Framework

**High-quality 2D physics simulations for viral video generation**

Kinetiq ist ein performantes Python-Framework zur Erstellung von 2D-Physiksimulationen mit deterministischer Video- und Audioausgabe. Es nutzt Pymunk für die Physik, Pygame für headless Rendering und FFmpeg zur Echtzeit-MP4-Kodierung über Memory-Pipes.

Jede Simulation ist durch einen Seed deterministisch reproduzierbar.

---

## 🎯 Features

- ✅ **Modulare Architektur** – Registry-System für Engines, Entities und Worlds
- ✅ **Deterministische Simulation** – Reproduzierbare Ergebnisse via Seed
- ✅ **Headless Rendering** – Kein Fenster nötig, direkt in MP4
- ✅ **Quality Presets** – Low/Balanced/High/Ultra für verschiedene Hardware
- ✅ **CLI + Interaktiv** – Flexible Bedienung
- 🚧 **Physics-Based Audio** – Kollisionsbasierte Sound-Synthese (in Entwicklung)

---

## 🚀 Installation

### Voraussetzungen

- Python ≥ 3.13
- FFmpeg (für Video-Kodierung)
- Fedora Linux (andere Distributionen möglich)

### Schritt-für-Schritt

```bash
# 1. Repository klonen
git clone https://github.com/TuxMarcel/kinetiq.git
cd kinetiq

# 2. Virtual Environment erstellen
python3.13 -m venv .venv
source .venv/bin/activate

# 3. Dependencies installieren
pip install pymunk pygame numpy scipy pyyaml

# 4. FFmpeg installieren (Fedora)
sudo dnf install ffmpeg

# 5. Testen
python main.py --list

📖 Bedienung
Interaktiver Modus

bash
```
python main.py
```

Zeigt ein Menü mit allen verfügbaren Welten und fragt Parameter ab.
CLI-Modus

bash
```
# Alle Welten auflisten
python main.py --list

# Welt rendern mit Parametern
python main.py test_drop --fps 60 --duration 5 --seed 42

# Custom Output-Pfad
python main.py test_drop -o output/my_video.mp4

# Quality Preset
python main.py test_drop --quality high
```


🏗️ Architektur

kinetiq/
├── core/                    # Framework-Kern
│   ├── registry.py          # Dynamic Registry (Engines/Entities/Worlds)
│   ├── entity.py            # BaseEntity ABC
│   ├── engine.py            # BaseEngine ABC
│   └── experiment.py        # BaseExperiment ABC
│
├── entities/                # Physikalische Bausteine
│   ├── circle.py            # Kreis-Entity
│   ├── rectangle.py         # Rechteck-Entity
│   ├── polygon.py           # Polygon-Entity (n-gon)
│   └── segment.py           # Statische Linie/Wand
│
├── engines/                 # Physik-Engines
│   └── pymunk_engine.py     # Standard Pymunk Engine
│
├── renderer/                # Visualisierung
│   └── pygame_capturer.py   # Headless Pygame → NumPy Array
│
├── pipeline/                # Video/Audio Pipeline
│   ├── runner.py            # SimulationRunner
│   └── video_encoder.py     # FFmpeg Pipe Encoder
│
├── worlds/                  # Szenen-Definitionen
│   └── test_drop/           # Test-Welt (Circle + Segment)
│       └── scene.py
│
└── output/                  # Gerenderte Videos

🔧 Development
Neue Entity hinzufügen

python
# entities/my_entity.py
from core.entity import BaseEntity
from core.registry import entities

@entities.register("my_entity")
class MyEntity(BaseEntity):
    def _calculate_moment(self):
        return ...
    
    def _create_shape(self):
        return ...

Neue World hinzufügen

python
# worlds/my_world/scene.py
from core.experiment import BaseExperiment
from core.registry import worlds
from engines.pymunk_engine import PymunkEngine

@worlds.register("my_world")
class MyWorld(BaseExperiment):
    name = "my_world"
    description = "My custom world"
    
    def setup(self):
        self.engine = PymunkEngine()
        # Entities hinzufügen...
13


🐛 Bekannte Probleme

    Audio-System noch nicht implementiert
    Trail-Konfigurierbarkeit fehlt
    FFmpeg-Check beim Startup fehlt

Siehe BACKLOG.md für vollständige Roadmap.

Kinetiq – Built with ❤️ for viral physics content
