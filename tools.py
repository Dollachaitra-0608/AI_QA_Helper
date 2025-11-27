from fuzzywuzzy import process

# Expanded factual dataset (50+ facts)
facts = {
    # Geography
    "capital of India": "New Delhi",
    "capital of USA": "Washington D.C.",
    "capital of France": "Paris",
    "capital of Japan": "Tokyo",
    "largest continent": "Asia",
    "smallest continent": "Australia",
    "largest ocean": "Pacific Ocean",
    "deepest ocean": "Mariana Trench",
    "largest desert": "Sahara Desert",
    "longest river": "Nile River",
    "highest mountain": "Mount Everest",
    "currency of India": "Indian Rupee",
    "currency of USA": "US Dollar",
    "currency of Japan": "Yen",
    
    # Science
    "largest planet": "Jupiter",
    "smallest planet": "Mercury",
    "speed of light": "299,792,458 meters per second",
    "largest mammal": "Blue Whale",
    "fastest land animal": "Cheetah",
    "hardest natural substance": "Diamond",
    "chemical symbol of water": "H2O",
    "chemical symbol of gold": "Au",
    "human body largest organ": "Skin",
    "human body largest bone": "Femur",
    
    # History
    "year India became independent": "1947",
    "year USA became independent": "1776",
    "first president of USA": "George Washington",
    "first prime minister of India": "Jawaharlal Nehru",
    "year World War 1 started": "1914",
    "year World War 2 started": "1939",
    "inventor of telephone": "Alexander Graham Bell",
    "inventor of light bulb": "Thomas Edison",
    "first man on the moon": "Neil Armstrong",
    "year Internet was invented": "1969",
    
    # Animals
    "national animal of India": "Bengal Tiger",
    "national bird of India": "Peacock",
    "national flower of India": "Lotus",
    "largest land animal": "African Elephant",
    "fastest bird": "Peregrine Falcon",
    "longest-living animal": "Greenland Shark",
    "largest reptile": "Saltwater Crocodile",
    "most venomous snake": "Inland Taipan",
    "largest fish": "Whale Shark",
    
    # General Knowledge
    "first programming language": "Fortran",
    "creator of Python": "Guido van Rossum",
    "first computer": "ENIAC",
    "highest-grossing film": "Avatar (2009)",
    "largest social media platform": "Facebook",
    "first Nobel Prize": "1901",
    "smallest country": "Vatican City",
    "largest country": "Russia",
    "tallest building": "Burj Khalifa",
    "longest railway": "Trans-Siberian Railway"
}

def factual_search(query: str):
    """
    Searches for factual answers using fuzzy matching.
    Returns answer if match found; otherwise, returns a default response.
    """
    key, score = process.extractOne(query, facts.keys())
    if score > 70:
        return facts[key]
    return "I don't have information on that."
