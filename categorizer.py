def categorize_expense(text):
    text = text.lower()

    if "uber" in text or "ola" in text or "bus" in text:
        return "Transport"
    elif "restaurant" in text or "food" in text or "zomato" in text:
        return "Food"
    elif "movie" in text or "netflix" in text:
        return "Entertainment"
    elif "amazon" in text or "flipkart" in text:
        return "Shopping"
    else:
        return "Others"