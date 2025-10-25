from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer
bot= ChatBot("mybot", logic_adapters=['chatterbot.logic.MathematicalEvaluation', 'chatterbot.logic.BestMatch', 'chatterbot.logic.TimeLogicAdapter'])
trainer = ListTrainer(bot)

trainer.train(["Hi",
                "Hello",
                "How are you?",
                "I am fine, thank you.",
                "What is your name?",
                "My name is ChatBot.",
                "What can you do?",
                "I can chat with you and answer your questions.",
                "Tell me a joke.",
                "Why did the chicken cross the road? To get to the other side!",
                "What is the capital of France?",
                "The capital of France is Paris.",
                "which movie do you like?",
                "1.lucifer,2.emburan,3.padakalam"])

trainer.train(["lucifer",
               "timing for liciver is 9:00 PM",])

trainer.train(["emburan",
               "show is at 3:00",])


while True:
    try:
        q= input("Ask me anything: ")
        if q.lower() == 'exit':
            print("Exiting the chatbot. Goodbye!")
            break

        else:
            response = bot.get_response(q)
            print(response)

    except Exception as e:
        print(f"An error occurred: {e}")