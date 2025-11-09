import ctypes


class MeraList:
    def __init__(self):
        self.size = 1
        self.n = 0
        # create a c type array with size =self.size
        self.A = self.make_array(self.size)

    def __len__(self):
        return self.n

    def append(self, item):
        if self.size == self.n:
            # resize

            self.__resize(self.size * 2)

        # append
        self.A[self.n] = item
        self.n = self.n + 1

    def __resize(self, new_capacity):
        # create a new array with new capacity
        B = self.make_array(new_capacity)
        self.size = new_capacity

        # copy the content of A to B
        for i in range(self.n):
            B[i] = self.A[i]

        # re assing A
        self.A = B

    def __getitem__(self, index):
        if 0 <= index < self.n:
            return self.A[index]
        else:
            return "Index error"

    def pop(self):
        if self.n == 0:
            return "Empty List"
        print(self.A[self.n - 1])
        self.n = self.n - 1

    def clear(self):
        self.n = 0
        self.size = 1

    def find(self, item):
        for i in range(self.n):
            if self.A[i] == item:
                return i
        return "value error -not found"

    def insert(self, position, item):
        if self.n == self.size:
            self.__resize(self.size * 2)

        # reverse loop start from the n and until position+1
        for i in range(self.n, position, -1):
            self.A[i] = self.A[i - 1]
        self.A[position] = item
        self.A[position] = item
        self.n = self.n + 1

    def __delitem__(self, pos):
        if 0 <= pos < self.n:
            for i in range(pos, self.n - 1):
                self.A[i] = self.A[i + 1]

            self.n = self.n - 1

    def remove_item(self, item):
        pos = self.find(item)

        if type(pos) == int:
            self.__delitem__(pos)

        else:
            return pos

    def make_array(self, capacity):
        # creates a c type array with size capacity
        return (capacity * ctypes.py_object)()

    def __str__(self):
        result = ""
        for i in range(self.n):
            result = result + str(self.A[i]) + ","

        return "[" + result[:-1] + "]"


L = MeraList()

print(type(L))

print(len(L))

L.append(10)
L.append("hello")
L.append(2.9)

print(len(L))

L.append(10)
L.append("hello")
L.append(2.9)

print(len(L))
print(L)
print(L[0])

L.pop()
print(L)

# L.clear()
# print("after clearing")
# print(L)


print(L.find(2.9))
print(L.find("hello"))
L.insert(1, 99)
print(L)
del L[0]
print(L)
print(L.size)
L.remove_item("hello")
print(L)
print(L.size)
print(len(L))

print(L.remove_item(100))
print(L.find(99))

# now perform sort/min/max/sum/extend   negative indexing   slicing  merge etc
