def get_advice(category):
    advice = {
        "Food": "Try reducing outside food spending and cook at home.",
        "Transport": "Consider public transport to save money.",
        "Entertainment": "Limit subscriptions and unnecessary spending.",
        "Shopping": "Avoid impulse buying. Plan purchases.",
        "Others": "Track this category carefully."
    }

    return advice.get(category, "Save more and invest wisely.")