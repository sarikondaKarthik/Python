#Count vowels in a string
text = "education"
vowels = "aeiou"
count = 0
for i in range(len(text)):
    if text[i] in vowels:
        count += 1
    else:
        count = count
print(count)