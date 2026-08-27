import random

CATEGORIES = {
    "fruits": [
        "apple", "banana", "orange", "mango", "grape",
        "peach", "melon", "cherry", "lemon", "plum",
        "kiwi", "pear", "berry", "fig", "lime",
    ],
    "animals": [
        "tiger", "eagle", "whale", "shark", "snake",
        "panda", "falcon", "turtle", "rabbit", "wolf",
        "otter", "koala", "camel", "bison", "moose",
    ],
    "countries": [
        "brazil", "japan", "egypt", "italy", "canada",
        "india", "mexico", "france", "germany", "spain",
        "norway", "peru", "chile", "cuba", "fiji",
    ],
    "colors": [
        "crimson", "scarlet", "violet", "indigo", "emerald",
        "azure", "coral", "ivory", "amber", "bronze",
        "silver", "golden", "olive", "maroon", "teal",
    ],
    "sports": [
        "soccer", "tennis", "hockey", "boxing", "golf",
        "cricket", "skiing", "karate", "sailing", "archery",
        "curling", "fencing", "rowing", "judo", "polo",
    ],
}


def get_categories():
    """Return list of available category names."""
    return list(CATEGORIES.keys())


def choose_word(category=None):
    """Pick a random word. If no category specified, pick from all words."""
    if category and category in CATEGORIES:
        word_list = CATEGORIES[category]
    else:
        word_list = []
        for words in CATEGORIES.values():
            word_list.extend(words)
    return random.choice(word_list)
