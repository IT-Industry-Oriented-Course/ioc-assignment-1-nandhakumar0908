def safety_check(text: str):
    blocked = ["diagnose", "treatment", "medicine", "prescribe"]

    for word in blocked:
        if word in text.lower():
            return False, f"Blocked medical request: {word}"

    return True, "Safe"
