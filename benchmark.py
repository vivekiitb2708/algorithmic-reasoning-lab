from algorithms.core import max_subarray
from random import Random
from timeit import repeat
from statistics import median

def brute(a):
    best=a[0]
    for i in range(len(a)):
        total=0
        for x in a[i:]:
            total+=x; best=max(best,total)
    return best

if __name__=='__main__':
    rng=Random(42)
    print('n,linear_ms,quadratic_ms')
    for n in (100,500,1000):
        a=[rng.randint(-100,100) for _ in range(n)]
        assert max_subarray(a)==brute(a)
        times=[median(repeat(lambda: f(a),number=1,repeat=5))*1000 for f in (max_subarray,brute)]
        print(f'{n},{times[0]:.4f},{times[1]:.4f}')
