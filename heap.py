class Heap:
    def __init__(self, data):
        self.data = list(data)
        self._build_heap()
        
    def _build_heap(self):
        n = len(self.data)
        for i in range((n // 2) - 1, -1, -1):
            self._sift_down(i)

    def _sift_down(self, i):
        n = len(self.data)
        while True:
            l = 2*i + 1
            r = 2*i + 2
            largest = i
            if l < n and self.data[l] > self.data[largest]:
                largest = l
            if r < n and self.data[r] > self.data[largest]:
                largest = r
            if largest == i:
                break
            self.data[i], self.data[largest] = self.data[largest], self.data[i]
            i = largest

    def _sift_up(self, i):
        while i > 0:
            p = (i - 1) // 2
            if self.data[i] > self.data[p]:
                self.data[p], self.data[i] = self.data[i], self.data[p]
                i = p
            else:
                break
    
    def insert(self, value):
        self.data.append(value)
        self._sift_up(len(self.data) - 1)
    
    def delete(self, value):
        n = len(self.data)
        for i in range(n):
            if self.data[i] == value:
                self.data[i], self.data[n - 1] = self.data[n - 1], self.data[i]
                self.data.pop()
                if i > 0 and self.data[i] > self.data[(i-1) // 2]:
                    self._sift_up(i)
                else:
                    self._sift_down(i)
                return
    
    def delete_max(self):
        n = len(self.data)
        self.data[0], self.data[n-1] = self.data[n-1], self.data[0]
        mx = self.data.pop()
        self._sift_down(0)
        return mx
    
    def find(self, value):
        for i, x in enumerate(self.data):
            if x == value:
                return i
        return -1

    def sort(self):
        # copy heap data
        d = Heap(self.data)
        # extract max repeatedly
        result = []
        for i in range(len(d.data)):
            result.append(d.delete_max())
        
        return result