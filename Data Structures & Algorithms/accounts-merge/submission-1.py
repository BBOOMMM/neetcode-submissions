class Solution:
    def accountsMerge(self, accounts: List[List[str]]) -> List[List[str]]:
        edges = defaultdict(list)
        father_name = defaultdict()
        parent = defaultdict()
        for account in accounts:
            name = account[0]
            for i in range(1, len(account)):
                edges[account[1]].append(account[i])
                father_name[account[i]] = name
                parent[account[i]] = account[i]
        
        def find(x):
            if x==parent[x]:
                return x
            parent[x] = find(parent[x])
            return parent[x]
        
        def union(x, y):
            root_x = find(x)
            root_y = find(y)
            if root_x == root_y:
                return False
            parent[root_x] = root_y
            return True
        
        for x in edges:
            for y in edges[x]:
                # x, y之间有一条边
                union(x, y)
        
        groups = defaultdict(list)
        for node in parent:
            # parent 都相同的是一组
            cur_parent = find(node)
            groups[cur_parent].append(node)
        
        ans = []
        for group_name in groups:
            cur = [father_name[group_name]]
            cur.extend(groups[group_name])
            ans.append(cur)

        return ans






