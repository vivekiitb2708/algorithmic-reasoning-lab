from collections import deque
from bisect import bisect_left
import heapq

def binary_search(values, target):
    """First matching index in sorted input, or -1."""
    i = bisect_left(values, target)
    return i if i < len(values) and values[i] == target else -1

def two_sum(values, target):
    seen = {}
    for i, x in enumerate(values):
        if target-x in seen:
            return seen[target-x], i
        seen[x] = i
    return None

def merge_intervals(intervals):
    if any(a > b for a,b in intervals):
        raise ValueError('Reversed interval')
    out = []
    for a,b in sorted(intervals):
        if out and a <= out[-1][1]:
            out[-1] = (out[-1][0], max(b,out[-1][1]))
        else:
            out.append((a,b))
    return out

def max_subarray(values):
    if not values:
        raise ValueError('Empty sequence')
    best = current = values[0]
    for i in range(1, len(values)):
        x = values[i]
        current = max(x,current+x)
        best = max(best,current)
    return best

def coin_change(coins, amount):
    if amount < 0 or any(c <= 0 for c in coins):
        raise ValueError('Invalid amount or denomination')
    dp = [0]+[amount+1]*amount
    for i in range(1,amount+1):
        dp[i] = min((dp[i-c]+1 for c in coins if c<=i), default=amount+1)
    return dp[amount] if dp[amount]<=amount else -1

def grid_distance(grid, start, end):
    """Shortest four-direction route; 0 is open, 1 blocked."""
    if not grid or not grid[0] or any(len(r)!=len(grid[0]) for r in grid):
        raise ValueError('Expected rectangular nonempty grid')
    h,w=len(grid),len(grid[0])
    def valid(p):
        r,c=p
        return 0<=r<h and 0<=c<w and grid[r][c]==0
    if not valid(start) or not valid(end): return -1
    q=deque([(start,0)]); seen={start}
    while q:
        (r,c),d=q.popleft()
        if (r,c)==end: return d
        for p in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
            if valid(p) and p not in seen:
                seen.add(p); q.append((p,d+1))
    return -1

def dijkstra(graph, source):
    if any(w<0 for edges in graph.values() for _,w in edges):
        raise ValueError('Negative edge')
    dist={source:0}; q=[(0,0,source)]; serial=0
    while q:
        d,_,u=heapq.heappop(q)
        if d!=dist[u]: continue
        for v,w in graph.get(u,[]):
            if d+w<dist.get(v,float('inf')):
                dist[v]=d+w; serial+=1; heapq.heappush(q,(d+w,serial,v))
    return dist

def matrix_multiply(a,b):
    if not a or not b or not a[0] or not b[0] or any(len(r)!=len(a[0]) for r in a) or any(len(r)!=len(b[0]) for r in b) or len(a[0])!=len(b):
        raise ValueError('Incompatible matrices')
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
