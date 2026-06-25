from gtts import gTTS
from pydub import AudioSegment

def generate_voice(text):

    voice_file = "static/audio/voice.mp3"

    # Add pauses between lines for rhythm
    text = text.replace("\n", "... ")

    tts = gTTS(text=text, lang="en")
    tts.save(voice_file)

    sound = AudioSegment.from_mp3(voice_file)

    # Slightly slow the voice (more musical)
    slowed = sound._spawn(sound.raw_data, overrides={
        "frame_rate": int(sound.frame_rate * 0.92)
    }).set_frame_rate(sound.frame_rate)

    # Increase volume
    slowed = slowed + 4

    slowed.export(voice_file, format="mp3")

    return voice_file