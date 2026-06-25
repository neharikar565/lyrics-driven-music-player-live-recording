from pydub import AudioSegment

def mix_audio(vocal, music):

    voice = AudioSegment.from_mp3(vocal)
    bgm = AudioSegment.from_mp3(music)

    bgm = bgm - 12

    combined = bgm.overlay(voice)

    output = "static/audio/final_song.mp3"

    combined.export(output, format="mp3")

    return output