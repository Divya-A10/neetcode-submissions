
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Solution:
    def findWords(self, board, words):

        # 1. Handle edge cases
        if not board or not board[0] or not words:
            return []

        rows = len(board)
        cols = len(board[0])

        # 2. Create the Trie
        root = TrieNode()

        # 3. Insert all words into the Trie
        for word in words:
            if len(word) > rows * cols:
                continue

            node = root

            for char in word:
                if char not in node.children:
                    node.children[char] = TrieNode()

                node = node.children[char]

            node.is_end = True

        # 4. Store found words
        result = []

        # 5. DFS + Backtracking
        def dfs(r, c, node, path):

            # Check boundaries
            if r < 0 or r >= rows or c < 0 or c >= cols:
                return

            # Check whether this cell was already visited
            if (r, c) in visited:
                return

            char = board[r][c]

            # Check whether this character exists in Trie
            if char not in node.children:
                return

            # Move to the next Trie node
            node = node.children[char]

            # Add character to current path
            path.append(char)

            # Check whether we found a complete word
            if node.is_end:
                result.append("".join(path))

                # Prevent duplicate results
                node.is_end = False

            # Mark current cell as visited
            visited.add((r, c))

            # Explore four directions
            dfs(r + 1, c, node, path)  # Down
            dfs(r - 1, c, node, path)  # Up
            dfs(r, c + 1, node, path)  # Right
            dfs(r, c - 1, node, path)  # Left

            # Backtrack
            visited.remove((r, c))
            path.pop()

        # 6. Start DFS from every board cell
        visited = set()

        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root, [])

        return result
