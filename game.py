# game.py
from ai import ask_ai

game_state = {
    "turn": 1,
    "hp": 100,
    "affection": -5,
    "scene": "研究所の入口"
}

while True:
    player_input = input("行動 > ")
    reply = ask_ai(game_state, player_input)
    print("\nAI:", reply)

    game_state["turn"] += 1
