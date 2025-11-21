from datetime import date

def calculate_days():
    try:
        print("Введіть першу дату (рік, місяць, день):")
        y1 = int(input("Рік: "))
        m1 = int(input("Місяць: "))
        d1 = int(input("День: "))

        print("Введіть другу дату (рік, місяць, день):")
        y2 = int(input("Рік: "))
        m2 = int(input("Місяць: "))
        d2 = int(input("День: "))

        date_one = date(y1, m1, d1)
        date_two = date(y2, m2, d2)

        delta = date_two - date_one
        
        print(f"Різниця в днях: {abs(delta.days)}")

    except ValueError:
        print("Error: Введіть коректні числа")

if __name__ == "__main__":
    calculate_days()
