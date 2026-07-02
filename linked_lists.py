"""
Implementation of Singly and doubly linked lists.
"""

from typing import Any, Optional


class SinglyNode:
    def __init__(self, value: Any, next: Optional["SinglyNode"] = None):
        self.value = value
        self.next = next

    def __str__(self) -> str:
        return str(self.value)


class SinglyLinkedList:
    def __init__(self, head: Optional[SinglyNode] = None):
        self.head = head

    def __str__(self) -> str:
        current = self.head
        if current is None:
            return "[]"
        result = []
        while current:
            result.append(str(current.value))
            current = current.next
        return " -> ".join(result)

    def insert_at_end(self, node: SinglyNode):
        if self.head is None:
            self.head = node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = node

    def insert_at_start(self, node: SinglyNode):
        if self.head is None:
            self.head = node
        else:
            node.next = self.head
            self.head = node


class DoublyNode:
    def __init__(
        self,
        value: Any,
        next: Optional["DoublyNode"] = None,
        prev: Optional["DoublyNode"] = None,
    ):
        self.value = value
        self.next = next
        self.prev = prev


class DoublyLinkedList:
    def __init__(
        self, head: Optional[DoublyNode] = None, tail: Optional[DoublyNode] = None
    ):
        self.head = head
        self.tail = tail

    def __str__(self) -> str:
        current = self.head
        if current is None:
            return "[]"
        result = []
        while current:
            result.append(str(current.value))
            current = current.next
        return " <-> ".join(result)

    def insert_at_end(self, node: DoublyNode):
        if self.tail is not None:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        else:
            # in case tail is not set or set to None
            if self.head is None:
                self.head = node
                self.tail = node
            else:
                current = self.head
                while current.next:
                    current = current.next
                current.next = node
                node.prev = current
                self.tail = node

    def insert_at_start(self, node: DoublyNode):
        if self.head is None:
            self.head = node
            self.tail = node
        else:
            self.head.prev = node
            node.next = self.head
            self.head = node


def demo_singly_linked_list() -> None:
    A = SinglyNode(1)
    B = SinglyNode(2)
    C = SinglyNode(3)
    D = SinglyNode(4)
    E = SinglyNode(5)

    A.next = B
    B.next = C
    C.next = D
    D.next = E

    singly_linked_list = SinglyLinkedList(A)

    print(singly_linked_list)

    print("Adding nodes at the end")

    F = SinglyNode(6)
    G = SinglyNode(7)
    singly_linked_list.insert_at_end(F)
    singly_linked_list.insert_at_end(G)
    print(singly_linked_list)

    print("Adding nodes at start")

    H = SinglyNode(8)
    I = SinglyNode(9)
    singly_linked_list.insert_at_start(H)
    singly_linked_list.insert_at_start(I)
    print(singly_linked_list)


def demo_doubly_linked_list() -> None:
    A = DoublyNode(1)
    B = DoublyNode(2)
    C = DoublyNode(3)

    A.next = B
    A.prev = None
    B.next = C
    B.prev = A
    C.next = None
    C.prev = B

    doubly_linked_list = DoublyLinkedList(A, C)

    print("Adding nodes at the end:")
    F = DoublyNode(6)
    G = DoublyNode(7)
    doubly_linked_list.insert_at_end(F)
    doubly_linked_list.insert_at_end(G)
    print(doubly_linked_list)

    print("Adding nodes at start:")
    H = DoublyNode(8)
    I = DoublyNode(9)
    doubly_linked_list.insert_at_start(H)
    doubly_linked_list.insert_at_start(I)
    print(doubly_linked_list)


def main():
    # print("Singly Linked list demo")
    # demo_singly_linked_list()

    print("Singly Linked list demo")
    demo_doubly_linked_list()


if __name__ == "__main__":
    print("Running linked list script..")
    main()
