# Stemming
from nltk.stem import PorterStemmer

ps = PorterStemmer()

text = "The students are studying different subjects and playing games"
words = text.split()

print("Original words:\t Stemmed words")

for word in words:
    print(word, "\t\t", ps.stem(word))