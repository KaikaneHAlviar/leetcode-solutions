class MyHashSet:

    def __init__(self):
        # Method 1: Via array
        # Unordered keys and value. keys[i] = values[i]
        self.values = []
        # Method 2: Via BST

    def add(self, key: int) -> None:
        if key not in self.values:
            self.values.append(key)

    def remove(self, key: int) -> None:
        if key in self.values:
            self.values.remove(key)

    def contains(self, key: int) -> bool:
        return key in self.values
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)