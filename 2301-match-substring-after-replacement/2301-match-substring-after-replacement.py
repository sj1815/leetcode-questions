class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)

        mp = defaultdict(set)

        for a, b in mappings:
            mp[a].add(b)

        for j in range(n - m + 1):
            for k in range(m):
                if s[j + k] != sub[k] and s[j + k] not in mp[sub[k]]:
                    break

                if k == m - 1:
                    return True

        return False