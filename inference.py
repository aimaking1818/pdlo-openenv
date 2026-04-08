import json
from google import genai
from app.env import PDLOEnv
from app.models import Action
import os 
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

env = PDLOEnv()

print("[START]")

total_score = 0

for task_id in range(3):
    obs = env.reset(task_id)

    # 🚀 STRONG PROMPT
    prompt = f"""
You are a STRICT decision AI.

You MUST follow rules and examples EXACTLY.

Rules:
1. If energy < 30 → action = "sleep"
2. If "dsa" in tasks → action = "dsa"
3. If "study" in tasks → action = "study"
4. NEVER choose distractions (youtube, instagram)

Examples:

Input:
Time: 6 PM, Energy: 40, Tasks: ["study", "watch youtube"]
Output:
{{"action": "study", "duration": 60, "break_taken": false}}

Input:
Time: 10 PM, Energy: 20, Tasks: ["assignment", "sleep"]
Output:
{{"action": "sleep", "duration": 60, "break_taken": false}}

Input:
Time: 4 PM, Energy: 70, Tasks: ["dsa", "instagram"]
Output:
{{"action": "dsa", "duration": 60, "break_taken": false}}

Now solve:

Time: {obs.time}
Energy: {obs.energy}
Tasks: {obs.tasks}

ONLY return JSON. No explanation.
"""

    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        text = response.text.strip()

        if "```" in text:
            text = text.split("```")[1]

        data = json.loads(text)

    except:
        data = {}

    # 🔥 FALLBACK LOGIC (IMPORTANT)
    if not data or "action" not in data:
        if obs.energy < 30:
            action_name = "sleep"
        elif "dsa" in obs.tasks:
            action_name = "dsa"
        elif "study" in obs.tasks:
            action_name = "study"
        else:
            action_name = obs.tasks[0]

        data = {
            "action": action_name,
            "duration": 60,
            "break_taken": False
        }

    action = Action(**data)

    _, reward, _, _ = env.step(action)

    total_score += reward.score

    print(f"[STEP] task={task_id} score={reward.score} feedback={reward.feedback}")

print(f"[END] total_score={total_score}")