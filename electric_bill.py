import datetime

TAX = 1.25

RED_START = "\033[31m"
RED_END = "\033[0m"

start_year = input("Skriv in start året: ")
start_month = input("Skriv in start månad: ")
start_day = input("Skriv in start dag: ")

end_year = input("Skriv in slut året: ")
end_month = input("Skriv in slut månad: ")
end_day = input("Skriv in slut dag: ")

start_meter = input("Skriv in elmätarens startvärde: ")
end_meter = input("Skriv in elmätarens slutvärde: ")

day_fare = input("Skriv in dagsavgiften: ")
kwh_price = input("Skriv in kw/h priset: ")

start_year = int(start_year)
start_month = int(start_month)
start_day = int(start_day)
end_year = int(end_year)
end_month = int(end_month)
end_day = int(end_day)
start_meter = int(start_meter)
end_meter = int(end_meter)
day_fare = float(day_fare)
kwh_price = float(kwh_price)

start_date = datetime.datetime(start_year, start_month, start_day)
end_date = datetime.datetime(end_year, end_month, end_day)

days = (end_date - start_date).days
meter_diff = end_meter - start_meter

total = day_fare * days
total += meter_diff * kwh_price
total *= TAX

print(f"Total kostnad efter skatt: {RED_START}{total}{RED_END}kr")
print(f"Dagar: {days}, Konsumerad ström: {meter_diff} kw/h")
print("Formula: pris = (dagar * dagsavgift + konsumerad ström * strömpris) * moms")
print(f"{total}kr = ({days} * {day_fare}kr + {meter_diff} * {kwh_price}kr/kwh) * {TAX}")