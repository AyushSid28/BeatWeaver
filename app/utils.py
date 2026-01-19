import music21 # will be used to handle music theory like chord nodes etc
import numpy as np
import io # will be used to handle binary data
from scipy.io.wavfile import write as write_wav
from synthesizer import Synthesizer,Waveform
from dotenv import load_dotenv


#Convert node to frequencies using this function
def note_to_frequencies(note_list): #note_list will have many nodes
    freqs=[]
    for note_str in note_list:
      try:
        note=music21.note.Note(note_str)
        freqs.append(note.pitch.frequency)
      except:
        continue 

    return freqs

def generate_wav_bytes_from_notes(notes_freq):
    synth=Synthesizer(osc1_waveform=Waveform.SINE,osc1_volume=1.0,use_osc2=False)
    sample_rate=44100 #44khz -standard sample rate for audio


    #iterating over notes_freq and generating sine wave for each frequency and then concatenating them
    audio=np.concatenate([synth.generate_constant_wave(freq,0.5) for freq in notes_freq])
    
    buffer=io.BytesIO()

    #converting audio to float32 and writing to buffer
    write_wav(buffer,sample_rate,audio.astype(np.float32))

    return buffer.getvalue()
    
    
  
























