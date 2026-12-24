class DynamicArray:
    
    def __init__(self, capacity: int):
        self.capacity=capacity
        self.n=0
        self.arr=[0]*capacity

    def get(self, i: int) -> int:
        return self.arr[i]


    def set(self, i: int, n: int) -> None:
        self.arr[i]=n


    def pushback(self, n: int) -> None:
        if self.n==self.capacity:
            self.resize()
        self.arr[self.n]=n
        self.n+=1


    def popback(self) -> int:
        self.n-=1
        return self.arr[self.n]
 

    def resize(self) -> None:
        self.capacity=2*self.capacity
        newArr=[0]*self.capacity
        for i in range (self.n):
            newArr[i]=self.arr[i]
        self.arr=newArr


    def getSize(self) -> int:
        return self.n
    
    def getCapacity(self) -> int:
        return self.capacity