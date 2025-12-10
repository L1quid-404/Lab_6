# .bachynskyi_3
import csv
import random
import os
from faker import Faker
from datetime import date

fake = Faker('uk_UA')

male_patronymics = [
    "Олександрович", "Іванович", "Петрович", "Миколайович", "Васильович",
    "Дмитрович", "Сергійович", "Андрійович", "Юрійович", "Володимирович",
    "Михайлович", "Вікторович", "Олегович", "Євгенович", "Анатолійович",
    "Григорович", "Богданович", "Ярославович", "Романович", "Степанович"
]

female_patronymics = [
    "Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Василівна",
    "Дмитрівна", "Сергіївна", "Андріївна", "Юріївна", "Володимирівна",
    "Михайлівна", "Вікторівна", "Олегівна", "Євгенівна", "Анатоліївна",
    "Григорівна", "Богданівна", "Ярославівна", "Романівна", "Степанівна"
]

def generate_employees(count=2000):
    employees = []
    males_count = int(count * 0.6)
    females_count = count - males_count
    
    for _ in range(males_count):
        employees.append({
            "Прізвище": fake.last_name_male(),
            "Ім’я": fake.first_name_male(),
            "По батькові": random.choice(male_patronymics),
            "Стать": "Чоловіча",
            "Дата народження": fake.date_between(start_date=date(1938, 1, 1), end_date=date(2008, 12, 31)),
            "Посада": fake.job(),
            "Місто проживання": fake.city(),
            "Адреса проживання": fake.address().replace('\n', ', '),
            "Телефон": fake.phone_number(),
            "Email": fake.email()
        })
        
    for _ in range(females_count):
        employees.append({
            "Прізвище": fake.last_name_female(),
            "Ім’я": fake.first_name_female(),
            "По батькові": random.choice(female_patronymics),
            "Стать": "Жіноча",
            "Дата народження": fake.date_between(start_date=date(1938, 1, 1), end_date=date(2008, 12, 31)),
            "Посада": fake.job(),
            "Місто проживання": fake.city(),
            "Адреса проживання": fake.address().replace('\n', ', '),
            "Телефон": fake.phone_number(),
            "Email": fake.email()
        })
    
    random.shuffle(employees)
    return employees

def save_to_csv(filename, data):
    fieldnames = ["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", 
                  "Посада", "Місто проживання", "Адреса проживання", "Телефон", "Email"]
    
    # Визначаємо шлях до поточної папки скрипта
    base_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(base_dir, filename)

    try:
        with open(full_path, mode='w', encoding='utf-8', newline='') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        print(f"Дані успішно збережено у файл: {full_path}")
    except IOError as e:
        print(f"Помилка при записі у файл: {e}")

if __name__ == "__main__":
    print("Генерація даних...")
    data = generate_employees(2000)
    save_to_csv("employees.csv", data)