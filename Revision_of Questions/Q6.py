# print first letter or word is vowel or not
word=input("Enter the word : ")

first_char=word.strip()[0]
if first_char in "AEIOUaeiou":
    print("The first character is vowel")
else:
    print("The first character is not vowel")