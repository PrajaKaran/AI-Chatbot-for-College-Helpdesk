import json
import random
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
import numpy as np
import os
from duckduckgo_search import DDGS
from datetime import datetime

# Download NLTK data if not already present
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')

try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab')

class ChatbotModel:
    def __init__(self, intents_file='intents.json'):
        self.intents_file = intents_file
        self.vectorizer = TfidfVectorizer(tokenizer=self.tokenize, stop_words='english')
        self.classifier = LinearSVC()
        self.intents_data = None
        self.tags = []
        self.patterns = []
        
        # Configure DuckDuckGo API (Free, no key required)
        self.ddgs = DDGS()
            
        self.load_and_train()

    def tokenize(self, text):
        # Basic tokenization and lowercase
        return [word.lower() for word in nltk.word_tokenize(text)]

    def load_and_train(self):
        # Load intents from JSON
        if not os.path.exists(self.intents_file):
            raise FileNotFoundError(f"{self.intents_file} not found!")

        with open(self.intents_file, 'r') as f:
            self.intents_data = json.load(f)

        # Prepare data for training
        for intent in self.intents_data['intents']:
            for pattern in intent['patterns']:
                self.patterns.append(pattern)
                self.tags.append(intent['tag'])

        # Train the model
        # 1. Transform text patterns to TF-IDF vectors
        X = self.vectorizer.fit_transform(self.patterns)
        # 2. Train the SVM classifier
        y = self.tags
        self.classifier.fit(X, y)
        print("Chatbot model trained successfully!")

    def get_response(self, user_input):
        # Transform the user input using the trained vectorizer
        user_vector = self.vectorizer.transform([user_input])
        
        # Predict the intent tag
        predicted_tag = self.classifier.predict(user_vector)[0]
        
        # Determine confidence/distance (LinearSVC uses decision_function)
        decision = self.classifier.decision_function(user_vector)
        confidence = np.max(decision)

        # If confidence is too low, we can return a fallback message
        if confidence < -0.2: 
            user_input_lower = user_input.lower()
            if 'time' in user_input_lower:
                now = datetime.now()
                return f"The current time is {now.strftime('%I:%M %p')}."
            elif 'date' in user_input_lower or 'day' in user_input_lower:
                now = datetime.now()
                return f"Today is {now.strftime('%A, %B %d, %Y')}."
                
            try:
                # Ask DuckDuckGo Text Search as a smart fallback (Real-Time API with NO KEY REQUIRED)
                results = self.ddgs.text(user_input, max_results=1)
                if results:
                    return f"I found this real-time answer online: {results[0]['body']}"
                else:
                    return "I'm sorry, I couldn't find a real-time answer for that."
            except Exception as e:
                print(f"API Error: {e}")
                return "I'm sorry, my real-time servers are currently busy. Could you try asking in a different way?"

        # Find the appropriate response for the predicted tag
        for intent in self.intents_data['intents']:
            if intent['tag'] == predicted_tag:
                return random.choice(intent['responses'])

        return "I am not sure how to help with that."

# Singleton instance for the app to use
chatbot = ChatbotModel()

if __name__ == "__main__":
    # Test the model from CLI
    print("College Helpdesk Chatbot CLI (Type 'quit' to exit)")
    while True:
        user_text = input("You: ")
        if user_text.lower() == 'quit':
            break
        response = chatbot.get_response(user_text)
        print(f"Bot: {response}")
