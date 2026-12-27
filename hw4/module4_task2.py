def get_cats_info(path):
    cats = []

    try:
        with open(path, encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                cat_id, name, age = line.split(",")
                cats.append({"id": cat_id, "name": name, "age": age})

    except FileNotFoundError:
        print(f"Файл не знайдено: {path}")
        return []
    except UnicodeDecodeError:
        print(f"Файл пошкоджений або має кодування, відмінне від UTF-8: {path}")
        return []
    except ValueError as error:
        print(f"Некоректний формат даних: {error}")
        return []
    except OSError as error:
        print(f"Не вдалося прочитати файл: {error}")
        return []

    return cats

cats_info = get_cats_info("cats_file.txt")
print(cats_info)
