import random

def generate_lyrics(prompt):

    lyrics_list = [
        f"{prompt} in the moonlight tonight",
        f"Dreaming of {prompt} in my heart",
        f"{prompt} echoes through the night",
        f"My soul sings about {prompt}",
        f"The rhythm of {prompt} never fades"
    ]

    lyrics = "\n".join(random.sample(lyrics_list,3))

    return lyrics