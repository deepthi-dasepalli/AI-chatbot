import nltk
from nltk.tokenize import word_tokenize

# Define intents and responses
intents = {
    "greeting": ["hello", "hi", "hey"],
    "goodbye": ["bye", "see you"],
    "thanks": ["thanks", "thank you"],
    "name": ["your name", "who are you"]
}

responses = {
    "greeting": "Hello! How can I help you?",
    "goodbye": "Goodbye! Have a nice day!",
    "thanks": "You're welcome!",
    "name": "I am an NLP chatbot created using Python."
}
"""def get_intent(user_input):
    tokens = word_tokenize(user_input.lower())

    for intent, keywords in intents.items():
        for word in tokens:pyth
            if word in keywords:
                return intent
    return "unknown """
def get_intent(user_input):
    input_lower = user_input.lower()
    for intent, keywords in intents.items():
        for keyword in keywords:
            if keyword in input_lower:
                return intent
    return "unknown"


def get_response(user_input):
    intent = get_intent(user_input)
    return responses.get(intent, "Sorry, I didn't understand that.")