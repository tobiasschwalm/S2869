# S2869 - Lernumgebung

Lernumgebung für den Kurs **Prinzipien und Architekturen in der Softwareentwicklung**.

Alle Übungen gibt es in zwei Varianten: **Java** (Ordner `src/`) und **Python** (Ordner `src_python/`). Die Aufgabenstellung ist identisch – wählen Sie die Sprache, mit der Sie arbeiten möchten.

---

## Schnellstart mit DevContainer (empfohlen)

Voraussetzungen: [Docker Desktop](https://www.docker.com/products/docker-desktop) und [VS Code](https://code.visualstudio.com/) mit der Extension **Dev Containers** (`ms-vscode-remote.remote-containers`).

1. Repository klonen
2. Ordner in VS Code öffnen
3. Wenn VS Code fragt: **„Reopen in Container"** wählen – oder über die Befehlspalette (`Ctrl+Shift+P`) → _Dev Containers: Reopen in Container_
4. Warten bis der Container gebaut ist (einmalig ~2 min)

Danach stehen Java 21, Python 3, Node.js und PlantUML direkt im integrierten Terminal zur Verfügung.

---

## Aufbau

Jede Aufgabe enthält:

- **Quelldateien** mit `TODO`-Markierungen (eigene Implementierung)
- **Unit-Tests**, die nach der Implementierung grün sein sollen
  – Java: `*Test.java` · Python: `test_*.py`
- **`aufgabe.pdf`** mit der Aufgabenstellung
- **`Makefile`** mit den Targets `compile`, `test`, `run`, `clean`

---

## Workflow

### 1. Datei öffnen

Eine Datei mit TODOs öffnen:

- **Java**: `*.java` aus dem Ordner `src/<aufgabe>/`
- **Python**: `*.py` aus dem Ordner `src_python/<aufgabe>/`

### 2. Implementieren

Die mit `// TODO` (Java) bzw. `# TODO` (Python) markierten Stellen ausfüllen.

### 3. Testen

**Option A – Test-Explorer (empfohlen, ein Klick)**

Reagenzglas-Symbol in der Seitenleiste öffnen – dort erscheinen alle Tests (Java und Python) und lassen sich einzeln, pro Aufgabe oder gesamt per Play-Button ausführen und debuggen.

**Option B – VS Code Task**

- `Ctrl+Shift+B` → **Kompilieren** (Build-Default-Task)
- `Ctrl+Shift+P` → _Tasks: Run Test Task_ → **Tests ausführen**

Die Tasks wirken immer auf die Aufgabe der gerade geöffneten Datei – bei Java wie bei Python. Kompilierungsfehler erscheinen direkt im **Problems**-Panel.

**Option C – Terminal**

```bash
# Java
cd src/14_strategy
make test      # kompiliert und führt Tests aus
make run       # startet das Hauptprogramm
make clean     # löscht kompilierte Dateien

# Python
cd src_python/14_strategy
make test      # führt die Unit-Tests aus (unittest)
make run       # startet das Hauptprogramm
make clean     # löscht den Bytecode-Cache
```
