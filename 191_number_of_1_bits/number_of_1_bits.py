class Solution:
    # Approach 1: Brute Force
    def hammingWeight1a(self, n: int) -> int:
        count = 0
        n_str = str(bin(n))
        iter_space = len(n_str)
        for _ in range(iter_space):
            if n_str[0] == '1':
                count += 1
            n_str = n_str[1:]
            # n_str[1:] creates new sliced str objects
            # This technically leads to O(N^2) space complexity assuming N is the number of bits of int n.
        return count
    
    def hammingWeight1b(self, n: int) -> int:
        count = 0
        n_str = str(bin(n))
        # Sol: simply iterate the string by the chars.
        for bit_char in n_str:
            if bit_char == '1':
                count += 1
        return count
    
    # Approach 2: Brian Kernighan’s Algorithm
    def hammingWeight2(self, n: int) -> int:
        count = 0
        while n:
            n = n & (n - 1)
            count += 1
        return count
    

