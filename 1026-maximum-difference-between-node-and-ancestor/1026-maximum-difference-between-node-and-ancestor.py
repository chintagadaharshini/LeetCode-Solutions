class Solution(object):
    def maxAncestorDiff(self, root):
        if not root:
            return 0

        def dfs(node, cur_min, cur_max):
            if node is None:
                return cur_max - cur_min

            cur_min = min(cur_min, node.val)
            cur_max = max(cur_max, node.val)

            left_diff = dfs(node.left, cur_min, cur_max)
            right_diff = dfs(node.right, cur_min, cur_max)

            return max(left_diff, right_diff)

        return dfs(root, root.val, root.val)
