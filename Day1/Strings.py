#String indexing

s = "Python Programming"
print(s[0])
print(s[5])
print(s[-1])
print(s[::-2])


#String slicing
# text[start : stop : jumps]
#Slicing extracts a portion of a string.

text = "java Python"
print([text[1:6:2]])
print(text[::-1])

#string methods

text = "programming"

print(text.upper())
print(text.lower())
print(text.capitalize())
print(text.casefold())
print(text.startswith("P"))
print(text.endswith("ing"))
print(text.count("a"))
print(text.find("RAMM"))
print(text.swapcase()) #converts uppercase letters to lowercase and lowercase letters to uppercase.
print(text.title())


#Split
# Splits a string from left to right and returns a list.
#string.split(separator, maxsplit)
text = "java,pythonn,c,c++,GO"
s = text.split(",")
print(s)
# split() – Divides a string into a list using a separator.
#rsplit() – Divides a string from right to left.
#splitlines() – Divides a string at line boundaries.
#partition() – Divides a string into three parts at the first separator
#rpartition() – Divides a string into three parts at the last separator
s = text.rsplit(",",2)
print(s)
s1 = " text ,lines, do, or,diee  "
s=s1.splitlines()
print(s)

#zfill:
#zfill() is a Python string method that adds zeros to the beginning of a string until it reaches the specified width.
#string.zfill(width)

text = "strings are easyy"
print(text.zfill(50))
#string.removeprefix(prefix)
print(text.removeprefix("strings"))
print(text.removeprefix("easy"))

#center()
#Centers a string within a specified width.
#string.center(width, fillchar)

text="python"
print(text.center(10,"*"))

#ljust()
#Left-aligns a string and adds padding characters on the right.
#string.ljust(width, fillchar)
print(text.ljust(10,"*"))

#rjust()
#Right-aligns a string and adds padding characters on the left.
#string.rjust(width, fillchar)