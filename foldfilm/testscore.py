import wave
f=wave.open("score.wav","wb")
f.setparams((2,2,48000,0,'NONE',''))
f.writeframes(bytes(48000*4*24));f.close()
