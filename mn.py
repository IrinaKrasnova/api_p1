import os
from dotenv import load_dotenv
import requests
from datetime import datetime

COUNTRY = "US"
YEAR = 2025

def get_holidays(api_key, country, year):
    url = f"https://calendarific.com/api/v2/holidays?api_key={api_key}&country={country}&year={year}"
    response = requests.get(url)
    data = response.json()

    if isinstance(data, dict):
        holidays = data.get("response", {}).get("holidays", [])
    else:
        holidays = []

    return holidays

def print_holidays(holidays):
    for holiday in holidays:
        iso_date = holiday.get("date", {}).get("iso", "")
        if iso_date:
            date_obj = datetime.fromisoformat(iso_date)
            formatted_date = date_obj.strftime("%d %B")
        else:
            formatted_date = "Дата неизвестна"

        name = holiday.get("name", "Без названия")
        description = holiday.get("description", "Описание отсутствует")

        print(f"Дата: {formatted_date}")
        print(f"Название праздника: {name}")
        print(f"Описание: {description}")
        print("-" * 40)

def main():
    load_dotenv()  # Загружаем переменные из .env
    api_key = os.getenv("API_KEY")

    if not api_key:
        print("Ошибка: API_KEY не найден. Проверь файл .env")
        return

    holidays = get_holidays(api_key, COUNTRY, YEAR)
    print_holidays(holidays)

if __name__ == "__main__":
    main()