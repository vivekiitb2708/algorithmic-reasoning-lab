import unittest
import random
from algorithms.core import *
class TestAlgorithms(unittest.TestCase):
    def test_search(self):
        self.assertEqual(binary_search([1,2,2,3],2),1)
        self.assertEqual(binary_search([],1),-1)
    def test_two_sum(self):
        self.assertEqual(two_sum([3,3],6),(0,1))
        self.assertIsNone(two_sum([3],6))
    def test_intervals(self):
        self.assertEqual(merge_intervals([(3,5),(1,3),(8,9)]),[(1,5),(8,9)])
        with self.assertRaises(ValueError): merge_intervals([(2,1)])
    def test_subarray(self):
        self.assertEqual(max_subarray([-5,-2,-9]),-2)
        with self.assertRaises(ValueError): max_subarray([])
    def test_coins(self):
        self.assertEqual(coin_change([1,3,4],6),2)
        self.assertEqual(coin_change([2],3),-1)
        self.assertEqual(coin_change([],0),0)
        with self.assertRaises(ValueError): coin_change([0],5)
    def test_grid(self):
        self.assertEqual(grid_distance([[0,1],[0,0]],(0,0),(1,1)),2)
        self.assertEqual(grid_distance([[0,1,0]],(0,0),(0,2)),-1)
        with self.assertRaises(ValueError): grid_distance([[0],[0,1]],(0,0),(1,0))
    def test_dijkstra(self):
        self.assertEqual(dijkstra({'a':[('b',5),('c',1)],'c':[('b',1)]},'a'),{'a':0,'b':2,'c':1})
        with self.assertRaises(ValueError): dijkstra({'a':[('b',-1)]},'a')
    def test_matrix(self):
        self.assertEqual(matrix_multiply([[1,2],[3,4]],[[5],[6]]),[[17],[39]])
        with self.assertRaises(ValueError): matrix_multiply([[1,2]],[[1]])
    def test_random_subarray(self):
        rng=random.Random(42)
        for _ in range(200):
            a=[rng.randint(-10,10) for _ in range(rng.randint(1,15))]
            self.assertEqual(max_subarray(a),max(sum(a[i:j]) for i in range(len(a)) for j in range(i+1,len(a)+1)))
    def test_random_two_sum(self):
        rng=random.Random(43)
        for _ in range(200):
            a=[rng.randint(-8,8) for _ in range(rng.randrange(15))]; t=rng.randint(-16,16)
            expected=any(a[i]+a[j]==t for i in range(len(a)) for j in range(i+1,len(a)))
            result=two_sum(a,t)
            self.assertEqual(result is not None,expected)
            if result is not None:
                i,j=result; self.assertNotEqual(i,j); self.assertEqual(a[i]+a[j],t)
if __name__=='__main__': unittest.main()
