"""
Simple rooted tree using linked-list style nodes.
"""

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.children = []

    def add_child(self, node):
        self.children.append(node)

# Uncomment for demo:
# if __name__ == "__main__":
#     root = TreeNode('root')
#     child1 = TreeNode('child1')
#     child2 = TreeNode('child2')
#     root.add_child(child1)
#     root.add_child(child2)
#     print("Root's children:", [c.value for c in root.children])
