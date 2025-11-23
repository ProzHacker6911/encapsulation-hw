class ReverseString:
    def __init__(self, text):
        self.text = text
    def reverse_words(self):
        words = self.text.split()
        reversed_words = words[::-1]
        return " ".join(reversed_words)
user_input = input("Enter a sentence: ")
obj = ReverseString(user_input)
result = obj.reverse_words()
print("Reversed sentence:", result)