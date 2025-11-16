import random
import string
print("*******Welcome to Code-Decode Section*******")
print("\n Lets Start The Operation... \n")
a = int(input("Enter the operation 1.Code or 2.Decode: "))
# <-------- ENCODER -------->
if a == 1:
    print("\n Let's Encode your input \n")
    sentence = (input("Enter your Sentence: "))
    def random3():
        return ''.join(random.choices(string.ascii_lowercase, k=3))
    words = sentence.split()
    new_words = []
    for word in words:
        if len(word) < 3:
            new_words.append(word[::-1])
        else:
            prefix = random3()
            suffix = random3()
            modified = word[1:] + word[0]
            new_words.append(prefix + modified + suffix)
    result = ' '.join(new_words)
    print("\nYour input in code language is:",result)
    print("\n Thank You !!! \n")
# <-------- DECODER -------->
elif a == 2:
    print("Let's Decode your input ")
    sentence=(input("Enter your Sentence: "))
    def random3():
        return ''.join(random.choices(string.ascii_lowercase, k=3))
    words = sentence.split()
    new_words = []
    for word in words:
        if len(word) <= 5:
            new_words.append(word[::-1])
        else:
            modified = word[3:-3]
            new_words.append(modified[-1]+modified[:-1])
    result = ' '.join(new_words)
    print("\nYour Decoded input is:",result)
    print("\n Thank You !!! \n")
else:
    print("Invalid Option Selected !")