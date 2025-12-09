import numpy as np 
import matplotlib.pyplot as plt

def downsampling (x, method = 1): 
    N = int(len(x)/2)
    y = np.zeros(N) #建立一個所有元素都是 0 的 NumPy 陣列。常用於初始化緩衝區、濾波器係數或建立零填充 (Zero Padding) 用的陣列
    
    if method == 1: 
        for n in range (N):
            y[n] = x[2*n] #抽樣
    else: 
        for n in range (N): #平均取樣
            y[n] = (x[2*n] + x[2*n+1]) / 2
    return y

def main():
    x = np.array([1,2,4,3,2,1,2,1])
    y1 = downsampling (x , 1)
    y2 = downsampling (x , 2)
    
    plt.figure(1)
    plt.stem(x)
    
    plt.figure(2)
    plt.stem(y1)
    
    plt.figure(3)
    plt.stem(y2)
    
    plt.show()

main()