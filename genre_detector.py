def detect_genre(prompt):

    prompt = prompt.lower()

    if "study" in prompt or "calm" in prompt or "relax" in prompt:
        return "lofi"

    elif "dance" in prompt or "party" in prompt:
        return "pop"

    elif "guitar" in prompt or "energy" in prompt:
        return "rock"

    elif "smooth" in prompt or "swing" in prompt:
        return "jazz"

    elif "piano" in prompt or "orchestra" in prompt:
        return "classical"

    else:
        return "pop"