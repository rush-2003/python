# Find kth smallest element

import heapq

k = 3
min_heap = [7, 10, 4, 3, 20, 15]

# min_heap = []

heapq.heapify(min_heap)

while min_heap:
    print(heapq.heappop(min_heap))
        
