capital = float(input("Ingresa el capital inicial: "))
tasa = float(input("Ingresa la tasa de interés mensual (ejemplo 0.05 para 5%): "))
meses = int(input("Ingresa el número de meses: "))

print("acumulación del saldo mes a mes:")

for mes in range(1, meses + 1):
    saldo = capital * (1 + tasa * mes)  
    print(f"Mes {mes}: Saldo = {saldo:.2f}")

print(f"Saldo final después de {meses} meses: {saldo:.2f}")
   