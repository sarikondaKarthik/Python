import re

text = """
My name is Karthik.
My email is karthik@gmail.com.
My phone number is 9876543210.
I am learning Python and Python is interesting.
My marks are 85, 90, and 95.
"""

# 1. re.match()
result = re.match(r"My",text.lstrip())
print(result.group() if result else "No match")

# 2. re.search()
result=re.search(r"My",text)
print(result.group() if result else "Not Match")


# 3. re.findall()
result=re.findall(r"\d+",text)
print(result)

# 4. re.finditer()
result=re.finditer(r"python",text,re.IGNORECASE)
for i in result:
    print("match:",i.group(),"pos:", i.start())


# 5. re.sub()
#re.sub(pattern, replacement, string, count=0, flags=0)
result=re.sub(r"Python","java",text,re.IGNORECASE)
print(result)

# 6. re.split()
#re.split(pattern, string, maxsplit=0, flags=0)
result = re.split(r"[,.\n]+",text.strip())
print(result)

# 7. re.compile()
#Compiles a regular expression pattern into a reusable Pattern object.
#re.compile(pattern, flags=0)
pattern = re.compile(r"\b[A-Za-z]+\b")
result=pattern.findall(text)
print(result)

# 8. re.fullmatch()
#Checks whether the entire string matches the given regular expression pattern.
#re.fullmatch(pattern, string, flags=0)
result = re.fullmatch(r"\d{10}", "9876543210")
print("fullmatch:")
print(result.group())