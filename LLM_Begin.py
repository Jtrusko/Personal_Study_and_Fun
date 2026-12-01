import random

# Example corpus (a small set of sentences for training)
corpus = [
    "I love programming in Python",
    "Python is amazing for machine learning",
    "I enjoy solving problems with Python",
    "Machine learning is a part of AI",
    "Natural language processing is a fascinating field"
]

# Create a dictionary to store word pairs
word_pairs = {}

# Populate the word_pairs dictionary with bigrams (pairs of consecutive words)
for sentence in corpus:
    words = sentence.lower().split()
    for i in range(len(words) - 1):
        if words[i] not in word_pairs:
            word_pairs[words[i]] = []
        word_pairs[words[i]].append(words[i + 1])

# Function to predict the next word based on the current word
def predict_next_word(current_word):
    current_word = current_word.lower()
    if current_word in word_pairs:
        return random.choice(word_pairs[current_word])
    else:
        return "No prediction available"

# Example: Predict the next word after "Python"
current_word = ('Machine')
next_word = predict_next_word(current_word)
print(f"The next word after '{current_word}' is: '{next_word}'")
