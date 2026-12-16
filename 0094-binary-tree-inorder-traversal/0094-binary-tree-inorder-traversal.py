# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:

        return_list = []
        self.collect_inorder(root, return_list)
        return return_list 

    def collect_inorder(self, current_node, return_list):
        if current_node is None:
            return 
        self.collect_inorder(current_node.left, return_list)

        return_list.append(current_node.val)

        self.collect_inorder(current_node.right, return_list)

        