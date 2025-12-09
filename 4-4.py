import numpy as np
import matplotlib.pyplot as plt
import struct
import wave

file = "sinusoid.wav"

amplitude = 30000
frequency = 100
duration = 3
fs = 44100
num_samples = duration*fs
num_channels = 1
sampwidth = 2
num_frames = num_samples 
comptype = "NONE"
componame = "not compressed"

t= np.linspace(0,duration, num_samples, endpoint = False)
x=amplitude*np.cos(2*np.pi*frequency*t)

wave_file = wave.open(file,'w')
wave_file.setparams((num_channels,sampwidth,fs,num_frames,comptype,componame))

for s in x:
    
    wave_file.writeframes(struct.pack('h',int(s)))
    
wave_file.close()


