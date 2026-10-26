from collections import deque

def isBipartite(graph):
    """
    :type graph: List[List[int]]
    :rtype: bool
    """
    N = len(graph)
    vist = [-1 for _ in range(N)]
    q = deque()

    for i in range(N):
        if vist[i] == -1:
            q.append(i)
            vist[i] = 0
            while len(q) > 0:
                u = q.popleft()
                t = 1 - vist[u]
        
                for v in graph[u]:
                    if vist[v] == -1:
                        vist[v] = t
                        q.append(v)
                    elif vist[u] == vist[v]:
                        return False
    return True