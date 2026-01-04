# 🎮 ECHO-STATE: Decision Strike

A **real-time 2D shooting game with a decision-based choice loop**, built completely in **Python using Pygame**.  
This project focuses on **game state design, risk–reward mechanics, and player-driven difficulty progression**, similar to modern indie and AAA gameplay systems.

---

## 🧠 Core Concept

**ECHO-STATE: Decision Strike** is not just a shooting game.

It combines:
- **Action gameplay (shooting, enemies, bosses)**
- **Choice Loop mechanics**, where player decisions permanently affect difficulty and rewards

Every choice matters.  
Every run feels different.

---

## ✨ Key Features

### 🔫 Shooting Gameplay
- Player movement with keyboard
- Bullet firing and collision detection
- Multiple enemies with increasing difficulty

### 🔁 Choice Loop System (Core Feature)
- At fixed time intervals, the game pauses
- Player must choose between **two risk–reward options**
- Each choice permanently alters:
  - Enemy speed
  - Spawn rate
  - Score rewards

### 📈 Progression System
- Level-based scaling
- Increasing enemy health and speed
- Boss fight every 5 levels

### ⏱ Pressure Mechanics
- Global countdown timer
- Player health system
- Game ends when time or HP reaches zero

### 🏆 Leaderboard (Persistent)
- High scores saved locally in `leaderboard.json`
- Displays top scores on game over screen

### 🧠 Game Architecture
- State-driven design
- Difficulty scaling through player decisions
- Replayable and extendable structure

---

## 🎮 Controls

| Key | Action |
|---|---|
| Arrow Keys | Move player |
| SPACE | Shoot |
| A | Choose LEFT option (during choice loop) |
| D | Choose RIGHT option (during choice loop) |
| ESC | Quit game |

---

## 🛠 Tech Stack

- **Language:** Python 3
- **Library:** Pygame
- **Storage:** JSON (for leaderboard)
- **Platform:** Desktop (Windows / Linux / macOS)
