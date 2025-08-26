from tkinter import *
from nltk.corpus import wordnet
import pyttsx3

# initialize text-to-speech engine
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to get the meaning of a word using WordNet
def meaning():
    query = str(text.get())
    synsets = wordnet.synsets(query)
    res = ''
    
    if synsets:
        for syn in synsets:
            res += f"{syn.definition()}\n"
        spokenText.set(res)
        speak("The meaning is: " + res)
    else:
        res = "Meaning not found"
        spokenText.set(res)
        speak(res)

# Creating the window 
wn = Tk() 
wn.title("Priya's Dictionary")
wn.geometry('700x500')
wn.config(bg='SlateGray1')

# Tkinter variables
text = StringVar()
spokenText = StringVar()

# Entry widget for word input
entry = Entry(wn, textvariable=text, font=('Arial',14))
entry.pack(pady=10)

# Button to get meaning
btn = Button(wn, text="Get Meaning", command=meaning, font=('Arial',12))
btn.pack(pady=5)

# Label to display meaning
label = Label(wn, textvariable=spokenText, wraplength=600, justify="left", font=('Arial',12), bg="SlateGray1")
label.pack(pady=10)

wn.mainloop()
