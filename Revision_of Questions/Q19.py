#find vowel count
text = "Hello World! Welcome to Python."
vowels="AEOIUaeiou"
vowel_count=0
for i in text:
    if i in vowels:
        vowel_count+=1
print("The all vowels =>",vowel_count)