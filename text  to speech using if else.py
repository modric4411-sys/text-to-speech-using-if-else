import pyttsx3

engine = pyttsx3.init()

print("Choose a message to speak:")
print("1. Greeting")
print("2. Time message")
print("3. Goodbye")

choice = input("Enter your choice (1/2/3):")

if choice == "1":
    text = "Hello! Welcome to the python text to speech program."
elif choice == "2":
    text = "Sorry, I cannot tell the time right now."
elif choice == "3":
    text = "Goodbye! Have a great day."
else:
    text = "Invalid choice. Please try again."

engine.say(text)
engine.runAndWait()
