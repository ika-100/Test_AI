# game.py
from ai import ask_ai

game_state = {
    "turn": 1,
    "hp": 100,
    "affection": 0,
    "trust_level": "low",   # ← 追加
    "scene": "研究所の入口"
}

while True:
    player_input = input("行動 > ")
    reply = ask_ai(game_state, player_input)
    print("\nAI:", reply)

    game_state["turn"] += 1


    # --- 信頼度変化 ---
    if game_state["affection"] < 0:
        game_state["trust_level"] = "low"
    elif game_state["affection"] < 5:
        game_state["trust_level"] = "mid"
    else:
        game_state["trust_level"] = "high"

    if "話" in player_input:
        game_state["affection"] += 1
    if "無視" in player_input:
        game_state["affection"] -= 1
