# agent.py
from tools import factual_search
from memory import add_to_memory
import random

# Keywords to detect factual queries
factual_keywords = [
    "capital", "continent", "ocean", "desert", "river", "mountain",
    "currency", "planet", "speed", "animal", "bird", "flower", "bone",
    "organ", "year", "president", "prime minister", "inventor", "first",
    "largest", "smallest", "tallest", "longest"
]

# Friendly responses for normal conversation
general_responses = [
    "That's interesting! Tell me more.",
    "I see! What else would you like to discuss?",
    "Oh, really? Go on...",
    "Thanks for sharing! How else can I help you?",
    "I understand! Can you explain a bit more?"
]

# Fallback responses if system doesn't understand
fallback_responses = [
    "Hmm, I'm not sure about that, but it's interesting!",
    "I don't have that information, but I'm happy to chat!",
    "That's a good question! I'm still learning new things.",
    "I’m not certain about that, but let's talk about something else!",
    "I don't know, but I’m excited to learn with you!"
]

greetings = ["hi", "hello", "hey", "good morning", "good afternoon", "good evening"]

farewells = ["bye", "goodbye", "see you", "later"]

def ai_agent(user_input: str):
    """
    AI agent function:
    - Detects factual queries
    - Handles greetings/farewells
    - Normal conversation uses general_responses
    - Unknown factual queries use fallback
    """
    add_to_memory("user", user_input)
    user_input_lower = user_input.lower().strip()

    # Check if query is factual
    if any(word in user_input_lower for word in factual_keywords):
        response = factual_search(user_input)
        if response == "I don't have information on that.":
            response = random.choice(fallback_responses)
    # Check if greeting
    elif any(word in user_input_lower for word in greetings):
        response = random.choice([
            "Hello! How are you today?",
            "Hi there! Nice to chat with you.",
            "Hey! How's it going?"
        ])
    # Check if farewell
    elif any(word in user_input_lower for word in farewells):
        response = random.choice([
            "Goodbye! Have a great day!",
            "See you later! Take care.",
            "Bye! Hope to chat again soon."
        ])
    # General conversation
    else:
        response = random.choice(general_responses)

    add_to_memory("agent", response)
    return response

