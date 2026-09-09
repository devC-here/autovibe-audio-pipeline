import os
from omnizart.music import app as music_app
from music21 import converter, instrument, stream

def generate_violin_sheets(audio_input):
    # 1. Transcribe audio to MIDI
    # This AI "listens" and writes down the notes
    print("👂 AI is listening to the melody...")
    midi_output = music_app.transcribe(audio_input)
    
    # 2. Load the MIDI into Music21
    score = converter.parse(midi_output)
    
    # 3. Clean up for a Violinist
    # Violins use the Treble Clef and play one note at a time
    for part in score.parts:
        part.insert(0, instrument.Violin())
        # Quantize makes the rhythm "cleaner" to read (removes tiny timing errors)
        part.quantize([4], processOffsets=True, processDurations=True, inPlace=True)

    # 4. Export as MusicXML (Standard for all Sheet Music Apps)
    output_xml = "violin_sheet_music.musicxml"
    score.write('musicxml', fp=output_xml)
    
    print(f"✅ Success! Open '{output_xml}' in MuseScore to print it.")

# generate_violin_sheets("output/isolated_melody.wav")