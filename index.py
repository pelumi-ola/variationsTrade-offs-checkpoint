# QUEUE IMPLEMENTATIONS

# 1. Array-Based Queue (Fixed Size)

class ArrayQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0

    def enqueue(self, element):
        if self.size == self.capacity:
            raise OverflowError("Queue is full")
        self.queue[self.rear] = element
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1

    def dequeue(self):
        if self.isEmpty():
            raise IndexError("Dequeue from an empty queue")
        element = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return element

    def isEmpty(self):
        return self.size == 0

    def peek(self):
        if self.isEmpty():
            raise IndexError("Peek from an empty queue")
        return self.queue[self.front]


# ------------------------------------------------------------
# 2. Linked List-Based Queue (Dynamic Size)
# ------------------------------------------------------------

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self.size = 0

    def enqueue(self, element):
        new_node = Node(element)
        if self.rear is None:
            self.front = self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.size += 1

    def dequeue(self):
        if self.isEmpty():
            raise IndexError("Dequeue from an empty queue")
        element = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.size -= 1
        return element

    def isEmpty(self):
        return self.front is None

    def peek(self):
        if self.isEmpty():
            raise IndexError("Peek from an empty queue")
        return self.front.data

# PRIORITY QUEUE IMPLEMENTATIONS

# 3. Min-Heap-Based Priority Queue

class MinHeapPriorityQueue:
    def __init__(self):
        self.heap = []

    def insert(self, element):
        self.heap.append(element)
        self._heapify_up(len(self.heap) - 1)

    def extractMin(self):
        if self.isEmpty():
            raise IndexError("Extract from an empty priority queue")
        if len(self.heap) == 1:
            return self.heap.pop()
        min_element = self.heap[0]
        self.heap[0] = self.heap.pop()  # Move last element to root
        self._heapify_down(0)
        return min_element

    def peekMin(self):
        if self.isEmpty():
            raise IndexError("Peek from an empty priority queue")
        return self.heap[0]

    def isEmpty(self):
        return len(self.heap) == 0

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index] < self.heap[parent]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._heapify_up(parent)

    def _heapify_down(self, index):
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left] < self.heap[smallest]:
            smallest = left
        if right < len(self.heap) and self.heap[right] < self.heap[smallest]:
            smallest = right

        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._heapify_down(smallest)


# 4. Ordered Array-Based Priority Queue

class OrderedArrayPriorityQueue:
    def __init__(self):
        self.queue = []

    def insert(self, element):
        # Binary search for the correct insertion position
        low, high = 0, len(self.queue)
        while low < high:
            mid = (low + high) // 2
            if self.queue[mid] < element:
                low = mid + 1
            else:
                high = mid
        self.queue.insert(low, element)

    def extractMin(self):
        if self.isEmpty():
            raise IndexError("Extract from an empty priority queue")
        return self.queue.pop(0)

    def peekMin(self):
        if self.isEmpty():
            raise IndexError("Peek from an empty priority queue")
        return self.queue[0]

    def isEmpty(self):
        return len(self.queue) == 0


# QUICK SMOKE TESTS

if __name__ == "__main__":

    print("=== Array Queue ===")
    aq = ArrayQueue(5)
    aq.enqueue(10)
    aq.enqueue(20)
    aq.enqueue(30)
    print("Peek:", aq.peek())        # 10
    print("Dequeue:", aq.dequeue())  # 10
    print("Dequeue:", aq.dequeue())  # 20
    print("isEmpty:", aq.isEmpty())  # False

    print("\n=== Linked List Queue ===")
    llq = LinkedListQueue()
    llq.enqueue("a")
    llq.enqueue("b")
    llq.enqueue("c")
    print("Peek:", llq.peek())        # a
    print("Dequeue:", llq.dequeue())  # a
    print("Dequeue:", llq.dequeue())  # b
    print("isEmpty:", llq.isEmpty())  # False

    print("\n=== Min-Heap Priority Queue ===")
    mhpq = MinHeapPriorityQueue()
    for val in [5, 1, 3, 2, 4]:
        mhpq.insert(val)
    print("PeekMin:", mhpq.peekMin())        # 1
    print("ExtractMin:", mhpq.extractMin())  # 1
    print("ExtractMin:", mhpq.extractMin())  # 2
    print("isEmpty:", mhpq.isEmpty())        # False

    print("\n=== Ordered Array Priority Queue ===")
    oapq = OrderedArrayPriorityQueue()
    for val in [5, 1, 3, 2, 4]:
        oapq.insert(val)
    print("PeekMin:", oapq.peekMin())        # 1
    print("ExtractMin:", oapq.extractMin())  # 1
    print("ExtractMin:", oapq.extractMin())  # 2
    print("isEmpty:", oapq.isEmpty())        # False