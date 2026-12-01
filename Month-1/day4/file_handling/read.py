'''file = open("notes.txt", "r")
content = file.read()

print(content)

file.close()'''


with open("notes.txt", "r") as file:
    content = file.read()
    print(content)

print()
#appending content
with open("notes.txt", "a") as file:
    file.write("\nI am presenting file handling")

with open("notes.txt", "r") as file:
    content = file.read()
    print(content)