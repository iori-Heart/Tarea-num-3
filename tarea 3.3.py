maximo = None
minimo = None

print("Ingresa números enteros (termina con -1):")

while True:
    numero = int(input("Número: "))
    
    if numero == -1:
        break
    
    if maximo is None and minimo is None:
        maximo = numero
        minimo = numero
    else:
        if numero > maximo:
            maximo = numero
        if numero < minimo:
            minimo = numero


if maximo is None and minimo is None:
    print("No ingresaste ningún número válido.")
else:
    print(f"Máximo: {maximo}")
    print(f"Mínimo: {minimo}")
