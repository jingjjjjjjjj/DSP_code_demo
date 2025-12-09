import numpy as np
import matplotlib.pyplot as plt
import scipy.signal as signal

t = np.linspace(0,1,1000,endpoint = False) #定義時間陣列
x = signal.square(2*np.pi*5*t) #產生方波

plt.plot(t,x) #繪圖
plt.xlabel('t(second)')
plt.ylabel('Amplitude')
plt.axis([0,1,-1.2,1.2]) #設定了繪圖的 x 軸範圍從 0 到 1，y 軸範圍從 -1.2 到 1.2    

plt.show()
