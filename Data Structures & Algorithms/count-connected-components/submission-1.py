class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [i for i in range(n)]
        
        # find the representative node
        def find(node):
            if node != parent[node]:
                return find(parent[parent[node]])
            else:
                return node
        
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)

            if p1 == p2:
                return 0

            parent[p1] = p2
            return 1

        res = n
        for edge in edges:
            res -= union(edge[0], edge[1])
        return res 