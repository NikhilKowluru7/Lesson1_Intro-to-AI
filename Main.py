name = input("Hello, What is your name?")
print("Nice to meet you",name)
mood = input("How are you feeling today? (good/bad)").lower()
if mood == "good":
    print("That's nice to hear!")
elif mood == "bad":
    print("I'm soo sorry to hear about that!")
else:
    print("It's ok, I understand it's difficult to express your feelings!")
print("That was a nice little talk, goodby for now",name)
