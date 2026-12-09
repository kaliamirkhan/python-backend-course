
items = []

while True:
    line = input("Введите товар (название цена количество): ")

    if line == "":
        break

    parts = line.rsplit(maxsplit=2)

    if len(parts) != 3:
        print("Неверный формат. Попробуйте ещё раз.")
        continue

    name = parts[0]

    try:
        price = float(parts[1])
        quantity = int(parts[2])
    except ValueError:
        print("Цена и количество должны быть числами.")
        continue

    if quantity <= 0 or price <= 0:
        print("Цена и количество должны быть больше нуля.")
        continue

    items.append((name, price, quantity))

total = 0

print("\nЧЕК")
print("-" * 45)

for name, price, quantity in items:
    amount = price * quantity
    total += amount

    print(f"{name:<15} {quantity} x {price:.2f} = {amount:.2f}")

print("-" * 45)

if total >= 30000:
    discount = total * 0.10
elif total >= 10000:
    discount = total * 0.05
else:
    discount = 0

print(f"{'Итого:':<30} {total:.2f}")
print(f"{'Скидка:':<30} {discount:.2f}")
print(f"{'К оплате:':<30} {total - discount:.2f}")
