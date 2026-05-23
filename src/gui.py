from tkinter import *

states = {
    ('q0', 'L'): 'q1',
    ('q1', 'F'): 'q2',
    ('q2', 'F'): 'q3',
    ('q3', 'F'): 'q4',

    ('q0', 'S'): 'q5',
    ('q5', 'S'): 'q6',
    ('q6', 'S'): 'q7',
    ('q7', 'S'): 'q8'
}

accept_states = ['q4', 'q8']

def detect():
    current = 'q0'
    input_string = entry.get()

    for symbol in input_string:
        if (current, symbol) in states:
            current = states[(current, symbol)]

    if current in accept_states:
        result.config(text="Intrusion Detected")
    else:
        result.config(text="Normal Traffic")

root = Tk()

root.title("DFA Intrusion Detection")

Label(root, text="Enter Traffic Pattern").pack()

entry = Entry(root)
entry.pack()

Button(root, text="Detect", command=detect).pack()

result = Label(root, text="")
result.pack()

root.mainloop()