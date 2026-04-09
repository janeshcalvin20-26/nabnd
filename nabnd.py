class node:
    def __init__(self, data):
        self.data = data 
        self.left = None
        self.right = None

# Create tree properly
root = node(12)
root.left = node(11)
root.right = node(13)

if root.left and root.left.left is None and root.left.right is None:
    print(root.left.data, "is a leaf node")

if root.right and root.right.left is None and root.right.right is None:
    print(root.right.data, "is a leaf node")