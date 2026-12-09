class MyHashMap:

    def __init__(self):
        # Method 1: Via array
        self.values = []

    def put(self, key: int, value: int) -> None:
        for i in range(len(self.values)):
            if self.values[i][0] == key:
                print(self.values[i][1])
                self.values[i][1] = value
                print(self.values[i][1])
                return
        
        self.values.append([key, value])

    def get(self, key: int) -> int:
        for i in range(len(self.values)):
            if self.values[i][0] == key:
                return self.values[i][1]
        return -1

    def remove(self, key: int) -> None:
        for i in range(len(self.values)):
            if self.values[i][0] == key:
                self.values.pop(i)
                return
        


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)