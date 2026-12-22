class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = defaultdict(list)
        for edge in edges:
            adj[edge[0]].append(edge[1])
            adj[edge[1]].append(edge[0])

        visited = set()
        def dfs(node, prev):
            visited.add(node)

            for neighbor in adj[node]:
                if neighbor == prev:
                    continue
                
                if neighbor in visited:
                    return False

                if not dfs(neighbor, node):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visited) == n

            