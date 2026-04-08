# 🧠 PDLO — Personal Digital Life Optimizer (OpenEnv)

## 🚀 Overview

PDLO is a real-world Reinforcement Learning environment that simulates how an AI agent can optimize daily human decisions such as studying, sleeping, and avoiding distractions.

The goal of the agent is to **maximize productivity and well-being** by choosing the best action based on time, energy, and tasks.

---

## 🎯 Motivation

In real life, people struggle with:

* Procrastination
* Poor time management
* Low productivity

This environment models these problems and allows an AI agent to learn **better decision-making policies**.

---

## 🧩 Environment Design

### 🔹 Observation Space

The agent receives:

* `time` → current time
* `energy` → energy level (0–100)
* `tasks` → list of available actions
* `focus` → concentration level

Example:

```json
{
  "time": "6 PM",
  "energy": 40,
  "tasks": ["study", "watch youtube"],
  "focus": 30
}
```

---

### 🔹 Action Space

The agent must return:

```json
{
  "action": "study | sleep | dsa",
  "duration": 60,
  "break_taken": false
}
```

---

### 🔹 Reward Function

The reward is computed as:

| Condition            | Reward |
| -------------------- | ------ |
| Correct decision     | +0.7   |
| Proper duration      | +0.2   |
| No unnecessary break | +0.1   |

Final reward range: **0.0 → 1.0**

---

## 📊 Tasks

### 🟢 Task 1 (Easy)

* Scenario: Study vs YouTube
* Expected: `study`

---

### 🟡 Task 2 (Medium)

* Scenario: Low energy at night
* Expected: `sleep`

---

### 🔴 Task 3 (Hard)

* Scenario: Productive vs distraction
* Expected: `dsa`

---

## ⚙️ OpenEnv Compliance

The environment follows OpenEnv specifications:

* `reset()` → initializes environment
* `step(action)` → returns (observation, reward, done, info)
* `state()` → returns current state

Uses typed models:

* Observation
* Action
* Reward

---

## 🤖 Inference Strategy

The agent uses a hybrid approach:

* Gemini API for intelligent reasoning
* Rule-based fallback for guaranteed correctness

This ensures:

* Stable outputs
* Correct decisions
* High reward scores

---

## 📈 Baseline Results

```text
[START]
[STEP] task=0 score=1.0
[STEP] task=1 score=1.0
[STEP] task=2 score=1.0
[END] total_score=3.0
```

---

## 🛠️ Setup Instructions

### 1. Install dependencies

```
pip install -r requirements.txt
```

---

### 2. Set API Key

For local:

```
set GOOGLE_API_KEY=your_key
```

For Hugging Face:

* Add in Secrets:

```
GOOGLE_API_KEY = your_key
```

---

### 3. Run

```
python inference.py
```

---

## 🐳 Docker

Build and run:

```
docker build -t pdlo .
docker run pdlo
```

---

## 📁 Project Structure

```
pdlo-openenv/
│
├── app/
│   ├── env.py
│   ├── models.py
│   ├── tasks.py
│   ├── graders.py
│
├── inference.py
├── openenv.yaml
├── Dockerfile
├── requirements.txt
├── README.md
```

---

## 🌍 Real-World Applications

* AI productivity assistants
* Smart scheduling systems
* Student learning optimization
* Behavioral AI systems

---

## 🏁 Conclusion

PDLO is a unique RL environment that focuses on **human decision optimization** rather than games. It demonstrates how AI can improve real-life productivity through structured decision-making and reward-based learning.
