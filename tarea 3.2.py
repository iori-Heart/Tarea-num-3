
   numero = int(input("Ingresa un número entero positivo: "))

binario = ""  

while numero > 0:
    digito = numero % 2         
    binario = str(digito) + binario  
    numero = numero // 2         

print("El número en binario es:", binario)