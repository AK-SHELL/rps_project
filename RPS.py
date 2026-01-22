import random

def player(prev_play, opponent_history=[]):
    # New match → reset state
    if prev_play == "":
        opponent_history.clear()
        return random.choice(["R", "P", "S"])

    opponent_history.append(prev_play)

    beats = {"R": "P", "P": "S", "S": "R"}

    # Counter frequency-based behavior
    if len(opponent_history) > 8:
        most_common = max(set(opponent_history), key=opponent_history.count)
        return beats[most_common]

    # Anti-reactive randomness
    if random.random() < 0.6:
        return beats[prev_play]

    return random.choice(["R", "P", "S"])
