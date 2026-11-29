from typing import List

class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])  # Path compression
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x != root_y:
            # Union by rank
            if self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            elif self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1


class Solution:
    def friendRequests(self, n: int, restrictions: List[List[int]], requests: List[List[int]]) -> List[bool]:
        dsu = DSU(n)
        result = []

        for u, v in requests:
            root_u = dsu.find(u)
            root_v = dsu.find(v)

            # Already in the same friend group
            if root_u == root_v:
                result.append(True)
                continue

            can_befriend = True
            for x, y in restrictions:
                root_x = dsu.find(x)
                root_y = dsu.find(y)

                # Check if merging root_u and root_v connects restricted pair (x, y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_befriend = False
                    break

            if can_befriend:
                dsu.union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result