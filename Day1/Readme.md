Python string methods
1. Case Conversion Methods:
Method	One-line explanation
upper()	Converts all characters into uppercase.
lower()	Converts all characters into lowercase.
capitalize()	Converts the first character to uppercase and the remaining characters to lowercase.
title()	Converts the first character of each word into uppercase.
swapcase()	Converts uppercase to lowercase and lowercase to uppercase.
casefold()	Converts a string into a normalized lowercase form for caseless comparison.

2. Searching Methods:
Method	One-line explanation
find()	Returns the first index of a substring; returns -1 if not found.
rfind()	Returns the last index of a substring; returns -1 if not found.
index()	Returns the first index of a substring; raises ValueError if not found.
rindex()	Returns the last index of a substring; raises ValueError if not found.
count()	Counts the occurrences of a substring.
startswith()	Checks whether a string starts with a specified prefix.
endswith()	Checks whether a string ends with a specified suffix.

3. Checking Methods (Boolean Methods):
Method	One-line explanation
isalpha()	Returns True if all characters are alphabetic.
isalnum()	Returns True if all characters are alphanumeric.
isascii()	Returns True if all characters are ASCII characters.
isdecimal()	Returns True if all characters are decimal digits.
isdigit()	Returns True if all characters are digits.
isnumeric()	Returns True if all characters are numeric.
isidentifier()	Checks whether a string is a valid Python identifier.
islower()	Checks whether all cased characters are lowercase.
isupper()	Checks whether all cased characters are uppercase.
istitle()	Checks whether a string follows title-case formatting.
isspace()	Returns True if all characters are whitespace.
isprintable()	Checks whether all characters are printable.

4. Removing Methods:
Method	One-line explanation
strip()	Removes specified characters from both ends.
lstrip()	Removes specified characters from the left side.
rstrip()	Removes specified characters from the right side.

5. Splitting and Joining Methods:
Method	One-line explanation
split()	Splits a string into a list from left to right.
rsplit()	Splits a string into a list from right to left.
splitlines()	Splits a string at line boundaries.
join()	Joins iterable elements into a single string using a separator.
partition()	Splits a string into three parts using the first occurrence of a separator.
rpartition()	Splits a string into three parts using the last occurrence of a separator.

6. Replacing and Modifying Methods:
Method	One-line explanation
replace()	Replaces occurrences of a substring with another substring.
translate()	Replaces characters according to a translation table.
maketrans()	Creates a translation table for use with translate().
expandtabs()	Replaces tab characters with spaces.

7. Alignment and Formatting Methods
Method	One-line explanation
center()	Centers a string within a specified width.
ljust()	Left-aligns a string within a specified width.
rjust()	Right-aligns a string within a specified width.
zfill()	Adds zeros to the left side of a string.
format()	Inserts values into placeholders in a string.
format_map()	Formats a string using a mapping such as a dictionary.

8. Encoding Methods
Method	One-line explanation
encode()	Converts a string into bytes using a specified encoding.

9. Other Useful String Operations
These are built-in functions or operators, not string methods.
Function / Operator	One-line explanation
len()	Returns the number of characters in a string.
ord()	Returns the Unicode code point of a character.
chr()	Returns the character represented by a Unicode code point.
str()	Converts an object into a string.
min()	Returns the smallest character based on Unicode value.
max()	Returns the largest character based on Unicode value.
sorted()	Returns a sorted list of string characters.
reversed()	Returns an iterator that traverses characters in reverse order.
in	Checks whether a substring exists in a string.
+	Concatenates two strings.
*	Repeats a string a specified number of times.
[]	Accesses a character using indexing.
[:]	Extracts a substring using slicing.


Important differences for interviews
Methods	Difference
find() vs index()	find() returns -1; index() raises ValueError when not found.
lower() vs casefold()	casefold() is more aggressive and suitable for caseless comparisons.
isdecimal() vs isdigit() vs isnumeric()	Their accepted numeric characters become progressively broader.
split() vs rsplit()	split() works from the left; rsplit() works from the right.
strip() vs replace()	strip() removes characters from the ends; replace() substitutes matching substrings anywhere.
partition() vs split()	partition() returns exactly three parts; split() returns a list of parts.
isalnum() vs isalpha()	isalnum() accepts letters and numbers; isalpha() accepts only letters.