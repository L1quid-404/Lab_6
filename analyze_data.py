# .bachynskyi_3
import pandas as pd
import matplotlib.pyplot as plt
import datetime

CSV_FILE = "employees.csv"

def calculate_age(birthdate_str):
    birthdate = datetime.datetime.strptime(birthdate_str, "%Y-%m-%d")
    today = datetime.datetime.today()
    return today.year - birthdate.year - ((today.month, today.day) < (birthdate.month, birthdate.day))

def get_age_category(age):
    if age < 18:
        return "younger_18"
    elif 18 <= age <= 45:
        return "18-45"
    elif 45 < age <= 70:
        return "45-70"
    else:
        return "older_70"

def analyze():
    try:
        # Зчитування даних
        df = pd.read_csv(CSV_FILE)
        print("Ok")

        # Додавання колонки віку
        df['Age'] = df['Дата народження'].apply(calculate_age)
        
        # Додавання колонки категорії віку
        df['Category'] = df['Age'].apply(get_age_category)

        # 1. Підрахунок статі
        gender_counts = df['Стать'].value_counts()
        print("\n--- Розподіл за статтю ---")
        print(gender_counts)
        
        plt.figure(figsize=(6, 6))
        gender_counts.plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['skyblue', 'pink'])
        plt.title('Співробітники за статтю')
        plt.ylabel('')
        plt.show()

        # 2. Підрахунок вікових категорій
        category_counts = df['Category'].value_counts()
        print("\n--- Розподіл за віковими категоріями ---")
        print(category_counts)

        plt.figure(figsize=(8, 5))
        category_counts.plot(kind='bar', color='green')
        plt.title('Співробітники за віковими категоріями')
        plt.xlabel('Категорія')
        plt.ylabel('Кількість')
        plt.xticks(rotation=0)
        plt.show()

        # 3. Підрахунок статі у кожній категорії
        gender_age_counts = df.groupby(['Category', 'Стать']).size().unstack()
        print("\n--- Розподіл статі за категоріями ---")
        print(gender_age_counts)

        gender_age_counts.plot(kind='bar', stacked=False, figsize=(10, 6))
        plt.title('Стать співробітників за віковими категоріями')
        plt.xlabel('Категорія')
        plt.ylabel('Кількість')
        plt.xticks(rotation=0)
        plt.legend(title='Стать')
        plt.show()

    except FileNotFoundError:
        print("Повідомлення про відсутність, або проблеми при відкритті файлу CSV.")
    except Exception as e:
        print(f"Виникла помилка: {e}")

if __name__ == "__main__":
    analyze()