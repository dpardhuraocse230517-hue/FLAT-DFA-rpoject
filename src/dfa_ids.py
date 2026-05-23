states = {
    ('q0', 'L'): 'q1',
    ('q1', 'F'): 'q2',
    ('q2', 'F'): 'q3',
    ('q3', 'F'): 'q4'
}

accept_states = ['q4']

current = 'q0'

input_string = input("Enter traffic pattern: ")

for symbol in input_string:
    if (current, symbol) in states:
        current = states[(current, symbol)]
    else:
        break

if current in accept_states:
    result = "Intrusion Detected"
else:
    result = "Normal Traffic"

print(result)

with open("logs.txt", "a") as file:
    file.write(f"{input_string} --> {result}\n")