from openai import OpenAI
from prompt import SYSTEM_PROMPT

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

def ask_ai(game_state, player_input):
    user_prompt = f"""
【現在のゲーム状態】
{game_state}

【プレイヤーの行動】
{player_input}
"""

    res = client.chat.completions.create(
        model="phi3",  # ← ここだけ変更
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.8
    )

    return res.choices[0].message.content
