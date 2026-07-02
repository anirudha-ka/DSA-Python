from collections import deque
from typing import Any, List, Optional


class TreeNode:
    def __init__(
        self,
        value: Any,
        left: Optional[TreeNode] = None,
        right: Optional[TreeNode] = None,
    ):
        self.value = value
        self.left = left
        self.right = right

    def __str__(self):
        return str(self.value)


class BinaryTree:
    def __init__(self, root: Optional[TreeNode] = None):
        self.root = root

    def as_list(self) -> List:
        """
        Returns a list representation of the binary tree.
        """
        if self.root is None:
            return []
        result = list()
        result.append(None)
        result.extend(self.level_order_traversal())
        return result

    def level_order_traversal(self) -> List:
        if self.root is None:
            return []
        result = []
        q = deque()
        q.append(self.root)
        while q:
            node = q.popleft()
            result.append(node.value)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)

        return result

    def preorder_dfs(self):
        if self.root is None:
            return []
        result = []
        stk = []
        stk.append(self.root)
        while stk:
            node = stk.pop()
            result.append(node.value)
            if node.right:
                stk.append(node.right)
            if node.left:
                stk.append(node.left)

        return result

    def inorder_dfs(self):
        if self.root is None:
            return []
        result = []
        stk = []
        node = self.root
        while stk or node:
            if node:
                stk.append(node)
                node = node.left
            else:
                n = stk.pop()
                result.append(n.value)
                node = n.right

        return result

    def postorder_dfs(self):
        if self.root is None:
            return []
        result = []
        stk = []
        node = self.root
        while node or stk:
            if node:
                stk.append(node)
                result.append(node.value)
                node = node.right
            else:
                node = stk.pop()
                node = node.left
        return result[::-1]

    def height(self) -> int:
        if self.root is None:
            return 0
        q = deque()
        q.append(self.root)
        height = 0
        while q:
            level_size = len(q)
            height += 1
            for _ in range(level_size):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return height

    def search_dfs(self, target_value: Any) -> Bool:
        if self.root is None:
            return False
        if self.root.value == target_value:
            return True
        stk = []
        stk.append(self.root)
        while stk:
            node = stk.pop()
            if node.value == target_value:
                return True
            if node.right:
                stk.append(node.right)
            if node.left:
                stk.append(node.left)

        return False


def example_build_tree() -> TreeNode:
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.left = TreeNode(10)
    return root


def print_tree(root: TreeNode):
    if root is None:
        return
    print(root, end=" ")
    print_tree(root.left)
    print_tree(root.right)


def preorder_traversal(root: TreeNode):
    if root is None:
        return
    print(root, end=" ")
    preorder_traversal(root.left)
    preorder_traversal(root.right)


def inorder_traversal(root: TreeNode):
    if root is None:
        return
    inorder_traversal(root.left)
    print(root, end=" ")
    inorder_traversal(root.right)


def postorder_traversal(root: TreeNode):
    if root is None:
        return
    postorder_traversal(root.left)
    postorder_traversal(root.right)
    print(root, end=" ")


def main():
    root_node = example_build_tree()

    # print(array_representation(root_node))
    # print("inorder_iterative: ", inorder_iterative(root_node))
    # print("postorder_iterative: ", postorder_iterative(root_node))
    # print("level_order:", level_order(root_node))
    #
    btree = BinaryTree(root_node)

    # print("preorder_dfs:", btree.preorder_dfs())
    # print("inorder_dfs:", btree.inorder_dfs())
    # print("postorder_dfs:", btree.postorder_dfs())
    # print("level_order:", btree.level_order_traversal())
    # print("height:", btree.height())
    # print("as_list:", btree.as_list())
    #
    target_value = 100
    print(
        f"Is {target_value} in binary tree:",
        btree.search_dfs(target_value=target_value),
    )


if __name__ == "__main__":
    print("running binary_tree.py")
    main()
