presupuesto = float(input("¿Cuánto dinero tienes para esta semana? Bs: "))

transporte = float(input("Gasto en transporte: Bs "))
alimentacion = float(input("Gasto en alimentación: Bs "))
materiales = float(input("Gasto en materiales de estudio: Bs "))
extras = float(input("Gastos extras: Bs "))

total = transporte + alimentacion + materiales + extras
saldo = presupuesto - total

print("RESUMEN SEMANAL")
print("Total gastado:", total, "Bs")

if saldo > 0:
    print("Te sobran", saldo, "Bs")
elif saldo == 0:
    print("Has utilizado todo tu presupuesto.")
else:
    print("Has gastado", abs(saldo), "Bs más de tu presupuesto.")