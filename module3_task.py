import random
import re
from datetime import datetime


def get_days_from_today(date_str):
    try:
        date = datetime.strptime(date_str, "%Y-%m-%d").date()
    except (ValueError, TypeError):
        return None
    return (datetime.today().date() - date).days


def get_ticket_numbers(min_num, max_num, quantity):
    for value in (min_num, max_num, quantity):
        if not isinstance(value, int):
            return []
    if min_num < 1 or max_num > 1000 or min_num > max_num:
        return []
    if quantity < 1 or quantity > max_num - min_num + 1:
        return []
    return sorted(random.sample(range(min_num, max_num + 1), quantity))


def normalize_phone(phone_number):
    phone = re.sub(r"\D","", phone_number)
    if not phone.startswith("+"):
        # Add the international code '+38', if it is not there
        phone = "+38" + phone.lstrip("38")
    return phone


if __name__ == "__main__":
    print(get_days_from_today("2021-10-09"))

    lottery_numbers = get_ticket_numbers(1, 49, 6)
    print("Ваші лотерейні числа:", lottery_numbers)

    raw_numbers = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]
    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
