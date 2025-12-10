# .bachynskyi_3
import csv
import datetime
from openpyxl import Workbook

CSV_FILE = "employees.csv"
XLSX_FILE = "employees.xlsx"

def calculate_age(birthdate_str):
    try:
        birthdate = datetime.datetime.strptime(birthdate_str, "%Y-%m-%d").date()
        today = datetime.date.today()
        age = today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))
        return age
    except ValueError:
        return 0

def create_xlsx():
    try:
        # Зчитування CSV
        with open(CSV_FILE, mode='r', encoding='utf-8') as f:
            reader = csv.reader(f)
            data = list(reader)
        
        if not data:
            print("CSV файл порожній.")
            return

        header = data[0]
        rows = data[1:]

        # Створення Excel книги
        wb = Workbook()
        
        # Словник для аркушів
        sheets = {
            "all": wb.active,
            "younger_18": wb.create_sheet("younger_18"),
            "18-45": wb.create_sheet("18-45"),
            "45-70": wb.create_sheet("45-70"),
            "older_70": wb.create_sheet("older_70")
        }
        sheets["all"].title = "all"

        # Записуємо заголовки на всі аркуші
        for sheet in sheets.values():
            sheet.append(header + ["Вік"]) # Додаємо колонку Вік у файл, для зручності

        for row in rows:
            # row[4] - це індекс колонки "Дата народження"
            age = calculate_age(row[4])
            row_with_age = row + [age]

            # Запис в all
            sheets["all"].append(row_with_age)

            # Розподіл за віком
            if age < 18:
                sheets["younger_18"].append(row_with_age)
            elif 18 <= age <= 45:
                sheets["18-45"].append(row_with_age)
            elif 45 < age <= 70:
                sheets["45-70"].append(row_with_age)
            else:
                sheets["older_70"].append(row_with_age)

        wb.save(XLSX_FILE)
        print("Ok")

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    except PermissionError:
        print(f"Помилка: Неможливо створити XLSX файл (можливо, він відкритий в іншій програмі).")
    except Exception as e:
        print(f"Непередбачена помилка: {e}")

if __name__ == "__main__":
    create_xlsx()