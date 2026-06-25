from midiutil import MIDIFile

def generate_music(genre):

    midi=MIDIFile(1)

    track=0
    time=0

    if genre=="pop":
        tempo=120
        notes=[60,64,67,72]

    elif genre=="edm":
        tempo=140
        notes=[72,76,79,84]

    elif genre=="lofi":
        tempo=70
        notes=[60,62,65,67]

    else:
        tempo=90
        notes=[55,59,62,67]

    midi.addTempo(track,time,tempo)

    for i,n in enumerate(notes):

        midi.addNote(track,0,n,i,1,100)

    file="static/music.mid"

    with open(file,"wb") as f:
        midi.writeFile(f)

    return file