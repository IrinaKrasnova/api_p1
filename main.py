import os
from dotenv import load_dotenv
import requests
from datetime import datetime

load_dotenv()

API_KEY = os.getenv("API_KEY")

# API_KEY = "Z9GNJwXtmf7AqvINl2fZNTHMoo5lkdq7"

url = f"https://calendarific.com/api/v2/holidays?api_key={API_KEY}&country=US&year=2025"

response = requests.get(url)
# try:
#     data = response.json()
#     holidays = data.get("response", {}).get("holidays", [])
# except (ValueError, AttributeError):
#     holidays = []

# for h in holidays:
#     print(h.get("name", "Без названия"))

holidays = response.json().get("response", {}).get("holidays", [])

# Красивый вывод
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