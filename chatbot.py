# imports for preprocessing
import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from data_generator import intents

# import for vectorization
from sklearn.feature_extraction.text import TfidfVectorizer

#imports for cosine similarity
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

#download english stopwords
nltk.download('stopwords')

stemmer = PorterStemmer()
stop_words = set(stopwords.words("english"))

def preprocess(text):
    tokens = word_tokenize(text.lower())

    words = [
        stemmer.stem(word)
        for word in tokens
        if word.isalnum()
        and word not in stop_words
    ]

    return " ".join(words)

patterns = []
tags = []

for tag, intent in intents.items():
    for pattern in intent["keywords"]:
        patterns.append(preprocess(pattern))
        tags.append(tag)

# Vectorize the patterns using TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(patterns)

# Start the chatbot loop
print("BBOT: Hi! How can I assist you today? (Type 'exit' to quit)")
while True:
    user_input = input("You: ")

# Check for exit condition
    if user_input.lower() == "exit":
        print("BBOT: Goodbye! Have a great day!")
        break

# Preprocess the user input and vectorize it
    processed_input = preprocess(user_input)
    input_vector = vectorizer.transform([processed_input])

# Calculate cosine similarity and find the best matching intent
    similarities = cosine_similarity(input_vector, X)
    best_match_index = np.argmax(similarities)

# If the similarity is above a certain threshold, respond with a random response from the matched intent
    if similarities[0, best_match_index] > 0.1:
        tag = tags[best_match_index]
        response = np.random.choice(intents[tag]["responses"])
        print(f"BBOT: {response}")
    else:
        print("BBOT: I'm sorry, I didn't understand that. Can you please rephrase?")
    
