import random

def player(prev_play, opponent_history=[]):
    if prev_play != "":
        opponent_history.append(prev_play)

    if not opponent_history:
        return random.choice(["R", "P", "S"])

    # Counter move function
    def counter(move):
        return {"R": "P", "P": "S", "S": "R"}[move]

    # Pattern detection (last 3 moves)
    if len(opponent_history) >= 3:
        last_three = opponent_history[-3:]
        for i in range(len(opponent_history) - 3):
            if opponent_history[i:i+3] == last_three:
                if i + 3 < len(opponent_history):
                    return counter(opponent_history[i+3])

    # Frequency strategy
    most_common = max(set(opponent_history), key=opponent_history.count)
    return counter(most_common)