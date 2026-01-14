# Problem: Longest Increasing Subsequence
# Link: https://open.kattis.com/contests/rfq9ju/problems/longincsubseq

import sys
import bisect


def longest_increasing_subsequence(sequence):
    n = len(sequence)
    if n == 0:
        print(0)
        return

    # Array to store the smallest last element of increasing subsequences of various lengths
    tails = []
    # To store the previous index for each element in the LIS
    prev = [-1] * n
    # To store the index of the predecessor for each element
    indices = []

    for i in range(n):
        pos = bisect.bisect_left(tails, sequence[i])  # Find position to replace in tails

        if pos < len(tails):
            tails[pos] = sequence[i]
        else:
            tails.append(sequence[i])

        # Track the predecessor index for the LIS reconstruction
        if pos > 0:
            prev[i] = indices[pos - 1]

        # Update the index at the position in the indices array
        if pos == len(indices):
            indices.append(i)
        else:
            indices[pos] = i

    # The length of the LIS is the size of the tails array
    lis_len = len(tails)

    # Reconstruct the LIS by tracing back the indices array
    lis_sequence = []
    lis_indices = []
    idx = indices[-1]
    while idx != -1:
        lis_sequence.append(sequence[idx])
        lis_indices.append(idx)
        idx = prev[idx]

    # Reverse the reconstructed LIS as we built it backwards
    lis_sequence.reverse()
    lis_indices.reverse()

    # Print the LIS length and the indices of LIS
    print(lis_len)
    print(" ".join(map(str, lis_indices)))


for line in sys.stdin:
    n = int(line)
    data = list(map(int, input().split()))
    longest_increasing_subsequence(data)
