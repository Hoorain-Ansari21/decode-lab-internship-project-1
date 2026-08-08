print("\n---- Welcome To Rule-Based AI ChatBot ----\n")


# This dictionary is the "brain" of the chatbot
# Each key is a question the bot understands, each value is the answer it gives back
# The "__" are just placeholders, they get replaced with real values inside info()
Data = {
    "hello": f"Hello! Nice to meet you __",
    "my name?": f"Your name is __.",
    "my age?":  f"Your age is __.",
    "i like you": "Thank you!, I like you too!!",
    "what are you doing?": "I'am chatting with you!",
    "bye": "GoodBye!"
}


# This function handles asking the user for their name and/or age
# It has three switches (first, name, age) that control what it asks for
def info(first=False, name=False, age=False):
    # first=True is only used once, right when the program starts
    # it asks for both name and age together
    if first:
        name = input("Enter your name: ").strip().title()
        Data["my name?"] = f"Your name is {name}."
        Data["hello"] = f"Hello! Nice to meet you {name}"

        age = int(input("Enter your age: "))
        Data["my age?"] = f"Your age is {age}."

    # after the program has started, name and age get asked separately
    # depending on which one the user wants to change
    else:
        if name:
            name = input("Enter your name: ").strip().title()
            Data["my name?"] = f"Your name is {name}."
            Data["hello"] = f"Hello! Nice to meet you {name}"


        if age:
            age = int(input("Enter your age: "))
            Data["my age?"] = f"Your age is {age}."



# This function makes user input easier to match
# It turns everything to lowercase and removes any extra/odd spacing
def clean_input(inp):
    inplst = inp.lower().split()   # split() breaks the sentence into words and removes extra spaces
    return " ".join(inplst)        # join() puts the words back together as one clean sentence

# strip() isn't used here because it only removes spaces from the left and right ends
# split() handles this better since it also cleans up extra spaces in the middle of the sentence



# This function decides what to do with whatever the user typed
def process(inp):
    cleanedInp = clean_input(inp=inp)   # clean the input first so matching works properly
    x = False   # this flag tracks whether a "change" request was already handled

    # Special case: if the user wants to change their saved name or age
    if "change" in cleanedInp:
        if "name" in cleanedInp:
            info(name=True)   # ask only for the new name
            print(f"\n---- Your name has been changed! ----\n")
            x = True

        if "age" in cleanedInp:
            info(age=True)   # ask only for the new age
            print(f"\n---- Your age has been changed! ----\n")
            x = True

    # Normal case: only runs if this input was NOT a "change" request
    if not x:     
        # Data.get() looks for the input as a key in Data
        # if it's not found, it uses the fallback message instead of crashing
        response = "--> " + Data.get(cleanedInp, "Sorry!, I have no info about your question!")
        print(response)



# Ask for name and age once, right when the program starts
info(first=True)



# This is the main loop that keeps the chatbot running until the user quits
while True:

    inp = input("\nAsk Any thing: ")
    cleanedInp = clean_input(inp=inp)

    # typing "quit" is the only way to exit the loop
    if cleanedInp == "quit":
        break

    process(inp=inp)   # send whatever the user typed to the process function


print("\n---- See you Later! ----\n")
