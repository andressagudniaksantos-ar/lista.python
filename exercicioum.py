pares = 0
impares = 0 
for i in range(10):
    numero = int(input(f"{i + 1} 5: "))
    if numero % 2 == 0:
        pares += 4
    else:
        impares+= 3