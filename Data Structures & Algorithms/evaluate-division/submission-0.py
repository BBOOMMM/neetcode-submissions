class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        parent = {}
        weight = {}

        def find(x, w):
            if x == parent[x]:
                return x, w
            parent[x], weight[x] = find(parent[x], w * weight[x])
            return parent[x], weight[x]
        
        def union(x, y, value):
            root_x, weight_x = find(x, 1)
            root_y, weight_y = find(y, 1)
            parent[root_y] = root_x
            weight[root_y] = weight_x / weight_y * value

        for i in range(len(equations)):
            a, b, value = equations[i][0], equations[i][1], values[i]
            if a not in parent:
                parent[a] = a
                weight[a] = 1
            if b not in parent:
                parent[b] = b
                weight[b] = 1
            union(a, b, value)
        
        ans = []
        for i in range(len(queries)):
            a, b = queries[i][0], queries[i][1]
            if a not in parent or b not in parent:
                ans.append(-1)
                continue
            root_a, weight_a = find(a, 1)
            root_b, weight_b = find(b, 1)
            if root_a != root_b:
                ans.append(-1)
            else:
                ans.append(weight_b/weight_a)
        
        return ans
