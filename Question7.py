import calendar
year = int(input("Enter the year: "))
month = input("Enter the month (number or name): ")
month_number = {"january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
                "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12} 
if month.isdigit():
    month = int(month)
else:
    month = month_number[month.lower()]
print(calendar.month(year, month))