# LeetCode 191. Number of 1 Bits

## 1. Algorithms & Asymptotics

### Approach 1: Brute Force
* **Strategy:** Loop through every bit of the binary representation of 'n' and count the number of set bits.
* **Time Complexity:** $O(N)$ (NOTE: N is the bitwidth of int n)
* **Space Complexity:** $O(N)$

### Approach 2: Brian Kernighan’s Algorithm
* **NOTE:** Brian Kernighan’s Algorithm is an optimized bit-manipulation method used to count the number of set bits (1s) in the binary representation of an integer. Instead of inspecting every bit sequentially, the algorithm optimizes the process by jumping directly between set bits.
* **Strategy:** Iterate n by eliminating every least significant set bits by taking n & (n - 1).
* **Time Complexity:** $O(S)$ (NOTE: S is the number of set bits, S < N)
* **Space Complexity:** $O(S)$

---

## 2. Hardware Implications & PPA

