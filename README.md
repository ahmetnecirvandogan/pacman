# Pacman Multi-Agent Search


This project implements various AI agents for a multi-agent version of Pacman, where Pacman must navigate layouts while avoiding (or hunting) ghosts. The implementation focuses on adversarial search algorithms and heuristic evaluation functions.

---

## Overview

Developed as part of the **UC Berkeley CS 188 Introduction to Artificial Intelligence** course.

## 🛠️ Usage

### Running the Agents
You can run different agents using the following commands:

**Reflex Agent:**
```bash
python3 pacman.py -p ReflexAgent -l testClassic
```

**Minimax Agent (Depth 2):**
```bash
python3 pacman.py -p MinimaxAgent -l smallClassic -a depth=2
```

**Alpha-Beta Agent:**
```bash
python3 pacman.py -p AlphaBetaAgent -a depth=3 -l smallClassic
```

**Expectimax Agent:**
```bash
python3 pacman.py -p ExpectimaxAgent -l minimaxClassic -a depth=3
```

### Options:
- `-l [layout]`: Specify the map (e.g., `tinyClassic`, `mediumClassic`, `trappedClassic`).
- `-p [agent]`: Specify the Pacman agent class.
- `-a [args]`: Pass arguments to the agent (e.g., `depth=2`).
- `-n [number]`: Number of games to play.
- `-q`: Run without graphics (quiet mode).

---

## 💯 Evaluation & Autograding

To validate the implementation and check scores for each question:

```bash
python3 autograder.py
```

To run a specific question (e.g., Question 2 - Minimax):
```bash
python3 autograder.py -q q2
```

---

## 📂 Project Structure

- `multiAgents.py`: Main file containing all implemented agents and evaluation functions.
- `pacman.py`: The main file that runs Pacman games.
- `game.py`: Logic for the Pacman world (GhostState, AgentState, etc.).
- `util.py`: Useful data structures for search.
- `graphicsDisplay.py`: Graphics for Pacman.
- `layouts/`: Directory containing different map configurations.

---
