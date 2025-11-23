N = int(input("Ingresa el tamaño del bloque (ejemplo 5): "))
caracter = input("Ingresa el carácter para el borde: ")

for i in range(N):              
    for j in range(N):          
        if i == 0 or i == N-1 or j == 0 or j == N-1:
            print(caracter, end='')   
        else:
            print(" ", end='')      
    print()  
