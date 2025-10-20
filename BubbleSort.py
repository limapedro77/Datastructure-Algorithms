def bubbleSort(array):
    size = len(array)
    
    for _ in array: # controla quantas vezes o array é percorrido
        print(array)
        is_sorted = True # permite que se for o melhor caso o ainda fique o(n) em temporal
        for i in range(size - 1):   # controla as comparações para cada vez que é percorrido
            if array[i] > array[i+1]:
                is_sorted = False
                array[i], array[i+1] = array[i+1], array[i]
            if is_sorted:
                return
                
bubbleSort([1,2,3,4,5])
            
#For aninhado recomendado para as situações: 
#   - comparar elementos entre si
#   - analisar elementos bidimensionais
#   - executar operações repetidas dentro de um laço