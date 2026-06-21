class Solution {
    public:
        // Approach 1: Brute Force
        int hammingWeight1(int n) {
            int count = 0;
            for (int i = 0; i < 32; i++) {
                if ((n & 1) == 1) {
                    count += 1;
                }
                n = n >> 1;
            }
            return count;
        }

        // Approach 2: Brian Kernighan’s Algorithm
        int hammingWeight2(int n) {
            int count = 0;
            while (n != 0) {
                n = n & (n - 1);
                count += 1;
            }
            return count;
        }
    };