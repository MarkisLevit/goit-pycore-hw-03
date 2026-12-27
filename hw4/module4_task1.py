# go it hw4
import csv


def calculate_salary_stats(file_path: str) -> tuple[float, float]:
    total_salary = 0.0
    employee_count = 0

    try:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            for row in csv.reader(file):
                if not row: 
                    continue
                if len(row) != 2:
                    raise ValueError(f"Очікувався рядок у форматі ім'я,зарплата: {row}")

                total_salary += float(row[1])
                employee_count += 1

        average_salary = total_salary / employee_count
    except FileNotFoundError:
        print(f"Файл не знайдено: {file_path}")
        return 0, 0
    except UnicodeDecodeError:
        # Підклас ValueError, тому перевіряється раніше за нього
        print(f"Файл пошкоджений або має кодування, відмінне від UTF-8: {file_path}")
        return 0, 0
    except ValueError as error:
        print(f"Некоректний формат даних: {error}")
        return 0, 0
    except OSError as error:
        print(f"Не вдалося прочитати файл: {error}")
        return 0, 0

    # Захист від ділення на нуль, якщо у файлі немає записів
    if employee_count == 0:
        return 0, 0
    return total_salary, average_salary

total, average = calculate_salary_stats("m4_file.txt")
print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")

