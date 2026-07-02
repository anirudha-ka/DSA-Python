"""
Priority Queue/Heap examples
"""

import heapq


def example_list() -> List[int]:
    return [3, 2, -4, 7, 0, 6, 9, 5]


def heapsort(arr: List[int]) -> List[int]:
    heapq.heapify(arr)
    return [heapq.heappop(arr) for _ in range(len(arr))]


def main():
    print("Heap stuff")

    A = example_list()
    print("Before:", A)
    # heapq.heapify(A)
    # print("After:", A)
    print("Sorted:", heapsort(A))


if __name__ == "__main__":
    main()
