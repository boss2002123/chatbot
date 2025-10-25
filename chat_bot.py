from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer
import webbrowser

# import pyttsx3


chatbot= ChatBot("mybot",logic_adapters=['chatterbot.logic.MathematicalEvaluation','chatterbot.logic.BestMatch','chatterbot.logic.TimeLogicAdapter']) #if error occurs # and edit time with pass

trainer = ChatterBotCorpusTrainer(chatbot)

trainer.train("chatterbot.corpus.english","chatterbot.corpus.english.conversations")

# def speak(text):
#     text_engine = pyttsx3.init()
#     text_engine.say(text)
#     text_engine.runAndWait()

# q= input("Ask me anything: ")

while True:
    try:
        q = input("Ask me anything: ")
        if q.lower() == 'exit':
            print("Exiting the chatbot. Goodbye!")
            break
        
        elif "search" in q.lower():

            print("Searching...",q.split("search")[1])

            url= "https://www.google.com/search?q=" + q.split("search")[1]
            webbrowser.get().open(url)
            print(url)

        else:
            response = chatbot.get_response(q)
            print(response)
            # speak(str(response))
        

        
        
    


    # except (KeyboardInterrupt, EOFError, SystemExit):w
    #     print("\nExiting the chatbot. Goodbye!")
    #     break
    except Exception as e:
        print(f"An error occurred: {e}")

# response = chatbot.get_response("Hello, how are you")
# print(response)