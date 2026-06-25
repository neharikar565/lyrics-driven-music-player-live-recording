from gtts import gTTS

def generate_voice(lyrics):

    text = " ".join(lyrics)

    tts = gTTS(text=text, lang='en')

    filename = "static/voice.mp3"

    tts.save(filename)

    return filename