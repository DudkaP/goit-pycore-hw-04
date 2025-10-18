import os

def total_salary(path):
    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        salaries = []
        for line in lines:
            line = line.strip()
            if not line:
                continue
            try:
                name, salary = line.split(",")
                salaries.append(float(salary))
            except ValueError:
                print(f"⚠️ Пропущено некоректний рядок: {line}")

        if not salaries:
            return 0, 0

        total = sum(salaries)
        average = total / len(salaries)
        return total, average

    except FileNotFoundError:
        print(f"❌ Файл '{path}' не знайдено.")
        return 0, 0
    except Exception as e:
        print(f"⚠️ Помилка при обробці файлу: {e}")
        return 0, 0


if __name__ == "__main__":
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "salary_file.txt")

    total, average = total_salary(file_path)
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")
