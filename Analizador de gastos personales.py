import csv
import matplotlib.pyplot as plt

gastos = []

print("=== Analizador de gastos Personales ===")

while True:
    categoria = input("categoria del gasto (o 'salir'):").strip()
    if categoria.lower()=="salir":
        break

    try:
        monto = float(input("Monto del gasto: "))
    except ValueError:
        print("Monto invalido. Intenta de nuevo.")
        continue

    gastos.append({"categoria": categoria, "monto":monto})
    print("Gasto agregado.\n")

if not gastos:
    print("No se registraron gastos.")
    exit()

total = sum(g["monto"]for g in gastos)
promedio = total/ len(gastos)

gastos_por_categoria = {}
for g in gastos:
    gastos_por_categoria[g["categoria"]] = (
        gastos_por_categoria.get(g["categoria"], 0) + g["monto"]
    )

    print("\nResumen:")
    print(f"Gastos total: ${total:.2f}")

    with open("gastos.csv", "w", newline="", encoding="utf-8") as archivo:
        writer = csv.DictWriter(archivo, fieldnames=["categoria", "monto"])
        writer.writeheader()
        writer.writerows(gastos)

    print("Datos guardados en gastos.csv")

categorias = list(gastos_por_categoria.Keys())
montos = list(gastos_por_categoria.values())

plt.figure()
plt.bar(categorias, montos)
plt.title("Gastos por categoria")
plt.xlabel("categoria")
plt.ylabel("Monto")
plt.tight_layout()
plt.show()
