import os

def get_cats_info(path):
    cats = []

    try:
        with open(path, "r", encoding="utf-8") as file:
            lines = file.readlines()

        for line in lines:
            line = line.strip()
            if not line:
                continue

            try:
                cat_id, name, age = line.split(",")
                cats.append({
                    "id": cat_id,
                    "name": name,
                    "age": age
                })
            except ValueError:
                print(f"⚠️ Пропущено некоректний рядок: {line}")

        return cats

    except FileNotFoundError:
        print(f"❌ Файл '{path}' не знайдено.")
        return []
    except Exception as e:
        print(f"⚠️ Помилка при обробці файлу: {e}")
        return []


if __name__ == "__main__":
    current_dir = os.path.dirname(__file__)
    file_path = os.path.join(current_dir, "cats_file.txt")

    cats_info = get_cats_info(file_path)
    print(cats_info)
