def grade_task(task, action):
    expected = task["expected"]

    score = 0.0

    if action.action == expected:
        score += 0.7
    else:
        return 0.1, "Wrong decision"

    if action.duration >= 30:
        score += 0.2
    else:
        return score, "Too short"

    if not action.break_taken:
        score += 0.1

    return score, "Good decision"