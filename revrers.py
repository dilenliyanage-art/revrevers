class Reveeerse:
    def __init__(self, s=""):
        self.s = s
word = input("Enter a word: ")
obj = Reveeerse(word)
print("Reversed string:", obj.s[::-1])