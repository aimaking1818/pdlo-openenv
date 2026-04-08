from app.models import Observation, Action, Reward
from app.tasks import TASKS
from app.graders import grade_task

class PDLOEnv:
    def __init__(self):
        self.task = None

    def reset(self, task_id=0):
        self.task = TASKS[task_id]
        return Observation(**self.task["input"])

    def step(self, action: Action):
        score, feedback = grade_task(self.task, action)

        reward = Reward(score=score, feedback=feedback)

        return (
            Observation(**self.task["input"]),
            reward,
            True,
            {}
        )

    def state(self):
        return self.task