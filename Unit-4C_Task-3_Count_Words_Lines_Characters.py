# Count Words, Lines and Characters

file = open("sample.txt", "r")

data = file.read()

words = len(data.split())
lines = len(data.splitlines())
characters = len(data)

print("Words:", words)
print("Lines:", lines)
print("Characters:", characters)

file.close()