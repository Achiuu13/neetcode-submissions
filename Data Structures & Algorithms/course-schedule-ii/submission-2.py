class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        m = defaultdict(list)
        res = []

        for u, v in prerequisites:
            m[u].append(v)

        visited = set()
        visiting = set()

        def dfs(course):
            if course in visiting:
                return False
            if course in visited:
                return True
            visiting.add(course)
            for preq in m[course]:
                if not dfs(preq):
                    return False
            visiting.remove(course)
            visited.add(course)
            res.append(course)
            return True
        for course in range(numCourses):
            if not dfs(course):
                return []
        return res