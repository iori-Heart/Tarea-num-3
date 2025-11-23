X = int(input("Ingresa un número entero positivo: "))

resta = 1       
contador = 0    

while X >= 0:
    X -= resta      
    resta += 2          
    contador += 1       

print(f"La raíz cuadrada entera es: {contador - 1}")

