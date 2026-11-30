
from typing import List

class Solution:
    def sumAndMultiply(self, s: str, queries: List[List[int]]) -> List[int]:

        MOD = 10**9 + 7
        n = len(s)

        prefix_num = [0] * (n + 1)
        prefix_sum = [0] * (n + 1)
        prefix_count = [0] * (n + 1)

        # Build prefix arrays
        for i in range(n):
            digit = int(s[i])

            prefix_num[i + 1] = prefix_num[i]
            prefix_sum[i + 1] = prefix_sum[i]
            prefix_count[i + 1] = prefix_count[i]

            if digit != 0:
                prefix_num[i + 1] = (
                    prefix_num[i] * 10 + digit
                ) % MOD

                prefix_sum[i + 1] += digit
                prefix_count[i + 1] += 1

        # Precompute powers of 10
        power = [1] * (n + 1)

        for i in range(1, n + 1):
            power[i] = (power[i - 1] * 10) % MOD

        answer = []

        for l, r in queries:

            count = prefix_count[r + 1] - prefix_count[l]

            total_sum = prefix_sum[r + 1] - prefix_sum[l]

            x = (
                prefix_num[r + 1]
                - prefix_num[l] * power[count]
            ) % MOD

            answer.append((x * total_sum) % MOD)

        return answer
