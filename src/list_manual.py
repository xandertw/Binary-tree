class IntegerList:
    def __init__(self, max_size=200):
        self.data = [None] * max_size  
        self.size = 0 
        self.max_size = max_size

    def add_element(self, value):
        if self.size >= self.max_size:
            print("List is full!")
            return False
        self.data[self.size] = value
        self.size += 1
        return True
    
    def print_list(self):
        for i in range(self.size):
            print(self.data[i], end=" ")
        print()
    
    def get_element(self, index):
        if 0 <= index < self.size:
            return self.data[index]
        return None


def selection_sort(arr, size):
    for i in range(size - 1):
        min_index = i
        for j in range(i + 1, size):
            if arr[j] < arr[min_index]:
                min_index = j
        
        arr[i], arr[min_index] = arr[min_index], arr[i]


def linear_search(arr, size, value):
    for i in range(size):
        if arr[i] == value:
            return i
    return -1