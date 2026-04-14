class ReverseString:
    def reserve_words(self, string):
        return " ".join(string.split()[::-1])


rev = ReverseString()
sentence = "Hell, How are you doing"
reverse_sentence = rev.reserve_words(sentence)

print(reverse_sentence)