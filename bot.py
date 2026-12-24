
import os
import requests

TOKEN = os.environ["BOT_TOKEN"]
CHANNEL = os.environ["CHANNEL_ID"]

def react(message_id):
    url = f"https://api.telegram.org/bot{TOKEN}/setMessageReaction"
    data = {
        "chat_id": CHANNEL,
        "message_id": message_id,
        "reaction": [{"type": "emoji", "emoji": "❤️"}]
    }
    return requests.post(url, json=data).json()

print("Bot is ready!")
