# Search and Replace in File

file = open("sample.txt", "r")
data = file.read()
file.close()

old_word = input("Enter word to search: ")
new_word = input("Enter new word: ")

data = data.replace(old_word, new_word)

file = open("sample.txt", "w")
file.write(data)
file.close()

print("Word replaced successfully")
print(data)