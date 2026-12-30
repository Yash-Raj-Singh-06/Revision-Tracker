from datetime import date, timedelta

raw = input("Enter start date (YYYY-MM-DD): ")  # e.g., 2026-12-20
days_to_add = int(input("Days to add: "))         # e.g., 15

start_date = date.fromisoformat(raw)
next_date = start_date + timedelta(days=days_to_add)

print(next_date.isoformat())  # 2027-01-04 (month and year roll over automatically)from datetime import date, timedelta

raw = input("Enter start date (YYYY-MM-DD): ")  # e.g., 2026-12-20
days_to_add = int(input("Days to add: "))         # e.g., 15

start_date = date.fromisoformat(raw)
next_date = start_date + timedelta(days=days_to_add)

#hello
print(next_date.isoformat())  # 2027-01-04 (month and year roll over automatically)
