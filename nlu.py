def detect_intent(text):
    if not text:
        return ""
    t = text.lower()
    if any(w in t for w in ("hi","hello","hey")):
        return "greet"
    if "book" in t:
        return "book_flight"
    if "status" in t or "flight" in t:
        return "flight_status"
    if "cancel" in t:
        return "cancel"
    if "help" in t:
        return "help"
    if "bye" in t or "goodbye" in t:
        return "goodbye"
    return ""
