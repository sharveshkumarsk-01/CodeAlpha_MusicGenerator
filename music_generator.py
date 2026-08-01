from music21 import stream, note
import random

def generate_music():
    melody = stream.Stream()

    notes = [
        "C4", "D4", "E4", "F4",
        "G4", "A4", "B4", "C5"
    ]

    for i in range(20):
        n = note.Note(random.choice(notes))
        n.quarterLength = 1
        melody.append(n)

    melody.write("midi", fp="generated_music.mid")