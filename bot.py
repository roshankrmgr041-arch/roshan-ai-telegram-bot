
import os
import requests
from flask import Flask, request

TOKEN = os.environ["BOT_TOKEN"]
URL = f"https://api.telegram.org/bot{TOKEN}"

app = Flask(__name__)

@app.route("/", methods=["GET"])
def home():
    return "Roshan AI Bot is running!"

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json or {}
    message = data.get("message", {})
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text", "")

    if not chat_id:
        return "OK"

    if text == "/start":
        reply = "Namaste! Welcome to Roshan AI Bot 🤖"
    elif text == "/help":
        reply = "Mujhse koi bhi sawal pooch sakte ho!"
    else:
        reply = "Namaste! Aapne kaha: " + text

    requests.post(
        f"{URL}/sendMessage",
        json={"chat_id": chat_id, "text": reply},
        timeout=15
    )
    return "OK"

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)
  
