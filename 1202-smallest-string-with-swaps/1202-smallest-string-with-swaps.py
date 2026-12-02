class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        rank = [0] * len(s)

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            px = find(x)
            py = find(y)

            if px == py:
                return

            if rank[px] < rank[py]:
                px, py = py, px

            parent[py] = px

            if rank[px] == rank[py]:
                rank[px] += 1

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by component
        groups = {}

        for i, char in enumerate(s):
            root = find(i)
            groups.setdefault(root, []).append(char)

        # Step 3: Sort each component's characters
        for group in groups.values():
            group.sort(reverse=True)

        # Step 4: Build smallest string
        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
