# Técnica de sliding window

array = [2, 1, 5, 1, 3, 2]

def sliding_window(arr, k):
    l = 0
    somaAtual = sum(arr[:k])
    maxSoma = somaAtual

    for r in range(k, len(arr)):
        somaAtual += arr[r] - arr[l]
        l += 1
        maxSoma = max(maxSoma, somaAtual)
    return maxSoma

print(sliding_window(array, 3))