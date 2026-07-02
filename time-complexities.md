# Time Complexities

### Array/List and strings

| Operation | Array/List | Strings(Immutable) |
| :---: | :---: | :---: |
| Appending to end | *O(1) | O(n) |
| Popping from end | O(1) | O(n) |
| Insertion, not from end | O(n) | O(n) |
| Deletion, not from end | O(n) | O(n) |
| Modifying an element | O(1) | O(n) |
| Random Access | O(1) | O(1) |
| Checking if element exists | O(n) | O(n) |
| Checking length | O(1) | O(1) |

\* Amortized

### Linked lists

| Operation | Singly Linked List | Doubly Linked List |
| :---: | :---: | :---: |
| Add/remove element at arbitrary position without pointer | O(n) | O(n) |
| Add/remove element at desired position given pointer before dp | O(1) | O(1) |
| Add/remove element at desired position given pointer at dp | O(n) | O(1) |
| Access element at arbitrary position without pointer | O(n) | O(n) |
| Check if element exists | O(n) | O(n) |
| Detect a cycle | O(n) | O(n) |

### Hash Sets

| Operation | Hash Set |
| :---: | :---: |
| Insertion | O(1) |
| Deletion | O(1) |
| Checking if element exists | O(1) |
| Checking length | O(1) |


### Hash Maps

| Operation | Hash Map |
| :---: | :---: |
| Insertion | O(1) |
| Deletion | O(1) |
| Checking if key exists | O(1) |
| Checking if value exists | O(n) |
| Checking length | O(1) |
| Retrieving value | O(1) |
| Updating value | O(1) |
| Iterating over keys, values or both | O(n) |


### Stacks

| Operation | Stack |
| :---: | :---: |
| Push | O(1) |
| Pop | O(1) |
| Peek (see top element) | O(1) |
| Checking length | O(1) |
| Check if element exists | O(n) |

### Queues

| Operation | Queue |
| :---: | :---: |
| Enqueue | O(1) |
| Dequeue | O(1) |
| Peek (see front element) | O(1) |
| Checking length | O(1) |
| Check if element exists | O(n) |

### Binary tree problems (DFS/BFS)

Given 'n' as the number of nodes in the tree, Most algorithms will run in O(n⋅k) time, where k is the work done at each node, usually O(1). This is just a general rule and not always the case. We are assuming here that BFS is implemented with an efficient queue.

### Binary search tree

Given 'n'as the number of nodes in the tree,

Add or remove element: O(n) worst case, O(logn) average case
Check if element exists: O(n) worst case, O(logn) average case

The average case is when the tree is well balanced - each depth is close to full. The worst case is when the tree is just a straight line.

### Heap/Priority Queue

| Operation | Heap/Priority Queue |
| :---: | :---: |
| Insertion | O(logn) |
| Deletion | O(logn) |
| Peek (see top element) | O(1) |
| Checking length | O(1) |
| Check if element exists | O(n) |
