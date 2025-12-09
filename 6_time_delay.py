import numpy as np 

x = np.array([1,2,4,3,2,1,1])
n0 = 2
y = x #初始化輸出訊號陣列 y。一開始，y 只是 x 的一個參考（或者說 y 和 x 指向相同的資料，但在迴圈內因為 np.insert 的操作，y 會變成一個新的陣列）。初始值為 [1,2,4,3,2,1,1]
for i in range (n0): #開始迴圈。迴圈會執行 n0 =2 次（即 i=0 和 i=1）。每執行一次迴圈，就會在訊號開頭插入一個 0，實現一個單位時間的延遲。
    y = np.insert(y,0,0) #numpy.insert(arr, obj, values, axis=None) 
    print(y)