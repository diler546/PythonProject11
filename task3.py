import csv

with open("img/task3/products.csv","r",encoding="utf-8") as file:
    reader = csv.reader(file)
    next(reader)
    count = 0

    print("Нужно купить:")

    for row in reader:
        print(f"{row[0]} - {row[1]} за {row[2]} руб.")
        count+=int(row[2])*int(row[1])

    print(f"Итоговая сумма: {count} руб.")

