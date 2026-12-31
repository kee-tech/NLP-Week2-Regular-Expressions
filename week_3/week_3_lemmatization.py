import nltk

from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag
from nltk.stem import WordNetLemmatizer

# Download necessary NLTK data
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('wordnet')

# Sample text
text = "The students are studying different subjects and playing games"

# Tokenization
words = word_tokenize(text)
print("Tokens:", words)

# Part-of-Speech Tagging
pos_tags = pos_tag(words)
print("POS Tags:", pos_tags)

# Lemmatization
lemmatizer = WordNetLemmatizer()

lemmatized_words = [lemmatizer.lemmatize(word) for word in words]

print("\nLemmatized words (default nouns):", lemmatized_words)