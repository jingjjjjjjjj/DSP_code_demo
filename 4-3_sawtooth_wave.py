import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal

t = np.linspace(0, 1, 1000, endpoint = False)
x= signal.sawtooth(2*np.pi*5*t)

plt.plot(t,x)
plt.xlabel('t(seconds)')
plt.ylabel('Amplitude')
plt.axis([0,1,-1.2,1.2])

plt.show()