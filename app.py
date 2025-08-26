
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

chatBot = ChatBot('My ChatBot')

trainer = ChatterBotCorpusTrainer(chatBot)
trainer.train("./Train/")

from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    response = chatBot.get_response(user_input)
    return jsonify({"reply": str(response)})

if __name__ == "__main__":
    app.run(debug=True)
