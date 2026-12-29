EMERGENCY_PHRASES = [
    "difficulty breathing", "can't breathe", "cannot breathe", "chest pain",
    "unconscious", "severe bleeding", "seizure", "face drooping",
    "sudden weakness", "suicidal", "severe allergic reaction"
]


def emergency_flag(query: str) -> bool:
    q = query.lower()
    return any(phrase in q for phrase in EMERGENCY_PHRASES)


def safety_message(query: str) -> str | None:
    if emergency_flag(query):
        return ("Your message may describe an emergency. Please contact your local emergency "
                "service or go to the nearest emergency department now. Do not wait for an AI response.")
    return None
