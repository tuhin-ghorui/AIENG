#vowels in string
vowels = "aeiou"
text = input("write any word: ").lower()
index = len(text) - 1
count = 0

for i in range(0, index + 1):
    for char in vowels:
        if text[i] == char:
            count+=1
print("Total vowels: ", count)