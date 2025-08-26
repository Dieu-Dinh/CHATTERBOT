from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

chatBot = ChatBot('My ChatBot')

with open("train_list.txt", "r", encoding="utf-8") as f:
    lines = [line.strip() for line in f if line.strip()]

trainer = ListTrainer(chatBot)
trainer.train(lines)