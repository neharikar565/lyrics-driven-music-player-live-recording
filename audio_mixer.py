import subprocess

def mix_audio(voice, music):

    output = "static/final_song.mp3"

    command = [
        "ffmpeg",
        "-i", voice,
        "-i", music,
        "-filter_complex", "amix=inputs=2:duration=longest",
        "-y",
        output
    ]

    subprocess.run(command)

    return output