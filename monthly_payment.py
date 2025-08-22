import os

def calculate_monthly_payment(principal, annual_rate, years):
    rate = annual_rate / 100 / 12  # omvandla till månadsränta
    months = years * 12  # omvandla år till månader
    payment = (principal * rate) / (1 - (1 + rate) ** -months)
    return payment

# sudda skärmen
os.system('cls')

# ta in avbetalningsinformation
principal = float(input("Lånebelopp: "))
annual_rate = float(input("Årsränta (%): "))
years = int(input("Löptid (år): "))

# skriv ut månatlig avbetalning
payment = calculate_monthly_payment(principal, annual_rate, years)
print(f"Din månatliga betalning är: {payment:.2f} kr")