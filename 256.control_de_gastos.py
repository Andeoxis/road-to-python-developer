gastos = []
for i in range(3):
    descripcion = input("Gasto: ").lower()
    monto = float(input("Monto: "))
    gastos.append({"descripcion": descripcion, "monto": monto})
total = 0
for gasto in gastos:
    print(gasto["descripcion"], gasto["monto"])
    total = total + gasto["monto"]
print("Total:", total)
mayor = gastos[0]
for gasto in gastos:
    if gasto["monto"] > mayor["monto"]:
        mayor = gasto
print("Gasto mayor:", mayor["descripcion"], mayor["monto"])