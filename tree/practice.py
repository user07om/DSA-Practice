from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(nums: list[int]):
    if not nums or nums[0] is None:
        return None

    i = 1
    root = TreeNode(nums[0])
    q = deque([root])

    while q and i < len(nums):
        node = q.popleft()
        if i < len(nums) and nums[i] is not None:
            node.left = TreeNode(nums[i])
            q.append(node.left)
        i += 1

        if i < len(nums) and nums[i] is not None:
            node.right = TreeNode(nums[i])
            q.append(node.right)
        i += 1

    return root


nodes = build_tree([1, 4, 3, 6, 7])
nodes2 = build_tree([1, 4, 3, 6, 8])

def pre_order(root):
    if root is None:
        return None

    print(root.val)
    pre_order(root.left)
    pre_order(root.right)

def in_order(root):
    if not root:
        return None

    in_order(root.left)
    print(root.val)
    in_order(root.right)


#HIGHT OF THE TREE:
def depth_height(root):
    if not root:
        return -1

    left = depth_height(root.left)
    right = depth_height(root.right)

    return 1 + max(left, right)


#IS SAME TREE
def is_same_tree(root1, root2):
    if not root1 and not root2:
        return True
    if not root1 or not root2 or root1.val != root2.val:
        return False

    left = is_same_tree(root1.left, root2.left)
    right = is_same_tree(root1.right, root2.right)

    return left and right


#INVERT TREE

