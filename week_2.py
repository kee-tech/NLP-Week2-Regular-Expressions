# write a program to implement regular expressions for text claning & pattern extraction..  
import re

# Sample input text
text = """
welcome to Anurag University!!!!
Contact us at: Email:faculty@gmail.com
phn:1234566789
website:https://www.anurag.edu.in

NLP is a field of AI that helps computers understand and process human languages.
"""

# USING REGULAR EXPRESSIONS

# Step 1: Text cleaning
cleaned_text = re.sub(r'[^\w\s]', '', text)
cleaned_text = re.sub(r'\s+', ' ', cleaned_text)

print("Cleaned text:")
print(cleaned_text)

# Step 2: Extract email addresses
email = re.findall(r'[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}', text)
print("\nExtracted email addresses:")
print(email)

# Step 3: Extract phone numbers
phone_numbers = re.findall(r'\b\d{10}\b', text)
print("\nExtracted phone numbers:")
print(phone_numbers)

# Step 4: Extract website URLs.
urls = re.findall(r'https?://\S+', text)
print("\nExtracted website URLs:")
print(urls)


# WITHOUT USING LIBRARIES


# WITHOUT USING LIBRARIES

# Step 1: Text cleaning
cleaned_text = ""

for ch in text:
    if ch.isalnum() or ch.isspace():
        cleaned_text += ch

words = cleaned_text.split()
cleaned_text = " ".join(words)

print("\nCleaned text after removing extra spaces:")
print(cleaned_text)

# Step 2: Extract email addresses
emails = []
words = text.split()

for word in words:
    word = word.strip(".,!:?")
    if "@" in word and "." in word:
        emails.append(word.replace("Email:", ""))

print("\nExtracted email addresses:")
print(emails)

# Step 3: Extract phone numbers
phone_numbers = []

for word in words:
    word = word.strip(".,!:?")
    if word.startswith("phn:"):
        number = word.replace("phn:", "")
        if number.isdigit() and len(number) == 10:
            phone_numbers.append(number)

print("\nExtracted phone numbers:")
print(phone_numbers)

# Step 4: Extract website URLs
urls = []

for word in words:
    word = word.strip(".,!:?")
    if "https://" in word or "http://" in word:
        urls.append(word.replace("website:", ""))

print("\nExtracted website URLs:")
print(urls)
