'''text = "Tuhin"
reversed_text = ""

for char in text:
    reversed_text = char + reversed_text

print(reversed_text)
'''

text = "hello"
reversed_text = ""
index = len(text) - 1

while index >= 0:
    reversed_text += text[index]
    index -= 1

print(reversed_text)
