print("Hello Vijay, How Can I Help You !")
while True:
    user = input("You: ")
    if user.lower() in ["bye", "exit", "quit"]:
       print("Bot: Goodbye! ")
       break
    elif user.lower() in ["hello", "how are you?"]:
        print("Bot: Fine ! What About You?")
    elif user.lower() in ["i need some help"]:
        print("Bot: ask anything")
    elif user.lower() in ["  "]:
        print("Bot: You didn't ask anything")
        
    else:
        print("Bot: You said ->", user)
    