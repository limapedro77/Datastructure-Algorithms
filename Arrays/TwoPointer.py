# Técnica two pointer para arrays iniciando na primeira posição e na última posição

array = [2, 7, 11, 15]
array.sort()

nums = list(enumerate(array))
nums.sort(key=lambda x: x[1])

target = 9

left =  0
right = len(array) - 1

for i in range(len(array)):
    soma = nums[left][1] + nums[right][1]
    if soma > target:
        right -= 1
    elif soma < target:
        left += 1
    elif soma == target:
        print([nums[left][0], nums[right][0]])
# Utilizamos a função enumerate que cria uma tupla com a posição e valor de cada elemento do array