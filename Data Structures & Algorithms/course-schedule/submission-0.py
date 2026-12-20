class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        
        for prereq in prerequisites:
            a = prereq[0]
            b = prereq[1]
            adj[a].append(b)

        visited = set()
        def dfs(node):
            if node in visited:
                return False
            if not adj[node]:
                return True

            visited.add(node)

            for neighbor in adj[node]:
                if not dfs(neighbor):
                    return False

            visited.remove(node)
            adj[node] = []

            return True

        for node in range(numCourses):
            if not dfs(node):
                return False
                
        return True
